# netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-3bit

## Resumen

Hy-MT3-30B-A3B-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo de traduccion tencent/Hy-MT3-30B-A3B, desarrollada por NetProjects (Paris Michalas) para ejecutarse en Apple Silicon. El modelo base es un mixture of experts (MoE) de Tencent con unos 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, orientado a traduccion multilingue en cerca de 100 idiomas.

La aportacion principal de esta build es LayerFit, una busqueda por capas que asigna presupuesto de bits de forma no uniforme: mide la sensibilidad de cada componente (expertos, experto compartido, atencion, embeddings y cabeza de salida) y concentra los bits donde mas reducen el error. Segun la model card, frente a una cuantizacion estandar de 3 bits del mismo tamano, LayerFit eleva la concordancia top-1 con bf16 del 81,5 % al 86,1 % y reduce la divergencia KL de 0,3768 a 0,2313 (un 39 % menos).

Es relevante porque permite ejecutar un modelo de traduccion de 30B MoE en Macs con 18 GB de memoria unificada, ocupando 13,2 GB en disco, manteniendo el router en float32 sin cuantizar. El repositorio incluye la implementacion MLX de la arquitectura `hy_v3` (`hy_v3.py`), necesaria porque mlx-lm todavia no la incorpora de serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `hy_v3` (mixture of experts) |
| Parametros totales | ~30B (segun el nombre del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | ~3B por token (segun la model card del build) |
| Longitud de contexto | no disponible (la model card recomienda hasta 4096 tokens nuevos de generacion) |
| Tipos de cuantizacion | 3 bits con precision mixta por capas (LayerFit); router en float32 sin cuantizar |
| Idiomas soportados | ~100 idiomas (segun la model card del build); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors); tamano del repo 13,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) denominada `hy_v3`, desarrollada por Tencent. Cada token activa aproximadamente 3.000 millones de parametros de un total de unos 30.000 millones, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La model card indica que el router de expertos permanece en float32 y no se cuantiza, lo que preserva la precision de la seleccion de expertos.

Esta build no modifica el entrenamiento del modelo base: es una conversion y cuantizacion posterior. LayerFit aplica una busqueda por capa que mide la degradacion de cada componente (expertos, experto compartido, atencion, embeddings y cabeza de salida) a baja precision y distribuye el presupuesto de bits donde mas ayuda. La receta exacta esta en `layerfit-recipe.json` dentro del repositorio. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, ya que la model card de este build remite a la del modelo original de Tencent.

## Capacidades

