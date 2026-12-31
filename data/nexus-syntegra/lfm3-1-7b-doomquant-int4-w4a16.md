# nexus-syntegra/LFM3-1.7B-DoomQuant-INT4-W4A16

## Resumen

LFM3-1.7B-DoomQuant-INT4-W4A16 es una cuantizacion de 4 bits en formato W4A16 de LiquidAI/LFM3-1.7B, un modelo de generacion de texto de 1.728.801.536 parametros, realizada por athor nexus-syntegra. La cuantizacion reduce el peso de descarga de 3,46 GB a 1,28 GB (un 63% menos) mientras conserva el 90,3% de las predicciones del siguiente token del modelo original, sobre una ventana de contexto de 262.144 tokens.

El modelo esta empaquetado en formato compressed-tensors y se sirve con vLLM, que carga el checkpoint directamente sin configuracion adicional (es necesario pasar una opcion de kernel concreta y una version reciente de vLLM: se probo con la version 0.36.0rc1.dev475+g83481a0be). Por lo tanto, esta pensado para entornos de inferencia en servidor con GPU NVIDIA RTX 30 o superiores, no para ejecucion en tokenizadores de CPU.

Su relevancia now reside en que las metricas publicadas por el autor muestran mejor fidelidad al modelo original que cuatro cuantizaciones estandar de 4 bits con un puno de uso y, en las pruebas del autor con una RTX 5090, mayor velocidad de generacion (610 tokens/s en un chat). Esto lo hace interesante para desplegar un modelo de cero punto siete miles de millones de parametros con contexto muy largo y multilingue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base pertenece a la familia LFM3 de LiquidAI; la cuantizacion no modifica la arquitectura) |
| Parametros totales | 1.728.801.536 (segun la model card; el recuento del repo es de 1,3 GB) |
| Parametros activos | no aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16 INT4 (4 bits, formato compressed-tensors, 5,93 bits por parametro de media) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | safetensors, compressed-tensors, para vLLM |

## Arquitectura y entrenamiento

No se ha publicado informacion especifica sobre la arquitectura interna del modelo original en la informacion disponible. Por las etiquetas y el nombre del modelo, corresponde a un transformer de LiquidAI de 1.728.801.536 parametros de la familia LFM3, orientado a generacion de texto conversacional.

La cuantizacion se realizo con DoomQuant, una tecnica propietaria de nexus-syntegra que prioriza la fidelidad respecto al modelo base antes que el tamano final. El proceso se valida sobre 279.459 tokens de texto no visto durante la cuantizacion y compara la distancia a la distribucion original del siguiente token ("drift") frente a cuantizaciones estandar. No hay informacion disponible sobre fases de RLHF, DPO ni sobre la composicion del dataset de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Soporte multilingue en 16 idiomas, con cobertura de espanol, ingles, chino, arabe, hindi, coreano, japones y varios idiomas europeos.
- Ventana de contexto de 262.144 tokens, adecuada para documentos extensos y conversaciones de larga duracion.
- Inferencia optimizada para vLLM con `--kernel-config '{"linear_backend_per_quant": {"mixed_precision": "humming"}}'`.
- Compatible con las versiones GGUF, MLX y NVFP4 del autor para otros entornos (llama.cpp, Ollama, LM Studio, macOS con chip Apple).
- No se dispone de informacion sobre tool calling, modo de razonamiento, capacidades de vision o audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite incorporar manuales completos y historial de cliente sin truncar.
- Procesamiento de documentos extensos en servidor: con la cuantizacion INT4 es posible servir el modelo en dos GPUs modestas y procesar documentos de decenas de miles de tokens contaminemente.
- Despliegue en produccion con vLLM: el formato compressed-tensors se integra directamente en un endpoint `vllm serve` con API compatible con OpenAI, util para detrás de un microservicio.
- Aplicaciones multilingues en Europa y Asia: cubre 16 idiomas, con lo que puede usarse en tareas de traduccion y asistencia en esos idiomas desde el mismo checkpoint, sin modelos por idioma.
- Prototipos de bajo coste en RTX 30 o superiores: 1,28 GB de pesos caben con holgura en una GPU de 8 GB, permitiendo ejecutar pruebas de calidad en una estacion de trabajo.
- Experimentacion comparativa de cuantizaciones: el autor publica variantes W4A16 (esta), W4A16-L y NVFP4 con metricas de drift, lo que lo hace util para evaluar el trade-off fidelidad/tamano/rendimiento en investigacion.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de fidelidad y velocidad realizadas por el autor con una NVIDIA RTX 5090, no resultados de benchmarks estandar.

