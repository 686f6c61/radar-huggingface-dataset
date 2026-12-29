# theiyobosa/functiongemma-270m-when2call-finetuned

## Resumen

FunctionGemma 270M · When2Call fine-tuned es un adaptador LoRA de investigación publicado por Iyobosa Evbayowieru sobre el modelo base `google/functiongemma-270m-it`, un checkpoint de 270 millones de parámetros orientado a function calling. El ajuste se realiza con supervisión (SFT sobre LoRA) utilizando las respuestas elegidas (chosen) del split de entrenamiento por preferencias del dataset `nvidia/When2Call`, y su objetivo concreto es mejorar la decisión de *cuándo* invocar una función: llamarla, pedir aclaración o declarar que no puede completar la petición con las herramientas disponibles.

El problema que aborda es habitual en asistentes con herramientas: los modelos pequeños tienden a emitir llamadas innecesarias o a inventar argumentos cuando falta información. Este adaptador reduce la tasa de falsas llamadas del 43,6 % al 13,7 % en la evaluación propia del autor (862 filas held-out), elevando la precisión end-to-end exacta del 55,7 % al 78,0 %. Es relevante ahora porque permite estudiar el compromiso entre llamadas exactas y llamadas espurias en un modelo de 270 M parámetros que cabe en CPU, sin necesidad de GPU ni de servicios de inferencia de pago.

Se distribuyen dos adaptadores: el v1 en el directorio raíz (recomendado) y un v2 reparado en `experimental-v2/`. No son pesos fusionados: requieren descargar el modelo base de Google, que está restringido (gated) y exige aceptar sus términos con una cuenta de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (FunctionGemma 270M base) con adaptador LoRA PEFT |
| Parametros totales | 270 M en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo oficial carga en float32) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (termos de licencia Gemma del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA en PEFT); base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es `google/functiongemma-270m-it`, un transformer decoder-only de 270 M de parámetros de la familia Gemma adaptado por Google a tareas de function calling. Sobre ese checkpoint se aplica un adaptador LoRA entrenado con aprendizaje supervisado (SFT) cuyas muestras son las respuestas *chosen* del split de entrenamiento por preferencias de `nvidia/When2Call`. El prompt de sistema empleado en inferencia instruye explícitamente al modelo: llamar a la herramienta si están todos los inputs requeridos, pedir la información que falte y decir que no puede completar la tarea si ninguna herramienta sirve, sin inventar herramientas ni datos.

El autor publica dos variantes. La v1 (directorio raíz) reduce sobre todo las llamadas innecesarias; la v2 (`experimental-v2/`) repara cuatro llamadas exactas adicionales pero no mejora la precisión global, por lo que el autor recomienda v1. No se especifican en la ficha el número de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO; el ajuste se describe como SFT por LoRA. Las dependencias de ejecución fijadas son `transformers==4.57.3`, `peft==0.18.1`, `huggingface-hub==0.36.2` y `sentencepiece`, con `revision="39eccb091651513a5dfb56892d3714c1b5b8276c"` del modelo base.

## Capacidades

- Generación de texto con formato de function calling, incluyendo nombre de herramienta y argumentos JSON.
- Decisión de cuándo llamar a una función, cuándo pedir aclaración y cuándo rechazar la petición por falta de herramientas adecuadas.
- Razonamiento de un solo paso con plantilla de chat que admite rol *developer* y esquema de herramientas (`apply_chat_template(..., tools=...)`).
- Ejecución en CPU con pesos en float32 (el ejemplo oficial no requiere GPU).
- No se documentan capacidades de visión, audio, agentes multi-paso, tool calling encadenado ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información publicada.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz o chat con pocas herramientas: el adaptador decide si emitir una llamada con argumentos, pedir el dato que falta o responder que la tarea está fuera de alcance, con una tasa de falsas llamadas del 13,7 % en la evaluación interna del autor.
- Investigación sobre calibración de tool calling: comparar v1 y v2 permite estudiar el compromiso entre exactitud de llamadas exactas (66,5 % vs 68,0 %) y precisión global (78,0 % en ambas).
- Prototipado en entornos sin GPU: al cargarse en float32 sobre CPU, sirve para validar prompts, esquemas de herramientas y plantillas de chat en un portátil.
- Evaluación de datasets de preferencias: este adaptador es un caso reproducible de uso de `nvidia/When2Call` para SFT, útil para quien quiera replicar la metodología o comparar con DPO.
- Filtrado previo en pipelines de agentes: como modelo de 270 M, puede actuar como primera capa que detecta peticiones no cubiertas por el catálogo de herramientas antes de invocar un modelo mayor.
- Docencia y formación: sirve para explicar LoRA, PEFT y evaluación estricta de function calling con métricas separadas de nombre de herramienta, argumentos y tasa de falsas llamadas.

