# WilliamDavis/ming-image-0.2-design-layer-int4e

## Resumen

Ming-Image-0.2-Design-Layer (int4 experts / FP8) es una copia cuantizada del checkpoint inclusionAI/Ming-Image-0.2-Design-Layer, publicada por el usuario WilliamDavis. El modelo original es un sistema multimodal de tipo image-text-to-image orientado a la descomposicion en capas (layer decomposition) de disenos graficos, es decir, separar una imagen compuesta en sus capas RGBA editables. Esta version cuantizada reduce el peso de los pesos para que el codificador MLLM y el DiT puedan convivir en una unica GPU de 24 GB, con un total de 17,2 GiB de pesos.

La cuantizacion aplica int4 simetrico a los expertos enrutados del MoE del MLLM (una escala bf16 por cada 64 entradas) y FP8 e4m3 con una escala bf16 por fila de salida al resto de capas lineales grandes: atencion, expertos compartidos, vision tower, conector y DiT. El modelo no incluye lm_head, ya que la tarea de descomposicion lee unicamente estados ocultos. El checkpoint no es un reemplazo directo del original: requiere un cargador que entienda este formato de cuantizacion.

Con 6.156.257.856 parametros totales y un repositorio de 18,4 GB, esta pensado para entornos de investigacion y produccion con recursos limitados que necesiten ejecutar el pipeline completo de descomposicion en una sola GPU consumer de gama alta. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM con MoE (bailingmm_moe_v2_lite) + DiT + VAE; descomposicion en capas |
| Parametros totales | 6.156.257.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 simetrico (expertos enrutados MoE), FP8 e4m3 (resto de lineales grandes), bf16 para escalas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float8_e4m3fn, uint8 para int4, bf16 para escalas) |

## Arquitectura y entrenamiento

El modelo base combina un codificador multimodal de lenguaje (MLLM) con arquitectura MoE, un transformador de difusion (DiT) y un VAE. La tarea principal es la descomposicion en capas: a partir de una imagen compuesta y una instruccion de texto, el sistema genera capas RGBA separadas que reconstruyen el diseno original. Esta variante cuantizada mantiene intactos el VAE, el MLP de condicionamiento, las configuraciones y el tokenizer; solo se cuantizan las capas lineales grandes.

La cuantizacion de los expertos enrutados del MoE usa int4 simetrico con una escala bf16 por cada 64 entradas, almacenada como `weight_int4` en uint8 con forma [out, in/2] y `weight_scale` bf16 con forma [out, in/64]. El resto de lineales grandes (atencion, expertos compartidos, vision tower, conector y DiT) usan FP8 e4m3 con una escala bf16 por fila de salida. El archivo `quantization.json` documenta los patrones exactos y los errores de peso medidos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de imagenes condicionada por texto e imagen (pipeline image-text-to-image).
- Descomposicion de disenos graficos en capas RGBA editables.
- Extraccion de capas con transparencia (canal alfa) a partir de una composicion plana.
- Procesamiento conjunto de entrada visual y textual mediante el codificador MLLM.
- Generacion de multiples capas en una sola pasada (se midieron trabajos de 6 y 11 capas).
- Soporte de resoluciones de 512 y 1024 en las pruebas de descomposicion.
- No se ha documentado soporte de tool calling, agentes ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Edicion de diseno grafico en produccion: el modelo separa un cartel o banner compuesto en capas RGBA, lo que permite a los disenadores modificar texto, fondos y elementos por separado sin rehacer la pieza desde cero.
- Automatizacion de flujos de trabajo en estudios de diseno: integrado en un pipeline que recibe el PSD o PNG final y devuelve capas editables, reduciendo el trabajo manual de reconstruccion de archivos fuente.
- Generacion de assets para interfaces: a partir de una captura o mockup, el modelo extrae elementos (iconos, fondos, texto) como capas independientes listas para exportar a herramientas de diseno.
- Investigacion en vision por computador: sirve como banco de pruebas para estudiar descomposicion en capas con cuantizacion agresiva, ya que mantiene una calidad de IoU alfa de 0,966-0,997 frente al original bf16.
- Prototipado en una sola GPU de 24 GB: al caber el MLLM y el DiT juntos en 17,2 GiB de pesos, permite iterar en estaciones de trabajo con RTX 4090 o similares sin infraestructura multi-GPU.
- Creacion de variaciones de diseno: dado un diseno base, el modelo puede generar capas que faciliten recolorear o reemplazar elementos manteniendo la estructura visual original.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye errores de peso medidos y comparacion con una copia all-FP8, lo que lo hace util como referencia para estudiar el impacto de int4 en expertos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta una metrica especifica de la tarea: frente al original bf16 en 10 trabajos de descomposicion (resoluciones 512 y 1024, 6 y 11 capas), el IoU alfa medio por capa se situa en 0,966-0,997, el mismo rango que una copia all-FP8 (0,967-0,997).

| Metrica | Esta version (int4 experts / FP8) | Copia all-FP8 | Original bf16 |
|---|---|---|---|
| IoU alfa medio por capa | 0,966-0,997 | 0,967-0,997 | referencia |
| Peso de pesos | 17,2 GiB | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 17,2 GiB de pesos, disenado para caber junto con el MLLM y el DiT en una GPU de 24 GB; se requiere margen adicional para activaciones y buffers.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A10G (24 GB), L4 (24 GB); para mayor holgura, A100 40/80 GB o H100.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) segun el autor; no se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: la libreria declarada es diffusers, pero el checkpoint no es drop-in: requiere un cargador personalizado que entienda el formato `weight_int4`/`weight_scale` y FP8 e4m3. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer (int4/FP8, este) | 6,16 B | no disponible | image-text-to-image, descomposicion en capas | MIT | Hugging Face |
| inclusionAI/Ming-Image-0.2-Design-Layer (bf16) | no disponible | no disponible | image-text-to-image, descomposicion en capas | MIT | Hugging Face |
| Copia all-FP8 del mismo modelo | no disponible | no disponible | image-text-to-image, descomposicion en capas | MIT | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un reemplazo directo del checkpoint original: las capas cuantizadas requieren un cargador especifico que interprete `weight_int4`, `weight_scale` y FP8 e4m3; los pipelines estandar de diffusers no lo cargaran sin adaptacion.
- No incluye `lm_head`, por lo que no puede usarse para generacion de texto autoregresiva; solo lee estados ocultos para la descomposicion.
- La cuantizacion int4 en los expertos MoE introduce errores de peso medidos; aunque el IoU alfa se mantiene en 0,966-0,997, puede haber degradacion en casos fuera de la distribucion de las 10 pruebas realizadas.
- Riesgo de alucinacion visual: como modelo generativo, puede inventar elementos o capas que no existen en la imagen de entrada; no se documentan tasas de error.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: MIT, permite uso comercial, pero se debe conservar el aviso de copyright de los autores originales (ver `LICENSE`).
- Para produccion: verificar el formato de cuantizacion en el entorno de despliegue, ya que no se documenta compatibilidad con servidores de inferencia habituales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WilliamDavis/ming-image-0.2-design-layer-int4e
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Revision del modelo base citada: `8cee63bf56703672f8a3a3b0a92fb34b9424d1ec`
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
