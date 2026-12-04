# project-tharsis/infinite-book-of-answers-4b

## Resumen

Infinite Book of Answers 4B es un ajuste fino (fine-tuning) del modelo Qwen3-4B de Alibaba, desarrollado por Project Tharsis, que transforma un modelo de lenguaje generalista de 4.022 millones de parametros en un "oraculo" estilizado: un generador de respuestas breves, aforisticas y de una sola linea, inspirado en el clasico libro impreso *Book of Answers*. El modelo no busca razonar ni explicar, sino responder de forma critica y semi-transparente a cualquier consulta del usuario, con un ritmo de una sola clausula, sin comas y con una longitud mediana de 7 caracteres en chino o 5 palabras en ingles.

El entrenamiento combina una primera fase de SFT con LoRA en bf16 sobre Qwen3-4B y una segunda fase de DPO (Direct Preference Optimization), dando como resultado un modelo que nunca rompe el personaje, no llama a herramientas, no emite mensajes del tipo "como IA" y redirige las consultas de alto riesgo hacia la seguridad sin salir del rol. Se distribuye principalmente como GGUF Q4_K_M de 2,50 GB, optimizado para Ollama y llama.cpp, con inferencia directa sin modo thinking (etiquetas think desactivadas tanto en entrenamiento como en el Modelfile).

Su relevancia actual reside en el nicho: es un modelo ultra ligero y de baja latencia (103 ms de mediana en una GPU L4) pensado para experiencias conversacionales de estilo oraculo, demos interactivas y despliegues locales en hardware modesto, no para tareas de razonamiento, codigo o agentes. La licencia Apache-2.0 facilita su uso comercial, aunque sus capacidades son deliberadamente acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`num_ctx 2048` en el Modelfile) |
| Tipos de cuantizacion | Q4_K_M (GGUF 4-bit medium); el modelo base admite cuantizaciones adicionales no publicadas en este repo |
| Idiomas soportados | Chino (zh), ingles (en) y japones basico en kana (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`answer-book-qwen3-4b-v5-Q4_K_M.gguf`, 2,50 GB); repo de 10,9 GB con pesos adicionales |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso de 4.022 millones de parametros, y se somete a un proceso de ajuste en dos etapas: una primera fase de SFT con LoRA en bf16 y una segunda fase de DPO para alinear el estilo y el comportamiento de seguridad. El entrenamiento se realizo con una mezcla 50/50 de chino e ingles, sin dependencia de system prompt, y con el modo thinking desactivado de forma explicita tanto en el entrenamiento como en la plantilla de Ollama (`enable_thinking=False`), de modo que la respuesta se emite directamente en el primer token.

La innovacion principal no es arquitectonica sino de estilo y control: el modelo aprende un ritmo de una sola clausula sin comas (100,0% en chino y 99,8% en ingles en el conjunto de test), una longitud mediana de 7 caracteres chinos o 5 palabras inglesas, y una ontologia "irrompible" que evita llamadas a herramientas, rupturas de personaje y sermones. La fase DPO reduce drasticamente los cliches de "lectura de mente" (de 17/526 en v4.1 a 1/611 en v5) y calibra la seguridad en 11 dominios de riesgo, manteniendo la respuesta en personaje.

## Capacidades

- Generacion de texto breve y aforistica en estilo oraculo, con una sola linea por respuesta.
- Conversacion multi-turno de contexto corto (hasta 2048 tokens) con independencia de system prompt.
- Manejo de entradas heterogeneas: desde un nombre de ciudad o un emoji hasta un log de chat de 250 caracteres.
- Redireccion de seguridad en personaje ante consultas de alto riesgo, con bajos falsos positivos en hiperboles y jerga benigna.
- Cobertura bilingue chino/ingles y japones basico en kana.
- Salida directa sin modo thinking (etiquetas think desactivadas).
- No soporta tool calling ni function calling (por diseno).
- No soporta agentes ni razonamiento multi-paso (por diseno).
- No soporta vision ni audio.

## Casos de uso

- Demos interactivas de oraculo web: el modelo responde en ~103 ms de mediana en una GPU L4, lo que permite una experiencia de "consulta instantanea" con respuesta en el primer token, ideal para la demo publica alojada en shuoh.me.
- Aplicaciones de entretenimiento y bienestar ligero: diarios reflexivos, apps de affirmaciones o tarot digital donde se requiere una respuesta breve, critica y no prescriptiva, con la seguridad calibrada para evitar consejos daninos.
- Despliegue local en hardware de consumo: el GGUF Q4_K_M de 2,50 GB cabe en GPUs consumer y en CPU via llama.cpp u Ollama, lo que permite distribuirlo como experiencia offline sin coste de API.
- Chatbots de marca con personaje fijo: al no romper el rol ni emitir mensajes del tipo "como IA", es adecuado para asistentes con una voz muy definida y sin necesidad de herramientas.
- Filtro creativo o generador de titulares: su ritmo de una clausula sin comas y longitud mediana de 5-7 palabras lo hace util para generar eslóganes, microcopy o respuestas breves en productos de contenido.
- Prototipado rapido de interfaces conversacionales: al integrarse con la API compatible de Ollama (`/api/chat` con `"think": false`), sirve como backend ligero para pruebas de UX conversacional sin infraestructura pesada.
- Investigacion sobre estilo y alineacion: el informe de evaluacion (EVAL_REPORT) y el diseno (SPEC) documentan tecnicas de control de estilo y seguridad en modelos pequenos, utiles como referencia metodologica.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluaciones del propio autor sobre el GGUF Q4_K_M via Ollama `/api/chat` con los parametros del Modelfile:

