# OpenDCAI/Omni-Edu-Pro-9B

## Resumen

Omni-Edu-Pro-9B es un modelo multimodal de tipo image-text-to-text desarrollado por OpenDCAI, orientado especificamente a la ensenanza y el aprendizaje en el ambito K-12 (educacion primaria y secundaria). Se construye como un fine-tuning del modelo Omni-Edu-9B mediante optimizacion de politica proximal (PPO) sobre el dataset Omni-Edu-Pro, y emplea la clase arquitectonica `Qwen3_5ForConditionalGeneration`, lo que lo vincula a la familia Qwen3.5. Cuenta con 9.409.813.744 parametros totales y se distribuye en precision BF16 bajo licencia Apache 2.0.

El modelo aborda un problema concreto: no solo resolver ejercicios escolares, sino razonar de forma pedagogica sobre ellos, identificando misconceptions del alumnado, conectando conceptos con el curriculo y generando retroalimentacion y andamiaje didactico. Esta orientacion lo diferencia de los modelos de proposito general, que suelen limitarse a dar la respuesta correcta sin diagnosticar el error ni adaptar la explicacion.

Es relevante ahora porque forma parte de una familia escalonada (4B, 9B y 27B) publicada con pesos abiertos, dataset propio, paper en arXiv y soporte para despliegue compatible con OpenAI via vLLM, lo que facilita su evaluacion e integracion en herramientas de asistencia docente e investigacion educativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5 para generacion condicional multimodal, accesible mediante `Qwen3_5ForConditionalGeneration` y `AutoProcessor` en Transformers. Acepta entradas de texto e imagen, y la model card indica que debe usarse la clase multimodal y el procesador incluso para conversaciones puramente textuales. El repositorio contiene los pesos completos en BF16 (18,8 GB).

El entrenamiento parte del checkpoint Omni-Edu-9B y aplica un ajuste con PPO (optimizacion de politica proximal) sobre el dataset Omni-Edu-Pro, un corpus orientado a tareas educativas. La model card no detalla el volumen de tokens, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del PPO. La innovacion destacable es el uso de aprendizaje por refuerzo para alinear el comportamiento pedagogico del modelo (diagnostico, andamiaje, conexion curricular) mas alla de la mera correccion de respuestas. El chat template debe formatearse con `enable_thinking=False`.

## Capacidades

- Competencia por asignaturas: resolucion de problemas K-12 en multiples materias y formatos de entrada (texto e imagen).
- Anclaje curricular: conexion de preguntas, conceptos y soluciones con estandares curriculares y prerequisitos.
- Razonamiento diagnostico: identificacion de misconceptions y lagunas en la comprension del estudiante.
- Soporte pedagogico: generacion de feedback dirigido, preguntas guia, explicaciones y andamiaje.
- Entrada multimodal: procesamiento de imagenes de ejercicios junto con texto.
- Conversacion multi-turno mediante chat template.
- Despliegue compatible con API OpenAI a traves de vLLM.
- No se documentan capacidades de tool calling, function calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Tutoria adaptativa en plataformas educativas: el modelo puede mantener conversaciones multi-turno con el alumnado, diagnosticar el error conceptual (por ejemplo, la idea erronea de que el verano se debe a la cercania al Sol) y ofrecer una pregunta guia antes de la explicacion, tal como se muestra en el ejemplo de la model card.
- Correccion asistida con feedback pedagogico: en lugar de limitarse a marcar respuestas correctas o incorrectas, el modelo genera explicaciones y pistas graduadas que el docente puede revisar antes de entregar al alumno.
- Analisis de ejercicios escaneados o fotografiados: gracias a su entrada image-text-to-text, puede procesar imagenes de examenes y cuadernos para extraer el problema y razonar sobre el.
- Asistencia a la preparacion docente: generacion de material de refuerzo, preguntas de practica y explicaciones alternativas alineadas con el curriculo y sus prerequisitos.
- Investigacion educativa: evaluacion de modelos sobre benchmarks como K12-Bench, GAOKAO-Bench o TutorBench para estudiar el comportamiento pedagogico de sistemas abiertos.
- Construccion de asistentes de estudio integrados en LMS: desplegado con vLLM como endpoint compatible con OpenAI, puede conectarse a plataformas de gestion del aprendizaje para responder dudas de alumnos con contexto curricular.
- Deteccion temprana de lagunas de aprendizaje: el razonamiento diagnostico permite agregar patrones de error por estudiante o por grupo y orientar intervenciones.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card comparan las tres variantes de la familia Omni-Edu-Pro. Los valores son porcentajes salvo LongTutor-T, que usa escala 1-5.

