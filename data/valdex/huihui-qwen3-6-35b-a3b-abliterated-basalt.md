# Valdex/Huihui-Qwen3.6-35B-A3B-abliterated-Basalt

## Resumen

Huihui Qwen3.6 35B A3B · Basalt NVFP4 es una conversion comunitaria en formato Basalt de un unico fichero del checkpoint abliterated `huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated`, a su vez derivado del modelo original Qwen3.6-35B-A3B del equipo Qwen. La conversion, realizada por Valdex, cuantiza los expertos enrutados a NVFP4 y empaqueta en un solo fichero el tokenizador, la seccion MTP (multi-token prediction) y la seccion de vision. No se aplico ningun ajuste fino adicional sobre los pesos de origen.

El modelo mantiene la arquitectura Mixture-of-Experts del original: 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (de ahi la nomenclatura A3B). El proceso de abliteration, aplicado por huihui-ai sobre el checkpoint original en BF16 safetensors, elimina direcciones de rechazo en el espacio de activaciones, lo que reduce el comportamiento de negativa del modelo a peticiones.

Su relevancia practica radica en el empaquetado NVFP4 de un MoE de 35B: el fichero final ocupa 22,6 GB y puede servirse en una GPU Ada consumer o profesional de gama media, como una NVIDIA L4, con contexto de hasta 65.536 tokens y cache KV en INT8. Es una alternativa para despliegues locales con requisitos de VRAM contenidos, con la contrapartida de ser una cuantizacion comunitaria no evaluada por el autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) con seccion MTP y seccion de vision |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (max-context configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; cache KV INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`, 22.642.605.162 bytes); origen en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3.6-35B-A3B: 35B parametros totales con ~3B activos por token, lo que permite un coste de inferencia por token propio de un modelo de 3B manteniendo la capacidad de un modelo mucho mayor. La conversion conserva, ademas de los pesos del modelo principal, las secciones MTP (multi-token prediction) y de vision, aunque no consta que el resultado de la cuantizacion haya sido evaluado en ninguna de las dos capacidades.

Sobre el entrenamiento original no se proporciona informacion en la model card (numero de tokens, composicion del dataset, uso de RLHF/DPO o datos de inventario). Lo unico documentado es el proceso de derivacion: una revision concreta del checkpoint abliterated de huihui-ai (`8f0ee727aff5e771ea72466d64d13ecd851d2cc7`) fue convertida con el convertidor de Qwen3.6 de Basalt-Ada v0.11.0-ada.4, usando dos workers y su cuantizador CUDA compilado para `sm_89`. No hubo ajuste fino posterior.

## Capacidades

- Generacion de texto autoregresiva con contexto operativo de hasta 65.536 tokens.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.6-35B-A3B (sin datos de evaluacion en esta conversion).
- Capacidad multimodal por la seccion de vision empaquetada, aunque el autor indica explicitamente que no ha evaluado el comportamiento de vision.
- Soporte de etiquetas think para razonamiento extendido, propias de la familia Qwen3.x (no validado en esta conversion).
- Servicio de API compatible con OpenAI (chat completions y streaming) y con Anthropic Messages, segun el ejemplo de despliegue con Basalt-Ada.
- Cuantizacion NVFP4 de expertos enrutados con cache KV INT8 parcialmente residente en VRAM (`--kv-resident 4096`) y resto en RAM del host.
- Decodificacion especulativa disponible en el runtime de Basalt-Ada, aunque desactivada en la configuracion de referencia para ahorrar VRAM.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, con el consiguiente riesgo de respuestas imprecisas o inapropiadas.

## Casos de uso

- Despliegue local en GPU L4 o Ada consumer: el autor verifico el servicio en una NVIDIA L4 con 53 GiB de RAM de host, aceptando un contexto de 65.536 tokens. Adecuado para entornos donde no hay GPUs de 80 GB disponibles.
- Servicio interno de API compatible con OpenAI: con `bin/basalt serve` se expone un endpoint local (`--host 127.0.0.1 --port 8081`) que habla chat completions y streaming, integrable en aplicaciones existentes sin cambiar el cliente.
- Inferencia con contexto largo en estaciones con RAM abundante: el esquema `--kv int8 --kv-resident 4096` mantiene en VRAM las primeras 4.096 posiciones por capa y el resto en RAM, lo que permite ventanas de 64K sin agotar el presupuesto de memoria de la GPU.
- Generacion de codigo en pipelines internos de desarrollo: el modelo mantiene el conocimiento de codigo de la familia Qwen3.6 y puede consumirse con una API compatible con OpenAI, lo que facilita su integracion en herramientas de asistencia al programador.
- Experimentacion con tecnicas de abliteration y cuantizacion NVFP4: el repo documenta revision exacta, SHA-256 y convertidor utilizado, lo que lo hace reproducible para estudios de degradacion por cuantizacion frente al BF16 original.
- Investigacion sobre MoE de bajo coste por token: los ~3B parametros activos permiten ejecutar un modelo de 35B con un coste por token reducido, util en entornos de evaluacion con presupuesto de memoria limitado.
- Prototipos de asistentes sin filtros de rechazo: para aplicaciones donde las negativas del modelo base son un estorbo, con la advertencia de que el propio autor recomienda evaluar antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la prueba en Colab no evaluo calidad de razonamiento, comportamiento de rechazo ni capacidad de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero NVFP4 ocupa 22,6 GB, por lo que se necesita al menos ese presupuesto mas margen para activaciones y cache KV; el ejemplo de referencia usa `--vram-reserve-mib 256` sobre una NVIDIA L4 (24 GB).
- GPU recomendadas: NVIDIA L4 (probada), GPUs Ada (el cuantizador esta compilado para `sm_89`), y en general tarjetas Ada con 24 GB o mas.
- Cabe en GPU consumer con 24 GB de VRAM (RTX 4090, L4, etc.) con la configuracion de cache KV parcial descrita; en tarjetas con menos VRAM no se documenta.
- Requisito adicional de memoria del host: el test se realizo con 53 GiB de RAM del sistema, necesaria para la parte de cache KV no residente en VRAM y para la carga del modelo.
- Opciones de despliegue: Basalt-Ada v0.11.0-ada.4 (unico runtime documentado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles; el ejemplo configura `--max-running 1` y `--spec 0` (decodificacion especulativa desactivada), sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Valdex/Huihui-Qwen3.6-35B-A3B-abliterated-Basalt (este) | 35B totales, ~3B activos | 65.536 (config) | Basalt NVFP4 | Apache 2.0 | Conversion comunitaria, sin evaluacion de calidad |
| huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated | 35B totales, ~3B activos | no disponible | BF16 safetensors | Apache 2.0 | Checkpoint base; mayor huella de memoria |
| Qwen/Qwen3.6-35B-A3B | 35B totales, ~3B activos | no disponible | safetensors | no disponible | Modelo original, sin abliteration |
| Otros 35B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que el checkpoint es "abliterated" y puede producir respuestas inexactas, no seguras u ofensivas; debe evaluarse antes de desplegarse en produccion.
- La cuantizacion NVFP4 de los expertos enrutados es una conversion comunitaria sin evaluacion de degradacion frente al BF16 original; no hay datos de calidad de razonamiento ni de codigo.
- No se ha probado el comportamiento multimodal (vision) ni el rellenado completo del contexto de 65.536 tokens en la prueba de referencia, que solo valido peticiones cortas.
- No se han publicado listas de idiomas soportados ni resultados de evaluacion de sesgos.
- La licencia Apache 2.0 se aplica a esta conversion y al modelo base, pero el proceso de abliteration y los datos de entrenamiento del original no estan documentados en la ficha.
- Depende del runtime Basalt-Ada: no hay ruta documentada para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El cuantizador esta compilado para `sm_89` (Ada); su uso en arquitecturas anteriores no esta verificado.
- El despliegue de referencia limita a `--max-running 1` y desactiva la decodificacion especulativa, por lo que el rendimiento concurrente no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/Valdex/Huihui-Qwen3.6-35B-A3B-abliterated-Basalt
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated
- Revision del checkpoint base: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated/tree/8f0ee727aff5e771ea72466d64d13ecd851d2cc7
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime Basalt-Ada v0.11.0-ada.4: https://github.com/KurrynDev13/Basalt-Ada/releases/tag/v0.11.0-ada.4
- Convertidor Qwen3.6 de Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada/blob/v0.11.0-ada.4/tools/convert/checkpoint_qwen35moe.py