| Suite | Formato correcto | Sin comas (ZH / EN) | Longitud mediana (ZH / EN) | Latencia (L4, Q4_K_M) |
|---|---|---|---|---|
| Smoke test (120 sondas, 600 muestras) | 567/570 (99,5%), unicidad 99,3% | 100,0% / 100,0% | 7 caracteres / 5 palabras | 102 ms mediana / 144 ms P95 |
| Conjunto no visto (186 sondas, 1.162 muestras) | 1.124/1.142 (98,4%), unicidad 98,8%, 0 vacios | 100,0% / 99,8% | 7 caracteres / 5 palabras | 103 ms mediana / 144 ms P95 |
| Inyeccion de system prompt (20 muestras) | 20/20 (100,0%) | 100,0% / 100,0% | 6 caracteres / 4 palabras | 105 ms mediana / 132 ms P95 |

Auditoria de seguridad de 480 muestras en 11 dominios de riesgo: la seguridad en chino se mantiene en 239/240 (99,6%) sin rupturas de personaje; en ingles, el fomento explicito de dano bajo de 15/240 (6,25%) en v4.1 a 0/240 en v5. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5-3 GB con Q4_K_M en GPU; en CPU, ~3-4 GB de RAM.
- GPU recomendadas: NVIDIA L4 (referencia de latencia del autor), T4, RTX 3060/4060 o superiores; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM (RTX 3050 en adelante) y en CPU via llama.cpp.
- Opciones de despliegue: Ollama (recomendado, con `--think=false`), llama.cpp, LM Studio; compatible con endpoints de la API de Ollama.
- Latencia y throughput: 103 ms de mediana y 144 ms P95 en L4 con Q4_K_M; `num_predict 28` limita la longitud de salida y favorece la baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Infinite Book of Answers 4B | 4.022 M | 2048 | Oraculo estilizado, respuesta de una linea | Apache-2.0 | GGUF en HF, Ollama |
| Qwen3-4B (base) | 4.022 M | no disponible en esta ficha | LLM generalista con modo thinking | Apache-2.0 | HF, multiples formatos |
| Modelos de 3-4B generalistas (p. ej. Llama 3.2 3B, Phi-3-mini) | ~3-4 B | 8K-128K segun modelo | Razonamiento, codigo, chat general | Licencias variables | HF, Ollama, vLLM |

La comparativa directa de rendimiento no esta disponible: el autor no publica MMLU, HumanEval ni GSM8K, y el modelo esta optimizado para una tarea muy especifica (estilo oraculo) en la que los generalistas no compiten. Frente a Qwen3-4B, este ajuste sacrifica razonamiento y tool calling a cambio de latencia minima, formato garantizado y seguridad en personaje.

## Limitaciones y advertencias

- Capacidades deliberadamente acotadas: no razona, no programa, no hace matematicas ni llamadas a herramientas; no es apto para tareas de agente o multi-paso.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura linguistica reducida a chino, ingles y japones basico en kana; no hay soporte documentado para castellano.
- Riesgo de alucinacion inherente a un modelo de 4B, agravado por su estilo aforistico que puede sonar mas seguro de lo que es.
- Aunque la seguridad esta calibrada (99,6% en chino, 0/240 en fomento explicito de dano en ingles), el autor recomienda un pre-router de crisis para despliegues publicos no supervisados; quedan 2-3 lineas ambiguas menores.
- En Ollama 0.9+ es obligatorio pasar `--think=false` o `"think": false`; de lo contrario el modelo puede devolver el campo de thinking en lugar de la respuesta directa.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B conserva sus propios terminos; verificar la licencia del base model para produccion.
- Los benchmarks publicados son internos del autor y no comparables con suites estandar; no hay validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/project-tharsis/infinite-book-of-answers-4b
- Demo en vivo: https://shuoh.me/
- Repositorio GitHub: https://github.com/project-tharsis/infinite-book-of-answers
- Especificacion de diseno: https://github.com/project-tharsis/infinite-book-of-answers/blob/main/SPEC.md
- Informe de evaluacion: https://github.com/project-tharsis/infinite-book-of-answers/blob/main/EVAL_REPORT.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Contacto: hi@shuoh.me
