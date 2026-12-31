# taylor-geospatial/OlmoEarth-v1_3-Base-NVFP4

## Resumen

OlmoEarth-v1_3-Base-NVFP4 es una version cuantizada en NVFP4 del modelo fundacional de observacion de la Tierra allenai/OlmoEarth-v1_3-Base, publicada por Taylor Geospatial dentro del programa Features of The World. No es un modelo nuevo: es un checkpoint derivado que reduce los pesos del original a 4 bits (FP4) con escalas FP8 y lo acompana de un stack de inferencia propio de alto rendimiento (kernels y atencion en FP8).

El modelo resuelve un problema concreto: obtener caracteristicas (embeddings) densas y compactas de series temporales de imagenes Sentinel-2 L2A para tareas de teledeteccion, con un coste de memoria y compute mucho menor que el modelo base de ~72,2 M de parametros en precision completa. La entrada es un cubo normalizado de Sentinel-2 de forma [B, H, W, T, 12] junto con marcas temporales (dia, mes 0-indexado, anio), y la salida incluye tokens espaciales de localizacion ([B, 64, 64, 768] con patch_size=2), un embedding de tile ([B, 768]) y tokens de estudiante de 128 dimensiones.

Es relevante ahora porque demuestra que un modelo de observacion de la Tierra puede ejecutarse en formatos de 4 bits con rutas nativas W4A4 (Blackwell) y W4A8 (Ada/Hopper) y atencion FP8, lo que abarata el procesado masivo de tiles satelitales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision para observacion de la Tierra (clase `olmoearth_nvfp4`, `custom_code`); detalles internos de capas no disponibles |
| Parametros totales | 72.226.719 (metadatos del Hub; pesos cuantizados a 4 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por cubo espacio-temporal: H x W con patch_size, T marcos temporales) |
| Tipos de cuantizacion | NVFP4 (pesos FP4 con escalas FP8); modos de ejecucion W4A4, W4A8 y W4A16; atencion en FP8 o BF16 |
| Idiomas soportados | no disponible (modelo de vision, sin salida de texto) |
| Licencia | OlmoEarth Artifact License (pesos y derivados); kernels y codigo de inferencia bajo Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base allenai/OlmoEarth-v1_3-Base, un modelo fundacional de observacion de la Tierra orientado a extraccion de caracteristicas. La arquitectura concreta del backbone (tipo de atencion, numero de capas, dimensiones por capa) no esta detallada en la informacion disponible; si se conocen las dimensiones de salida: tokens espaciales de 768 dimensiones por posicion, un vector de tile de 768 dimensiones y tokens auxiliares de estudiante de 128 dimensiones. El modelo consume cubos de Sentinel-2 L2A con 12 bandas y series temporales T, mas marcas temporales de tres componentes.

La innovacion tecnica principal es la ruta de cuantizacion y ejecucion: los pesos se almacenan en NVFP4 y se despachan automaticamente a W4A4 en GPU Blackwell y a W4A8 en Ada/Hopper, con atencion en FP8 sobre el backend mas rapido disponible (cuDNN FP8 / FlashAttention-4 en Blackwell, FlashAttention-3/4 en Hopper, FP8 en SM 8.9 de Ada) o en BF16. Ademas se ofrece atencion espacial con ventanas desplazadas y zancada configurable (presets `global`, `balanced`, `fast`, `balanced_shifted`, `fast_shifted`); el preset `fast_shifted` usa ventanas alternas de 64 px (640 m) con zancada de 40 m para eliminar costuras entre tiles con un sobrecoste minimo frente a `fast`. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; al tratarse de un modelo de extraccion de caracteristicas, estos ultimos normalmente no aplican.

## Capacidades

- Extraccion de caracteristicas de imagenes satelitales: genera tokens espaciales y un embedding global de tile a partir de cubos Sentinel-2 L2A.
- Procesado de series temporales: acepta T marcos temporales con marcas de dia, mes y anio, lo que permite modelar estacionalidad y cambios en el tiempo.
- Salidas multiples: `location_tokens` ([B, 64, 64, 768]), `pooler_output` ([B, 768]) y `student_location_tokens` ([B, 64, 64, 128]).
- Modos de ejecucion configurables en tiempo de ejecucion: `auto`, `w4a4`, `w4a8`, `w4a16` para las capas lineales y `fp8` o `bf16` para la atencion.
- Atencion espacial con ventanas globales o desplazadas, para controlar coste y artefactos de costura entre tiles.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de extraccion de caracteristicas visuales.
- No se documentan capacidades de vision general (VQA, deteccion, segmentacion como tarea nativa), solo embeddings de imagen.

## Casos de uso

