# snehasan/GroundedAI-Qwen3.5-2B

## Resumen

GroundedAI-Qwen3.5-2B es un adaptador LoRA de 43,7 MB que se monta sobre el modelo base Qwen/Qwen3.5-2B (2.000 millones de parametros) para especializarlo en razonamiento documental con evidencia y resistencia a alucinaciones. Lo desarrolla Sneha Santoshkumar en el marco del Adaption Adaptive Intelligence Challenge, utilizando la plataforma AutoScientist y el flujo de datos adaptativos de Adaption Labs. El objetivo es que el modelo priorice la evidencia suministrada, reconozca cuando la informacion es insuficiente y detecte afirmaciones contradictorias en lugar de generar respuestas plausibles pero no respaldadas por el documento fuente.

El problema que aborda es concreto: los LLM tienden a responder con seguridad sobre contenido que no aparece en los documentos de referencia, lo que supone un riesgo en flujos empresariales, interpretacion de politicas, cumplimiento normativo, educacion y gestion del conocimiento. La propuesta es un ajuste por instrucciones (SFT) sobre un dataset sintetico de 300 ejemplos originales ampliado hasta 1.000 mediante el flujo de aumentacion de datos de Adaption. Es relevante ahora porque los adaptadores pequenos y de bajo coste permiten especializar modelos de 2B para tareas de grounding documental sin reentrenar el modelo completo.

No es un checkpoint autonomo: requiere cargar el modelo base Qwen/Qwen3.5-2B con una version compatible de Transformers y PEFT. El repositorio ocupa 0,1 GB e incluye los pesos del adaptador, ficheros de configuracion y artefactos del tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | 2B en el modelo base; adaptador LoRA de 43,7 MB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de adaptacion | LoRA (rank 16, alpha 32) |
| Metodo de entrenamiento | Supervised Fine-Tuning (SFT) |
| Plataforma de entrenamiento | Adaption Labs AutoScientist |
| Libreria | PEFT |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen3.5-2B y anade un adaptador LoRA entrenado mediante SFT supervisado. La configuracion inicial del entrenamiento fue: 3 epocas, rango LoRA 16, alpha 32, tasa de aprendizaje 5e-5, scheduler coseno, warmup ratio 0,1, gradient clipping 1,0 y weight decay 0,01. La model card advierte explicitamente que estos valores describen la configuracion inicial y no una receta final verificada tras la optimizacion por AutoScientist.

El dataset de partida, `groundedai-document-reasoning-v1`, contiene 300 ejemplos sinteticos de instrucciones orientados a razonamiento documental y resistencia a alucinaciones. Se solicitaron 700 ejemplos adicionales del mismo dominio mediante el flujo de aumentacion de datos de Adaption, hasta alcanzar 1.000 ejemplos. El dataset cubre razonamiento factual, calculos numericos, preguntas ambiguas, evidencia contradictoria, informacion insuficiente e instrucciones adversariales. No se documenta el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Respuesta a preguntas fundamentada en evidencia (evidence-grounded QA) sobre documentos suministrados.
- Razonamiento documental multi-paso.
- Deteccion de evidencia insuficiente: el modelo debe indicar cuando el documento no permite responder.
- Resistencia a alucinaciones: prioriza la evidencia frente a respuestas plausibles no respaldadas.
- Manejo de preguntas enganosas o mal formuladas.
- Razonamiento numerico sobre datos del documento.
- Identificacion de evidencia contradictoria entre fuentes.
- Resistencia a prompt injection embebida en el documento (objetivo de entrenamiento, no propiedad de seguridad garantizada).
- Generacion de texto conversacional e instruccional en ingles.
- No se documentan capacidades de tool calling, function calling, agentes autonomos, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Preguntas y respuestas sobre documentos empresariales: el modelo recibe un documento junto con una pregunta y responde citando solo la evidencia disponible; es adecuado porque el entrenamiento penaliza respuestas no respaldadas por el texto fuente.
- Interpretacion de politicas corporativas: permite consultar manuales internos y obtener respuestas que distinguen entre lo que la politica establece y lo que no; util en cumplimiento y auditoria.
- Asistencia sobre manuales de RRHH: consultas sobre elegibilidad, vacaciones o permisos con deteccion explicita de informacion insuficiente, reduciendo respuestas inventadas.
- Analisis de procedimientos operativos estandar (SOP): extraccion de requisitos y condiciones de un procedimiento, con identificacion de conflictos entre secciones.
- Razonamiento sobre documentos educativos: apoyo a estudiantes o profesores con respuestas ancladas en el material didactico proporcionado.
- Gestion del conocimiento basada en evidencia: integracion en buscadores internos que pasan fragmentos recuperados al modelo y exigen respuestas justificadas.
- Investigacion sobre modelos de lenguaje fiables: el adaptador sirve como referencia reproducible para estudiar grounding y resistencia a alucinaciones con un coste de entrenamiento bajo.