| Metrica | OmniEdu-4B-Pro | OmniEdu-9B-Pro | OmniEdu-27B-Pro |
|---|---:|---:|---:|
| K12-Bench EM | 60,26 % | 61,41 % | 64,53 % |
| K12-Bench F1 | 73,28 % | 75,17 % | 77,63 % |
| MathFish Acc. | 84,61 % | 84,20 % | 86,60 % |
| EDUMATH MaC | 88,00 % | 92,39 % | 93,50 % |
| GAOKAO-Bench Full | 90,87 % | 93,73 % | 97,40 % |
| EXAMS-V | 61,63 % | 67,00 % | 69,71 % |
| MDK12-Bench Full | 58,82 % | 62,07 % | 67,76 % |
| MathTutor-S | 93,37 % | 88,95 % | 90,06 % |
| MathTutor-SH | 93,62 % | 87,23 % | 91,49 % |
| MathTutor Overall | 92,33 % | 91,01 % | 92,76 % |
| TutorBench | 51,07 % | 53,16 % | 59,69 % |
| LongTutor-E | 67,45 % | 68,30 % | 78,41 % |
| LongTutor-T | 2,34 | 2,55 | 2,96 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de otros desarrolladores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16 con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB seria necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: Transformers (con soporte Qwen3.5 reciente), vLLM para API compatible con OpenAI; no se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-Edu-Pro-9B | 9,41 B | no disponible | K12-Bench EM 61,41 %; GAOKAO-Bench 93,73 % | Apache 2.0 | Pesos en HF |
| Omni-Edu-Pro-4B | no disponible | no disponible | K12-Bench EM 60,26 %; GAOKAO-Bench 90,87 % | Apache 2.0 | Pesos en HF |
| Omni-Edu-Pro-27B | no disponible | no disponible | K12-Bench EM 64,53 %; GAOKAO-Bench 97,40 % | Apache 2.0 | Pesos en HF |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica que las soluciones y el material instruccional generados deben ser revisados antes de su uso con estudiantes; no debe desplegarse sin supervision en contextos de evaluacion real.
- No se documentan sesgos conocidos ni evaluaciones de robustez o seguridad.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en explicaciones curriculares o referencias a estandares; no se han publicado tasas de error en este aspecto.
- Idiomas soportados no disponibles; el modelo esta orientado al curriculo K-12 y los benchmarks incluyen GAOKAO y EXAMS-V, lo que sugiere foco en contextos educativos chinos y de examenes, con posible menor cobertura para el curriculo espanol.
- Longitud de contexto no disponible, lo que dificulta planificar conversaciones largas o documentos extensos.
- No se documentan cuantizaciones oficiales; el despliegue en hardware limitado requiere conversiones propias no validadas por el autor.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido pedagogico generado recae en el integrador.
- El modelo esta marcado con `enable_thinking=False` en el chat template; usarlo de otra forma puede degradar la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-9B
- Paper: https://arxiv.org/abs/2609.23088
- Pagina del proyecto: https://haolpku.github.io/Omni-Edu/
- Repositorio GitHub: https://github.com/haolpku/Omni-Edu
- Dataset: https://huggingface.co/datasets/lhpku20010120/Omni-Edu-Pro
- Coleccion de modelos: https://huggingface.co/collections/OpenDCAI/omniedu-pro
- Modelo base: https://huggingface.co/lhpku20010120/Omni-Edu-9B
- Variante 4B: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-4B
- Variante 27B: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-27B
- Documentacion Qwen3.5 en Transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
