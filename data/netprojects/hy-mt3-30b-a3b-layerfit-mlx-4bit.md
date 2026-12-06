# netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit

## Resumen

Hy-MT3-30B-A3B LayerFit MLX 4-bit es una cuantizacion de 4 bits del modelo de traduccion tencent/Hy-MT3-30B-A3B, publicada por NetProjects (Paris Michalas) para su ejecucion en Apple Silicon mediante MLX. El modelo base es un transformer de mezcla de expertos (MoE) de Tencent con aproximadamente 30.000 millones de parametros totales y unos 3.000 millones activos por token, disenado especificamente para traduccion automatica multilingue en torno a 100 idiomas.

La aportacion de esta build no es el modelo en si, sino la tecnica de cuantizacion LayerFit: en lugar de asignar el mismo numero de bits a todas las capas, se mide la sensibilidad de cada componente (expertos, experto compartido, atencion, embeddings y cabeza de salida) y se distribuye el presupuesto de bits donde mas reduce el error. Segun el autor, esto mejora la concordancia top-1 con bf16 del 90,4 % al 91,6 % y reduce la divergencia KL un 38 % respecto a una cuantizacion estandar de 4 bits del mismo tamano.

Es relevante ahora porque permite ejecutar un modelo de traduccion de 30B en Macs con 24 GB de memoria unificada, un escenario hasta hace poco reservado a GPUs de datacenter o a modelos mucho mas pequenos. El repositorio ocupa 16,9 GB y la licencia es Apache-2.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `hy_v3`) |
| Parametros totales | 30.064.725.888 (~30B) |
| Parametros activos | ~3B por token (segun model card) |
| Longitud de contexto | no disponible (la model card menciona hasta 4.096 tokens nuevos de generacion, no la ventana de contexto) |
| Tipos de cuantizacion | 4 bits con mezcla de precision por capa (LayerFit); existen builds de 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | ~100 idiomas (traduccion); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 16,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con unos 30B de parametros totales y aproximadamente 3B activos por token, lo que reduce el coste de inferencia frente a un denso del mismo tamano. La arquitectura se identifica como `hy_v3`, que mlx-lm no incluye de serie; por eso el repositorio incorpora `hy_v3.py`, una implementacion MLX propia, y `config.json` apunta a ella, requiriendo `trust_remote_code=True`. El router de la MoE se mantiene en float32 y no se cuantiza, lo que preserva la seleccion de expertos.

Sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay informacion en la documentacion proporcionada; debe consultarse la model card de tencent/Hy-MT3-30B-A3B. La innovacion tecnica de esta build es LayerFit: un search por capa que mide la degradacion de cada bloque a baja precision y asigna bits de forma no uniforme dentro del mismo presupuesto de tamano. El autor reporta que a 6 bits o mas la mejora de LayerFit es marginal, por lo que la tecnica esta pensada para 3 y 4 bits.

## Capacidades

- Traduccion automatica multilingue en torno a 100 idiomas, con prompts que piden salida solo del texto traducido.
- Traduccion en ambos sentidos: la model card cita pruebas hacia griego, chino, japones, aleman, frances, espanol, arabe y ruso, y desde griego y chino hacia ingles.
- Generacion de texto condicionada por prompt de traduccion, con temperatura recomendada de 0,7 y top_p de 1,0.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a traduccion, no a tareas agenticas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Traduccion de documentacion tecnica en local: un equipo puede procesar manuales y guias en varios idiomas sin enviar contenido a APIs externas, usando el modelo en un Mac con 24 GB y prompts con instruccion explicita de salida limpia.
- Localizacion de productos de software: traducir cadenas de interfaz y textos de ayuda a decenas de idiomas con un unico modelo, ajustando el prompt para preservar marcadores y placeholders.
- Traduccion de correspondencia y contratos en entornos con requisitos de privacidad: al ejecutarse en hardware propio, los textos no salen del dispositivo, lo que encaja en despachos y departamentos legales con politicas estrictas de datos.
- Preprocesado multilingue para pipelines de datos: traducir corpus a un idioma comun antes de indexarlos o analizarlos, aprovechando que el modelo cubre cerca de 100 idiomas.
- Prototipado rapido en Apple Silicon: investigadores que quieran evaluar el comportamiento del modelo base de Tencent sin acceso a GPUs pueden usar esta build de 16,9 GB en un portatil Mac y comparar con la version bf16.
- Traduccion de subtitulos y contenido editorial: procesar lotes de frases cortas con temperatura 0,7 y hasta 4.096 tokens nuevos por generacion, revisando la salida por la posibilidad de alucinacion en segmentos ambiguos.
- Integracion en herramientas de escritorio para macOS: al usar MLX y `mlx-lm`, el modelo se puede empaquetar en aplicaciones nativas de Apple Silicon que ofrezcan traduccion sin conexion.

