# sinricpro/sinricpro-voice-assistant-3.3-2b-GGUF

## Resumen

SinricPro Voice Assistant 3.3 2B GGUF es la version cuantizada en formato GGUF del modelo sinricpro/sinricpro-voice-assistant-3.3-2b, un asistente de voz para domotica desarrollado por SinricPro sobre la arquitectura LFM3 de Liquid AI. El modelo recibe texto o audio (voz) y emite llamadas a herramientas (tool calling) para controlar dispositivos del hogar, ademas de respuestas conversacionales. Su pipeline es any-to-any y esta disenado para integraciones de bajo coste en entornos de domotica.

El repositorio incluye dos ficheros: el modelo de lenguaje cuantizado en Q8_0 (1,85 GB) y el proyector de audio mmproj-LFM3-Audio-2B-F16.gguf (0,57 GB), necesario para procesar voz. Con ambos ficheros, el modelo ocupa aproximadamente 3 GB de VRAM con contexto de 8k, lo que permite ejecutarlo en GPUs de consumo como una RTX 3060. Solo soporta ingles y esta pensado para despliegue local con llama.cpp en version b13505 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia LFM3 de Liquid AI) |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuracion probada; no se han probado contextos mayores) |
| Tipos de cuantizacion | Q8_0 (unico fichero de modelo ofrecido en este repo) |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License (lfm1.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es sinricpro/sinricpro-voice-assistant-3.3-2b, derivado de la familia LFM3 de Liquid AI, y esta adaptado como asistente de voz para domotica con soporte de tool calling. El repositorio GGUF incluye el proyector de audio mmproj-LFM3-Audio-2B-F16.gguf, que es el fichero original de Liquid AI sin modificaciones y permite al modelo procesar entrada de audio (voz) ademas de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo fue afinado exclusivamente en ingles, aunque el system prompt menciona diez idiomas. El formato GGUF es compatible con llama.cpp estandar sin forks ni parches, y el tool calling se obtiene a traves de la plantilla de chat embebida en el GGUF (requiere la flag `--jinja`).

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entrada de audio (voz) mediante el proyector mmproj, con soporte para voz limpia y ruidosa.
- Tool calling / function calling para controlar dispositivos de domotica (encender/apagar, ajustar estado, etc.).
- Gestion de conversaciones multi-turno con aclaraciones (por ejemplo, preguntar "que luz?" cuando la peticion es ambigua).
- Capacidad any-to-any: entrada de texto o audio, salida de texto con llamadas a herramientas.
- No se mencionan capacidades de vision, razonamiento matematico avanzado ni generacion de codigo general.

## Casos de uso

- Control por voz de dispositivos del hogar: el modelo recibe comandos hablados (WAV en `input_audio`) y emite llamadas a herramientas como `turn_device_on_off_tool` con el ID del dispositivo y el estado deseado, integrándose en un asistente local sin dependencia de la nube.
- Automatizacion de escenas y rutinas: el modelo invoca `run_scene_tool` y `schedule_action_tool` (que el usuario debe implementar) para ejecutar escenas o programar acciones, lo que permite construir rutinas de domotica por voz.
- Asistente de voz embebido en hardware de consumo: con unos 3 GB de VRAM en Q8_0 y contexto de 8k, puede desplegarse en una RTX 3060 12 GB o en cualquier GPU CUDA con 4 GB libres, lo que lo hace viable para mini-PCs o cajas de domotica con GPU.
- Atencion al usuario en el hogar con aclaraciones: el modelo gestiona turnos de conversacion y pregunta cuando la orden es ambigua (por ejemplo, "que luz?"), devolviendo el control al usuario para el siguiente turno.
- Integracion en pipelines de automatizacion con tool calling: al exponerse como servidor llama.cpp (`llama-server --jinja`), puede conectarse a un orquestador que ejecute las herramientas y devuelva los resultados al modelo.
- Prototipado rapido de asistentes de voz en ingles: los ejemplos del repositorio (`example.py`, `example_system_prompt.txt`, `example_tools.json`) permiten probar el ciclo completo de peticion, tool call y respuesta con un hogar de tres dispositivos.
- Evaluacion de cuantizacion para despliegue: el modelo sirve como referencia para medir el impacto de Q8_0 frente a bf16 en tareas de tool calling (90,3% frente a 90,2% global en 2.540 casos).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 2.540 casos de prueba (texto escrito, voz limpia y voz ruidosa con voces sinteticas):

| Metrica | Global | Texto | Voz limpia | Voz ruidosa |
|---|---|---|---|---|
| Transformers (bf16) | 90,2% | 92,9% | 90,5% | 87,1% |
| Q8_0 (GGUF) | 90,3% | 92,9% | 90,6% | 87,4% |

La model card indica que, para la version anterior del modelo, Q4_K_M (no ofrecido en este repositorio) puntuo 0,8 puntos por debajo de Q8_0.

## Requisitos de hardware

- VRAM estimada: unos 3 GB con Q8_0 y el proyector de audio en contexto de 8k (1,85 GB de modelo + 0,57 GB de proyector + contexto).
- GPU recomendadas: cualquier GPU CUDA con 4 GB o mas libres deberia poder cargarlo; solo se han probado RTX 3060 12 GB y RTX 3090 24 GB.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB y superiores con CUDA. No se han probado CPU-only, Apple silicon, AMD ni Vulkan.
- Opciones de despliegue: llama.cpp (release b13505 o posterior) con `llama-server -m ... --mmproj ... --jinja -ngl 99 -c 8192 -np 1`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en RTX 3060 12 GB, unas 1,0 s por peticion escrita y 0,6 s por peticion de voz (version anterior, 40 casos); en RTX 3090, mediana de 0,3 s por peticion sobre 7.620 peticiones de prueba.
- Nota: si se ejecuta tambien el modelo completo para salida de voz, necesita otros 4-5 GB adicionales. Una lista de 30 o mas dispositivos alarga el prompt y aumenta el consumo de memoria y tiempo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, la version bf16 del mismo modelo (Transformers) obtiene un 90,2% global frente al 90,3% de Q8_0, y la cuantizacion Q4_K_M de la version anterior quedaba 0,8 puntos por debajo de Q8_0.

## Limitaciones y advertencias

- Solo ingles: el system prompt lista diez idiomas, pero el modelo se afino unicamente en ingles.
- El servidor llama.cpp devuelve texto; las respuestas habladas del modelo no estan disponibles a traves de llama.cpp y requieren un motor TTS propio o el repositorio del modelo completo.
- El modelo envia comandos independientemente del estado reportado por el dispositivo y pide al usuario implementar `schedule_action_tool` y `run_scene_tool`.
- No se han probado contextos superiores a 8k, ni ejecucion en CPU-only, Apple silicon, AMD o Vulkan.
- Las pruebas de velocidad se realizaron con una version anterior del modelo (40 casos en RTX 3060).
- Riesgo de alucinacion y sesgos: no se han documentado en la informacion disponible.
- Licencia LFM Open License (lfm1.0): es necesario revisar sus terminos para uso comercial.
- El ejemplo de `example.py` no se ha ejecutado desde una descarga limpia segun la propia model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sinricpro/sinricpro-voice-assistant-3.3-2b-GGUF
- Modelo base: https://huggingface.co/sinricpro/sinricpro-voice-assistant-3.3-2b
- Ejemplos: https://huggingface.co/sinricpro/sinricpro-voice-assistant-3.3-2b-GGUF/tree/main/examples
- Script de ejemplo: https://huggingface.co/sinricpro/sinricpro-voice-assistant-3.3-2b-GGUF/blob/main/examples/example.py
- System prompt de ejemplo: https://huggingface.co/sinricpro/sinricpro-voice-assistant-3.3-2b-GGUF/blob/main/examples/example_system_prompt.txt
- Herramientas de ejemplo: https://huggingface.co/sinricpro/sinricpro-voice-assistant-3.3-2b-GGUF/blob/main/examples/example_tools.json
- Plantilla de system prompt: https://huggingface.co/sinricpro/sinricpro-voice-assistant-3.3-2b-GGUF/blob/main/examples/system_prompt_template.txt
- Definiciones de herramientas: https://huggingface.co/sinricpro/sinricpro-voice-assistant-3.3-2b-GGUF/blob/main/examples/tools.json
- Licencia: https://huggingface.co/sinricpro/sinricpro-voice-assistant-3.3-2b-GGUF/blob/main/LICENSE
