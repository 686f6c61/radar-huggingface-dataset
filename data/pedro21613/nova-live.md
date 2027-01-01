# Pedro21613/Nova-Live

## Resumen

Nova Live es un proyecto de asistente de voz en tiempo real en portugués brasileño (con soporte multilingüe parcial) publicado bajo el identificador `Pedro21613/Nova-Live`. No es un modelo de lenguaje en sentido estricto, sino un paquete de inferencia y aplicación que orquesta tres componentes: transcripción de voz (STT) con `openai/whisper-large-v3-turbo`, razonamiento con un LLM de la familia Nova (PT-BR) y síntesis de voz (TTS) con una voz Piper (`vozz`, `pt_BR-faber-medium-uint8.onnx`). El repositorio se etiqueta con la librería `piper` y ocupa 0.0 GB, por lo que los pesos reales residen en repositorios externos enlazados desde la model card.

El problema que resuelve es la construcción de un asistente conversacional de baja latencia con escucha continua, interrupción por voz (barge-in), streaming por cláusulas mediante SSE y un expansor de abreviaturas portuguesas (`vc`, `tô`, `blz`, `pq`, `hj`, `tmj`, `vlw`) antes de la síntesis. El despliegue se realiza con FastAPI, un frontend en Canvas 2D a 60 fps (Voice Orb) y un túnel HTTPS de Cloudflare (`trycloudflare.com`) para habilitar el micrófono en navegadores.

Es relevante porque documenta un patrón completo de extremo a extremo para asistentes de voz en portugués, con rutas de respaldo (whisper-small, faster-whisper en CPU con int8, edge-tts) y selección automática del backend del LLM entre `llama-cpp-python` con GGUF `Q4_K_M` y PyTorch `fp16` con SDPA en GPU T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de aplicación: STT (Whisper large-v3-turbo) + LLM tipo transformer causal (familia Nova, `LlamaForCausalLM` en Nova-1.0-PTBR) + TTS Piper (ONNX) |
| Parametros totales | No disponible para Nova-Live; el LLM subyacente Nova-2.0-PTBR ocupa ~5,8 GB en `fp16` (tamaño exacto de parámetros no disponible); Nova-1.0-PTBR declara 138,44M parámetros |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (1,8 GB) y `Q8_0` (3,1 GB) en Nova-2.0-PTBR-Flash; ONNX `uint8` para la voz Piper; `int8` en el fallback faster-whisper CPU |
| Idiomas soportados | `pt` (portugués, con variante `pt-br`); la model card menciona soporte multilingüe parcial vía `edge-tts` |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y `fp16` para el LLM; ONNX para el TTS; el repositorio Nova-Live en sí no contiene pesos (0.0 GB) |

## Arquitectura y entrenamiento

Nova Live no publica detalles de entrenamiento propios: es una capa de orquestación. El pipeline consta de: (1) STT con `openai/whisper-large-v3-turbo` en PyTorch nativo `fp16` con SDPA sobre GPU T4, con fallback automático a `whisper-small` y a `faster-whisper` en CPU `int8`; (2) LLM con autoselección en arranque entre `llama-cpp-python` cargando Nova-2.0-PTBR-Flash GGUF `Q4_K_M` (cuando el offload a GPU es rápido) y PyTorch T4 `fp16` con SDPA cargando Nova-2.0-PTBR; (3) TTS con Piper ejecutando `pt_BR-faber-medium-uint8.onnx` en servidor mediante `piper-tts`, con fallback a `edge-tts` para voces multilingües.

