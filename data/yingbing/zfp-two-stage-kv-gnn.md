# Yingbing/zfp-two-stage-kv-gnn

## Resumen

`Yingbing/zfp-two-stage-kv-gnn` es un checkpoint de investigacion que agrupa dos grafos neuronales (GNN) para la gestion de la KV cache en un LLM servido: un predictor de niveles ("tiers") que decide antes del prefill donde ubicar cada bloque de 16 tokens (descartar, disco, CPU o GPU) y un modelo de ranking destilado de anchura 64 que, tras el prefill y antes del decoding, ordena los chunks de 512 tokens para compresion ZFP al 20 %, 40 %, 60 % y 80 %. El autor es Yingbing y el repositorio se publica bajo la libreria PyTorch con etiquetas de investigacion (`gnn`, `kv-cache`, `zfp`, `ranking`).

No es un modelo de lenguaje: es un modulo auxiliar que se acopla a un modelo servidor (entrenado y validado con Llama 3.1 8B) sin anadir pasadas forward adicionales al LLM, mediante hooks sobre el prefill normal. Su relevancia practica es que cuantifica el coste de anadir esta capa de decision: en una MI210 con prompts de 5.697-5.916 tokens, el sobrecoste emparejado medido es de 46,40 ms (5,03 %) sobre un prefill de 922,21 ms.

