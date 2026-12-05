# vezilka-ai/VezilkaLLM-Instruct

## Resumen

VezilkaLLM-Instruct es un modelo de lenguaje conversacional de 3.880 millones de parametros especializado en macedonio, desarrollado por el proyecto "Utilizing AI and National Large Language Models to Advance Macedonian Language Capabilities", coordinado por la Facultad de Informatica e Ingenieria (FCSE) de la Universidad Ss. Cyril and Methodius de Skopje. El modelo parte de VezilkaLLM, un preentrenamiento continuado de Gemma 3 4B sobre texto macedonio, y se afina por instrucciones para funcionar como asistente conversacional.

La relevancia del modelo radica en su condicion de modelo fundacional abierto para una lengua de bajos recursos como el macedonio, con una licencia heredada de Gemma que permite uso comercial bajo los terminos de Google. Con 3.880 millones de parametros almacenados en float32, emplea la arquitectura del decodificador de texto de Gemma 3 (`Gemma3ForCausalLM`) y el formato de chat propio de Gemma 3.

El modelo se publico en agosto de 2025 (version 1.0.0) y esta disenado tanto para prototipado e investigacion como para servir de punto de partida para ajustes finos en tareas en macedonio. Su evaluacion se realizo sobre una suite de benchmarks traducidos automaticamente del serbio, lo que condiciona la interpretacion de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text decoder (`Gemma3ForCausalLM`), transformer causal |
| Parametros totales | 3.880.263.168 (3,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Macedonio (mk) |
| Licencia | Gemma Terms of Use (heredada del modelo base) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura del decodificador de texto de Gemma 3, un transformer causal con 3,88 mil millones de parametros. No se trata de una arquitectura MoE ni hibrida: es un transformer denso estandar implementado mediante la clase `Gemma3ForCausalLM` de la libreria transformers. El modelo base VezilkaLLM se obtuvo mediante preentrenamiento continuado de Gemma 3 4B sobre el corpus `LVSTCK/macedonian-corpus-cleaned-dedup`, segun se detalla en la model card de dicho modelo base.

El ajuste por instrucciones se realizo sobre traducciones al macedonio de UltraChat, un conjunto de dialogos multiturno generados por ChatGPT y publicados bajo licencia MIT. Los datos de entrenamiento combinan `LVSTCK/ultrachat-sft-mk` (16.150 conversaciones traducidas con la API de Google Translate, equivalentes a 33,8 millones de tokens formateados con la plantilla de chat del modelo) y una traduccion de UltraChat realizada por FCSE que no se ha publicado. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en macedonio: respuestas coherentes y gramaticalmente adecuadas en dicha lengua.
- Conversacion multiturno: soporta el formato de chat de Gemma 3 mediante `apply_chat_template`.
- Seguimiento de instrucciones: afinado especificamente para responder a instrucciones en macedonio.
- Respuesta a preguntas: el ejemplo de la model card consulta el capital de Macedonia.
- Generacion de texto abierta: redaccion y continuacion de texto en macedonio.
- Punto de partida para ajuste fino: disenado explicitamente como base para tareas especificas en macedonio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al macedonio segun la model card; no se documenta soporte de otras lenguas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en macedonio para investigacion y prototipado: el modelo puede mantener dialogos multiturno usando el formato de chat de Gemma 3, lo que lo hace adecuado para experimentar con interfaces conversacionales en esta lengua de bajos recursos.
- Generacion de texto en macedonio: redaccion de borradores, resumenes y parafrasis en macedonio, aprovechando el preentrenamiento continuado sobre corpus macedonio.
- Punto de partida para ajuste fino en tareas macedonias: el modelo esta pensado explicitamente como base para fine-tuning en tareas especificas (clasificacion, extraccion, generacion especializada) dentro del ecosistema macedonio.
- Respuesta a preguntas sobre conocimiento general en macedonio: util para construir sistemas de FAQ o bases de conocimiento conversacionales en macedonio, con la advertencia de verificar los hechos generados.
- Educacion y divulgacion en macedonio: generacion de material didactico o explicaciones en macedonio para plataformas educativas, con revision humana obligatoria.
- Investigacion linguistica y de PLN en lenguas de bajos recursos: el modelo sirve como referencia abierta para estudiar el comportamiento de modelos fundacionales en macedonio y comparar con Gemma 3 4B.
- Prototipado de asistentes locales: al ser un modelo de 3,88 mil millones de parametros, puede desplegarse en entornos con recursos moderados para pruebas internas antes de una evaluacion de seguridad completa.

## Benchmarks y rendimiento

Evaluacion zero-shot sobre la suite de evaluacion macedonia `LVSTCK/macedonian-llm-eval`, traducida automaticamente del serbio. Se reporta exactitud con error estandar.

| Benchmark | VezilkaLLM | gemma-3-4b-it | VezilkaLLM-Instruct |
|---|---|---|---|
| ARC Easy | **0,5324** ± 0,0102 | 0,4638 ± 0,0102 | 0,5055 ± 0,0103 |
| ARC Challenge | 0,3072 ± 0,0135 | 0,2867 ± 0,0132 | **0,3183** ± 0,0136 |
| BoolQ | 0,7333 ± 0,0077 | **0,8070** ± 0,0069 | 0,7333 ± 0,0077 |
| HellaSwag | 0,4139 ± 0,0049 | 0,3751 ± 0,0048 | **0,4212** ± 0,0049 |
| OpenBookQA | 0,2660 ± 0,0198 | 0,2600 ± 0,0196 | **0,2980** ± 0,0205 |
| PIQA | **0,6529** ± 0,0111 | 0,5832 ± 0,0115 | 0,6485 ± 0,0111 |
| WinoGrande | **0,5975** ± 0,0138 | 0,5596 ± 0,0140 | 0,5777 ± 0,0139 |

Segun la model card, estos benchmarks miden conocimiento y razonamiento a traves de probabilidades de respuesta y no miden la calidad del seguimiento de instrucciones. La suite fue traducida automaticamente, por lo que las puntuaciones incluyen ruido de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en float32 (aproximadamente 15,5 GB), por lo que la inferencia en precision completa requiere del orden de 16 GB o mas de VRAM. Con cuantizacion a bfloat16 o float16 se reduce a unos 8 GB; con cuantizaciones de 8 bits o 4 bits, a unos 4-2 GB, aunque estos valores son estimaciones y no estan documentados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, una GPU con 16 GB o mas (por ejemplo, A100, H100 o RTX 4090) permite inferencia en precision completa; GPUs consumer de 8-12 GB podrian servir con cuantizacion.
- Cabe en GPU consumer: si, con cuantizacion, en GPUs de 8 GB o mas; en precision float32 requiere GPUs de gama alta con 16 GB o mas.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. Otras opciones como vLLM, llama.cpp u Ollama no estan documentadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento (media benchmarks macedonios) |
|---|---|---|---|---|---|
| VezilkaLLM-Instruct | 3,88 mil millones | no disponible | Gemma Terms of Use | Macedonio | Ver tabla de benchmarks |
| VezilkaLLM (base) | 3,88 mil millones | no disponible | Gemma Terms of Use | Macedonio | Ligeramente superior en ARC Easy, BoolQ, PIQA y WinoGrande; inferior en ARC Challenge, HellaSwag y OpenBookQA |
| Gemma 3 4B IT | ~4 mil millones | no disponible | Gemma Terms of Use | Multilingue | Inferior en la mayoria de benchmarks macedonios; superior en BoolQ (0,8070) |

La comparativa se limita a los modelos incluidos en la evaluacion de la model card. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha publicado ninguna evaluacion de seguridad del modelo, que puede producir texto falso, ofensivo o danino.
- El modelo puede afirmar hechos incorrectos con fluidez; su salida debe verificarse antes de confiar en ella.
- La suite de evaluacion fue traducida automaticamente, por lo que las puntuaciones incluyen ruido de traduccion y no miden la generacion abierta.
- Mas del 86 % del corpus de preentrenamiento del modelo base proviene de rastreos web, por lo que puede reproducir estereotipos y sesgos del texto macedonio de la web sobre genero, etnia, religion y politica.
- Los datos de instrucciones fueron generados por ChatGPT y traducidos en parte por traduccion automatica, por lo que el modelo puede reproducir sesgos del generador y errores o frases poco idiomaticas de la traduccion.
- El modelo no debe usarse para decisiones que afecten a la salud, situacion legal, finanzas o acceso a servicios de las personas sin revision humana.
- No debe desplegarse publicamente sin una evaluacion de seguridad para el contexto de uso previsto.
- Queda fuera de alcance cualquier uso prohibido por la Politica de Usos Prohibidos de Gemma.
- La licencia Gemma Terms of Use impone restricciones y obligaciones para uso comercial que deben revisarse antes de produccion.
- El soporte linguistico se limita al macedonio; no se documenta calidad en otras lenguas.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vezilka-ai/VezilkaLLM-Instruct
- Modelo base VezilkaLLM: https://huggingface.co/vezilka-ai/VezilkaLLM
- Gemma 3 4B PT: https://huggingface.co/google/gemma-3-4b-pt
- Gemma 3 4B IT: https://huggingface.co/google/gemma-3-4b-it
- Dataset de ajuste: https://huggingface.co/datasets/LVSTCK/ultrachat-sft-mk
- Dataset de preentrenamiento: https://huggingface.co/datasets/LVSTCK/macedonian-corpus-cleaned-dedup
- Suite de evaluacion macedonia: https://huggingface.co/datasets/LVSTCK/macedonian-llm-eval
- UltraChat original: https://huggingface.co/datasets/stingning/ultrachat
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Contacto: contact@finki.ukim.mk