## Benchmarks y rendimiento

Resultados del autor sobre 862 filas held-out propias, con datos congelados, prompt y decodificación greedy idénticos. No son puntuaciones del test oficial de NVIDIA.

| Metrica | Original | v1 | v2 reparado |
|---|---:|---:|---:|
| Precisión exacta end-to-end | 55,7 % | 78,0 % | 78,0 % |
| Precisión llamar vs no llamar | 68,7 % | 84,8 % | 84,6 % |
| Herramienta exacta + argumentos | 65,4 % | 66,5 % | 68,0 % |
| Precisión del nombre de herramienta | 85,7 % | 79,8 % | 80,5 % |
| Tasa de falsas llamadas (menor es mejor) | 43,6 % | 13,7 % | 14,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM: con 270 M de parámetros en float32 el peso del modelo ocupa aproximadamente 1,1 GB, más la sobrecarga del adaptador LoRA; el ejemplo oficial funciona en CPU sin GPU.
- En cuantizaciones de 4 bits o 8 bits el requisito sería de pocos cientos de megas, aunque el autor no publica cuantizaciones ni pruebas de las mismas.
- GPU recomendadas: no disponibles en la información; cualquier GPU consumer (por ejemplo una RTX 3060 o superior) sería suficiente por tamaño, pero no hay mediciones publicadas.
- Cabe en GPU consumer y en CPU.
- Despliegue: `transformers` + `peft` (único camino documentado). No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador no fusionado se requiere cargar primero el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| theiyobosa/functiongemma-270m-when2call-finetuned | 270 M (base) + LoRA | No disponible | Gemma | Adaptador PEFT sobre FunctionGemma; 78,0 % exacto en su eval interna |
| google/functiongemma-270m-it | 270 M | No disponible | Gemma | Modelo base, gated; 55,7 % exacto en la eval del autor |
| Otros modelos de tool calling de tamaño comparable | No disponible | No disponible | No disponible | No hay datos comparables en la información proporcionada |

No se dispone de comparativas frente a modelos de otros proveedores en la información publicada; las únicas cifras son las del base frente a las dos variantes del adaptador.

## Limitaciones y advertencias

- Requiere aceptar los términos de la licencia Gemma del modelo base y autenticarse en Hugging Face para descargar `google/functiongemma-270m-it`; el adaptador por sí solo no es autónomo.
- Uso comercial sujeto a los términos de la licencia Gemma del checkpoint base; el autor no ofrece garantías adicionales.
- Las métricas son experimentales sobre 862 filas propias, no sobre el test oficial de NVIDIA, y no deben compararse directamente con resultados publicados de terceros.
- La precisión del nombre de herramienta empeora tras el ajuste (de 85,7 % a 79,8 % en v1), lo que indica un intercambio entre evitar llamadas espurias y acertar la herramienta.
- La tasa de falsas llamadas del 13,7 % sigue siendo no trivial para producción; conviene combinarla con validación de argumentos aguas abajo.
- Riesgo de alucinación de herramientas o argumentos: el prompt del autor lo mitiga con instrucciones explícitas, pero no hay evaluación de robustez frente a prompts adversarios.
- No se documentan sesgos, idiomas soportados ni longitud de contexto; no se recomienda asumir cobertura multilingüe.
- Es un proyecto de investigación con 2 descargas y 0 likes en el momento de la ficha; sin mantenimiento ni soporte garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/theiyobosa/functiongemma-270m-when2call-finetuned
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Repositorio GitHub del autor: https://github.com/theiyobosa/functiongemma-tool-calling-finetuning
- Dataset: https://huggingface.co/datasets/nvidia/When2Call
- Gestión de tokens de Hugging Face: https://huggingface.co/settings/tokens
