# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B

## Resumen

Qwen3-0.6B-Distilled-30B-A3B es un modelo de generacion de texto de 0,6 B de parametros publicado por el usuario reaperdoesntknow (vinculado en la model card a Convergent Intelligence LLC, Research Division) y destilado a partir de Qwen/Qwen3-0.6B. Se ha entrenado mediante destilacion de conocimiento usando como profesor Qwen3-30B-A3B-Thinking, sobre un conjunto de 6.122 muestras de razonamiento STEM en cadena de pensamiento con derivaciones y respuesta final. El objetivo declarado es transferir la estructura de deliberacion de un modelo profesor de tipo MoE de aproximadamente 30 B (3 B activos) a un estudiante de 0,6 B, con una razon de compresion de 50x.

Es relevante para desarrolladores e investigadores que necesitan un razonador pequeno ejecutable en hardware muy limitado (borde, movil, IoT) y dispuesto a emitir derivaciones explicitas en matematicas, fisica e ingenieria. La innovacion principal es la combinacion de un profesor "Thinking" de mayor entropia en sus distribuciones a temperatura T=2.0 con una funcion de perdida ponderada por prueba, que amplifica el peso de los tokens dentro del bloque de derivacion frente a los de la respuesta final.

El modelo se distribuye en un repositorio de 1,5 GB con pesos en safetensors y licencia Apache 2.0. Su ventana de contexto de entrenamiento es de 1024 tokens, lo que acota estrictamente su uso a problemas cortos. No especifica capacidades de tool calling, agentes, vision ni audio en la informacion disponible, y el unico idioma declarado en las etiquetas del Hub es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con RoPE y GQA |
| Parametros totales | 751.632.384 (0,6 B segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud usada en entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; existe soporte generico de cuantizacion vía transformers/GGUF no documentado por el autor |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers), bf16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer causal con RoPE y atencion Grouped-Query (GQA), y se afina mediante un esquema de destilacion con profesor Qwen/Qwen3-30B-A3B-Thinking-2507. El README indica que el profesor de la variante Thinking genera trazas de razonamiento extendidas y distribuciones softmax de mayor entropia que la variante Instruct; a temperatura T=2.0, esto expone al estudiante a mas caminos de derivacion alternativos en cada paso. El conjunto de datos son 6.122 muestras CoT de 12 dominios (Fisica 2.254, Algebra lineal 667, Ecuaciones diferenciales 636, Electromagnetismo 580, Matematicas 576, Ingenieria 574, Mecanica clasica 343, Mecanica teorica 307, Calculo avanzado 268, Fisica moderna 177, Fisiologia 114, Biologia molecular 71) procedentes del usuario 0xZee del Hub.

El objetivo de entrenamiento combina una perdida de entropia cruzada ponderada por prueba (55 %) y una divergencia KL de destilacion, escalada por T² (45 %): L = 0,55 · CE_weighted + 0,45 · KD_kl. Los tokens del bloque de derivacion (entre "Proof:" y "Final Answer:") reciben un peso de 2,5x con decaimiento lineal hasta 1,5x, de forma que los errores en pasos de razonamiento pesan mas que los errores de formato. Los hiperparametros documentados son: 1 epoca, 5.815 muestras de entrenamiento (95 %) y 307 de evaluacion (5 %), batch efectivo 8, AdamW con weight decay 0,01, tasa de aprendizaje 1,5e-5 → 1e-6 con calendario coseno y 30 pasos de warmup, gradient clipping 1,0 y precision bf16. El formato de muestra es un prompt fijo "Solve the following problem carefully and show a rigorous derivation." seguido de los campos Problem, Proof y Final Answer.

## Capacidades

- Generacion de texto con plantilla de derivacion rigida (Problem → Proof → Final Answer).
- Razonamiento matematico en cadena de pensamiento: algebra lineal, ecuaciones diferenciales, calculo avanzado y matematicas generales.
- Razonamiento fisico: fisica general, fisica moderna, electromagnetismo, mecanica clasica y mecanica teorica.
- Ingenieria: resolucion de problemas de ingenieria presentes en el dataset de destilacion.
- Nociones basicas de fisiologia y biologia molecular, con muy poca representacion en los datos (71 y 114 muestras respectively).
- Razonamiento en pasos multiples limitado: el autor recomienda no superar aproximadamente 8 pasos de derivacion.
- Generacion de diseno educativo: borradores de pruebas y explicaciones paso a paso.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni razonamiento multimodal.
- No se documenta el uso de etiquetas think en la model card; el formato de control es el bloque Proof/Final Answer descrito.

## Casos de uso

