# qwertyuiasdfgmnbvcrtyu/indic-voice-care-adapter-v1

## Resumen

Indic Voice-Care Adapter v1 es un adaptador LoRA para el modelo base Qwen/Qwen3-4B-Base, desarrollado por el usuario qwertyuiasdfgmnbvcrtyu para la Adaptive Intelligence Challenge de HackCulture (diciembre de 2026). El adaptador está especializado en atención al cliente por voz con code-mixing indio: turnos en hinglish y tenglish donde el asistente responde en lenguaje natural y termina emitiendo una llamada a herramienta en formato JSON estructurado (estado de pedido, estado de reembolso, reprogramación, bloqueo de tarjeta, recarga, escalado y verificación de identidad).

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Base, con 4.000 millones de parámetros, y se distribuye como un adaptador PEFT de 138 MB en safetensors (rango 16, alpha 32). El entrenamiento se realizó con LoRA SFT durante 3 épocas con learning rate 5e-5 y scheduler coseno, usando la plataforma Adaption AutoScientist sobre un dataset sintético de 1.000 filas generado con Adaption Adaptive Data.

Su relevancia actual radica en que aborda un nicho poco cubierto: asistentes de atención al cliente multilingües para el mercado indio que combinan habla code-mixed con tool calling estructurado. No obstante, sus métricas de calidad en selección de herramienta (61,0%) y coincidencia exacta de argumentos (13,6%) limitan seriamente su uso en producción sin capas adicionales de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base) con adaptador LoRA (PEFT) |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA de 138 MB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors) |
| Idiomas soportados | Hindi (hi), telugu (te), ingles (en); patrones code-mixed hinglish y tenglish en alfabeto latino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Base, un transformer denso de 4.000 millones de parámetros. La adaptación consiste en un LoRA con rango 16 y alpha 32, entrenado mediante SFT supervisado durante 3 épocas con learning rate 5e-5 y scheduler coseno. El adaptador resultante pesa 138 MB en safetensors y se carga con la librería PEFT de Hugging Face.

Los datos de entrenamiento provienen de un dataset sintético de 750 filas generado con Adaption Adaptive Data (Invent), limpiado a 595 filas y posteriormente aumentado por AutoScientist hasta su mínimo de 1.000 filas. La composición del set final es de 369 filas con llamada a herramienta y 631 sin llamada; por idioma, 848 filas en inglés/hinglish, 58 en hindi y 94 en telugu por script. Se reservaron 112 filas originales como split de evaluación held-out, excluidas de entrenamiento, tuning y reetiquetado. No se documenta el uso de RLHF ni DPO; el método es SFT puro sobre datos sintéticos. La innovación principal es la combinación de code-mixing indio con tool calling estructurado en un adaptador ligero, aunque el propio autor reconoce inconsistencias en el etiquetado de referencia que limitan el rendimiento.

## Capacidades

- Generación de texto conversacional en hindi, telugu e inglés, con soporte de turnos code-mixed hinglish y tenglish en alfabeto latino.
- Tool calling y function calling estructurado en JSON: el modelo emite una respuesta hablada seguida de una llamada a herramienta con nombre y argumentos.
- Herramientas cubiertas: estado de pedido, estado de reembolso, reprogramación, bloqueo de tarjeta, recarga, escalado y verificación de identidad.
- Generación de JSON válido para llamadas a herramienta: 100% de validez en el split held-out de 112 filas con formato de chat Qwen.
- Capacidad de respuesta en texto plano sin llamada a herramienta (limitada: solo 7,5% de acierto en filas sin llamada).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento multi-paso más allá del tool calling.

## Casos de uso

- Atención al cliente por voz en hinglish: el adaptador puede gestionar turnos conversacionales donde el usuario mezcla hindi e inglés en alfabeto latino y el asistente responde y emite una llamada a herramienta para consultar el estado de un pedido. Adecuado por su entrenamiento específico en este patrón, aunque requiere validación externa de los argumentos.
- Consulta de estado de pedido: un usuario pregunta "mera order A1234 kahan hai?" y el modelo genera una llamada a la herramienta de estado de pedido. Útil como primera capa de un pipeline de atención, con validación posterior del ID de pedido.
- Gestión de reembolsos y reprogramaciones: el modelo puede emitir llamadas a herramientas de reembolso o reprogramación en conversaciones de soporte postventa. Requiere un validador de esquema y de valores para compensar el 13,6% de coincidencia exacta de argumentos.
- Bloqueo de tarjeta de emergencia: escenario de alta urgencia donde el modelo emite la llamada a la herramienta de bloqueo. Apto solo con verificación de identidad externa y confirmación humana, dado el riesgo de falsos positivos.
- Recarga y escalado a agente humano: el adaptador puede clasificar la intención y emitir la llamada de recarga o de escalado. Útil como enrutador de intenciones en un sistema de IVR inteligente.
- Prototipado de asistentes multilingües para el mercado indio: por su tamaño (4B) y licencia Apache-2.0, sirve para experimentar con code-mixing y tool calling en entornos de investigación o demos, no para producción sin capas de validación.
- Investigación sobre code-mixing y tool calling: el adaptador y su informe de evaluación (eval_report.md) son un caso de estudio sobre cómo el etiquetado inconsistente limita las métricas de no-call y de argumentos exactos.

