# pipecat-ai/phonellm-max-alpha-2-fp8

## Resumen

PhoneLLM Max Alpha 2 (FP8) es un modelo de lenguaje de solo texto desarrollado por pipecat-ai, disenado especificamente para integrarse en pipelines de agentes de voz sobre telefonia. Se trata de una cuantizacion FP8 del modelo PhoneLLM Max Alpha 2, que a su vez es un ajuste fino supervisado de parametros completos del backbone linguistico de NVIDIA Nemotron 3.5 Super VL 120B-A12B, tras eliminar el codificador de vision y el proyector. El modelo resuelve el problema de generar respuestas rapidas y precisas con soporte de tool calling en conversaciones telefonicas, donde la latencia y la fiabilidad de las llamadas a funciones son criticas.

La arquitectura es un transformer hibrido de tipo NemotronH con mezcla de expertos (MoE), con 123.600 millones de parametros totales y 12.000 millones activos por token, lo que permite un equilibrio entre capacidad y coste computacional. El contexto maximo validado en despliegue es de 32.768 tokens. Esta variante FP8, generada con NVIDIA ModelOpt, reduce el peso de los pesos a aproximadamente 128,3 GB distribuidos en 88 shards de safetensors, manteniendo una cache KV en BF16.

La relevancia actual del modelo radica en su especializacion: no es un modelo generalista, sino un componente optimizado para agentes de voz que necesitan razonamiento breve, llamadas a herramientas y respuestas deterministas (temperatura 0). Su licencia OpenMDW 1.1, heredada del modelo base, permite su redistribucion con condiciones de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH (transformer hibrido con mezcla de expertos, MoE) |
| Parametros totales | 123.611.033.088 (123,6 mil millones) |
| Parametros activos | 12 mil millones (aproximado, segun nomenclatura A12B del modelo base) |
| Longitud de contexto | 32.768 tokens (maximo validado en despliegue) |
| Tipos de cuantizacion | FP8 (post-entrenamiento con NVIDIA ModelOpt); cache KV en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (88 shards, ~128,3 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura NemotronH, un transformer hibrido con mezcla de expertos (MoE) que combina capas de atencion con capas de estado espacial (SSM, segun el flag `--mamba-ssm-cache-dtype` en la configuracion de vLLM). El backbone linguistico procede de NVIDIA Nemotron 3.5 Super VL 120B-A12B, al que se le eliminaron el codificador de vision y el proyector antes del entrenamiento, resultando en un modelo de solo texto. El ajuste fino fue supervisado con parametros completos (full-parameter SFT) sobre el modelo base, orientado a conversaciones telefonicas con tool calling.

La cuantizacion FP8 se aplico mediante NVIDIA ModelOpt como paso de post-entrenamiento, con decisiones de precision por capa registradas en `config.json` y `hf_quant_config.json`. Esta exportacion no incluye escalas de cache KV cuantizada, por lo que debe servirse con cache KV en BF16. Los pesos conservan el bloque de prediccion multi-token (MTP) del modelo base, aunque la receta de despliegue recomendada no lo utiliza. El modelo incorpora un modo de razonamiento denominado "microthinking": emite una frase corta de razonamiento antes de cada respuesta, y no ha sido entrenado para funcionar con el razonamiento desactivado.

## Capacidades

- Generacion de texto conversacional optimizada para interacciones telefonicas de multiples turnos.
- Razonamiento breve ("microthinking"): produce una frase de razonamiento antes de cada respuesta, con separacion del campo `reasoning` en la API.
- Tool calling y function calling: soporte nativo con parser `qwen3_coder` en vLLM y `--enable-auto-tool-choice`.
- Integracion en pipelines de agentes de voz (pipecat) para atencion telefonica automatizada.
- Respuestas deterministas con `temperature=0`, adecuadas para produccion.
- Soporte de streaming y cache de prefijos (prefix caching) en vLLM.
- Capacidades multilingues: limitadas al ingles.
- No dispone de vision ni audio (el codificador de vision fue eliminado del modelo base).

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 32.768 tokens, suficiente para mantener el historial de una llamada completa con datos del cliente y llamadas a herramientas de consulta.
- Reservas y gestion de citas por voz: con tool calling nativo, el agente puede invocar funciones de calendario, comprobar disponibilidad y confirmar reservas dentro de una misma llamada, con respuestas deterministas gracias a temperatura 0.
- Soporte tecnico de primer nivel: el modelo puede diagnosticar problemas comunes consultando APIs internas mediante function calling y derivar a un humano cuando sea necesario, manteniendo el contexto de la conversacion.
- Verificacion de identidad y autenticacion telefonica: el razonamiento breve permite al agente explicar los pasos de verificacion y llamar a servicios de validacion, con respuestas predecibles y auditables.
- Encuestas y recogida de datos por telefono: el contexto largo permite mantener el hilo de un cuestionario extenso y registrar respuestas estructuradas mediante herramientas.
- Enrutamiento inteligente de llamadas: el modelo clasifica la intencion del usuario en los primeros turnos y llama a funciones de transferencia o asignacion de colas, con baja latencia gracias a la cuantizacion FP8.
- Asistentes de voz integrados en centralitas (PBX) o plataformas de telefonia IP: al ser un modelo de solo texto, se combina con ASR y TTS en el pipeline de pipecat, donde actua como el componente de razonamiento y decision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las pruebas de despliegue en cuatro GPU L40S (TP4, ocho secuencias concurrentes), ocho H100 (TP8, 16 secuencias) y ocho L40S (TP8, ocho secuencias) cubrieron respuestas de texto, llamadas a herramientas, separacion del razonamiento, streaming, cache de prefijos y peticiones concurrentes, pero explicitamente no constituyen una evaluacion de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 128,3 GB, por lo que se necesita un minimo de ~130 GB de VRAM solo para pesos, mas la cache KV en BF16 y el overhead de vLLM. En la practica, se requieren multiples GPU.
- GPU recomendadas: configuracion validada en 4x NVIDIA L40S (TP4) y en 8x H100 (TP8) o 8x L40S (TP8). No cabe en una unica GPU de consumo.
- No es viable en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una o dos GPU de 80 GB.
- Opciones de despliegue: vLLM >= 0.30 (lectura de la configuracion ModelOpt desde `config.json`). No se menciona soporte para llama.cpp, Ollama o TGI.
- Parametros de servicio recomendados: `--max-model-len 32768`, `--gpu-memory-utilization 0.90`, `--tensor-parallel-size 4`, `--max-num-seqs 8`, `--kv-cache-dtype bfloat16`, `--enable-prefix-caching`, `--async-scheduling`, `--mamba-ssm-cache-dtype float32`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser nemotron_v3`.
- Latencia y throughput: no se proporcionan cifras concretas en la informacion disponible; la model card solo confirma que las pruebas de servicio superaron los escenarios indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PhoneLLM Max Alpha 2 (FP8) | 123,6 B totales / 12 B activos | 32.768 tokens | OpenMDW 1.1 | Hugging Face (este repositorio) |
| PhoneLLM Max Alpha 2 (BF16) | 123,6 B totales / 12 B activos | no disponible | OpenMDW 1.1 | Hugging Face (modelo base) |
| PhoneLLM Mini Alpha 2 | no disponible | no disponible | no disponible | Hugging Face (variante de velocidad) |
| NVIDIA Nemotron 3.5 Super VL 120B-A12B | 120 B totales / 12 B activos | no disponible | OpenMDW 1.1 | Hugging Face (modelo base original, multimodal) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni validado para otros idiomas.
- El razonamiento ("microthinking") esta siempre activo: el modelo no ha sido entrenado para funcionar con el pensamiento desactivado, lo que anade latencia y tokens de salida en cada respuesta.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en un contexto telefonico, las respuestas incorrectas pueden tener impacto directo en el usuario.
- No incluye vision ni audio, a pesar de derivar de un modelo multimodal; no debe esperarse capacidad de procesamiento de imagenes.
- La cuantizacion FP8 puede introducir degradacion de calidad respecto a la version BF16; no se han publicado metricas de dicha degradacion.
- La exportacion no incluye escalas de cache KV cuantizada: es obligatorio servir con cache KV en BF16, lo que incrementa los requisitos de memoria.
- Requiere vLLM >= 0.30 y una configuracion de servicio especifica; no es compatible con herramientas de inferencia mas ligeras como llama.cpp u Ollama.
- La licencia OpenMDW 1.1 exige conservar una copia del acuerdo y los avisos de copyright y origen en cualquier redistribucion o derivado; es responsabilidad del usuario revisar los terminos completos antes de uso comercial.
- El bloque de prediccion multi-token (MTP) incluido en los pesos no se utiliza en la receta de despliegue recomendada.
- El modelo es una version alpha (segun su nombre), por lo que su estabilidad y calidad en produccion no estan garantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pipecat-ai/phonellm-max-alpha-2-fp8
- Modelo base (BF16): https://huggingface.co/pipecat-ai/phonellm-max-alpha-2
- Revision BF16 de origen: https://huggingface.co/pipecat-ai/phonellm-max-alpha-2/tree/5b4e69cf1c98f6539379584574eff7c0e0a0b3fb
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Blog de pipecat-ai sobre PhoneLLM Alpha 2: https://www.daily.co/blog/phonellm-alpha-2/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