El repo ocupa 0,1 GB, incluye el codigo de carga e inferencia (`two_stage_kv_gnn.py`, `serving_prefill_features.py`) y el bundle `two_stage_model.pt`, pero no contiene pesos del LLM servidor, tokenizador, grafo del corpus, prompts ni caches KV. La evaluacion independiente, la precision de tiers en vivo y la precision de ranking por la ruta de captura completa siguen pendientes segun el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos GNN separadas: predictor de tiers (FastShortQ V18 congelado) y GNN de ranking destilada de anchura 64 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (opera sobre prompts de 5.697-5.916 tokens en las pruebas del autor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `two_stage_model.pt` (checkpoint PyTorch custom, no AutoModel) |

## Arquitectura y entrenamiento

El bundle contiene dos rutas independientes. La primera, ejecutada antes del prefill, recibe las entradas de grafo de FastShortQ (IDs y mascara de tokens, nodos codificados del grafo del corpus, IDs de nodos recuperados, recencia de posicion e IDs de pasaje, IDs de fuente de bloque y puntuaciones de recuperacion), los IDs del prompt y un mapeo explicito de chunks; devuelve tiers para bloques originales de 16 tokens (0 = descartar, 1 = disco, 2 = CPU, 3 = GPU), resumenes de tier por chunk y representaciones cacheadas para el ranking. Los resumenes de tier de chunk toman el maximo sobre bloques solapados y no imponen un presupuesto independiente por chunk. La segunda ruta, tras el prefill, combina esas representaciones cacheadas con 48 features de KV y 32 de atencion extraidas del modelo servidor y produce puntuaciones y ordenacion de chunks a cuatro tasas de compresion.

Solo la ruta de ranking fue afinada; el predictor de tiers y su tabla de embeddings de tokens permanecieron congelados y se verifico su preservacion exacta. El entrenamiento uso 256 preguntas y 64 de calibracion (con reutilizacion de calibracion para seleccion), semilla 45 y epoca 10, con una perdida que combina 70 % de ranking por pares medido y 30 % de ordenacion del profesor (temperatura 2). El objetivo es el error de salida de atencion completa de un chunk aislado; las puntuaciones ordenan chunks dentro de cada tasa y no son estimaciones numericas de dano ni comparables entre tasas.

## Capacidades

- Prediccion de tiers antes del prefill para bloques de 16 tokens con cuatro destinos: descartar, disco, CPU y GPU.
- Resumen de tier por chunk de 512 tokens a partir de bloques solapados.
- Ranking de chunks de 512 tokens tras el prefill, con ordenaciones independientes al 20 %, 40 %, 60 % y 80 % de compresion ZFP.
- Extraccion de features numericas (48 de KV y 32 de atencion) mediante hooks sobre el prefill normal, sin pasadas forward extra del LLM.
- Captura de features en vivo con `ServingPrefillCapture` sobre un modelo servidor compatible.
- Politica por defecto configurable: prioridad aprendida, fraccion GPU 0,05, CPU 0,20, disco 0,25 y `protect_last=2`.
- No es un generador de texto: no tiene capacidades de lenguaje, vision, tool calling ni agentes.

## Casos de uso

- Gestion de memoria KV en servidores LLM de contexto largo: el predictor de tiers decide que bloques de 16 tokens pueden ir a disco, CPU o GPU antes del prefill, lo que permite planificar el reparto de la cache en prompts de miles de tokens (el autor prueba con 5.697-5.916 tokens).
- Compresion selectiva de KV con ZFP: tras el prefill, el ranking ordena los chunks de 512 tokens dentro de cada tasa (20/40/60/80 %) para aplicar compresion a los menos sensibles primero, en lugar de comprimir de forma uniforme.
- Integracion en un pipeline de serving existente: el colector se engancha al prefill del modelo servidor sin pasadas extra, con un sobrecoste medido de 46,40 ms (5,03 %) en MI210; encaja en servicios que ya usan Llama 3.1 8B con KV residente.
- Investigacion sobre politicas de cache: el bundle expone las representaciones intermedias y la politica de tiers, util para experimentar con presupuestos de GPU/CPU/disco y comparar heuristicas de ordenacion.
- Prototipado de compresion de KV en entornos academicos: al ser un modulo PyTorch aislado con codigo de carga incluido, permite reproducir la calibracion (256 preguntas de entrenamiento, 64 de calibracion) y medir la precision de ranking por pares.
- Analisis de sensibilidad por capa: el colector muestrea las capas 0, 10, 21 y 31 del modelo servidor, lo que sirve para estudiar que capas aportan mas informacion al ranking de chunks.

## Benchmarks y rendimiento

Precision de ranking por pares en calibracion: **81,19 %** frente a **81,11 %** en la inicializacion (cambio de 0,074 puntos porcentuales; el autor indica que no es evidencia de mejora significativa). Mide el orden de pares de chunks dentro de la misma pregunta y tasa, excluyendo pares con diferencia de objetivo `log10` menor o igual a 0,1.

Tiempos en MI210, batch 1, tres prompts reales de 5.697-5.916 tokens con diez chunks cada uno, tres repeticiones en caliente:

| Medicion | Mediana |
|---|---:|
| Etapa de tier/politica, pooling/grafo y texto de ranking antes del prefill | 14,78 ms |
| Features numericas y ranking tras el prefill | 31,40 ms |
| Prefill del servidor sin captura | 922,21 ms |
| Prefill del servidor con captura | 923,09 ms |
| Ruta completa hasta el ranking | 968,61 ms |
| Tiempo anadido emparejado | 46,40 ms (5,03 %) |

La codificacion estatica del grafo del corpus cuesta 549,50 ms una vez y se cachea; debe contarse cuando las representaciones no se reutilizan. Son medianas de componentes que no tienen por que sumar, y no son medidas de throughput ni de aceleracion por compresion. Quedan excluidos tokenizacion, recuperacion, carga del modelo, staging CPU-GPU, compresion real y decoding.

## Requisitos de hardware

- GPU con CUDA para cargar el bundle (`TwoStageKVGNN.from_bundle(..., device="cuda")`); las pruebas del autor se hicieron en una AMD MI210.
- VRAM estimada para el modulo auxiliar: no disponible; el repo pesa 0,1 GB, pero el consumo real depende de las representaciones del grafo y de las features capturadas.
- El modelo servidor debe tener KV completo residente en orden original de tokens y proyecciones de query sin fusionar que expongan entradas de RoPE.
- Restricciones del colector actual: 32 capas, dimension de cabeza 128, una unica peticion sin padding, capas muestreadas 0, 10, 21 y 31.
- No hay soporte directo para KV paginado, tensor parallelism, backends fusionados o compilados, forwards concurrentes ni prefill en streaming; requieren adaptadores.
- Opciones de despliegue: carga mediante `huggingface_hub.snapshot_download` y codigo Python propio; no es un checkpoint AutoModel y no se documenta integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 46,40 ms de sobrecoste emparejado por peticion en las condiciones medidas; throughput no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria (predictores GNN de politicas de KV cache con ranking ZFP). Datos no disponibles.

## Limitaciones y advertencias

- La evaluacion independiente, la precision de tiers en vivo y la precision de ranking por la ruta de captura completa siguen pendientes; el 81,19 % procede de features de evaluacion archivadas.
- Preservar los pesos de tiers no demuestra precision de tiers nueva.
- Las puntuaciones de ranking ordenan chunks dentro de una tasa; no son estimaciones de dano numerico, predicciones de F1 ni comparables entre tasas.
- Entrenado y validado con Llama 3.1 8B; otro modelo servidor necesita validacion o reentrenamiento.
- El modelo de ranking se entreno con contexto completo; descartar o reordenar chunks fisicamente antes del prefill cambia la distribucion de entrada y no esta validado.
- Los resumenes de tier por chunk toman el maximo sobre bloques solapados y no garantizan un presupuesto independiente por chunk.
- Las mediciones de eficiencia son de muestra pequena (tres prompts) y no miden throughput, velocidad de compresion ni decoding.
- No se incluyen pesos del LLM servidor, tokenizador, grafo del corpus, prompts ni caches KV.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sesgos, riesgo de alucinacion e idiomas: no aplica directamente al ser un modulo de gestion de cache, pero no hay informacion publicada al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yingbing/zfp-two-stage-kv-gnn
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