| Metrica | W4A16 (este repo) | W4A16-L | NVFP4 | Original |
|---|---:|---:|---:|---:|
| Peso de descarga (GB) | 1,28 | 1,35 | 1,35 | 3,46 |
| Siguiente palabra correcta (% de 100) | 90,3 | no disponible | no disponible | 100 |
| Palabras cambiadas (de 100) | 9,7 | 7,5 | 10,3 | 0 |
| Drift (menor mejor) | 65,7 | 38,1 | 71,3 | 0 |
| Generacion, 1 conversacion (tokens/s) | 610 | 598 | 442 | 349 |
| Generacion, 128 conversaciones (tokens/s) | 26.483 | no disponible | no disponible | 25.039 |
| Lectura de prompt (tokens/s) | 66.755 | 67.020 | 139.045 | 65.259 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: peso de pesos 1,28 GB, mas overhead de KV cache para hasta 262.144 tokens de contexto; no se publica una cifra exacta de VRAM.
- GPU recomendadas: NVIDIA RTX Serie 30 o superior (requisito explicito del autor para el formato W4A16); la medicion de rendimiento se realizo con una RTX 5090.
- Cabe en GPU de consumo: si, en tarjetas RTX 3060 (12 GB), RTX 4060 Ti (16 GB) y superiores tienen margen para la cache de contexto.
- Opciones de despliegue: vLLM (probado con version 0.36.0rc1.dev475+g83481a0be); el autor ofrece variantes GGUF (llama.cpp, Ollama, LM Studio) y MLX para macOS con chip Apple.
- Rendimiento: 610 tokens/s de generacion con un usuario y 26.483 tokens/s totales con 128 conversaciones simultaneas en una RTX 5090, segun la model card.
- No se huh podido confirmar soporte oficial para AMD o Intel en este formato concreto; la variante GGUF esta indicada como compatible con esas plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DoomQuant-INT4-W4A16 (este) | 1,728.801.536 | 262.144 | W4A16 INT4 (1,28 GB) | lfm1.0 | Hugging Face, vLLM |
| LFM3-1.7B original (LiquidAI) | 1,728.801.536 | 262.144 | BF16 (3,46 GB) | lfm1.0 | Hugging Face |
| LFM3-1.7B-DoomQuant-INT4-W4A16-L | no disponible | no disponible | INT4 (1,35 GB) | lfm1.0 | Hugging Face |
| LFM3-1.7B-DoomQuant-NVFP4 | no disponible | no disponible | NVFP4 (1,35 GB) | lfm1.0 | Hugging Face |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una deriva medible: el 9,7% de las predicciones de siguiente token cambian respecto al modelo original, con un drift de 65,7 (menor es mejor). No es una copia bit a bit.
- Al depender de un backend de kernel concreto ("humming"), requiere una version reciente de vLLM; el autor advierte de que versiones antiguas pueden no reconocerlo.
- La licencia lfm1.0 ("other") impone condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE antes de explotarlo en produccion.
- No se dispone de datos de sesgo, alucinacion, ni de evaluaciones independientes sobre este checkpoint cuantizado.
- El contexto anunciado de 262.144 tokens no se acompañao de cifras de VRAM necesaria para llenarlo, por lo que en GPUs de consumo habra que limitar la ventana efectiva.
- El rendimiento publicado por el autor se ha medido con hardware y version de kernel concretos; otras configuraciones pueden no replicar las cifras.
- No hay informacion sobre capacidades de tool calling, modo de razonamiento o multimodalidad; no conviene asumirlas en diseno de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-INT4-W4A16
- Variante W4A16-L: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-INT4-W4A16-L
- Variante NVFP4: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-NVFP4
- Variante GGUF: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF
- Variante MLX: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ4e
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
