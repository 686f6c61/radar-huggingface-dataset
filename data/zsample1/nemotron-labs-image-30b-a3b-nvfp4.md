# zsample1/Nemotron-Labs-Image-30B-A3B-NVFP4

## Resumen

Nemotron-Labs-Image-30B-A3B-NVFP4 es una cuantizacion de solo pesos (weight-only) en formato NVFP4 del modelo de generacion de imagenes nvidia/Nemotron-Labs-Image-30B-A3B, publicada por el usuario zsample1. El checkpoint original es un modelo de NVIDIA Labs orientado a text-to-image con arquitectura hibrida Nemotron-H (Mamba-2 combinada con atencion y capas MoE), y esta version lo comprime de los 124 GiB en FP32 del original a unos 21 GB en disco, manteniendo el decodificador de pixeles (tokenizer de imagen) sin modificar.

La relevancia de esta ficha esta en que demuestra la viabilidad de servir un modelo de generacion de imagenes de 30B parametros (con 3B activos por token, al ser MoE) en hardware de un solo nodo compacto como el DGX Spark (GB10), con latencias de aproximadamente 45 segundos por imagen de 1024x1024 y unos 20 segundos por imagen en lotes de cuatro. Para ello requiere un parche especifico de vLLM y un script de servicio que inyecta la cabecera de resolucion en el prompt.

