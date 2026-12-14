# Vigaa2023/cleanclaim-code-support

## Resumen

CleanClaim Code Support Checker (v3) es un modelo de clasificación de texto en ingles desarrollado por Vigaa2023, un estudiante de Ciencias de la Computacion de la University of West London, como parte de un proyecto de aprendizaje llamado CleanClaim. El modelo responde a una unica pregunta binaria: si una documentacion clinica (una frase de diagnostico corta) respalda o no un codigo ICD-10-CM concreto. Se trata de un fine-tuning del modelo BiomedBERT de Microsoft, con unos 109,5 millones de parametros y una licencia MIT.

El modelo resuelve un problema concreto del ciclo de ingresos sanitario en Estados Unidos: la verificacion de que la documentacion clinica justifica el codigo de diagnostico antes de presentar una reclamacion. La tarea se formula como clasificacion de pares de texto (documentacion, descripcion del codigo) con dos etiquetas: `0` = not_supported y `1` = supported. Esta pensado como un primer filtro que marca codigos para revision por parte de un codificador humano, no como sustituto de un profesional.

Su relevancia actual es limitada pero ilustrativa: es un ejemplo pequeno, reproducible y de licencia permisiva de como aplicar modelos de lenguaje biomedicos a una tarea administrativa muy especifica. El autor documenta de forma transparente el proceso de iteracion (v1, v2, v3), incluidos los fallos de diseno y las fugas de datos detectadas, lo que lo convierte en un caso de estudio util sobre evaluacion honesta de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), fine-tuning de BiomedBERT |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 estandar; no se documentan variantes GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT base (12 capas, hidden size 768, 12 cabezas de atencion, aproximadamente 110 millones de parametros) inicializado desde microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext, preentrenado con abstracts de PubMed y articulos completos de PubMed Central. Sobre esa base se anade una cabeza de clasificacion de secuencias para la tarea de pares de texto, con dos etiquetas de salida.

El entrenamiento se realizo durante 1 epoca, con batch size 32, learning rate 2e-5 con AdamW y longitud maxima de 64 tokens, en una unica GPU NVIDIA T4 (Google Colab) durante unos 19 minutos. Los datos son 150.881 pares generados automaticamente a partir de fuentes publicas: descripciones de codigos ICD-10-CM FY2027 e indice ICD-10-CM de CMS. Se construyeron cuatro tipos de pares: descripcion exacta, caso por defecto "unspecified", terminos del indice y negativos dificiles. En total cubre 26.181 codigos (99,8% de los codigos de diagnostico) y 50.270 frases de documentacion distintas. Se excluyeron los codigos de lesion y causa externa (capitulos S, T, V, W, X, Y; unos 48.648 codigos, cerca del 65% de ICD-10-CM) porque sus variantes de encuentro y lateralidad habrian dominado el conjunto. No se usaron datos de pacientes. Se aplico control de fuga eliminando 97 filas de entrenamiento cuya documentacion coincidia con diagnosticos del conjunto de test.

## Capacidades

- Clasificacion binaria de pares (documentacion clinica, descripcion de codigo ICD-10-CM) en supported / not_supported.
- Deteccion de codigos excesivamente especificos no respaldados por la documentacion (por ejemplo, rechazar "alergica al polen" si la nota solo dice "rinitis alergica").
- Manejo de terminos del indice alfabetico de ICD-10-CM, no solo de descripciones literales.
- Discriminacion entre codigos similares mediante negativos dificiles (por ejemplo, laringitis aguda frente a cronica).
- Asignacion del codigo "unspecified" por defecto cuando la documentacion no especifica la variante.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento. No genera texto libre: solo devuelve una probabilidad de clasificacion.
- Capacidad multilingue: unicamente ingles.

## Casos de uso

