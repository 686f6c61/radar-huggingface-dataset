# supreme-777/MedHawk-9B-v0.1

## Resumen

MedHawk-9B-v0.1 es un adaptador LoRA (PEFT) publicado por el usuario supreme-777 sobre el modelo base FreedomIntelligence/HuatuoGPT-3-9B, de 9.000 millones de parametros y orientado a generacion de texto en el dominio medico. El adaptador se presenta como la capa de modelo de una plataforma denominada MedHawk, descrita por su autor como infraestructura sanitaria nacional para India con seis modulos: triaje primario, seguimiento de recuperacion a 48 horas, cribado preventivo a 90 dias, motor de esquemas publicos (PM-JAY, Jan Aushadhi), sincronizacion con ABDM mediante FHIR R4 v6.5.0 y vigilancia de brotes epidemicos.

El interes tecnico inmediato es que se trata de un ajuste relativamente ligero, publicado en safetensors y ejecutable con la libreria PEFT, que incorpora tecnicas de refuerzo con recompensa (G-DPO y CISPO) y alineamiento de seguridad, y que declara soporte de uso de herramientas (22 herramientas offline, segun la model card). El repositorio ocupa 0,3 GB, coherente con un adaptador y no con pesos completos.

El modelo se distribuye bajo licencia Apache 2.0 y solo declara ingles como idioma soportado, pese a que la narrativa de la model card se centra en India y en lenguas regionales. Las cifras de rendimiento que aparecen en la propia model card (65,42 % en HealthBench Professional con juez local, 22/22 herramientas offline) son autoinformadas y provienen de la descripcion del autor, no de una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA (PEFT) sobre HuatuoGPT-3-9B |
| Parametros totales | 9.000 millones en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el adaptador se publica en bf16 y la cuantizacion aplicable dependera del modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

Otros datos del repositorio: pipeline text-generation, 88 descargas, 1 like, creado el 29 de diciembre de 2026 y actualizado el mismo dia.

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre HuatuoGPT-3-9B, un modelo medico de 9.000 millones de parametros con arquitectura transformer decoder-only. MedHawk no reentrena los pesos base: anade modulos de bajo rango sobre el base congelado. Los tags del repositorio indican que el ajuste se realizo con tecnicas de aprendizaje por refuerzo con recompensa (G-DPO y CISPO) y alineamiento de seguridad, en el marco de un proceso descrito como reinforcement-learning.

Los conjuntos de datos declarados en la model card son FreedomIntelligence/OnePO-Medical-20K, ekacare/Eka_NFI_MCQA, ekacare/IndianBrandedDrug-MCQA, ekacare/protocol-mcq-sample, ekacare/nfi-drug-mcq-sample, openlifescienceai/medmcqa y openai/healthbench-professional. Estos datos abarcan preguntas medicas de opcion multiple, formularios nacionales de medicamentos indios (NFI), protocolos clinicos y tareas de evaluacion de calidad de respuesta clinica. No se informa del numero total de tokens de entrenamiento, a decir, ni de la composicion porcentual de cada subconjunto. Tampoco se detalla la metodologia de RL ni los hiperparametros del adaptador (rango, alfa, targets). El tag abdm/fhir sugiere que parte del entrenamiento cubre generacion de documentos FHIR y uso de herramientas, pero no hay detalle tecnico publicado.

## Capacidades

- Generacion de texto conversacional en el dominio clinico.
- Razonamiento clinico orientado a triaje (etiquetas GREEN/AMBER/RED mencionadas en la model card).
- Consulta de interacciones farmacologicas (DDI) mediante herramientas offline.
- Uso de herramientas (tool calling) y function calling, segun los tags y la cifra "22/22 herramientas offline" de la model card.
- Razonamiento multi-paso para el encadenamiento de modulos descrito por el autor (triaje, seguimiento a 48 horas, cribado a 90 dias).
- Generacion de documentos estructurados AFIR/FHIR R4 v6.5.0 con codificacion SNOMED-CT, LOINC y ICD-11 (declarado como sandbox-ready, no con escritura en vivos sobre MoHFW).
- Alineamiento de seguridad y limitacion de prescripcion autonoma de medicamentos de la lista Schedule H/H1, segun el autor.
- Capacidades multilingues: no disponibles en la ficha; la etiqueta de idioma solo declara ingles.
- Modo de pensamiento explicito, vision o audio: no disponibles.