El modelo base esta bajo licencia NVIDIA de uso no comercial (investigacion y evaluacion), y esta cuantizacion hereda esa misma restriccion. No es un modelo de proposito general: es un generador de imagenes condicionado por texto, sin capacidades de chat, razonamiento ni codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Nemotron-H (Mamba-2 + atencion + MoE), con cabecera de vision |
| Parametros totales | 32.282.583.360 (~32,3B) |
| Parametros activos | ~3B (MoE, segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible (el modelo opera sobre tokens de vision; 4.160 tokens de vision para 1024x1024) |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors` `nvfp4-pack-quantized`), grupo de 16, escalas FP8 E4M3 por bloque + escala global FP32 |
| Idiomas soportados | No disponible (modelo text-to-image; el prompt de texto se procesa pero no se documentan idiomas) |
| Licencia | NVIDIA License (uso no comercial, investigacion y evaluacion) |
| Formato de pesos | safetensors (cuantizados NVFP4 + bfloat16/float32 en capas no cuantizadas) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Nemotron-H, una pila hibrida que intercala capas Mamba-2 (modelos de espacio de estados) con capas de atencion y capas de mezcla de expertos (MoE). Esta cuantizacion conserva esa estructura y aplica NVFP4 a los expertos enrutados y compartidos del MoE, a las proyecciones `in_proj` y `out_proj` de Mamba-2, y a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de atencion. Las proyecciones QKV comparten una escala global por capa para permitir la fusion en vLLM.

La cuantizacion se realizo directamente desde el checkpoint FP32 de NVIDIA (revision `d7c2ba6`) sin dataset de calibracion. Para cada bloque de 16 valores se elige la mejor de ocho escalas candidatas (de 1,00 a 0,79) minimizando el error cuadratico, con un error RMS relativo de aproximadamente el 8,8% en cada tensor cuantizado. Se mantienen en mayor precision las embeddings (bfloat16), el router del MoE (`mixer.gate`), las normas, los vectores de Mamba y `conv1d` (float32). El decodificador de pixeles (Nemotron-Labs-Image-Tokenizer) se incluye sin modificar, con unos 2,4 GB.

Una innovacion critica es que la `lm_head` se cuantiza a NVFP4 y se recortan las 131.072 filas de tokens de texto (`lm_head_row_offset: 131072`), conservando solo los 3 tokens de enmarcado de imagen y los 196.560 tokens de vision. Esto reduce el coste de la cabeza de salida pero rompe la compatibilidad con vLLM y Transformers estandar: requiere el parche `patch_vllm.py` y el servidor `server.py` del repositorio ZackSample/nemotron-image-spark, que escribe la cabecera de resolucion en el prompt para que la generacion solo muestree tokens de vision.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resoluciones 1024x1024, 1184x880, 1248x832 y 880x1184.
- Generacion por lotes (batch) de varias imagenes simultaneamente: 4 imagenes de 1024x1024 en una sola pasada.
- Decodificacion de pixeles integrada mediante el tokenizer de imagen incluido.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues documentadas ni de modo thinking.
- No soporta vision de entrada (es un modelo de salida de imagen, no de comprension).
- No soporta audio.

## Casos de uso

- Generacion de ilustraciones para prototipado de producto: el modelo produce imagenes de 1024x1024 en unos 45 segundos en un DGX Spark, adecuado para iterar sobre conceptos visuales en entornos de investigacion sin depender de servicios en la nube.
- Creacion de assets para investigacion en vision por computador: permite generar lotes de imagenes sinteticas (4 por pasada en ~81 s) para aumentar datasets de entrenamiento o evaluacion, con resoluciones que coinciden con las entrenadas.
- Pruebas de concepto de pipelines text-to-image en hardware local: al caber en un solo nodo GB10 con unos 31 GB de memoria GPU total (incluido el decodificador), sirve para validar arquitecturas de servicio antes de escalar.
- Evaluacion comparativa de cuantizaciones: el checkpoint permite medir el impacto de NVFP4 W4A16 frente al FP32 original en calidad de imagen y throughput, con un error RMS documentado del 8,8%.
- Generacion de imagenes en entornos aislados o con requisitos de privacidad: al ejecutarse localmente con vLLM, los prompts no salen del nodo, lo que encaja en laboratorios con datos sensibles.
- Docencia y formacion en modelos generativos: el stack reproducible (parche de vLLM, script de cuantizacion `make_nvfp4.py`, servidor con UI y API) facilita demostrar el ciclo completo de cuantizacion y despliegue de un modelo MoE hibrido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos de rendimiento son de inferencia en un DGX Spark (GB10) con vLLM 0.21.0, Marlin W4A16 y CUDA graphs activados:

| Escenario | Tokens de vision | Tiempo total | Throughput | Desglose |
|---|---|---|---|---|
| 1 imagen 1024x1024 | 4.160 | ~45 s | 93 tok/s | 44,6 s generacion + 1,0 s decodificacion de pixeles |
| Lote de 4 imagenes 1024x1024 | 16.640 | ~81 s | 210 tok/s | 79,1 s generacion + 2,2 s decodificacion (~20 s/imagen) |

Memoria GPU total observada: ~31 GB incluyendo el decodificador de pixeles.

## Requisitos de hardware

- VRAM estimada: ~31 GB en GPU para inferencia completa (modelo NVFP4 + decodificador de pixeles), segun la medicion del autor en DGX Spark.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el objetivo validado; cualquier GPU con soporte de NVFP4 y al menos ~32 GB de memoria deberia poder alojarlo, aunque no se documentan pruebas en otras.
- Cabe en GPU de consumo: no confirmado; el requisito de ~31 GB supera la VRAM de las RTX 4090 (24 GB) y queda justo por encima de una RTX 5090 (32 GB), sin validacion publicada.
- Opciones de despliegue: exclusivamente vLLM 0.21.0 con el parche `patch_vllm.py` y el servidor `server.py` del repositorio ZackSample/nemotron-image-spark. No carga en vLLM estandar ni en Transformers. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~45 s por imagen individual, ~20 s por imagen en lotes de 4 (210 tok/s de generacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Image-30B-A3B-NVFP4 (este) | ~32,3B totales, ~3B activos | No disponible | NVFP4 W4A16, safetensors | NVIDIA (no comercial) | Hugging Face, requiere parche vLLM |
| nvidia/Nemotron-Labs-Image-30B-A3B (base) | ~32,3B totales, ~3B activos | No disponible | FP32, safetensors (124 GiB) | NVIDIA (no comercial) | Hugging Face |
| Alternativas de text-to-image de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Licencia NVIDIA de uso no comercial: solo permite investigacion y evaluacion; el uso comercial esta prohibido.
- No carga en vLLM ni Transformers estandar: depende de un parche especifico para vLLM 0.21.0 y de un servidor propio, lo que incrementa el coste de mantenimiento y el riesgo de rotura con actualizaciones.
- La `lm_head` recortada elimina los tokens de texto: el modelo no puede generar texto, solo tokens de vision, lo que limita su uso a generacion de imagenes.
- Error de cuantizacion documentado de ~8,8% RMS relativo por tensor; no se han publicado metricas de impacto en la calidad visual (FID, CLIP), por lo que la degradacion real es desconocida.
- Riesgo de sesgos y alucinacion visual: al ser un modelo generativo entrenado por NVIDIA, puede reproducir sesgos de los datos de entrenamiento y producir contenido inexacto o no solicitado; no se documentan mitigaciones.
- Resoluciones limitadas a las cuatro entrenadas (1024x1024, 1184x880, 1248x832, 880x1184); otras resoluciones no estan soportadas.
- Idiomas soportados no documentados: se desconoce la cobertura linguistica de los prompts de texto.
- Repositorio con muy poca traccion (36 descargas, 0 likes) y publicado por un usuario individual, no por NVIDIA: conviene validar la reproducibilidad de la cuantizacion antes de usarlo en produccion.
- Fecha de creacion del repositorio en 2026-11-30; verificar la vigencia de las versiones de vLLM, torch y transformers indicadas en el quick start.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/zsample1/Nemotron-Labs-Image-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B
- Repositorio de servicio y parche: https://github.com/ZackSample/nemotron-image-spark
- Script de cuantizacion: https://github.com/ZackSample/nemotron-image-spark/blob/main/make_nvfp4.py
- Licencia NVIDIA: incluida en el repositorio como LICENSE
