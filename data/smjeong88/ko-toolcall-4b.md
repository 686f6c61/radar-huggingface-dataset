# smjeong88/ko-toolcall-4b

## Resumen

ko-toolcall-4b es un modelo de 4.000 millones de parámetros ajustado con QLoRA a partir de Qwen3-4B-Instruct-2507 para actuar como agente de consulta de normativa interna en coreano. Lo desarrolla el usuario smjeong88 como proyecto personal de aprendizaje, sin vinculación con la Korea Industrial Complex Corporation, y se apoya únicamente en normativa pública de esa entidad (gastos de viaje, servicio, viajes al extranjero, trabajo flexible y tarjetas corporativas) publicada en el portal ALIO.

El modelo no memoriza cifras ni artículos: aprende el comportamiento de invocar dos herramientas (`calculate_travel_expense` y `search_regulation`), extraer los argumentos correctos, citar el artículo devuelto por la búsqueda y rechazar preguntas fuera de alcance. La lógica de negocio y los datos viven en las herramientas, de modo que un cambio normativo no exige reentrenar el modelo. Se distribuye en GGUF cuantizado Q4_K_M (2,4 GB) y como adaptador LoRA, con licencia Apache 2.0.

Su relevancia es metodológica: demuestra que un ajuste ligero sobre un modelo de 4B, con 1.101 conversaciones sintéticas y una sola GPU T4 durante 284 minutos, puede elevar la precisión global del 60% al 80% en una tarea de tool calling acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | 4B (heredados del modelo base; el adaptador LoRA añade un conjunto reducido de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento filtró conversaciones de más de 4.096 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits); adaptador LoRA en precisión original para transformers + peft |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros, y se ajusta mediante QLoRA: la base se congela en 4 bits nf4 y se entrenan adaptadores LoRA con r=16, α=32 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down. La pérdida se calcula únicamente en las posiciones de los tokens del asistente, excluyendo preguntas del usuario y resultados de herramientas. Hiperparámetros: 2 épocas, learning rate 2e-4, batch efectivo 16 (1 × acumulación 16), fp16 y gradient checkpointing. El entrenamiento se ejecutó en una única Kaggle T4 de 16 GB durante 284 minutos, con pérdida final de 0,0057 en entrenamiento y 0,0115 en validación, que siguió descendiendo hasta el final.

Los datos son 1.101 conversaciones de entrenamiento y 58 de validación (22 ejemplos de más de 4.096 tokens fueron descartados). Se generaron 1.020 diálogos de cálculo de dietas, preguntas de seguimiento y rechazos mediante script, con las cifras calculadas por código para garantizar la respuesta correcta; los 163 restantes son respuestas de búsqueda normativa destiladas de Qwen3-8B y filtradas para conservar solo aquellas cuya cita aparecía realmente en los resultados de recuperación. No se redistribuyen ni los datos de entrenamiento ni los textos normativos originales, aunque los scripts de generación están en el repositorio de GitHub. La innovación principal es de diseño, no arquitectónica: el conocimiento permanece en las herramientas (calculadora y RAG) y el modelo aprende solo la política de uso, incluida la conservación de argumentos en preguntas de seguimiento.

## Capacidades

- Selección de herramienta: distingue preguntas de importe (`calculate_travel_expense`) de preguntas normativas (`search_regulation`).
- Extracción de argumentos: convierte una petición en lenguaje natural en campos estructurados (grado, área, mismo día, días, noches, región, etc.).
- Cita de fundamento: incluye en la última línea el artículo devuelto por la herramienta como justificación.
- Rechazo de fuera de alcance: responde con una frase fija cuando la pregunta no guarda relación con la normativa.
- Preguntas de seguimiento: mantiene los argumentos previos y recalcula solo el valor modificado.
- Tool calling y function calling en formato OpenAI, compatible con el endpoint `/api/chat` de Ollama.
- Modo de razonamiento desactivable mediante la opción `think: false`; se recomienda desactivarlo y usar `temperature: 0`.
- Capacidades multilingües: no disponibles; el modelo está entrenado y evaluado solo en coreano.
- Sin capacidades de visión, audio ni generación de código general.

## Casos de uso