- Primer filtro en un flujo de codificacion medica: dado un diagnostico corto y un codigo propuesto, el modelo devuelve una probabilidad de soporte que permite priorizar la revision humana de los codigos con menor confianza.
- Auditoria de documentacion clinica (CDI): detectar pares en los que el codigo asignado es mas especifico de lo que la documentacion permite justificar, y devolverlos al codificador para ampliar la nota.
- Formacion de codificadores: usar el modelo como corrector automatico en ejercicios donde el alumno propone un codigo para una descripcion y recibe retroalimentacion inmediata.
- Control de calidad previo al envio de reclamaciones: integrado en un pipeline que valide lotes de pares diagnostico-codigo antes de la presentacion, reduciendo rechazos por falta de soporte documental.
- Investigacion en NLP clinico: servir como linea base reproducible para experimentos de clasificacion de soporte documental, dado su bajo coste de entrenamiento (19 minutos en una T4) y su licencia MIT.
- Prototipado en entornos con recursos limitados: su tamano de 110 millones de parametros permite ejecutarlo en CPU o en GPU consumer para demos y pruebas de concepto sin infraestructura dedicada.
- Generacion de conjuntos de datos sinteticos de evaluacion: el enfoque de construccion de pares a partir del indice ICD-10-CM puede replicarse para crear benchmarks de verificacion de codigos en otros sistemas.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre 159 pares nota-codigo extraidos de 40 diagnosticos de notas clinicas de MTSamples (30 soportados, 129 no soportados; 8 pares "unsure" excluidos).

| Modelo | Precision | Recall | F1 |
|---|---|---|---|
| Siempre "no" | 0,0 | 0,0 | 0,0 |
| Linea base basada en reglas | 73,3 | 73,3 | 73,3 |
| v1: solo descripciones exactas | 94,1 | 53,3 | 68,1 |
| v2: + terminos del indice (con fuga en test) | 61,0 | 83,3 | 70,4 |
| v3: + negativos dificiles, sin fuga (este modelo) | 77,8 | 70,0 | 73,7 |

El conjunto de test es muy pequeno (30 pares positivos), por lo que un solo ejemplo desplaza el F1 unos 3 puntos. Las etiquetas del test se crearon con asistencia de IA y no han sido revisadas por un codificador medico certificado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 440 MB de pesos) y alrededor de 220 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo se entreno en una NVIDIA T4 y funciona sin problemas en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe en cualquier GPU consumer e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (PyTorch) de forma nativa; exportacion a ONNX Runtime para CPU; integracion en FastAPI o similar para servir la clasificacion. No se documentan pesos GGUF ni soporte nativo en llama.cpp u Ollama, aunque la conversion a ONNX es directa.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo y la longitud maxima de 64 tokens, se espera una latencia de milisegundos por par en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CleanClaim Code Support Checker v3 | 109,5 M | 64 tokens | Clasificacion binaria de soporte documental ICD-10-CM | MIT | Hugging Face |
| microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext | 110 M | 512 tokens | Modelo base de lenguaje biomedico (MLM) | MIT | Hugging Face |
| Modelos BERT base genericos (bert-base-uncased) | 110 M | 512 tokens | Clasificacion y representaciones generales | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos especializados en verificacion de soporte documental de codigos ICD-10-CM con los que comparar directamente; el autor no cita alternativas en la model card.

## Limitaciones y advertencias

- Conjunto de test muy pequeno (159 pares, 30 positivos): los resultados son indicativos, no concluyentes.
- Las etiquetas del test se generaron con asistencia de IA y no han sido validadas por un codificador medico certificado.
- El modelo solo ve una frase corta de diagnostico y una descripcion de codigo; no puede leer notas clinicas completas ni capturar contexto que cambie la codificacion correcta.
- Los datos de entrenamiento son sinteticos y derivan de la redaccion de ICD-10-CM, no del lenguaje real de los medicos; abreviaturas, errores ortograficos y formulaciones inusuales pueden confundirlo.
- Aun rechaza en ocasiones codigos "unspecified" correctos cuando la descripcion del codigo anade palabras por defecto como "Acute" o "Pure".
- Solo cubre codigos de diagnostico ICD-10-CM de Estados Unidos; no incluye codigos de lesion ni causa externa, y no se ha probado con otros sistemas como ICD-10-AM o codigos de procedimiento CPT.
- No debe usarse para tomar decisiones reales de codificacion, facturacion o clinicas sin revision de un profesional cualificado, ni como dispositivo medico.
- Riesgo de sesgo derivado de la fuente de datos (terminologia oficial de CMS) y de la ausencia de datos de pacientes reales.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vigaa2023/cleanclaim-code-support
- Repositorio del proyecto CleanClaim: https://github.com/vigaa2023/cleanclaim
- Modelo base BiomedBERT: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Conjunto de datos MTSamples en Kaggle: https://www.kaggle.com/datasets/tboyle10/medicaltranscriptions
- Fuente de codigos ICD-10-CM FY2027 (CMS): no disponible como enlace directo en la informacion proporcionada.