Entre las innovaciones de ingeniería destacan el expansor `expand_for_voice()`, que normaliza abreviaturas coloquiales portuguesas antes de la síntesis para evitar lecturas literalizadas; el streaming por cláusula mediante SSE; la gestión de barge-in con cola de audio continua; y un frontend FastAPI con Canvas 2D a 60 fps que implementa física de muelle y barra de nivel de micrófono. La serie Nova incluye Nova-1.0-PTBR, descrito como entrenado 100 % desde cero con 138,44M parámetros en el estándar HF `LlamaForCausalLM`; no se especifican número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Conversación de voz en tiempo real con escucha continua y detección de interrupción por voz (barge-in).
- Transcripción de audio en portugués mediante Whisper large-v3-turbo, con degradación controlada a whisper-small y faster-whisper CPU int8.
- Razonamiento y generación de texto en portugués brasileño mediante los LLM de la familia Nova.
- Síntesis de voz neural en servidor con Piper (voce `pt_BR-faber-medium-uint8.onnx`) y voces alternativas vía `edge-tts`.
- Expansión de abreviaturas coloquiales PT-BR a palabras completas antes del TTS.
- Streaming por cláusula sobre SSE para reducir la latencia percibida en la primera respuesta hablada.
- Interfaz web con Voice Orb en Canvas 2D a 60 fps y túnel HTTPS automático con `cloudflared`.
- Autoselección de backend de LLM según disponibilidad y velocidad del offload a GPU.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio nativo en el LLM ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente de voz en portugués para atención al usuario: el pipeline completo integra STT, LLM y TTS con barge-in, de modo que el usuario puede interrumpir la respuesta hablando; es adecuado porque el servidor evita la dependencia del motor de voz del navegador.
- Prototipado rápido de interfaces conversacionales en Kaggle o Colab: el script `serve_nova_live.py` instala dependencias, ejecuta un self-test de TTS, STT y LLM e imprime la URL pública HTTPS, lo que permite validar el flujo completo en una sola ejecución.
- Accesibilidad web con entrada por voz: el túnel `trycloudflare.com` resuelve el requisito de contexto seguro para el micrófono en móvil y escritorio, permitiendo desplegar dictado o asistencia por voz en páginas web.
- Demos de baja latencia con streaming por cláusula: el envío de audio por SSE a medida que se generan cláusulas reduce el tiempo hasta la primera vocalización frente a esperar la respuesta completa.
- Normalización de texto coloquial portugués para locución: `expand_for_voice()` convierte `vc`, `tô`, `tá`, `blz`, `pq`, `hj`, `tmj` y `vlw` en formas desarrolladas, útil en asistentes de voz y sistemas de locución automática.
- Evaluación comparativa de backends de inferencia: la autoselección entre `llama-cpp-python` con GGUF `Q4_K_M` y PyTorch `fp16` con SDPA permite medir en el mismo entorno el compromiso entre VRAM, throughput y latencia.
- Base para asistentes bilingües: la combinación de Piper para PT-BR con `edge-tts` para otras voces permite extender el prototipo a escenarios multilingües con esfuerzo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que `serve_nova_live.py` imprime benchmarks en consola tras el self-test de TTS, STT y LLM, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el autor recomienda NVIDIA T4 con 15 GB de VRAM o superior; la mayor parte del consumo se atribuye a Whisper large-v3-turbo en `fp16` y al LLM Nova-2.0-PTBR en `fp16` (~5,8 GB de pesos) o GGUF `Q4_K_M` (1,8 GB).
- GPU recomendadas: NVIDIA T4 como mínimo documentado; GPUs con más memoria (A10, L4, A100, H100) son compatibles por arquitectura, aunque no se documentan pruebas específicas.
- Encaje en GPU de consumo: no disponible. No se documenta soporte verificado en RTX 4090 u otras GPUs consumer; el fallback de faster-whisper en CPU `int8` sugiere viabilidad parcial en CPU, pero el TTS y el LLM no aparecen validados en ese escenario.
- Opciones de despliegue: `serve_nova_live.py` como entrypoint principal; `llama-cpp-python` para el backend GGUF; PyTorch con SDPA para el backend `fp16`; `piper-tts` para la síntesis; `faster-whisper` como alternativa CPU; `cloudflared` para el túnel HTTPS; FastAPI como servidor web. No se documenta integración con vLLM, TGI u Ollama.
- Latencia y throughput: no disponible. El diseño usa streaming por cláusula vía SSE y frontend a 60 fps, pero no se publican milisegundos ni tokens por segundo.
- Requisitos de sistema adicionales: Python 3.10 o superior y `ffmpeg` instalado (se instala automáticamente vía `apt-get` si falta en Linux/Kaggle).