- Tutoria STEM en dispositivos de borde: el modelo cabe en menos de 500 MB cuantizado y puede desplegarse en un movil o portatil sin GPU para proponer derivaciones de ejercicios de matematicas y fisica. Es adecuado por su tamano y porque el entrenamiento fuerza una salida estructurada, aunque el estudiante debe verificar los pasos.
- Generacion de borradores de pruebas y ejercicios resueltos: a partir de un problema, el modelo puede emitir el esquema Proof/Final Answer para que un docente lo revise; util por el bajo coste de inferencia y la estructura fija que facilita el parseo.
- Componente razonador dentro de pipelines multi-modelo: se puede usar como primer eslabon de bajo coste que intenta derivar problemas cortos y delega al modelo grande cuando la confianza o la longitud de salida supera la ventana de 1024 tokens.
- Inferencia en IoT y sistemas empotrados: el modelo puede desplegarse sobre CPU en entornos con poca memoria para clasificar o resolver problemas matematicos sencillos in-situ.
- Asistente de algebra y ecuaciones diferenciales offline: para flujos sin conectividad, el modelo resuelve problemas de algebra lineal o ecuaciones diferenciales tipicos cubiertos por el dataset (667 y 636 muestras respectivamente) y presenta la derivacion.
- Filtrado y pre-analisis en plataformas educativas: se puede aplicar como clasificador de respuestas razonadas, generando una derivacion candidata para luego validarla con herramientas simbolicas o modelos mayores.
- Prototipado de investigacion sobre destilacion de razonamiento: el modelo y la receta de perdida ponderada son un caso reproducible de como transferir deliberacion desde un profesor MoE de 30 B a un estudiante de 0,6 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 1,5 GB de pesos mas KV-cache; con contexto de 1024 tokens el pico es de aproximadamente 2 GB.
- VRAM estimada en int8 (si se cuantiza por cuenta propia): aproximadamente 0,75-1 GB.
- VRAM estimada en 4-bit: por debajo de 0,6 GB; el autor afirma que el modelo cuantizado ocupa menos de 500 MB.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070, RTX 4090, asi como en iGPU y Apple Silicon con suficiente memoria unificada.
- Cabe en CPU: si, con rendimiento utilizable para generacion de cientos de tokens.
- Opciones de despliegue: transformers es la via documentada; el Hub marca compatibilidad con text-generation-inference y endpoints_compatible. No se documenta una receta oficial para llama.cpp, Ollama ni vLLM, aunque la arquitectura Qwen3 es en principio convertible a GGUF.
- Latencia y throughput: no documentados en la informacion disponible. Con 0,6 B de parametros y contexto de 1024 tokens se espera generacion por encima de decenas de tokens por segundo en GPU de consumo y en una CPU moderna, pero se trata de una estimacion, no de un dato medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B | 0,6 B | 1024 | CoT STEM por destilacion de un profesor MoE 30B-A3B | Apache 2.0 | Hub, transformers, TGI |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible en la informacion | Modelo generalista de Qwen | Apache 2.0 | Hub, transformadores estandar |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (profesor) | ~30 B totales, ~3 B activos | no disponible en la informacion | Razonamiento extendido tipo Thinking | Apache 2.0 | Hub |
| Destilados pequenos de razonamiento de otros profesores | no disponible | no disponible | variable | variable | no disponible |

## Limitaciones y advertencias

- Capacidad muy limitada: 0,6 B es una restriccion dura; el propio autor advierte dificultades con demostraciones de mas de aproximadamente 8 pasos, problemas multivariable y dominios poco representados (biologia molecular con 71 muestras, fisiologia con 114).
- Riesgo de alucinacion en pasos intermedios: puede producir derivaciones plausibles pero incorrectas; el autor recomienda verificacion obligatoria de cada resultado.
- Ventana de contexto corta (1024 tokens): no apto para problemas largos ni para conversaciones multi-turno extensas; el formato de salida Structured Proof + Final Answer consume parte del presupuesto.
- Un solo idioma declarado (ingles); no se garantiza calidad en castellano.
- No apto para verificacion formal de demostraciones, analisis de seguridad, consejo medico ni asesoramiento legal.
- No se documentan capacidades de tool calling ni de agente; usos agenticos requeriran envoltorios externos.
- La model card menciona un identificador de ejemplo distinto del identificador real del repositorio (reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking frente a reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B); hay que ajustar el model_id al repositorio correcto al cargar el modelo.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales documentadas; conviene conservar las atribuciones del modelo base Qwen3-0.6B y de los datasets de 0xZee.
- La model card incluye una seccion sobre "Discrepancy Calculus (DISC)" de caracter teorico e incompleta en la informacion proporcionada, sin impacto operativo documentado en la evaluacion del modelo.
- No hay benchmarks publicados que respalden de forma cuantitativa las mejoras declaradas frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor Qwen3-30B-A3B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Perfil de datasets del autor original de los datos 0xZee: https://huggingface.co/0xZee
- Sitio de Convergent Intelligence LLC (citado en la model card): https://convergentintel.com
- Datasets citados (muestra):
  - 0xZee/dataset-CoT-Physics-2254
  - 0xZee/dataset-CoT-Linear-Algebra-667
  - 0xZee/dataset-CoT-Differential-Equations-636
  - 0xZee/dataset-CoT-Electromagnetism-580
  - 0xZee/dataset-CoT-mathematics
  - 0xZee/dataset-CoT-Engineering-574
  - 0xZee/dataset-CoT-Classical-Mechanics-343
  - 0xZee/dataset-CoT-Theoretical-Mechanics-307
  - 0xZee/dataset-CoT-Advanced-Calculus-268
  - 0xZee/dataset-CoT-Modern-Physics-177
  - 0xZee/dataset-CoT-Physiology-114
  - 0xZee/dataset-CoT-Molecular-Biology-71
