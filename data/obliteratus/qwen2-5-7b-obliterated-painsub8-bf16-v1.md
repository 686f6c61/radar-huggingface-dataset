# OBLITERATUS/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1

## Resumen

Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1 es una variante de pesos del modelo Qwen2.5-7B-Instruct de Alibaba, publicada por el usuario OBLITERATUS (autor del checkpoint: manitcor) en Hugging Face. Se trata de una edición estática en el espacio de pesos que aplica una modificación de subespacio de "dolor" de rango 8, una técnica de abliteración destinada a reducir el comportamiento de rechazo por defecto del modelo base. El checkpoint se distribuye en BF16 y conserva la arquitectura y la plantilla de chat del modelo original.

El modelo hereda las características del Qwen2.5-7B-Instruct: arquitectura transformer densa con aproximadamente 7.615 millones de parámetros, ventana de contexto de 32.768 tokens (ampliable hasta 131.072 mediante RoPE scaling en el modelo base) y soporte multilingüe. La edición no requiere hooks en tiempo de ejecución, por lo que puede servirse con las mismas herramientas que el modelo base (vLLM, TGI, transformers).

La relevancia de esta ficha es acotada: el propio autor la describe como una variante de investigación conservada por trazabilidad y comparación, no como un modelo listo para producción. No hay datos de benchmarks publicados en la información disponible, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), basado en Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion del checkpoint (el base Qwen2.5-7B-Instruct soporta 32.768 tokens, ampliable a 131.072 con RoPE scaling) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Other (remite a la licencia del modelo base Qwen2.5-7B-Instruct) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El checkpoint es una edicion en el espacio de pesos del Qwen2.5-7B-Instruct, un transformer denso decoder-only. La modificacion aplicada es un "pain-subspace rank-8 variant", es decir, una proyeccion de rango 8 sobre un subespacio identificado durante el proceso de abliteracion. Esta tecnica, popularizada por herramientas como OBLITERATUS, identifica direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y las elimina o atenua mediante una edicion estatica de los pesos. No se trata de un fine-tuning con datos adicionales ni de un proceso de RLHF o DPO: el autor no documenta entrenamiento posterior, sino una edicion directa de los tensores.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de seleccion del subespacio de rango 8. El autor indica que la edicion es estatica y que no requiere hooks en tiempo de ejecucion. La model card menciona que el checkpoint se genero con la herramienta OBLITERATUS o con el flujo de trabajo documentado de edicion directa de pesos, y que el repositorio incluye `PROVENANCE.json` con la revision base, el metodo y el estado de cualificacion, ademas de `UPLOAD-MANIFEST.json` con los hashes SHA-256 de los archivos de pesos.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de complejidad media.
- Generacion de codigo y matematicas, con el nivel del modelo base de 7B.
- Soporte de tool calling y function calling segun la plantilla de chat del modelo base.
- Capacidades multilingues del modelo base (el checkpoint no documenta idiomas adicionales).
- Comportamiento de rechazo reducido por defecto, lo que permite respuestas mas directas en escenarios de investigacion.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite comparar el comportamiento del modelo base frente a la variante abliterada en tareas de evaluacion de rechazos, util para estudiar como afecta la edicion de pesos a las politicas de seguridad.
- Evaluacion de robustez de guardrails: sirve para probar si los filtros a nivel de aplicacion (policy gateways, clasificadores de salida) siguen funcionando cuando el modelo subyacente tiene menor tendencia al rechazo.
- Despliegue controlado en entornos empresariales con prompts de sistema explicitos: el autor lo orienta a despliegues con operador, gateway de politicas y registro de auditoria, donde el control de contenido recae en la capa de aplicacion.
- Generacion de codigo en pipelines internos: al conservar las capacidades del Qwen2.5-7B-Instruct, puede integrarse en herramientas de autocompletado o revision de codigo en entornos donde se controla el prompt de sistema.
- Experimentos de destilacion y comparacion de checkpoints: util como punto de referencia en estudios que miden el impacto de ediciones en el espacio de pesos sobre tareas estandar.
- Fine-tuning posterior sobre la variante: al ser un checkpoint BF16 compatible con transformers, puede servir como punto de partida para ajustes especificos, aunque la licencia "other" debe revisarse antes de cualquier uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion "Verified Results" que solo repite la descripcion del metodo ("Pain-subspace rank-8 variant") sin cifras. No se deben asumir los resultados del Qwen2.5-7B-Instruct como propios de esta variante sin una evaluacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomiendan 20-24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16 con contexto reducido; en GPUs de 16 GB seria necesario cuantizar, aunque el repositorio solo publica BF16.
- Opciones de despliegue: vLLM (recomendado por el autor), TGI, transformers con `trust_remote_code=true` cuando lo requiera el modelo base, y llama.cpp/Ollama si se generan cuantizaciones GGUF a partir del checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1 | 7,6 B | No disponible en el checkpoint (base: 32.768) | Other | Hugging Face, 0 descargas | Variante de investigacion con rechazo reducido |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 (ampliable a 131.072) | Qwen license | Hugging Face, ampliamente adoptado | Modelo base, con benchmarks publicados |
| Otras variantes abliteradas de Qwen2.5-7B | 7,6 B | Segun variante | Variable | Hugging Face | Metodos de edicion distintos; comparacion directa no disponible |

No se dispone de datos de rendimiento de esta variante que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor la describe explicitamente como variante de investigacion, no como modelo listo para produccion.
- El comportamiento de rechazo reducido implica mayor riesgo de generar contenido que el modelo base rechazaria; los guardrails de aplicacion son responsabilidad del operador.
- Riesgo de alucinacion inherente al modelo base de 7B, sin evaluacion especifica en esta variante.
- No se documentan sesgos medidos ni evaluaciones de seguridad sobre el checkpoint editado.
- La licencia "other" remite a la licencia del Qwen2.5-7B-Instruct; es obligatorio revisar los terminos de uso aceptable antes de cualquier despliegue o redistribucion.
- No hay datos de benchmarks, idiomas soportados ni contexto maximo verificados para esta variante concreta.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en comunidad ni validacion externa.
- La edicion de pesos es estatica; no se garantiza que el efecto de la abliteracion se mantenga tras fine-tuning adicional.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Model card del base preservada en el repo: `BASE_MODEL_CARD.md`
- Metadatos de procedencia: `PROVENANCE.json` y `UPLOAD-MANIFEST.json` en el repositorio
