# t4g5g4dr4/nyx-kb-1b

## Resumen

nyx-kb-1b es un ajuste fino (fine-tune) de tipo QLoRA sobre el modelo base google/gemma-3-1b-it, desarrollado por el usuario t4g5g4dr4. Su objetivo es actuar como un asistente en arabe egipcio especializado en terminologia de programacion y gestion de pequenos negocios, respondiendo unicamente a partir de un conjunto cerrado de 26 archivos Markdown en arabe y rechazando explicitamente las preguntas fuera de su dominio de conocimiento.

El modelo tiene aproximadamente 1.000 millones de parametros (heredados de Gemma 3 1B) y se distribuye principalmente como un archivo GGUF cuantizado en Q4_K_M de 806 MB, pensado para ejecutarse en CPU mediante Ollama o llama.cpp. Su relevancia radica en que ejemplifica un caso de ajuste fino muy ligero (dos epocas de QLoRA con r=16 y secuencia de 2048, unas 67 minutos en Kaggle T4 x2) orientado a un nicho linguistico y tematico concreto, con un comportamiento de rechazo calibrado y metricas publicadas de forma inusualmente transparente, incluidas las tasas de error.

El modelo esta bajo licencia Gemma Terms of Use, heredada del modelo base, y su uso comercial, redistribucion y nuevos ajustes estan permitidos siempre que se cumpla la politica de uso prohibido de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-3-1b-it), ajuste fino con QLoRA |
| Parametros totales | ~1B (heredados del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (secuencia de QLoRA); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); safetensors tambien presente en el repositorio |
| Idiomas soportados | Arabe (ar), con enfasis en arabe egipcio; el modelo base soporta mas idiomas, pero el ajuste esta orientado al arabe |
| Licencia | Gemma Terms of Use (https://ai.google.dev/gemma/terms) |
| Formato de pesos | GGUF (gemma-3-1b-it.Q4_K_M.gguf, 806 MB) y safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it y se ajusta mediante QLoRA con rango r=16 y longitud de secuencia 2048 durante dos epocas, en aproximadamente 67 minutos sobre Kaggle T4 x2. El conjunto de entrenamiento consta de 23.387 filas en total, compuestas por 26 archivos Markdown en arabe sobre programacion y negocios (unos 2.900 terminos y 352 bloques de codigo), 2.474 respuestas unicas extraidas de su FAQ (cada respuesta con 2-3 formulaciones de pregunta) y aproximadamente 2.000 ejemplos de rechazo con una unica formulacion fija ("no estoy seguro y no tengo esa informacion en los archivos"). Todas las respuestas se derivan del texto de esos archivos y el codigo se copia literalmente de los bloques de codigo contenidos en ellos.

No se menciona en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion adicionales, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El entrenamiento se orienta a un comportamiento de recuperacion y rechazo mas que a una mejora general de capacidades.

## Capacidades

- Explicacion de terminos de programacion y de negocios en arabe egipcio, con respuesta breve o detallada.
- Generacion de ejemplos de codigo y explicacion de su funcionamiento, tomados literalmente de los bloques de codigo de sus archivos de conocimiento.
- Respuesta a preguntas de gestion de pequenos negocios: precios, costes, punto de equilibrio, contratos, marketing y estudios de viabilidad.
- Comportamiento de rechazo fuera de dominio: ante preguntas que requieren informacion que no tiene, responde con una frase de rechazo predefinida.
- Conversacion en arabe egipcio, con posible mezcla de arabe estandar en explicaciones tecnicas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Asistente de terminologia para desarrolladores araboparlantes: el modelo explica en arabe egipcio terminos de programacion y negocios a partir de sus archivos, util como ayuda rapida de consulta en entornos donde el usuario prefiere explicaciones en dialecto egipcio.
- Apoyo a la documentacion interna de una empresa: puede integrarse como chatbot sobre un corpus cerrado de 26 archivos Markdown, respondiendo solo con la informacion contenida en ellos y rechazando lo que no cubre, lo que reduce el riesgo de respuestas inventadas.
- Formacion y onboarding de personal no tecnico: responde preguntas basicas de gestion (precios, costes, punto de equilibrio, contratos) en lenguaje coloquial, adecuado para pequenos emprendedores.
- Ejecucion local en CPU: al distribuirse como GGUF Q4_K_M de 806 MB, puede desplegarse en portatiles sin GPU mediante Ollama o llama.cpp, lo que lo hace viable en entornos con recursos limitados.
- Prototipado de sistemas de rechazo calibrado: sirve como referencia para experimentar con tecnicas de "no se" en asistentes de dominio cerrado, dado que publica tasas de rechazo correcto e incorrecto.
- Base para nuevos ajustes finos: al estar bajo licencia Gemma y en formato safetensors, puede reutilizarse como punto de partida para ampliar el corpus de conocimiento o ajustar el dialecto.
- Evaluacion de calidad de asistentes de nicho: sus metricas detalladas (aciertos estrictos y laxos, rechazos fuera de dominio) permiten comparar metodologias de evaluacion en modelos pequenos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a evaluaciones propias del autor sobre gemma-3-1b-it tras el entrenamiento, no a benchmarks estandar:

| Conjunto de evaluacion | Estricto | Laxo |
|---|---|---|
| 50 preguntas generales (mismo conjunto que la version 2) | 15/50 | 16/50 |
| 50 terminos reservados de sus archivos (no entrenados) | 17/50 | 27/50 |
| 20 preguntas de los 5 archivos nuevos | 1/20 | 1/20 |

- "Estricto" exige que todas las palabras de la rubrica esten presentes; "laxo" exige al menos una palabra distintiva. Ambos se miden sobre las mismas respuestas.
- Rechazo fuera de dominio: de 24 preguntas, 21 rechazos limpios, 2 respuestas sin afirmacion y 1 invencion.
- Los resultados no son estables entre ejecuciones: en una segunda ejecucion con el mismo modelo y las mismas preguntas se obtuvieron 17/50 estrictos y 19/50 laxos, con 6 rechazos incorrectos en lugar de 5 (variacion de +-2 por ruido de muestreo).
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo GGUF Q4_K_M ocupa 806 MB, por lo que la huella de memoria es inferior a 1 GB en CPU.
- GPU recomendadas: no se especifican; el autor indica que el archivo GGUF esta pensado para ejecucion en CPU.
- Cabe en GPU de consumo: si, dado el tamano del archivo cuantizado, aunque no se documentan pruebas en GPU concretas (RTX 4090, etc.).
- Opciones de despliegue: Ollama (con el Modelfile incluido) y llama.cpp; el repositorio tambien contiene safetensors.
- Latencia y throughput estimados: no disponibles.
- Comandos de despliegue documentados: `ollama create nyx-kb-1b -f Modelfile` y `ollama run nyx-kb-1b`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nyx-kb-1b | ~1B | 2048 en entrenamiento | 15-17/50 estricto en preguntas generales; 17/50 estricto en terminos reservados | Gemma Terms of Use | Hugging Face (GGUF + safetensors) |
| google/gemma-3-1b-it | ~1B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Gemma Terms of Use | Hugging Face |
| gemma-3-3b-it | ~3B | No disponible en la informacion proporcionada | El autor indica que la precision de nyx-kb-1b es inferior a un modelo de 3B sobre la misma materia | Gemma Terms of Use | Hugging Face |

No se dispone de datos comparativos de benchmarks entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo esta entrenado sobre un corpus cerrado de 26 archivos, lo que puede introducir sesgos de cobertura tematica.
- Riesgo de alucinacion: se documenta 1 invencion en 24 preguntas fuera de dominio; el rechazo no es garantizado en todos los casos.
- Rechazos incorrectos: en 5 de 50 preguntas (6 en una segunda ejecucion) el modelo rechazo respuestas que si estaban en sus archivos, principalmente preguntas de calculo formuladas de forma similar a preguntas de precios en vivo.
- Preguntas de tipo "como hago X": los archivos contienen mas definiciones que procedimientos, por lo que las respuestas a preguntas de pasos pueden ser incompletas.
- Precision limitada: 15-17 aciertos de 50 en preguntas generales indica que la mayoria de respuestas son incorrectas o incompletas; el modelo es un asistente pequeno sobre una materia concreta, no una referencia.
- Tamano 1B: responde mejor a preguntas de sus archivos que a preguntas generales, y su precision es inferior a la de un modelo de 3B sobre la misma materia.
- Sin conocimiento actualizado: no conoce informacion del dia, no navega por internet y no dispone de precios, fechas o nombres en vivo.
- Mezcla de dialectos: responde mayoritariamente en arabe egipcio, pero puede mezclar arabe estandar en explicaciones tecnicas (los archivos estan escritos en arabe tecnico estandar).
- Errores en detalles tecnicos: posibles imprecisiones en terminologia avanzada.
- Dependencia del system prompt: usar un system prompt distinto cambia el comportamiento de rechazo; el prompt de entrenamiento es "انت مساعد مصري متخصص في البرمجة والبيزنس. بترد بالمصري، من اللي في ملفاته بس، ومبتخترعش أرقام ولا أسماء ولا أسعار."
- Restricciones de licencia: Gemma Terms of Use exige cumplir la politica de uso prohibido de Google; los archivos derivados de Gemma heredan esa licencia.
- Nombre temporal: el autor indica que el nombre del modelo es provisional.
- Variabilidad entre ejecuciones: las metricas fluctuan en torno a +-2 puntos entre ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t4g5g4dr4/nyx-kb-1b
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
