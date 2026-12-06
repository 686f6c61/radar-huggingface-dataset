# zisbraindead/Qwen4-35B-A3B-JARVIS-FP8

## Resumen

Qwen4-35B-A3B-JARVIS-FP8 es una variante afinada de Qwen4-35B-A3B, un modelo MoE de la familia Qwen4, especializada en asistentes de voz. El problema que aborda es concreto: en un asistente de voz, el usuario solo escucha lo que el modelo entrega a su herramienta de texto-a-voz (TTS); una respuesta escrita como texto de chat normal es una respuesta que nadie oye. El Qwen4-35B-A3B original cae en ese error en aproximadamente uno de cada nueve turnos, incluso con una herramienta `speak` disponible. Este modelo está ajustado para hablar a través de la herramienta y conserva el razonamiento, el uso de herramientas y la velocidad del modelo base.

El ajuste no es un fine-tuning convencional: es una edición dirigida de los pesos. Se midió y se eliminó la parte del estado interno del modelo que se inclina hacia "escribir texto" en el momento en que deja de razonar. Todo lo demás es el modelo original, en el mismo formato FP8 que Qwen/Qwen4-35B-A3B-FP8. Los pesos a plena precisión están en zisbraindead/Qwen4-35B-A3B-JARVIS, y esta build es su cuantización byte a byte.

Es relevante ahora porque los asistentes de voz desplegados en dispositivos domésticos necesitan un modelo que respete el canal de salida (TTS) de forma fiable, y este modelo reduce las respuestas escritas como texto del 3,8 % al 0,17 % sin degradar la precisión de las llamadas a herramientas ni el throughput. La contrapartida es que depende de la herramienta `speak`: sin ella, rinde peor que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe); etiqueta de pipeline image-text-to-text |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre indica 3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible en la model card; la configuracion de servicio usa `--max-model-len 32768` |
| Tipos de cuantizacion | FP8 (esta build); pesos a plena precision en el modelo base |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4, según la etiqueta `qwen4_moe`. Los parámetros totales reales suman 56.823.261.843, mientras que el nombre del modelo (35B-A3B) sugiere 35B totales con 3B activos por token; la discrepancia entre el nombre y el recuento de safetensors no se explica en la información disponible. La pipeline declarada es image-text-to-text, lo que apunta a capacidades multimodales de imagen y texto, aunque la model card se centra en el uso como asistente de voz.