## Casos de uso

- Triaje clinico automatizado en zonas con escasez de especialistas: el modelo clasifica sintomas con contexto longitudinal y devuelve una etiqueta GREEN/AMBER/RED, lo que permite derivar a atencion primaria o escalar a hospital sin requerir consulta presencial inmediata.
- Deteccion de interacciones farmacologicas: el uso de tool calling contra un catalogo offline de medicamentos (NFI, medicamentos indios) permite comprobar DDI antes de sugerir alivio sintomatico basico.
- Generacion de resumenes de traspaso SBAR: el modelo puede sintetizar una historia clinica en cinco lineas (situacion, antecedentes, evaluacion, recomendacion) para pasarsela al medico firmante en una cola de aprobacion.
- Enrutado a esquemas publicos de salud: dada una diagnostico o derivacion, el modelo recupera eligibilidad para PM-JAY, Jan Aushadhi o planes estatales, con explicacion hablada de requisitos y documentacion necesaria.
- Generacion de documentos FHIR R4 para integracion con ABDM: emite bundles documentales con codificacion SNOMED, LOINC e ICD-11 para el sandbox de ABDM y eSanjeevani, reduciendo el trabajo manual de codificacion en consultas pequenas.
- Vigilancia epidemiologica local: analisis de series sintomaticas agregadas durante ventanas de 7 dias para detectar picos y redactar borradores de formularios IDSP S.
- Seguimiento post-consulta a 48 horas y cribado preventivo a 90 dias: llamadas o mensajes estructurados que recogen evolucion de sintomas y marcan empeoramiento o signos precoces de tuberculosis, cancer o enfermedades chronicas.
- Procesamiento offline en dispositivo o servidor de baja capacidad: al ser un adaptador LoRA sobre un base de 9B, se puede desplegar en nodos perifericos sin salida a la nube, coherente con el objetivo de "zero cloud egress" del autor.

## Benchmarks y rendimiento

La model card informa de un resultado autoinformado: 65,42 % en HealthBench Professional (525 tareas) usando un juez local. No se aporta la particion de evaluacion, el prompt ni la metodologia de juicio.

| Benchmark | Resultado | Contexto |
|---|---|---|
| HealthBench Professional (525 tareas) | 65,42 % | Autoinformado por el autor, juez local |
| Herramientas offline | 22/22 | Autoinformado por el autor |
| MMLU | no disponible | |
| HumanEval | no disponible | |
| GSM8K | no disponible | |
| MedMCQA | no disponible | |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en bf16 ocupa aproximadamente 0,3 GB; el modelo base de 9B en bf16 requiere en torno a 18 GB de VRAM incluyendo el adaptador. En cuantizacion de 8 bits las estimaciones se reducen a unos 9-10 GB y en 4 bits a unos 5-6 GB. No hay mediciones publicadas por el autor.
- GPU recomendadas: A100 40 GB, H100, L40S o A6000 para el modelo base en bf16 con margen de contexto. RTX 4090 (24 GB) ejecuta el base en bf16 con contexto corto y el adaptador sin problema.
- Consumer GPU: cabe en RTX 4090 en bf16 con una ventana de contexto moderada; en RTX 3090/4080 o inferiores es necesario cuantizar el base (4 u 8 bits) o reducir la ventana.
- Opciones de despliegue: vLLM o TGI cargan el base y aplican el adaptador LoRA con peft, aunque el consumo real depende de la longitud de contexto no especificada; llama.cpp u Ollama requieren fusionar el adaptador con el base y exportar a GGUF, ya que el repositorio solo contiene pesos PEFT en safetensors.
- Latencia y throughput: no disponibles. Al no haberse publicado la arquitectura completa del base ni la longitud de contexto de HuatuoGPT-3-9B, no se pueden dar cifras fiables de tokens por segundo.

## Comparativa con modelos similares

No se dispone de la model card detallada de HuatuoGPT-3-9B ni de comparaciones publicadas con modelos coetaneos de la misma categoria en la informacion proporcionada. La siguiente tabla recoge solo los datos disponibles y marca con "no disponible" los campos que faltan.

