# sanaullah7964/AuraATS-Resume-Parser-MiniLM-V3

## Resumen
AuraATS-Resume-Parser-MiniLM-V3 es un modelo compacto de reconocimiento de entidades nombradas (NER) y etiquetado de tokens (token-classification) especializado en la extraccion estructurada de informacion de curriculos en ingles. Lo desarrolla Sanaullah, del Departamento de Ciencias de la Computacion de la Universidad de Abasyn (Islamabad), como parte del proyecto AuraATS, un sistema de analisis de curriculos con demo publica. Deriva por fine-tuning de AuraATS-Resume-Parser-MiniLM-V2 y esta basado en arquitectura BERT/MiniLM.

El modelo resuelve la extraccion automatica de 13 tipos de entidades: NAME, EMAIL, PHONE, LOCATION, COMPANY, TITLE, DATE, DEGREE, INSTITUTION, FIELD, SKILL, CERT y LANGUAGE. Con 33,2 millones de parametros y distribucion en ONNX FP32 (127 MiB) e INT8 (32 MiB), esta pensado para ejecutarse en CPU, lo que facilita el despliegue en navegador o entornos sin GPU.

Su relevancia practica es limitada y el propio autor lo advierte: es un prototipo de investigacion con un rendimiento fuerte en curriculos cortos y regulares (F1 estricto del 97,08 % en validacion de la misma fuente) pero muy debil en curriculos largos y variados (F1 estricto del 18,8 %). El autor indica explicitamente que no debe usarse para aceptar, rechazar o clasificar candidatos de forma automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT / MiniLM (transformer encoder), fine-tune desde AuraATS-Resume-Parser-MiniLM-V2 |
| Parametros totales | 33,2 M |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens por ventana (requiere fragmentacion por ventanas con solape para textos mas largos) |
| Tipos de cuantizacion | ONNX FP32 (127 MiB) y ONNX INT8 (32 MiB) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (onnx/model.onnx y onnx/model_quantized.onnx), tokenizer de transformers.js |
| Tarea | token-classification (NER) |
| Numero de etiquetas | 27 (B- e I- para 13 entidades mas O) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura MiniLM, un transformer encoder derivado de BERT con atencion multi-cabeza estandar, afinado para la tarea de token classification (NER). Produce etiquetas BIO (B- e I- para cada una de las 13 entidades mas la clase O), por lo que la decodificacion BIO es necesaria para convertir las etiquetas en entidades. El modelo etiqueta palabras individualmente y no establece vinculos relacionales: no asigna un cargo a su empresa o a sus fechas.

No se dispone de informacion detallada en la documentacion publica sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO; estos datos no estan disponibles. El entrenamiento se realizo mediante fine-tuning sobre la version V2 del propio modelo. Como innovacion practica destaca la exportacion directa a ONNX (FP32 e INT8) y la compatibilidad con transformers.js, que habilita inferencia en CPU y en navegador. Para curriculos largos el autor recomienda fragmentar el texto en ventanas de 256 tokens con solape de 64 y tomar la etiqueta de cada palabra desde la ventana en la que queda mas alejada de los bordes.

## Capacidades
- Extraccion de entidades nombradas en curriculos en ingles: 13 tipos (NAME, EMAIL, PHONE, LOCATION, COMPANY, TITLE, DATE, DEGREE, INSTITUTION, FIELD, SKILL, CERT, LANGUAGE).
- Etiquetado de tokens a nivel de palabra con esquema BIO (27 etiquetas incluyendo O).
- Inferencia sobre CPU gracias a los formatos ONNX FP32 e INT8.
- Ejecucion en navegador o entornos ligeros mediante transformers.js.
- Procesamiento de textos largos mediante fragmentacion en ventanas de 256 tokens con solape de 64.
- No ofrece generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No implementa agentes ni razonamiento multi-paso.
- No realiza vinculacion de relaciones entre entidades (cargo, empresa, fechas quedan como entidades independientes).

## Casos de uso
- Extraccion de datos estructurados de curriculos cortos y regulares: para candidatos con formato convencional (encabezados claros, secciones estandar) el modelo alcanza F1 estricto del 97,08 % en validacion de la misma fuente, lo que permite poblar una base de datos de candidatos con campos basicos (nombre, email, telefono, empresa, titulo, institucion, titulo academico).
- Clasificacion previa de candidatos en un ATS prototipo, siempre como asistencia y no como decision automatica: el modelo puede extraer SKILL, FIELD y DEGREE como senales para busqueda o filtrado manual, no para ranking o rechazo.
- Ejecucion en navegador o edge sin GPU: con 32 MiB en INT8 y transformers.js, puede integrarse en un formulario web de carga de curriculos para extraer contacto y datos basicos localmente, evitando enviar datos personales a servidores.
- Normalizacion de datos de contacto: combinando el modelo con reglas de expresion regular para email y telefono (documentadas por el autor) se mejora la deteccion de EMAIL y PHONE en curriculos con formatos irregulares.
- Prototipado academico de pipelines de information extraction: sirve como punto de partida para investigacion en extraccion de informacion sobre curriculos, con inferencia rapida en CPU y sin dependencias de hardware especializado.
- Deteccion de habilidades y certificaciones para indexacion: puede alimentar buscadores internos de talento extrayendo SKILL y CERT, siempre que los curriculos tengan una estructura predecible.
- Preprocesado de datos para LLM: como etapa previa de extraccion de entidades antes de alimentar un modelo generativo, reduciendo la carga del contexto a manejar por el LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (verificacion no independiente). Las metricas de precision, recall y F1 corresponden a coincidencia estricta de spans con los 13 tipos de entidad.

