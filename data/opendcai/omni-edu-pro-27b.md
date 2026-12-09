# OpenDCAI/Omni-Edu-Pro-27B

## Resumen

Omni-Edu-Pro-27B es un modelo multimodal de tipo image-text-to-text especializado en aprendizaje y ensenanza K-12, desarrollado por OpenDCAI a partir de OmniEdu-27B mediante optimizacion de politica proximal (PPO) sobre el dataset Omni-Edu-Pro. Con 27.356.728.560 parametros en precision BF16, se construye sobre la arquitectura Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`) y esta disenado para resolver problemas escolares, conectar conceptos con el curriculo, diagnosticar misconceptions y ofrecer retroalimentacion pedagogica estructurada.

El modelo forma parte de una familia de tres tamanos (4B, 9B y 27B) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su propuesta diferencial no es solo resolver ejercicios, sino hacerlo con fundamento curricular: vincular preguntas y soluciones a estandares y prerrequisitos, identificar lagunas de comprension y generar andamiaje pedagogico en lugar de respuestas directas.

Es relevante ahora porque cubre una categoria poco atendida por los modelos generalistas: la tutoria automatica con grounding curricular y razonamiento diagnostico. Los resultados declarados por el autor lo situan por delante de sus variantes menores en practicamente todas las metricas de evaluacion, incluyendo tareas de tutoria de contexto largo como LongTutor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5 para generacion condicional multimodal, con un procesador (`AutoProcessor`) que prepara entradas de texto e imagen de forma conjunta. Segun la model card, incluso las conversaciones puramente textuales deben canalizarse a traves de la clase de modelo multimodal y su procesador, lo que indica un diseno unificado para ambas modalidades.

El entrenamiento parte de OmniEdu-27B y aplica PPO (optimizacion de politica proximal) utilizando el dataset Omni-Edu-Pro, un corpus orientado a tareas educativas. La model card no detalla el volumen de tokens, la composicion exacta del dataset ni si hubo etapas adicionales de SFT o DPO. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal. El template de chat debe formatearse con `enable_thinking=False`, lo que sugiere que el modelo base dispone de un modo de razonamiento que en esta variante se desactiva por defecto.

## Capacidades

- Competencia por asignaturas: resolucion de problemas K-12 en multiples materias y formatos de entrada (texto e imagen).
- Grounding curricular: vinculacion de preguntas, conceptos y soluciones con estandares curriculares y prerrequisitos.
- Razonamiento diagnostico: identificacion de misconceptions y lagunas en la comprension del estudiante.
- Soporte pedagogico: generacion de retroalimentacion dirigida, preguntas guia, explicaciones y andamiaje.
- Entrada multimodal: procesamiento de imagenes de enunciados junto con texto.
- Conversacion multi-turno mediante template de chat.
- Modo thinking configurable (desactivado por defecto con `enable_thinking=False`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria de matematicas con diagnostico: el modelo puede recibir un enunciado y la respuesta erronea de un estudiante, identificar el misconception concreto y devolver una pregunta guia antes de la explicacion completa, tal como se muestra en el ejemplo de la model card.
- Correccion de deberes con imagenes: un estudiante fotografia un ejercicio manuscrito o impreso; el modelo procesa la imagen y genera una solucion paso a paso con justificacion curricular.
- Asistente para profesores: generacion de material de refuerzo alineado con estandares curriculares y prerrequisitos, util para planificar secuencias didacticas.
- Evaluacion formativa automatizada: analisis de respuestas abiertas para detectar lagunas de comprension y emitir retroalimentacion individualizada.
- Plataformas de aprendizaje adaptativo: integracion via API compatible con OpenAI (desplegable con vLLM) para servir conversaciones de tutoria multi-turno con contexto largo.
- Investigacion educativa: evaluacion de modelos en tareas de grounding curricular y tutoria, con pesos abiertos y licencia permisiva para reproducir experimentos.
- Soporte multilingue en el aula: no disponible en la informacion proporcionada; requiere validacion previa antes de desplegarlo en entornos no anglosajones.

## Benchmarks y rendimiento

Resultados declarados por el autor (porcentajes; LongTutor-T en escala 1-5). La columna del modelo evaluado es OmniEdu-27B-Pro.

| Metrica | OmniEdu-4B-Pro | OmniEdu-9B-Pro | OmniEdu-27B-Pro |
|---|---:|---:|---:|
| K12-Bench EM | 60,26 | 61,41 | 64,53 |
| K12-Bench F1 | 73,28 | 75,17 | 77,63 |
| MathFish Acc. | 84,61 | 84,20 | 86,60 |
| EDUMATH MaC | 88,00 | 92,39 | 93,50 |
| GAOKAO-Bench Full | 90,87 | 93,73 | 97,40 |
| EXAMS-V | 61,63 | 67,00 | 69,71 |
| MDK12-Bench Full | 58,82 | 62,07 | 67,76 |
| MathTutor-S | 93,37 | 88,95 | 90,06 |
| MathTutor-SH | 93,62 | 87,23 | 91,49 |
| MathTutor Overall | 92,33 | 91,01 | 92,76 |
| TutorBench | 51,07 | 53,16 | 59,69 |
| LongTutor-E | 67,45 | 68,30 | 78,41 |
| LongTutor-T | 2,34 | 2,55 | 2,96 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, mas memoria para el procesador visual, cache KV y activaciones; en la practica requiere del orden de 60-70 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con paralelismo tensorial.
- Consumer GPU: no cabe en una sola GPU de consumo en BF16. Con cuantizacion a 8 bits o 4 bits podria aproximarse a 16-24 GB, pero no se han publicado pesos cuantizados oficiales ni se confirman tipos de cuantizacion soportados.
- Opciones de despliegue: Transformers con `device_map="auto"` (ejemplo oficial), vLLM con API compatible con OpenAI (ejemplo en el repositorio del proyecto). Soporte de llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-Edu-Pro-27B | 27,36B | no disponible | Tutoria K-12 multimodal con grounding curricular | Apache 2.0 | Hugging Face |
| Omni-Edu-Pro-9B | no disponible | no disponible | Misma familia, menor tamano | Apache 2.0 | Hugging Face |
| Omni-Edu-Pro-4B | no disponible | no disponible | Misma familia, menor tamano | Apache 2.0 | Hugging Face |
| Modelos generalistas multimodales de ~27B | no disponible | no disponible | Proposito general | variable | no disponible |

La comparativa con alternativas fuera de la familia Omni-Edu no esta disponible en la informacion proporcionada, ya que la model card solo reporta resultados frente a las variantes 4B y 9B del mismo proyecto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la model card exige revision humana de soluciones y material instruccional antes de su uso con estudiantes.
- Cobertura idiomatica no declarada: no se especifican idiomas soportados, por lo que el rendimiento fuera del ingles o del chino (idiomas dominantes en los benchmarks citados) debe validarse empiricamente.
- Longitud de contexto no documentada: limita la planificacion de despliegues con conversaciones o documentos largos.
- Sin datos de cuantizacion: no hay pesos GGUF ni AWQ/GPTQ oficiales, lo que complica el despliegue en hardware de consumo.
- Uso previsto acotado: investigacion educativa, herramientas de asistencia al profesorado y aplicaciones de apoyo al aprendizaje; no debe usarse como sustituto de la supervision docente.
- El template de chat requiere `enable_thinking=False`; alterar este ajuste puede degradar la calidad de las respuestas.
- Resultados de benchmarks declarados por el autor, sin verificacion independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-27B
- Paper: https://arxiv.org/abs/2609.23088
- Pagina del proyecto: https://haolpku.github.io/Omni-Edu/
- Repositorio GitHub: https://github.com/haolpku/Omni-Edu
- Dataset: https://huggingface.co/datasets/lhpku20010120/Omni-Edu-Pro
- Coleccion de modelos: https://huggingface.co/collections/OpenDCAI/omniedu-pro
- Modelo base: https://huggingface.co/lhpku20010120/Omni-Edu-27B
- Variante 4B: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-4B
- Variante 9B: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-9B
- Documentacion de Qwen3.5 en Transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