| Modelo | Parametros | Contexto | Licencia | Dominio | Benchmarks publicados |
|---|---|---|---|---|---|
| MedHawk-9B-v0.1 | adaptador LoRA sobre base 9B | no disponible | apache-2.0 | medico, India, public health | autorreportados (HealthBench Pro 65,42 %) |
| HuatuoGPT-3-9B (base) | 9.000 M | no disponible | no disponible | medico | no disponible en esta ficha |
| EkaCare/NFI-MCQA (referencia de dataset, no modelo) | no aplica | no aplica | no disponible | medico indio | no aplica |
| Modelo comparable de tamano 9B tipo Qwen2.5-7B o Llama-3.1-8B | ~7-8B | 32K-128K en sus versiones | variable | generalistas | n/a en esta ficha |

## Limitaciones y advertencias

- El unico benchmark publicado es autoinformado (HealthBench Professional 65,42 % con juez local); falta validacion externa y no se documenta la metodologia.
- La etiqueta de idioma solo declara ingles, aunque la narrativa de la model card se centra en lenguas regionales de India; no hay evidencia en la ficha de que el modelo soporte hindi, tamil, telugu, bengali u otras.
- La model card mezcla la descripcion del modelo con la descripcion de una plataforma completa (modulos M1-M6, orquestador "Second Brain", ABDM/IDSP). La mayor parte de esas funciones son de ingenieria del sistema, no capacidades del adaptador en si. No se debe asumir que el modelo por separado genere esa funcionalidad.
- Riesgo de alucinacion en dosis, contraindicaciones y codificacion clinica: lo hace especialmente sensible en un dominio donde un error puede causar dano. El autor declara bloqueo de prescripciones Schedule H/H1 y sujecion a cola de sign-off medico, pero no se aporta tasa de falsos positivos ni resultados de red-teaming.
- El codigo de integracion AFIR/ABDM se declara "sandbox-ready", sin escritura en vivos sobre MoHFW; no existe certificacion regulatoria documentada en la ficha.
- Los datos de entrenamiento son de dominio indio (datasets NFI, EkaCare, MedMCQA); la transferencia a poblaciones fuera de India es incierta.
- El repositorio pesa 0,3 GB, muy por debajo del tamano de pesos completos: es necesario descargar HuatuoGPT-3-9B para ejecutar el modelo. Si el base no esta disponible o cambia, el adaptador queda inoperativo.
- La licencia Apache 2.0 del adaptador no necesariamente cubre la licencia del modelo base; no se indica en la informacion disponible cual es la del base. Verificar antes de uso comercial.
- Sin ficha sobre longitud de contexto, cuantizaciones probadas, throughput ni requisitos de GPU, la planificacion de produccion requiere mediciones locales.
- Etiquetas de razonamiento tipo think: no se mencionan en la informacion proporcionada, por lo que no se puede confirmar si el modelo las emite o consume.
- El modelo se publico en diciembre de 2026, con 88 descargas; no hay historial de incidencias ni una comunidad activa que permita estimar su robustez.

## Enlaces

- [Hugging Face: supreme-777/MedHawk-9B-v0.1](https://huggingface.co/supreme-777/MedHawk-9B-v0.1)
- [Repositorio GitHub del autor (Supremedev7/MedHawk)](https://github.com/Supremedev7/MedHawk)
- [Modelo base: FreedomIntelligence/HuatuoGPT-3-9B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-9B)
- [Dataset FreedomIntelligence/OnePO-Medical-20K](https://huggingface.co/datasets/FreedomIntelligence/OnePO-Medical-20K)
- [Dataset ekacare/Eka_NFI_MCQA](https://huggingface.co/datasets/ekacare/Eka_NFI_MCQA)
- [Dataset ekacare/IndianBrandedDrug-MCQA](https://huggingface.co/datasets/ekacare/IndianBrandedDrug-MCQA)
- [Dataset ekacare/protocol-mcq-sample](https://huggingface.co/datasets/ekacare/protocol-mcq-sample)
- [Dataset ekacare/nfi-drug-mcq-sample](https://huggingface.co/datasets/ekacare/nfi-drug-mcq-sample)
- [Dataset openlifescienceai/medmcqa](https://huggingface.co/datasets/openlifescienceai/medmcqa)
- [Dataset openai/healthbench-professional](https://huggingface.co/datasets/openai/healthbench-professional)