## Benchmarks y rendimiento

La model card solo reporta tasas de victoria comparativas del proyecto, calculadas por la plataforma Adaption AutoScientist:

| Modelo | Win rate |
|---|---:|
| Base Qwen3.5-2B | 44% |
| GroundedAI (adaptado) | 56% |
| Mejora absoluta | +12 puntos porcentuales |

La propia model card advierte de que estos resultados representan tasas de victoria comparativas de la plataforma sobre el dataset del proyecto y no deben interpretarse como precision en benchmarks independientes ni como una tasa medida de reduccion de alucinaciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre un modelo de 2B, el requisito depende del modelo base. En precision completa (fp16/bf16) se estiman aproximadamente 4-5 GB de VRAM; en cuantizacion de 8 bits, alrededor de 2,5-3 GB; en 4 bits, en torno a 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en fp16; A100, H100 o L4 para despliegues de mayor volumen o batched.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090, siempre que se cargue el modelo base en cuantizacion adecuada.
- Opciones de despliegue: transformers junto con PEFT para cargar el adaptador; vLLM y TGI para servir el modelo base combinado con el adaptador (verificar compatibilidad de versiones); llama.cpp u Ollama no admiten directamente adaptadores PEFT sin fusion previa de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GroundedAI-Qwen3.5-2B | 2B (base) + LoRA | no disponible | Grounding documental y resistencia a alucinaciones | Apache 2.0 | Adaptador PEFT en Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Modelo generalista | Apache 2.0 | Checkpoint completo en Hugging Face |
| Adaptadores LoRA similares de dominio | variable | no disponible | Especializacion por tarea | variable | Hugging Face |

La comparativa directa con otros adaptadores de grounding documental no esta disponible en la informacion proporcionada. La referencia mas cercana es el modelo base Qwen3.5-2B, del que GroundedAI hereda arquitectura, contexto y licencia, y sobre el que la model card reporta una tasa de victoria del 56% frente al 44% del base en el dataset del proyecto.

## Limitaciones y advertencias

- Entrenado sobre un dataset sintetico relativamente pequeno (300 ejemplos originales, 1.000 tras aumentacion), lo que limita la generalizacion.
- No se ha realizado evaluacion independiente en benchmarks; la unica metrica disponible es la tasa de victoria reportada por la plataforma de entrenamiento.
- El modelo puede generar respuestas no respaldadas o incorrectas a pesar del objetivo de grounding.
- La resistencia a prompt injection es un objetivo de entrenamiento, no una propiedad de seguridad garantizada.
- No debe sustituir el juicio profesional en decisiones de alto impacto (legal, medico, financiero, compliance critico).
- Los usuarios deben verificar las respuestas contra los documentos fuente.
- Soporte exclusivo de ingles; no se documenta multilinguismo.
- Es un adaptador LoRA, no un checkpoint autonomo: requiere el modelo base Qwen/Qwen3.5-2B y versiones compatibles de Transformers y PEFT.
- No se documentan sesgos conocidos especificos; al heredar el modelo base, arrastra los sesgos de Qwen3.5-2B.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador no incluye garantias de idoneidad para produccion sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/snehasan/GroundedAI-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs (plataforma de entrenamiento): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