- Traduccion multilingue entre cerca de 100 idiomas, con prompts que especifican el idioma de destino y la instruccion de devolver solo la traduccion.
- Generacion de texto en modo instructivo, con plantillas de prompt de Tencent.
- Razonamiento y contexto de conversacion limitado a la ventana del modelo base (longitud exacta no disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada; el pipeline declarado es `translation`.
- Ejecucion local en Apple Silicon mediante mlx-lm (>= 0.32.2), con `trust_remote_code=True` para cargar `hy_v3.py`.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir manuales y guias a griego, chino, japones, aleman, frances, espanol, arabe o ruso desde una Mac con 18 GB de memoria, sin enviar el contenido a servicios en la nube, gracias a que los pesos ocupan 13,2 GB en disco.
- Traduccion en lote de articulos y contenidos editoriales: con mlx_lm.generate y los parametros recomendados (temperatura 0.7, top_p 1.0, hasta 4096 tokens nuevos), se pueden procesar pasajes largos en un pipeline local por lotes.
- Asistencia a la traduccion en aplicaciones de escritorio para macOS: al ser una build MLX, se integra en apps nativas de Apple Silicon que necesiten traduccion sin conexion.
- Traduccion de soporte al cliente multilingue: el modelo cubre cerca de 100 idiomas y puede traducir tickets y conversaciones entre idiomas europeos, asiaticos y arabe, aunque la ventana de contexto exacta no esta documentada.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye `layerfit-recipe.json` y metricas de concordancia con bf16, lo que permite reproducir y comparar el efecto de la precision mixta por capas en tareas de traduccion.
- Prototipado de pipelines de traduccion en entornos con memoria limitada: con 18 GB de memoria unificada recomendada, es una opcion para desarrolladores que quieran probar un MoE de 30B en un portatil Apple antes de desplegar la version completa en servidor.

## Benchmarks y rendimiento

| Metrica | 3-bit estandar | LayerFit 3-bit |
|---|---|---|
| Concordancia top-1 con bf16 | 81,5 % | 86,1 % |
| Divergencia KL | 0,3768 | 0,2313 (39 % menor) |
| Prompts de traduccion superados | no disponible | 10/10 |
| Coincidencia de siguiente token con bf16 | no disponible | 94,6 % de 204 posiciones |

Los datos proceden del harness del autor: pesos comparados contra su conversion bf16 de tencent/Hy-MT3-30B-A3B, con pasajes en varios idiomas, medidos en un MacBook Pro M5 Max el 27 de noviembre de 2026 con mlx-lm 0.32. Los 10 prompts de traduccion cubren traducciones a griego, chino, japones, aleman, frances, espanol, arabe y ruso, y desde griego y chino a ingles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada: 18 GB de memoria unificada en Mac (segun la model card); la build de 4 bits del mismo autor recomienda 24 GB.
- Tamano en disco: 13,2 GB.
- GPU compatibles: Apple Silicon (la model card cita un MacBook Pro M5 Max como equipo de medida); no se mencionan GPU NVIDIA.
- Cabe en GPU de consumo: si, en Macs con al menos 18 GB de memoria unificada; no hay datos para GPU NVIDIA.
- Opciones de despliegue: mlx-lm (>= 0.32.2) con `--trust-remote-code`; no se indican opciones para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-LayerFit-MLX-3bit (esta build) | ~30B totales, ~3B activos | no disponible | 86,1 % top-1 con bf16; 10/10 prompts de traduccion | Apache-2.0 | MLX, 13,2 GB |
| Hy-MT3-30B-A3B-LayerFit-MLX-4bit (mismo autor) | ~30B totales, ~3B activos | no disponible | no disponible | Apache-2.0 | MLX, 16,9 GB, 24 GB de memoria recomendada |
| Hy-MT3-30B-A3B-MLX-6bit / 8bit (mismo autor) | ~30B totales, ~3B activos | no disponible | no disponible | Apache-2.0 | MLX, builds estandar sin LayerFit |
| tencent/Hy-MT3-30B-A3B (modelo base) | ~30B totales, ~3B activos | no disponible | referencia bf16 del harness del autor | Apache-2.0 | pesos originales de Tencent |

No se dispone de datos de modelos de traduccion de otros fabricantes en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion frente a bf16: la concordancia top-1 es del 86,1 % y la coincidencia de siguiente token del 94,6 %, por lo que no es equivalente al modelo original.
- La arquitectura `hy_v3` no esta incluida en mlx-lm; es obligatorio usar `trust-remote-code` y ejecutar el codigo `hy_v3.py` incluido en el repositorio, lo que implica revisar ese codigo antes de usarlo en produccion.
- Solo funciona en Apple Silicon con MLX; no hay builds GGUF ni soporte documentado para GPU NVIDIA.
- La longitud de contexto no esta documentada en la informacion disponible; la recomendacion de hasta 4096 tokens nuevos se refiere a la generacion, no a la ventana total.
- No hay informacion sobre sesgos, riesgo de alucinacion ni calidad por idioma mas alla de los 10 prompts de prueba del autor.
- La licencia Apache-2.0 permite uso comercial, pero `LICENSE.txt` es el archivo de Tencent sin modificar y `NOTICE` describe la conversion; conviene revisar ambos.
- El autor declara no estar afiliado a Tencent; LayerFit es una marca registrada de NetProjects.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Build de 4 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Web del autor: https://netprojects.com
