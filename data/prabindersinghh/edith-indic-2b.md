# prabindersinghh/EDITH-Indic-2B

## Resumen

EDITH-Indic-2B es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-2B, desarrollado por Prabinder Singh, orientado a convertir comandos de voz en hindi, punyabí (en escritura gurmuji o romana), hinglish e inglés en una única acción JSON estructurada dentro del contrato de 17 acciones del asistente de auriculares open source EDITH. El modelo resuelve el problema de la traducción de intención hablada a llamada de herramienta en un contexto de dispositivo con recursos limitados, donde el modelo base no aprende el formato de salida sin ejemplos explícitos.

La relevancia actual radica en que demuestra que un ajuste fino pequeño y dirigido (LoRA r32 sobre 9.192 filas) puede transformar un modelo generalista de 2.213 millones de parámetros en un clasificador de acciones fiable para lenguas indoarias, pasando de un 47% de éxito del modelo base con few-shot a un 94% en el banco de pruebas propio. El modelo está pensado para ejecutarse en el dispositivo (on-device) junto al asistente EDITH, con los pesos fusionados publicados y el adaptador LoRA disponible por separado.

La arquitectura subyacente es la del transformer Qwen3.5-2B, con licencia Apache 2.0 y soporte declarado para hindi, punyabí e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B) con ajuste fino LoRA fusionado |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor menciona una build de 4 bits en MLX sin mediciones publicadas) |
| Idiomas soportados | Hindi (devanagari), punyabí (gurmuji y romano), hinglish, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), con adaptador LoRA en el subdirectorio `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se entrena mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales del modelo de lenguaje, usando la plataforma Adaption AutoScientist. La receta emplea una tasa de aprendizaje de 2e-4, 3 épocas, programación coseno y un 5% de warmup. Los pesos publicados son los fusionados; el adaptador LoRA aislado se conserva en el subdirectorio `adapter/` del repositorio.

El conjunto de entrenamiento consta de 9.192 filas distribuidas en hindi (1.470), gurmuji (1.506), punyabí en escritura romana (2.500), inglés (3.101) e hinglish (998), construido con Adaption Adaptive Data y verificado con Adaption Visualize. El autor documenta que una ejecución previa con la receta por defecto de la plataforma (tasa 1e-5, 1 época) alcanzó un 59,8% de win rate y un 0% en EarBench-Indic por no haber aprendido el formato de salida, lo que subraya la importancia de la receta elegida. La tarea se formula como generación de una única acción JSON con argumentos normalizados a inglés, y la inferencia recomendada usa decodificación greedy con las etiquetas think desactivadas.

## Capacidades

- Conversión de comandos de voz en hindi, punyabí (gurmuji y romano), hinglish e inglés a una acción JSON del contrato EDITH.
- Soporte de function calling mediante un contrato fijo de 17 acciones: `web_search`, `calendar_read`, `calendar_add`, `reminder_add`, `gmail_search`, `email_draft`, `drive_search`, `memory_search`, `music`, `call_assistant`, `whisper`, `bookmark`, `briefing`, `sleep`, `stop`, `chat` y `clarify`.
- Extracción de argumentos estructurados normalizados (día, hora, duración, acción, destinatario) y de texto libre.
- Generación de una única acción por turno, sin razonamiento multi-paso ni cadenas de herramientas.
- Capacidad de solicitar aclaración (`clarify`) cuando falta un dato, aunque el autor documenta que a veces adivina el destinatario en lugar de preguntar.
- Capacidades multilingües limitadas a los idiomas declarados; no se documenta visión, audio ni otras modalidades pese a la etiqueta `image-text-to-text` del modelo base.

## Casos de uso

- Asistente de voz en auriculares: el modelo recibe la transcripción de un comando en hindi o punyabí y devuelve la acción JSON que el asistente EDITH ejecuta en el dispositivo, aprovechando su tamaño de 2B para inferencia local.
- Gestión de calendario por voz: un comando como el del ejemplo de la model card se traduce en `calendar_add` con título, día, hora y duración normalizados, adecuado para agendas manejadas sin pantalla.
- Creación de recordatorios y búsquedas: las acciones `reminder_add`, `web_search`, `gmail_search` y `drive_search` permiten al usuario dictar consultas en su idioma y obtener llamadas estructuradas listas para el backend.
- Control de reproducción musical y llamadas: las acciones `music`, `call_assistant` y `stop` cubren comandos cortos de control, un escenario donde el modelo muestra buen rendimiento pese a la advertencia sobre paráfrasis casi idénticas en el conjunto de prueba.
- Redacción de correos dictados: `email_draft` genera un borrador con los argumentos normalizados a inglés, útil para usuarios que dictan en hindi o punyabí pero escriben en inglés.
- Asistente de memoria y briefing: `memory_search` y `briefing` permiten recuperar información personal o generar un resumen diario a partir de un comando hablado, integrándose en el flujo del asistente de auriculares.
- Investigación sobre adaptación de modelos pequeños a lenguas de bajos recursos: el repositorio, el dataset y las dos ejecuciones publicadas sirven como referencia reproducible para ajustar modelos de 2B a tareas de function calling en indoario.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), con el mismo prompt, decodificación greedy y scorer para todos los modelos. Éxito = acción correcta, slots estructurados exactos y argumentos de texto libre con F1 de solapamiento de palabras ≥ 0,5.

EarBench-Indic v1 (100 comandos escritos a mano, congelados antes de existir los datos de entrenamiento):

| Modelo | Éxito | Acción correcta | Hindi | Punyabí (gurmuji) | Punyabí (romano) |
|---|---:|---:|---:|---:|---:|
| EDITH-Indic-2B | 94,0 | 97,0 | 97,4 | 89,2 | 96,0 |
| Qwen3.5-2B base (contrato + 6 ejemplos) | 47,0 | 73,0 | 52,6 | 40,5 | 48,0 |
| EDITH-Tiny v4 (270M) | 48,0 | 64,0 | 71,1 | 18,9 | 56,0 |

EarBench v0 (156 comandos en inglés y hinglish):

| Modelo | Éxito | Inglés | Hinglish |
|---|---:|---:|---:|
| EDITH-Indic-2B | 92,9 | 92,5 | 94,0 |
| Qwen3.5-2B base, 6-shot | 53,2 | 54,7 | 50,0 |
| EDITH-Tiny v4 | 83,3 | 84,9 | 80,0 |

La evaluación held-out de AutoScientist reporta un 91,0% de win rate frente al modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para 2.213 millones de parámetros, en fp16 se requieren aproximadamente 4,4 GB de pesos más overhead de activaciones; en 4 bits, alrededor de 1,2-1,5 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 o RTX 3090 en fp16 es suficiente; para despliegue en servidor, A100 o H100 aportan margen de throughput.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB en cuantización de 4 bits, aunque el autor no publica mediciones.
- Opciones de despliegue: transformers (uso documentado en la model card con `device_map="auto"` y `dtype="auto"`); el autor menciona una build de 4 bits en MLX para teléfono, sin latencia medida. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las puntuaciones se midieron en CPU en fp32, lo que no es representativo del despliegue en dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito EarBench-Indic v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EDITH-Indic-2B | 2,21B | No disponible | 94,0 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B base (6-shot) | 2B | No disponible | 47,0 | Según modelo base | Hugging Face |
| EDITH-Tiny v4 | 270M | No disponible | 48,0 | No disponible | Integrado en la app EDITH |

La comparativa se limita a los modelos incluidos por el autor en su propia evaluación; no se dispone de datos frente a otros ajustes de function calling en lenguas indoarias.

## Limitaciones y advertencias

- EarBench-Indic consta de 100 comandos escritos por un único hablante nativo; no es una afirmación sobre todos los dialectos del hindi o el punyabí.
- Algunos comandos muy cortos ("next song", "stop") son casi paráfrasis de filas de entrenamiento por naturaleza; el autor indica que se eliminaron las coincidencias exactas, pero el riesgo de contaminación parcial persiste.
- Errores residuales documentados: a veces se adivina un destinatario ausente en lugar de emitir `clarify`, y se registró al menos una hora hablada mal interpretada.
- Las puntuaciones se midieron en CPU en fp32; la latencia en teléfono con una build de 4 bits en MLX no se ha medido.
- Los argumentos se normalizan a inglés por diseño, de modo que un correo dictado en hindi se redacta en inglés.
- Riesgo de alucinación en los argumentos de texto libre y en la elección de acción cuando el comando queda fuera del contrato de 17 acciones.
- No se documentan sesgos específicos más allá de los heredados del modelo base Qwen3.5-2B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y los benchmarks no están verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabindersinghh/EDITH-Indic-2B
- Dataset de acciones: https://huggingface.co/datasets/prabindersinghh/edith-indic-actions
- Repositorio del asistente EDITH: https://github.com/prabindersinghh/edith-airpods
- Código, pipeline de datos y predicciones: https://github.com/prabindersinghh/edith-indic
- Contrato de acciones (schema.py): https://github.com/prabindersinghh/edith-indic/blob/main/schema.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
