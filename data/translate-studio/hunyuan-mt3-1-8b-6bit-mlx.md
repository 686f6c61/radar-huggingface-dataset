# translate-studio/Hunyuan-MT3-1.8B-6bit-MLX

## Resumen

Hunyuan-MT3-1.8B-6bit-MLX es una cuantización de 6 bits del modelo de traducción Hy-MT3-1.8B desarrollado por Tencent, publicada por el usuario translate-studio. El repositorio no introduce cambios en la arquitectura, el tokenizer ni el formato de prompt del modelo original: únicamente recuantiza los pesos liberados para que puedan ejecutarse en Apple Silicon mediante el framework MLX. Está pensado para traducción en dispositivo (on-device), sin servidor ni cuenta de usuario, y es el motor que utiliza la aplicación Translate Studio para iPhone y iPad.

El modelo base es un transformer denso de aproximadamente 1.790 millones de parámetros (1.791.080.448 según los safetensors) especializado en traducción multilingüe. La cuantización emplea 6 bits con tamaño de grupo 64 y esquema afín, generando un repositorio de unos 1,5 GB (aproximadamente 1,46 GB de pesos). La licencia es Apache 2.0, la misma que la del modelo original.

Su relevancia actual reside en que demuestra que un modelo de traducción de casi 1.800 millones de parámetros puede ejecutarse en hardware de consumo Apple (iPhone, iPad, Mac) con una pérdida de calidad controlada por la cuantización, eliminando la dependencia de servicios en la nube para tareas de traducción de texto y fotografía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Hunyuan, `hunyuan_v1_dense`); arquitectura idéntica al modelo base |
| Parametros totales | 1.791.080.448 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64, afín (MLX) |
| Idiomas soportados | Multilingüe (lista concreta de idiomas no disponible en esta ficha; consultar la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (cuantizado) |

## Arquitectura y entrenamiento

El repositorio es una recuantización del modelo tencent/Hy-MT3-1.8B, un transformer denso de la familia Hunyuan orientado a traducción automática. No se ha modificado la arquitectura, el tokenizer ni el formato de prompt: el proceso aplicado es `mlx_lm convert -q --q-bits 6 --q-group-size 64`, que convierte los pesos originales a safetensors MLX con cuantización afín de 6 bits y grupos de 64 parámetros.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas más allá de la propia cuantización para inferencia en dispositivo. Para esos datos debe consultarse la model card del modelo base de Tencent.

## Capacidades

- Traducción automática multilingüe de texto, con el idioma destino especificado en inglés dentro del prompt.
- Traducción de imágenes dentro de la aplicación Translate Studio (la app procesa fotos en dispositivo; la capacidad de visión concreta del modelo base no está documentada en esta ficha).
- Ejecución en dispositivo en Apple Silicon mediante MLX, sin conexión a servidor.
- Formato de prompt de instrucción único: no utiliza system prompt; se emplea la plantilla de traducción de Tencent con el nombre del idioma destino en inglés.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Traducción en dispositivo en aplicaciones iOS: integrado en Translate Studio, el modelo traduce texto y fotos directamente en iPhone o iPad, sin enviar datos a un servidor, lo que resulta adecuado para usuarios preocupados por la privacidad.
- Traducción de documentos sensibles: al ejecutarse localmente, permite traducir contratos, informes médicos o correspondencia confidencial sin que el contenido salga del dispositivo.
- Traducción offline en viajes: al no requerir conexión, es útil en entornos sin red o con conectividad limitada, como vuelos o zonas rurales.
- Prototipado de pipelines de traducción en Mac: desarrolladores pueden usar MLX en equipos Apple Silicon para evaluar la calidad del modelo antes de integrarlo en un producto.
- Traducción por lotes de contenido multilingüe: con 1,5 GB de pesos, puede desplegarse en Macs con memoria unificada para procesar lotes de textos en local.
- Aplicaciones de accesibilidad: integración en herramientas que traduzcan texto en pantalla o fotografías en tiempo real en dispositivos Apple, aprovechando la inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos cuantizados ocupan aproximadamente 1,46 GB; con overhead de inferencia (KV cache, buffers MLX) se recomienda al menos 2-3 GB de memoria unificada disponible.
- Hardware objetivo: Apple Silicon (iPhone, iPad y Mac con chip M-series); la model card indica explícitamente que funciona en iPhone e iPad.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX está orientado a Apple Silicon; para GPU NVIDIA habría que usar el modelo base o una cuantización GGUF equivalente.
- Opciones de despliegue: MLX (`mlx_lm`) y la aplicación Translate Studio; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este repositorio concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hunyuan-MT3-1.8B-6bit-MLX (este) | 1,79 B | no disponible | MLX safetensors 6 bits | Apache 2.0 | Hugging Face |
| tencent/Hy-MT3-1.8B (base) | 1,79 B | no disponible | safetensors sin cuantizar | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, etc.) | 1,79 B | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos de traducción en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 6 bits puede introducir una degradación de calidad en la traducción respecto a los pesos originales en fp16/bf16; no se documenta la magnitud de esa pérdida.
- El modelo está empaquetado en formato MLX, por lo que solo es utilizable en Apple Silicon; no es portable a GPU NVIDIA o entornos CUDA sin reconversión.
- No se documenta la longitud de contexto soportada; textos largos pueden truncarse o degradar la calidad.
- El formato de prompt es estricto: sin system prompt y con el idioma destino en inglés; un uso incorrecto de la plantilla puede producir salidas con explicaciones adicionales.
- Riesgo de alucinación y de errores en idiomas de bajos recursos: no se dispone de datos específicos sobre sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base de Tencent para condiciones adicionales de atribución.
- El repositorio tiene un uso muy reducido (35 descargas, 0 likes) y fue actualizado por última vez en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/translate-studio/Hunyuan-MT3-1.8B-6bit-MLX
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Aplicación Translate Studio (App Store): https://apps.apple.com/app/id6790445523
