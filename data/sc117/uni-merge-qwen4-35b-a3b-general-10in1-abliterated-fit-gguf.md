# SC117/Uni-Merge-Qwen4-35B-A3B-General-10in1-abliterated-FIT-GGUF

## Resumen
Uni-Merge-Qwen4-35B-A3B-General-10in1-abliterated-FIT-GGUF es una distribucion en formato GGUF de un modelo derivado de la familia Qwen, publicado por el usuario SC117. El nombre indica que se trata de un "merge" de diez variantes de proposito general sobre una base Qwen etiquetada como "Qwen4-35B-A3B", es decir, un modelo con aproximadamente 35 000 millones de parametros en configuracion de mezcla de expertos (A3B sugiere unos 3 000 millones de parametros activos), y adicionalmente una version "abliterated", tecnica que elimina o atenua direcciones internas asociadas a rechazos de seguridad.

El uso relevante es el de modelos GGUF sin censura orientada a inferencia local: el repositorio ocupa 27,5 GB y emplea cuantizacion con imatrix, lo que facilita su ejecucion con llama.cpp, Ollama o servidores compatibles con GGUF en GPUs de consumo. No obstante, la informacion disponible es muy limitada: no consta la model card del autor, ni licencia, idiomas, arquitectura o datos de entrenamiento, por lo que cualquier evaluacion para produccion exige revisar el repo directamente y asumir riesgo de derivacion de modelos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (denominacion indica mezcla de expertos, no confirmado en la informacion) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (el nombre del modelo indica 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (tags indican imatrix y archivos GGUF; niveles concretos no especificados) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se dispone de model card ni documentacion tecnica en la informacion proporcionada, por lo que no es posible confirmar arquitectura de red, numero total de capas, activacion, ni dimensiones de experts. El nombre del repositorio indica una base denominada "Qwen4-35B-A3B", lo que sugiere un transformer con mezcla de expertos dispersa, y el segmento "General-10in1" apunta a una fusion de diez variantes "General" mediante tecnicas de merge de pesos. El sufijo "abliterated" indica que se han aplicado tecnicas de ablacion de direcciones asociadas a refusals en los pesos, aunque el procedimiento exacto y el modelo base subyacente no estan documentados.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, etapas de ajuste (SFT, DPO, RLHF) ni procesos de cuantizacion concretos mas alla de la mencion a imatrix en los tags. Tampoco existe informacion sobre hiperparametros del merge o si se han realizado validaciones ponderadas por expertos.

## Capacidades
- Conversacion multi-turno en teoria, dada la etiqueta "conversational" del Hub, aunque sin modelo de chat ni plantilla documentada.
- Generacion de texto, razonamiento y codigo presumiblemente heredados del modelo Qwen base, sin datos verificados.
- Soporte de tool calling no documentado.
- Capacidad de agentes o multi-step reasoning no documentada.
- Soporte multilingue no disponible.
- Modo de pensamiento (etiquetas think) no documentado.
- Vision y audio no documentados; los tags no indican modalidades adicionales.
- Ausencia de filtros de rechazo por diseño (version abliterated), lo que se traduce en menor probabilidad de negativas a peticiones concretas.

## Casos de uso
- Laboratorio de evaluacion local: permite comparar el efecto de un merge masivo y una ablacion de refusals frente al modelo base Qwen, monitorizando degradacion en percentiles de respuestas y coherencia en prompts largos.
- Estudios de seguridad de LLM en entornos academicos: util para analizar la eficacia de tecnicas de abliteration y el impacto en politicas internas y comportamiento frente a peticiones delicadas, siempre dentro de un sandbox.
- Inferencia local sin conexion en estaciones de trabajo con GPUs de consumo: el formato GGUF e imatrix estan disenados para ejecutarse con llama.cpp u Ollama, facilitando prototipos de chatbots que no salen de la red local.
- Generacion creativa de ficcion y guiones con menor tasa de rechazo: puede acoplarse a un frontal de usuario para explorar narrativas sensibles o resolucion de problemas sin necesidad de aprobar prompts uno a uno.
- Microscopia de comportamiento de merges: permite investigar las diferencias entre las diez aportaciones del merge y afinar nuevas combinaciones partiendo de pesos intermedios.
- Benchmarks internos como referencia basura: si la licencia lo permite, serviria como modelo de comparacion para pipelines de evaluacion de modelos abliterated antes de adoptar uno en aplicaciones internas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 27,5 GB de repositorio y pesos GGUF de 4 a 8 bits, se espera un rango aproximado de 20-35 GB segun la cuantizacion elegida; la cifra exacta no esta documentada.
- GPU recomendadas por clase: H100 80 GB y A100 80 GB para inferencia a longitudes de contexto maximas y por encima de 4 bits; multiples RTX 4090 en tandem para cuantizaciones de 4-5 bits; GPUs consumer individuales de 24 GB pueden ejecutar versiones muy comprimidas con descarga parcial de capas en CPU.
- Viabilidad en consumer GPU: puede caber en 24 GB si se aplica cuantizacion Q4 y se limita el contexto, aunque el margen es ajustado.
- Despliegue: llama.cpp y Ollama son las rutas naturales por el formato GGUF; vLLM no soporta GGUF de forma estable y exigiria convertir a otro formato; TGI no esta orientado a GGUF.
- Latencia y throughput: no disponibles; dependen en gran medida de la precision efectiva, el numero de capas cargadas en VRAM y la longitud de contexto.

## Comparativa con modelos similares
No se dispone de informacion verificada sobre los modelos que componen el merge ni sobre el modelo base Qwen4-35B-A3B, por lo que no se pueden construir comparativas fiables con alternativas como otras variantes Qwen abliteradas o merges GGUF publicos. Se recomienda no citar comparativas hasta conseguir datos del repo.

## Limitaciones y advertencias
- Alucinacion: no hay evaluaciones que cuantifiquen tasas de alucinacion; en modelos fusionados sin validacion externa suele aumentar el riesgo.
- Sesgos: al carecer de informacion sobre su dataset de alineacion, los sesgos pueden ser importantes y no estan medidos.
- Abliteration: la eliminacion de filtros de rechazo puede incrementar la generacion de contenido dañino o inapropiado, lo que exige filtros y politicas de seguridad en produccion.
- Licencia desconocida: al no constar licencia no se garantiza el uso comercial; en ausencia de licencia explicita debe tratarse el modelo como no apto para produccion.
- Trazabilidad: el origen de los diez modelos del merge no esta documentado, lo que complica la auditoria de procedencia y la confianza en su entrenamiento.
- Formato GGUF: la cuantizacion con imatrix introduce perdidas que pueden degradar tareas de razonamiento y codigo si se usan niveles bajos.
- Idioma: no hay informacion sobre calidad en castellano; no asumir un rendimiento multilingue.
- Antiguedad: la ficha se ha creado el 1 de enero de 2027, pero no existe contexto sobre su comunidad, lo que anticipa pocas pruebas realizadas y soporte limitado.

## Enlaces
- Hugging Face: https://huggingface.co/SC117/Uni-Merge-Qwen4-35B-A3B-General-10in1-abliterated-FIT-GGUF
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos asociados a este modelo.