**Metricas declaradas (metricas en escala 0-1):**

| Conjunto de evaluacion | Precision | Recall | F1 |
|---|---|---|---|
| Same-source validation (652 curriculos) | 0,9687 | 0,9729 | 0,9708 |
| External long resumes (93 curriculos) | 0,196 | 0,181 | 0,188 |

**F1 de valor para 7 campos nucleo (valores en %, de la model card):**

| Conjunto de prueba | Curriculos | V3-A, permisivo / exacto | V3-A + reglas de contacto, permisivo / exacto |
|---|---:|---:|---:|
| Curriculos cortos de otro autor | 275 | 89,1 / 70,7 | 89,5 / 71,0 |
| Muestra de test sintetica AuraATS | 300 | 84,4 / 53,2 | 92,0 / 60,4 |
| Curriculos largos externos | 93 | 50,4 / 35,2 | 54,4 / 38,6 |

Definiciones segun el autor:
- **Exacto**: la cadena predicha es igual a la de referencia.
- **Permisivo**: una cadena contiene a la otra o comparten al menos la mitad de sus palabras.
- **Reglas de contacto**: dos patrones de expresion regular para email y telefono. El autor advierte que se escribieron tras observar los conjuntos de prueba, por lo que su ganancia puede ser ligeramente optimista.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en CPU. Con ONNX INT8 (32 MiB) o FP32 (127 MiB) el consumo de memoria es minimo y puede ejecutarse en equipos convencionales sin GPU.
- GPU recomendadas: no es necesario GPU. Opcionalmente puede ejecutarse en cualquier GPU con soporte de ONNX Runtime (CUDA Execution Provider), incluso en modelos consumer como RTX 3050 o superiores; el modelo de 33,2 M de parametros ocupa una fraccion minima de la VRAM.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es su caso de uso optimo.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), transformers.js para navegador o Node.js, Hugging Face Transformers (via AutoTokenizer; el formato de pesos principal es ONNX). No hay informacion sobre soporte especifico de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuraATS-Resume-Parser-MiniLM-V3 | 33,2 M | 256 tokens por ventana | F1 estricto 97,08 % (validacion misma fuente); 18,8 % (curriculos largos externos) | Apache 2.0 | Hugging Face (transformers.js/ONNX) |
| AuraATS-Resume-Parser-MiniLM-V2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas generales de NER (BERT-base, DistilBERT NER) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |
| Alternativas especificas de extraccion de curriculos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos suficientes para comparar con modelos alternativos concretos; las filas de alternativas genericas se marcan como no disponible. El unico comparable con datos es el modelo base V2, del cual este V3 es un fine-tune.

## Limitaciones y advertencias
- Sesgo de dominio importante: el modelo funciona bien en curriculos cortos y regulares (similares a los de la fuente de entrenamiento) y muy mal en curriculos largos y variados. El F1 estricto cae de 0,9708 a 0,188 en curriculos largos externos.
- Estado de prototipo de investigacion: el autor indica explicitamente que no debe usarse para aceptar, rechazar o ordenar candidatos de forma automatica.
- Riesgo de alucinacion o extraccion erronea: al ser un NER, puede etiquetar incorrectamente entidades o perderse entidades en formatos no vistos; la ausencia de vinculacion relacional implica que los campos extraidos no estan contextualmente asociados.
- Ventana de 256 tokens: los curriculos largos requieren fragmentacion con solape, lo que introduce dependencia de la estrategia de troceo y puede degradar la extraccion en bordes de ventana.
- Solo ingles: no soporta curriculos en otros idiomas.
- Sin verificacion independiente: los resultados del model-index tienen `verified: false`, es decir, son declarados por el autor.
- Las reglas de contacto recomendadas en la model card se ajustaron tras observar los conjuntos de prueba, por lo que su ganancia reportada puede ser optimista.
- No hay informacion sobre sesgos de genero, raza o procedencia en los datos de entrenamiento o en las predicciones.
- Licencia Apache 2.0 permite uso comercial, pero el estado de prototipo y los malos resultados en datos reales variados desaconsejan su uso en produccion para decisiones sobre personas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sanaullah7964/AuraATS-Resume-Parser-MiniLM-V3
- Modelo base (V2): https://huggingface.co/sanaullah7964/AuraATS-Resume-Parser-MiniLM-V2
- Demo del proyecto AuraATS: https://driven.ai.studio/
- Dataset citado en benchmarks (oksomu/resume-ner): no se ha proporcionado URL directa en la informacion disponible.