## Benchmarks y rendimiento

Métricas de tool calling sobre el split held-out de 112 filas (59 con llamada a herramienta, 53 sin llamada), decodificación greedy, formato de chat Qwen:

| Metrica | Qwen3-4B-Base | Este adaptador | IC 95% adaptador |
|---|---|---|---|
| JSON de tool call valido | 0,0% (0/59) | 100% (59/59) | 93,9-100 |
| Precision del nombre de herramienta | 0,0% (0/59) | 61,0% (36/59) | 48,3-72,4 |
| Coincidencia exacta de argumentos | 0,0% (0/59) | 13,6% (8/59) | 7,0-24,5 |
| No-call correcto | 100% (53/53) | 7,5% (4/53) | 3,0-17,9 |

Comparativa con otras variantes entrenadas por el autor:

| | Base | Este adaptador | LoRA propio, 595 filas | LoRA propio, reetiquetado 545 filas |
|---|---|---|---|---|
| JSON de tool call valido | 0,0% | 100% | 89,8% | 91,5% |
| Precision del nombre de herramienta | 0,0% | 61,0% | 49,2% | 47,5% |
| Coincidencia exacta de argumentos | 0,0% | 13,6% | 23,7% | 13,6% |
| No-call correcto | 100% | 7,5% | 17,0% | 5,7% |

Impacto del formato de prompt sobre las mismas 112 filas:

| Formato | JSON valido | Nombre herramienta | Argumentos exactos | No-call correcto |
|---|---|---|---|---|
| Chat Qwen (usado arriba) | 100% | 61,0% | 13,6% | 7,5% |
| Alpaca | 98,3% | 57,6% | 11,9% | 15,1% |
| "User: ... Assistant:" | 74,6% | 44,1% | 6,8% | 41,5% |
| Prompt plano | 78,0% | 6,8% | 5,1% | 37,7% |

La evaluación de AutoScientist de Adaption reportó una win rate del 81% para el modelo adaptado frente al 20% del base, con una pérdida de evaluación final de 1,29. Son cifras reportadas por la plataforma, no reproducidas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en fp16 requiere aproximadamente 8-9 GB; en cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. El adaptador LoRA añade unos 138 MB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegues de producción con varias instancias; RTX 4090 (24 GB) o RTX 3090 (24 GB) para desarrollo y pruebas en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4060 Ti (16 GB) con cuantización de 4 bits.
- Opciones de despliegue: transformers + peft (como en la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp y Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo de 4B, se espera latencia baja en GPU modernas, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic Voice-Care Adapter v1 (este) | 4B (base) + LoRA | No disponible | Sí, con 61,0% de precisión de nombre y 13,6% de argumentos exactos | Apache-2.0 | Hugging Face |
| Qwen3-4B-Base | 4B | No disponible | No nativo en este formato (0% JSON válido en la evaluación) | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct | 4B | No disponible | Soporte de tool calling en formato Qwen | Apache-2.0 | Hugging Face |
| Adaptadores LoRA propios del autor (595 y 545 filas) | 4B (base) + LoRA | No disponible | Sí, con 23,7% y 13,6% de argumentos exactos respectivamente | Apache-2.0 | No publicados como modelo separado |

No se dispone de comparativas con otros adaptadores específicos para code-mixing indio y tool calling en la información proporcionada.

## Limitaciones y advertencias

- El adaptador llama a una herramienta casi siempre, incluso cuando la respuesta correcta es texto plano: solo 7,5% de acierto en las 53 filas sin llamada.
- Los valores exactos de los argumentos suelen ser incorrectos (13,6% de coincidencia), por lo que el ID de pedido o el importe no deben confiarse al modelo sin validación externa.
- Las etiquetas de referencia son inconsistentes sobre cuándo la verificación de identidad debe ser una llamada a herramienta y cuándo una pregunta en texto; esto limita el techo de la métrica de no-call para cualquier modelo sobre este dataset.
- Entrenamiento exclusivamente con datos sintéticos; no validado con audio real de clientes.
- Cobertura de code-mixing limitada a patrones hindi y telugu en alfabeto latino; otras lenguas indias no están cubiertas.
- Modelo pequeño (4B): conversaciones largas con múltiples temas pueden perder contexto anterior.
- Todas las métricas provienen de una única ejecución sobre 112 filas, con intervalos de confianza amplios (por ejemplo, 48,3-72,4 para precisión de nombre de herramienta).
- El formato de prompt se eligió observando las filas held-out, por lo que las cifras principales son ligeramente optimistas.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones de calidad hacen desaconsejable su uso en producción sin capas de validación y verificación humana.
- Riesgo de alucinación en nombres de herramienta y argumentos, con posible escalado incorrecto o bloqueo erróneo de tarjetas si no se valida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwertyuiasdfgmnbvcrtyu/indic-voice-care-adapter-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/qwertyuiasdfgmnbvcrtyu/indic-voice-care-data
- Informe de evaluación (eval_report.md): incluido en el repositorio del modelo
- Plataforma Adaption: https://adaptionlabs.ai
- Adaptive Intelligence Challenge (HackCulture): https://hackculture.io/hackathons/adaptive-intelligence-challenge