## Benchmarks y rendimiento

Los unicos datos publicados son los del autor de la cuantizacion, medidos contra su propia conversion bf16 del modelo base, no contra el modelo original de Tencent.

| Metrica | 4-bit estandar | LayerFit 4-bit |
|---|---|---|
| Concordancia top-1 con bf16 | 90,4 % | 91,6 % |
| Divergencia KL | 0,1270 | 0,0787 (38 % menor) |
| Concordancia de siguiente token en 204 posiciones de traduccion | 97,1 % | 98,0 % |
| Prompts de traduccion superados | no disponible | 10/10 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible. Las mediciones se realizaron en un MacBook Pro M5 Max el 27 de noviembre de 2026 con mlx-lm 0.32.

## Requisitos de hardware

- Memoria recomendada: 24 GB de memoria unificada para la build de 4 bits (16,9 GB en disco); 18 GB para la de 3 bits (13,2 GB).
- GPU recomendadas: Apple Silicon (series M1 a M5); el autor midio en un MacBook Pro M5 Max. No hay datos de rendimiento en GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 24 GB o mas; en GPUs discretas no se documenta, ya que el formato es MLX.
- Despliegue: `mlx-lm>=0.32.2` con `mlx_lm.generate` y `--trust-remote-code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; solo se indica que la medicion se hizo con mlx-lm 0.32 en M5 Max, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Hy-MT3-30B-A3B LayerFit MLX 4-bit | 30B totales, ~3B activos | no disponible | Apache-2.0 | MLX safetensors, Apple Silicon |
| Hy-MT3-30B-A3B MLX 4-bit (estandar, mismo autor) | 30B totales, ~3B activos | no disponible | Apache-2.0 | MLX safetensors, Apple Silicon |
| Hy-MT3-30B-A3B LayerFit MLX 3-bit | 30B totales, ~3B activos | no disponible | Apache-2.0 | MLX safetensors, 13,2 GB, 18 GB de memoria |
| tencent/Hy-MT3-30B-A3B (original) | 30B totales, ~3B activos | no disponible | Apache-2.0 | safetensors bf16, requiere GPU o gran memoria |

Frente a la build estandar de 4 bits del mismo autor, LayerFit mejora la concordancia con bf16 (98,0 % frente a 97,1 % en posiciones de traduccion) sin aumentar el tamano. Frente al modelo original en bf16, esta build sacrifica precision a cambio de caber en 24 GB. No se dispone de comparaciones con otros modelos de traduccion (por ejemplo, NLLB o modelos comerciales) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: la concordancia top-1 con bf16 es del 91,6 %, por lo que aproximadamente 1 de cada 12 predicciones difiere del modelo completo.
- Los benchmarks del autor son internos, con su propia conversion bf16 y un conjunto reducido de 10 prompts y 204 posiciones; no equivalen a una evaluacion estandarizada de calidad de traduccion.
- No hay datos publicados sobre sesgos del modelo base ni sobre su comportamiento en idiomas de bajos recursos dentro del conjunto de ~100.
- Riesgo de alucinacion y de anadir explicaciones no solicitadas: la model card insiste en instruir al modelo para que solo emita la traduccion.
- El contexto maximo no esta documentado; el limite de 4.096 tokens nuevos se refiere a la generacion, no a la ventana de entrada.
- Requiere `--trust-remote-code` por la arquitectura `hy_v3` y el codigo incluido en el repositorio; conviene auditar `hy_v3.py` antes de usarlo en produccion.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA sin reconvertir los pesos.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Tencent y LayerFit es una marca de NetProjects; el archivo `LICENSE.txt` es el de Tencent sin modificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Build de 3 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-3bit
- Build de 6 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Build estandar de 4 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-4bit
- Coleccion de builds LayerFit: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