El entrenamiento no es un fine-tuning con RLHF ni DPO: es una edición de pesos dirigida. El autor midió la parte del estado interno del modelo que se inclina hacia "escribir texto" en el momento en que deja de razonar y la eliminó. El resto de los pesos es el modelo original, cuantizado a FP8 de forma idéntica a Qwen/Qwen4-35B-A3B-FP8. La model card menciona decodificación especulativa con método MTP (multi-token prediction) y 3 tokens especulativos como configuración de servicio, y soporte de parsers de tool calling y de razonamiento en vLLM.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Llamada a herramientas (tool calling / function calling) con parsers dedicados en vLLM (`--tool-call-parser qwen4`).
- Uso de agentes y razonamiento multi-paso: la model card muestra cadenas de llamadas `speak` -> `ask_user` -> `done`.
- Modo de razonamiento con parser específico (`--reasoning-parser qwen4`), con etiquetas think.
- Salida hablada a través de la herramienta `speak`: el modelo entrega el texto a TTS en lugar de escribirlo como chat.
- Herramienta `ask_user` para preguntas de aclaración habladas y espera de respuesta del usuario.
- Herramienta `done` para cerrar el turno cuando la petición está resuelta.
- Capacidades multimodales de imagen y texto según la pipeline declarada (image-text-to-text); no se detallan en la model card.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Asistentes de voz domésticos: el modelo gestiona el turno completo entregando cada respuesta a la herramienta `speak`, de modo que el usuario siempre escucha una contestación y no un texto silencioso. Es el escenario para el que fue ajustado y donde mide 0,17 % de respuestas escritas como texto.
- Atención al cliente por voz: con `ask_user` puede pedir aclaraciones habladas y esperar la respuesta del usuario, encadenando varios turnos con contexto de conversación.
- Agentes de servicio al cliente con herramientas: en tau2-bench resuelve el 79,5 % de las tareas en 278 conversaciones con herramienta `speak`, por lo que encaja en flujos de resolución de incidencias con acciones sobre sistemas.
- Integración en pipelines de function calling: con 74,8 % de precisión global en BFCL v4 (4.441 casos con herramienta `speak`), sirve para enrutar peticiones a APIs y ejecutar acciones estructuradas.
- Asistentes de voz en dispositivos con GPU única: la configuración medida corre en una NVIDIA DGX Spark con vLLM, lo que permite desplegarlo en un equipo compacto con 31 tokens por segundo.
- Automatización de tareas multi-paso con confirmación hablada: el patrón `speak` -> `ask_user` -> `done` permite confirmar acciones antes de ejecutarlas, útil en domótica o reservas.
- Sustitución de un modelo de chat por un canal de voz: cualquier producto que ya use Qwen4-35B-A3B y quiera añadir salida TTS fiable puede cambiar a esta build manteniendo el mismo formato FP8 y el mismo servidor vLLM.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|---|
| Voice-assistant scenarios (1.000 escenarios, 41 herramientas) | Respuestas escritas como texto en lugar de habladas (%) | 3,8 | 0,17 |
| Voice-assistant scenarios | Turnos con texto plano (%) | 11,2 | 2,7 |
| Voice-assistant scenarios | Llamadas a herramientas juzgadas correctas (%) | 69,3 | 68,9 |
| Voice-assistant scenarios | Tokens por segundo | 31,1 | 31,0 |
| BFCL v4 (4.441 casos, con herramienta speak) | Precision global (%) | 75,5 | 74,8 |
| tau2-bench (278 conversaciones, con herramienta speak) | Tareas resueltas (%) | 78,1 | 79,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en FP8, por lo que se necesita al menos esa cantidad de memoria de GPU más overhead de KV cache; con contexto de 32.768 tokens y KV cache en FP8 la huella crece por encima de los 60 GB.
- GPU recomendadas: NVIDIA DGX Spark (configuración medida por el autor), A100 80 GB, H100 80 GB.
- Cabe en GPU de consumo: no de forma directa en FP8 con 60,2 GB de pesos; una RTX 4090 de 24 GB no puede alojar esta build sin cuantización adicional no publicada.
- Opciones de despliegue: vLLM (configuración de referencia con `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`, decodificación especulativa MTP con 3 tokens y KV cache FP8); TensorFold (medido en torno a 64 tokens por segundo en la misma máquina frente a 31 con vLLM).
- Latencia y throughput: 31,0 tokens por segundo con vLLM en DGX Spark; 64 tokens por segundo con TensorFold en la misma máquina.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento en voz/function calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JARVIS-FP8 | 56.823.261.843 | no disponible (servicio a 32.768) | 68,9 % llamadas correctas; 0,17 % respuestas como texto; 74,8 % BFCL v4; 79,5 % tau2-bench | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | no disponible | no disponible | 69,3 % llamadas correctas; 3,8 % respuestas como texto; 75,5 % BFCL v4; 78,1 % tau2-bench | no disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Depende de una herramienta de habla: como modelo de chat plano, o con herramientas pero sin `speak`, rinde peor que el modelo original según la propia model card.
- Solo inglés declarado; no hay soporte multilingüe confirmado.
- Los benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`); no deben tomarse como resultados auditados.
- La discrepancia entre el nombre (35B-A3B) y los parámetros reales de safetensors (56,8B) no se explica en la información disponible y conviene verificarla antes de planificar el despliegue.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de sesgo o factualidad.
- La licencia apache-2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B y conviene revisar las condiciones del modelo base.
- El ajuste es una edición de pesos sobre un comportamiento muy concreto; cambios en el prompt de sistema o en la definición de herramientas pueden alterar el equilibrio medido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zisbraindead/Qwen4-35B-A3B-JARVIS-FP8
- Modelo base (pesos a plena precisión): https://huggingface.co/zisbraindead/Qwen4-35B-A3B-JARVIS
- Modelo de referencia FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- TensorFold: https://github.com/ashhart/TensorFold
- BFCL (Berkeley Function-Calling Leaderboard): https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
