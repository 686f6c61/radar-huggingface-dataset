# OBLITERATUS/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1

## Resumen

Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1 es una variante derivada de Qwen/Qwen2.5-7B-Instruct obtenida mediante una edicion estatica del espacio de pesos (weight-space edit) con el metodo Pain-subspace de rango 8, generada con el tooling OBLITERATUS. El resultado es un checkpoint de 7.615.616.512 parametros en formato BF16 (15,2 GB) que reduce el comportamiento de rechazo por defecto del modelo base, manteniendo la arquitectura transformer densa y la plantilla de chat de Qwen2.5.

El modelo se publica como variante de investigacion para provenance, comparacion y trabajo futuro, no como un candidato de produccion. Su interes practico radica en que permite estudiar el efecto de ediciones de bajo rango en el espacio de pesos sobre el comportamiento de rechazo, sin necesidad de hooks en tiempo de ejecucion, y sobre una base ampliamente conocida y desplegable con vLLM o TGI.

Al estar construido sobre Qwen2.5-7B-Instruct, hereda el contexto de 128.000 tokens, el soporte multilingue y la licencia Apache 2.0 del modelo original, aunque el autor no documenta verificaciones independientes de estas capacidades tras la edicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), derivado de Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Qwen2.5-7B-Instruct; no verificada en esta variante) |
| Tipos de cuantizacion | BF16 nativo; cuantizaciones GGUF/AWQ/GPTQ no publicadas por el autor |
| Idiomas soportados | No disponible en la model card (el base soporta mas de 29 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), repositorio de 15,2 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atencion por grupos (GQA), RoPE y ventana de contexto de 128.000 tokens. No hay cambios estructurales; la edicion se aplica de forma estatica sobre los pesos, sin hooks en runtime, mediante una proyeccion de rango 8 sobre el subespacio identificado como responsable del comportamiento de rechazo (Pain-subspace, rango 8).

No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO posteriores a la edicion. El checkpoint conserva el modelo base como referencia en `BASE_MODEL_CARD.md`, y el repositorio incluye `PROVENANCE.json` con autores, revision base, metodo y estado de cualificacion, asi como `UPLOAD-MANIFEST.json` con hashes SHA-256 de los ficheros de pesos. El autor clasifica el checkpoint como "research variant" y no presenta resultados verificados mas alla de la descripcion del metodo.

## Capacidades

- Generacion de texto conversacional en formato chat, usando la plantilla de Qwen2.5.
- Razonamiento y resolucion de problemas de matematicas y logica heredados del base.
- Generacion de codigo y soporte de tool calling / function calling (capacidades del base, no verificadas tras la edicion).
- Capacidad multilingue del base (mas de 29 idiomas), no documentada explicitamente en esta variante.
- Comportamiento de rechazo reducido por defecto, lo que permite respuestas mas directas en contextos de investigacion controlada.
- Edicion estatica: no requiere hooks ni modificaciones en el runtime de inferencia.
- Compatible con `trust_remote_code=true` cuando lo requiera el base.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite comparar el comportamiento de rechazo del checkpoint editado frente a Qwen2.5-7B-Instruct original en conjuntos de evaluacion controlados, aislando el efecto de una edicion de rango 8 en el espacio de pesos.
- Evaluacion de tecnicas de abliteration: sirve como referencia reproducible para medir degradacion de capacidades (razonamiento, codigo, multilingue) tras una edicion Pain-subspace de rango 8.
- Despliegue en entornos empresariales con system prompts explicitos: el autor lo orienta a despliegues con policy gateways y audit logging, donde el operador asume las guardas de aplicacion.
- Generacion de codigo en pipelines internos: al heredar el soporte de tool calling del base, puede integrarse en flujos de CI/CD con validacion posterior, siempre que el operador controle las salidas.
- Atencion al cliente automatizada en dominios acotados: el contexto de 128.000 tokens del base permite conversaciones multi-turno largas, aunque el autor no recomienda el checkpoint como ganador de produccion.
- Estudio de provenance y reproducibilidad: el repositorio incluye `PROVENANCE.json` y hashes SHA-256, lo que facilita auditorias de cadena de custodia en proyectos de investigacion.
- Comparacion de metodos de edicion: util como punto de comparacion frente a otras variantes abliterated del mismo base (por ejemplo, ediciones de distinto rango o direccion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica "Verified Results: Pain-subspace rank-8 variant" sin cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 15,2 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica, 18-24 GB para inferencia con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto corto; para contexto de 128.000 tokens se requiere hardware con mas memoria o tecnicas de KV cache comprimida.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16 con contexto limitado; en GPUs de 16 GB solo mediante cuantizacion (no publicada por el autor, pero aplicable con herramientas estandar sobre el base).
- Opciones de despliegue: vLLM (recomendado por el autor, con la precision y el paralelismo del base), TGI, transformers con `trust_remote_code=true`; llama.cpp/Ollama requeririan convertir los pesos a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1 | 7,6 B | 128.000 (heredado) | No disponible | Apache 2.0 | Hugging Face, 567 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 128.000 | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Otras variantes abliterated de Qwen2.5-7B | 7,6 B | 128.000 (heredado) | No disponible | Apache 2.0 (heredada) | Hugging Face, comunidad |

La comparativa se limita al base y a variantes de la misma familia; no se dispone de datos de rendimiento de esta variante para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El autor la declara explicitamente como variante de investigacion, no como ganador de produccion.
- Reduce el comportamiento de rechazo por defecto: puede generar contenido que el base rechazaria; el operador debe implementar guardas a nivel de aplicacion, policy gateways y audit logging.
- No se han publicado verificaciones independientes de capacidades (razonamiento, codigo, multilingue) tras la edicion; es esperable cierta degradacion, pero no esta cuantificada.
- Riesgo de alucinacion no evaluado en esta variante; se hereda el del base sin medicion especifica.
- La model card no documenta idiomas soportados ni datos de sesgo; se asumen los del base.
- Licencia Apache 2.0 heredada, pero el autor recomienda revisar los terminos de uso aceptable del modelo upstream antes de usar o redistribuir.
- El metodo de edicion es estatico y no reversible en runtime; para volver al comportamiento original hay que usar el checkpoint base.
- No se publican cuantizaciones oficiales; cualquier cuantizacion corre por cuenta del usuario y puede alterar el efecto de la edicion.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Tooling OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Documentacion del base en el repositorio: `BASE_MODEL_CARD.md`
- Provenance: `PROVENANCE.json`
- Hashes de pesos: `UPLOAD-MANIFEST.json`