- Generacion de embeddings para busqueda y similitud geoespacial: indexar millones de tiles Sentinel-2 usando el `pooler_output` de 768 dimensiones y responder consultas por vecino mas cercano sobre tiles similares (por ejemplo, localizar cultivos o superficies urbanas parecidas).
- Clasificacion de cobertura del suelo a bajo coste: usar `student_location_tokens` de 128 dimensiones como entrada a un clasificador ligero entrenado por el usuario, aprovechando la cuantizacion NVFP4 para procesar volumenes grandes de tiles en GPU de gama media.
- Monitorizacion de cambios multitemporales: alimentar el modelo con cubos de T marcos y marcas temporales para detectar deforestacion, crecimiento urbano o cambios en masas de agua comparando embeddings entre fechas.
- Downstream de segmentacion densa: emplear la rejilla de tokens espaciales de 768 dimensiones como caracteristicas de un decodificador ligero para segmentacion semantica de tiles de 128 px (con patch_size=2).
- Pipelines de preprocesado en produccion: el modo `set_spatial_attention(preset="fast_shifted")` con ventanas alternas de 64 px y zancada de 40 m reduce costuras entre tiles, lo que resulta adecuado para mosaicos grandes generados por lotes.
- Despliegue en flotas heterogeneas: el despacho automatico W4A4 en Blackwell y W4A8 en Ada/Hopper permite el mismo checkpoint en servidores de distintos ciclos de GPU, con atencion FP8 donde este disponible.
- Prototipado en investigacion: el repo ocupa 0,1 GB y se carga con `transformers` y `trust_remote_code=True`, lo que facilita experimentar con extraccion de caracteristicas satelitales sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 72,2 M de parametros en NVFP4, los pesos ocupan del orden de 36 MB teoricos mas escalas FP8 y sobrecarga; el repo pesa 0,1 GB. El consumo real dependera del tamano del cubo de entrada (H x W x T x 12) y de las activaciones en BF16/FP16. No se publican cifras exactas de VRAM pico.
- GPU recomendadas: Blackwell para la ruta nativa W4A4; Ada y Hopper (por ejemplo, RTX 4090, L40S, H100) para W4A8; en GPUs sin soporte de estos formatos se puede forzar `exec_mode="w4a16"` y `attn_mode="bf16"`.
- Cabe en GPU de consumo: el modelo es pequeno (72 M de parametros) y en un formato de 4 bits deberia caber en GPUs de consumo con soporte FP4/FP8 (serie RTX 40 y 50); no hay datos publicados de consumo medido.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `device_map="cuda"`; el propio stack de kernels del repositorio. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (es un modelo de extraccion de caracteristicas, no de generacion de texto).
- Latencia y throughput estimados: no disponibles. El autor solo indica que `fast_shifted` tiene un sobrecoste minimo frente al preset `fast` y que la atencion FP8 usa el backend mas rapido disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OlmoEarth-v1_3-Base-NVFP4 (este) | 72,2 M (metadatos) | Cubos Sentinel-2 [B,H,W,T,12] + timestamps | NVFP4, W4A4/W4A8/W4A16 | OlmoEarth Artifact License (pesos); Apache-2.0 (codigo) | Hugging Face, 0 descargas, 0 likes |
| allenai/OlmoEarth-v1_3-Base | No disponible en la informacion; es el modelo base del que deriva | Misma interfaz de entrada | Precision completa (no documentado) | OlmoEarth Artifact License | Hugging Face (modelo base referenciado) |
| Otros modelos fundacionales de observacion de la Tierra | No disponibles en la informacion | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El checkpoint depende de codigo remoto (`trust_remote_code=True`), lo que implica ejecutar codigo del autor al cargar el modelo; conviene revisarlo antes de usarlo en produccion.
- La licencia de pesos es la OlmoEarth Artifact License (no es Apache ni MIT), con terminos y restricciones de uso que deben consultarse en LICENSE.txt antes de cualquier despliegue comercial. Solo los kernels y el codigo de inferencia son Apache-2.0.
- Es un modelo de extraccion de caracteristicas: no genera texto, no hace tool calling y no responde preguntas; no debe evaluarse como un LLM.
- La entrada esta restringida a cubos Sentinel-2 L2A normalizados con 12 bandas y marcas temporales de tres componentes; otras fuentes o bandas requieren adaptacion.
- La cuantizacion a 4 bits puede introducir perdida de calidad en los embeddings frente al modelo base; no se publican mediciones de degradacion.
- No hay datos publicados de sesgos, de evaluacion cuantitativa, de idiomas (no aplica directamente) ni de latencia en produccion.
- El modelo tiene 0 descargas y 0 likes en el Hub, por lo que no existe validacion comunitaria publica de su comportamiento.
- Los presets de atencion espacial desplazada pueden alterar los resultados respecto a la atencion global; deben documentarse y fijarse por version.

## Enlaces

- Hugging Face: https://huggingface.co/taylor-geospatial/OlmoEarth-v1_3-Base-NVFP4
- Modelo base: https://huggingface.co/allenai/OlmoEarth-v1_3-Base
- Programa Features of The World: https://taylorgeospatial.org/innovation/features-of-the-world/
- Licencia de pesos (LICENSE.txt): https://huggingface.co/taylor-geospatial/OlmoEarth-v1_3-Base-NVFP4/blob/main/LICENSE.txt