## Comparativa con modelos similares

| Proyecto | Tipo | Componentes | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nova Live (`Pedro21613/Nova-Live`) | Pipeline de asistente de voz | Whisper large-v3-turbo + LLM Nova + Piper `vozz` | pt, pt-br | Apache-2.0 | Hugging Face (repo de 0.0 GB) |
| Nova-2.0-PTBR | LLM de texto | `LlamaForCausalLM` merged `fp16`, ~5,8 GB | pt-br | Apache-2.0 | Hugging Face |
| Nova-2.0-PTBR-Flash | LLM de texto cuantizado | GGUF `Q4_K_M` (1,8 GB) y `Q8_0` (3,1 GB) | pt-br | Apache-2.0 | Hugging Face |
| Nova-1.0-PTBR | LLM de texto base | 138,44M parámetros, arquitectura estilo Llama | pt-br | no disponible en la información | Hugging Face |
| `vozz` (Pedro21062014/vozz) | Modelo TTS | Piper `pt_BR-faber-medium-uint8.onnx` | pt-br | no disponible en la información | GitHub |

No se han facilitado datos de benchmarks ni comparativas con alternativas de terceros (por ejemplo, otros asistentes de voz open source), por lo que la comparativa se limita a las variantes de la propia serie Nova.

## Limitaciones y advertencias

- El repositorio `Pedro21613/Nova-Live` no contiene pesos (0.0 GB): la reproducibilidad depende de repositorios y URLs enlazados externamente (`Nova-2.0-PTBR`, `Nova-2.0-PTBR-Flash`, `vozz`), que pueden cambiar o desaparecer.
- No hay benchmarks publicados: no es posible acreditar calidad de transcripción, de razonamiento ni de síntesis con cifras objetivas.
- No se documenta la longitud de contexto del LLM, ni el número de tokens de entrenamiento, ni si hubo RLHF/DPO; esto limita la evaluación para conversaciones largas.
- El soporte multilingüe es parcial y se apoya en `edge-tts`; el LLM de la serie Nova está orientado a portugués brasileño y no se detalla rendimiento en otros idiomas.
- El autor advierte de riesgo de alucinación implícito al usar un LLM generativo, pero no publica tasas de error ni estrategias de mitigación.
- El despliegue depende de `cloudflared` y de los dominios `trycloudflare.com`: no es una solución pensada para producción con garantías de disponibilidad, y el túnel expone un servicio público temporal.
- La instalación automática de `ffmpeg` vía `apt-get` requiere permisos de administrador o un entorno gestionado (Kaggle/Colab).
- El modo de autoselección de backend puede producir comportamiento no determinista entre arranques, lo que complica el rendimiento reproducible en producción.
- Licencia Apache-2.0 declarada para Nova-Live, pero no se especifica la licencia de los modelos dependientes (`vozz`, pesos de la serie Nova-1.0/2.0) en la información disponible.
- La fecha de creación del repositorio (2027-01-01) y el contador de descargas (0) indican un proyecto recién publicado sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Pedro21613/Nova-Live
- Nova-2.0-PTBR: https://huggingface.co/Pedro21613/Nova-2.0-PTBR
- Nova-2.0-PTBR-Flash: https://huggingface.co/Pedro21613/Nova-2.0-PTBR-Flash
- Nova-1.0-PTBR: https://huggingface.co/Pedro21613/Nova-1.0-PTBR
- Repositorio `vozz`: https://github.com/Pedro21062014/vozz
- Repositorio `nova-live`: https://github.com/Pedro21062014/nova-live