- Asistente de dietas de viaje para empleados: el modelo extrae grado, destino, duración y medio de transporte de la consulta y llama a la calculadora, que devuelve el importe exacto; es adecuado porque las cifras nunca dependen del modelo sino del código.
- Consulta de normativa interna con RAG: ante preguntas sobre servicio, viajes al extranjero o tarjetas corporativas, invoca `search_regulation` y responde citando el artículo recuperado; el ajuste enseña a citar solo lo devuelto por la búsqueda.
- Atención al personal en mesa de ayuda: gestiona conversaciones multi-turno manteniendo el contexto de la consulta anterior, útil para aclaraciones del tipo "y si son tres noches".
- Filtro de alcance en un chatbot corporativo: el 100% de rechazo en preguntas fuera de dominio lo hace apto como primera capa que deriva consultas no normativas a otro sistema.
- Sustitución de datos sin reentrenamiento: al cambiar una tabla de importes o un artículo, basta con actualizar la herramienta o el índice de recuperación; el modelo no requiere ajuste.
- Despliegue en intranet con hardware modesto: el GGUF Q4_K_M de 2,4 GB cabe en GPUs de gama media y en CPU, con 5,5 segundos de respuesta media medidos en una GTX 1070.
- Prototipo de agentes de dominio acotado: sirve como plantilla reproducible (scripts y guion de entrenamiento publicados) para construir asistentes con conocimiento externo en coreano.

## Benchmarks y rendimiento

Evaluación sobre 40 preguntas separadas de los datos de entrenamiento, con prompt de sistema corto y temperatura 0. Los artículos correctos de las preguntas de evaluación se excluyeron del conjunto de entrenamiento.

| Metrica | Qwen3-4B-Instruct-2507 (Q4) | ko-toolcall-4b (Q4_K_M) |
|---|---|---|
| Seleccion de herramienta | 88% | 95% |
| Precision de argumentos de calculo | 50% | 75% |
| Importe calculado correcto | 75% | 83% |
| Respuesta normativa con articulo correcto | 60% | 60% |
| Rechazo de fuera de alcance | 0% | 100% |
| Precision global de respuesta | 60% | 80% |
| Tiempo medio de respuesta (GTX 1070) | 8,5 s | 5,5 s |

## Requisitos de hardware

- VRAM estimada: unos 2,4 GB para el GGUF Q4_K_M; en torno a 8-9 GB en fp16 para el modelo base completo con el adaptador.
- GPU recomendadas: cualquier GPU con 4 GB o más para la versión Q4_K_M; el entrenamiento se realizó en una T4 de 16 GB.
- Cabe en GPU de consumo: sí, en GTX 1070 (medición reportada), RTX 3060, RTX 4060 y superiores; también es viable en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama pull hf.co/smjeong88/ko-toolcall-4b:Q4_K_M`), llama.cpp y transformers + peft con el subdirectorio `lora-adapter`.
- Latencia y throughput: 5,5 segundos de respuesta media en GTX 1070 con Q4_K_M; no hay datos de throughput en tokens por segundo.
- Advertencia de despliegue: no sobrescribir la plantilla de chat incluida en el GGUF; con otra plantilla la precisión de argumentos cae del 75% al 33%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ko-toolcall-4b | 4B | No disponible (entrenado con corte a 4.096 tokens) | Tool calling en coreano para normativa interna | Apache 2.0 | Hugging Face (GGUF y LoRA) |
| Qwen3-4B-Instruct-2507 | 4B | No disponible en la informacion proporcionada | Modelo generalista multilingue con tool calling | Apache 2.0 | Hugging Face |
| Qwen3-8B | 8B | No disponible en la informacion proporcionada | Modelo generalista, usado como destilador en este proyecto | Apache 2.0 | Hugging Face |

Frente a su modelo base, ko-toolcall-4b mejora la precisión global de 60% a 80% y el rechazo de fuera de alcance de 0% a 100%, a costa de especializarse en dos herramientas y un dominio concreto. No se dispone de comparación con otros modelos de tool calling en coreano.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para dos herramientas y un prompt de sistema concretos; no es un modelo genérico de tool calling y su rendimiento fuera de ese esquema no está garantizado.
- Errores conocidos: clasifica como área metropolitana ciudades que no lo son (Changwon, Pohang), pierde argumentos previos en preguntas de seguimiento muy cortas y rechaza en exceso algunas consultas de servicio (baja médica, reconocimiento médico).
- Alucinación: al ser un modelo de 4B puede equivocarse; las respuestas sobre dietas o decisiones de personal deben contrastarse con la normativa original y el departamento responsable.
- Dependencia del prompt: usar una plantilla de chat distinta a la de entrenamiento degrada la extracción de argumentos.
- Idioma: solo coreano; no hay evaluación en castellano ni en otros idiomas.
- Licencia: Apache 2.0, igual que el modelo base, sin restricciones adicionales para uso comercial, aunque el proyecto se declara personal y no vinculado a la entidad cuyos textos utiliza.
- Datos: no se redistribuyen los textos normativos ni el conjunto de entrenamiento; la reproducibilidad depende de los scripts publicados y de las fuentes públicas de ALIO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smjeong88/ko-toolcall-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de entrenamiento y evaluación: https://github.com/smvtr123123-cyber/regulation-agent
- Informe de entrenamiento: https://github.com/smvtr123123-cyber/regulation-agent/blob/main/docs/week4-training.md
- Portal ALIO de normativa pública: https://www.alio.go.kr
