# Timu-code/hahoe-ko-pii-ner

## Resumen

hahoe-ko-pii-ner es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de datos personales identificables (PII) en texto coreano. Lo desarrolla Timu-code como componente del proyecto Hahoe, una herramienta que se ejecuta en el navegador para enmascarar datos personales antes de que el texto se envie a un chat de IA. El modelo parte de atonlee/koelectra-ko-pii-ner (KoELECTRA-small, 14 millones de parametros) y se ha reentrenado sobre dialogos coreanos para mejorar la cobertura en conversaciones reales.

La arquitectura es ELECTRA en su variante small, con 14.071.355 parametros totales, y mantiene las 59 etiquetas BIO sobre 29 tipos de entidad y el tokenizador del modelo original. Su relevancia practica reside en que ofrece inferencia local en el navegador mediante ONNX cuantizado a uint8 (14,7 MB), lo que permite desplegar filtrado de PII sin enviar datos a servidores externos. El repositorio ocupa 0,1 GB y la licencia es Apache-2.0.

El modelo esta pensado para un caso de uso muy concreto: privacidad en primer lugar en aplicaciones de chat con IA dirigidas a usuarios coreanos. No es un modelo generativo ni un asistente general, sino un clasificador de tokens de alta especializacion que devuelve etiquetas de entidad sobre cada token de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (KoELECTRA-small), transformer encoder |
| Parametros totales | 14.071.355 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con ventanas de 300 caracteres) |
| Tipos de cuantizacion | uint8 ONNX cuantizado (model_quantized.onnx, 14,7 MB); pesos PyTorch en safetensors |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (cuantizado uint8) |
| Pipeline | token-classification |
| Etiquetas | 59 etiquetas BIO sobre 29 tipos de entidad |
| Tamano del repositorio | 0,1 GB |
| Modelo base | atonlee/koelectra-ko-pii-ner (finetune) |

## Arquitectura y entrenamiento

El modelo es un encoder ELECTRA en variante small, reentrenado a partir de atonlee/koelectra-ko-pii-ner. Mantiene intactos el tokenizador y el esquema de etiquetado del modelo original (59 etiquetas BIO sobre 29 tipos de entidad), de modo que es un reemplazo directo en pipelines existentes. La tarea es token-classification: cada token recibe una etiqueta de entidad o la etiqueta exterior.

El reentrenamiento utilizo ventanas de 300 caracteres, con 5.067 ventanas extraidas de cada uno de tres conjuntos: KDPII v1 (dialogo coreano, el texto objetivo a aprender), townboy/korean-pii-dataset (formularios y documentos que el modelo original ya conocia, para evitar olvido catastrofico) y el split de validacion de BCCard/privacy-filter-openpii-masking (texto empresarial y de desarrollo, etiquetado con las propias predicciones del modelo original, aprendizaje sin olvido). Los tokens de nombre tienen un peso 8 veces mayor en la funcion de perdida. Se conservo el checkpoint con mejor F1 medio sobre los tres conjuntos de validacion. Algunas etiquetas de KDPII se excluyeron de la perdida (fechas de nacimiento, titulaciones, apodos, altura, peso, sexo y apellidos antes de un cargo), segun se detalla en el codigo de entrenamiento. No se menciona uso de RLHF ni DPO; es un ajuste supervisado clasico.

## Capacidades

- Deteccion y clasificacion de entidades de datos personales (PII) en texto coreano, con 29 tipos de entidad y 59 etiquetas BIO.
- Etiquetado a nivel de token con agregacion de spans (aggregation_strategy simple en el pipeline de Transformers).
- Enmascaramiento de PII en dialogos, formularios, documentos y texto empresarial o de desarrollo.
- Inferencia en navegador mediante Transformers.js y ONNX cuantizado a uint8.
- Inferencia en Python mediante la libreria transformers.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de tool calling, function calling ni capacidades de agente.
- Capacidad multilingue limitada al coreano; no se declaran otros idiomas.

## Casos de uso

- Filtrado de PII en chats con IA en el navegador: el modelo se ejecuta localmente con Transformers.js y enmascara nombres, telefonos y otros datos antes de enviar el texto a un servicio de chat, de modo que la informacion sensible no sale del dispositivo del usuario.
- Preprocesamiento de dialogos de atencion al cliente: al estar entrenado sobre KDPII (dialogo coreano), detecta PII en conversaciones multi-turno y permite anonimizar transcripciones antes de almacenarlas o analizarlas.
- Anonimizacion de formularios y documentos: conserva la capacidad del modelo base sobre formularios gracias al reentrenamiento con townboy/korean-pii-dataset, util para digitalizar y procesar documentos coreanos sin exponer datos personales.
- Saneamiento de logs y texto tecnico: el reentrenamiento con BCCard/privacy-filter-openpii-masking le permite operar sobre texto empresarial y de desarrollo, enmascarando datos personales en registros antes de compartirlos con terceros.
- Cumplimiento normativo en pipelines de datos: integrado como paso previo a tareas de analitica o entrenamiento, reduce el riesgo de tratar PII sin enmascarar en flujos automatizados con texto coreano.
- Extension de privacidad en aplicaciones web: al ocupar 14,7 MB en ONNX cuantizado, puede empaquetarse en una extension o aplicacion web que ofrezca proteccion de datos en tiempo real sin dependencia de servidores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la configuracion por defecto de Hahoe (reglas mas modelo) y sobre los tipos que Hahoe enmascara por defecto. Un span cuenta como completamente enmascarado solo si no queda ningun caracter sin enmascarar; un span parcialmente enmascarado se considera fuga.

| Metrica | Modelo original | Este modelo |
|---|---|---|
| KDPII test: completamente enmascarado | 96,4% | 97,8% |
| KDPII test: fugas / falsos enmascarados | 26 / 62 | 13 / 36 |
| Hahoe synthetic set v0: completo / falsos | 100% / 0 | 100% / 1 |
| Hahoe synthetic set v1: completo / falsos | 94,3% / 5 | 95,2% / 11 |

El autor advierte que el modelo aprendio de KDPII train, por lo que KDPII test mide su rendimiento sobre el mismo tipo de texto. Los conjuntos sinteticos v0 y v1 reflejan el comportamiento sobre otro tipo de texto; en v1 enmascara mas cadenas numericas que no son datos personales, como numeros de seguimiento, numeros de pedido y hashes de commit. Todos los ajustes se eligieron sobre KDPII valid y KDPII test se ejecuto una sola vez al final.

## Requisitos de hardware

- Inferencia en CPU viable: el modelo tiene 14 millones de parametros y el ONNX cuantizado ocupa 14,7 MB, por lo que cabe en cualquier equipo.
- VRAM estimada para inferencia en GPU: inferior a 1 GB en la mayoria de configuraciones (pesos de 14 millones de parametros mas activaciones de secuencias cortas).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, series RTX 20/30/40) acelera la inferencia pero no es necesaria.
- Cabe en cualquier GPU consumer y en dispositivos moviles o navegadores.
- Opciones de despliegue: Transformers.js (navegador y Node.js), transformers en Python, ONNX Runtime, llama.cpp no aplica (no es un modelo generativo), vLLM y TGI no aplican (no es un modelo de generacion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Timu-code/hahoe-ko-pii-ner | 14,1 M | no disponible | ko | Apache-2.0 | safetensors, ONNX | Reentrenado sobre dialogo coreano; orientado a navegador |
| atonlee/koelectra-ko-pii-ner | no disponible | no disponible | ko | no disponible | no disponible | Modelo base; mismo esquema de 59 etiquetas BIO |
| ai4privacy/pii-masking-openpii-1.5m | no disponible | no disponible | no disponible | no disponible | no disponible | Conjunto de datos de origen, no modelo comparable directo |

La informacion disponible no permite una comparacion cuantitativa con otros modelos de NER de PII en coreano. El unico punto de referencia directo es el modelo base, sobre el que este mejora en KDPII test (97,8% frente a 96,4% de spans completamente enmascarados).

## Limitaciones y advertencias

- Especializado exclusivamente en coreano; no se declara soporte para otros idiomas.
- Entrenado con ventanas de 300 caracteres; no se documenta la longitud de contexto efectiva, lo que limita el procesamiento de documentos largos sin troceado.
- Riesgo de falsos positivos sobre cadenas numericas que no son PII (numeros de seguimiento, numeros de pedido, hashes de commit), especialmente en texto sintetico tipo v1.
- El rendimiento en KDPII test esta medido sobre el mismo tipo de texto que el de entrenamiento; puede no generalizar igual a otros dominios.
- No es un modelo generativo: no puede redactar, resumir ni responder preguntas; solo etiqueta tokens.
- Algunas categorias de PII quedaron fuera de la funcion de perdida durante el entrenamiento (fechas de nacimiento, titulaciones, apodos, altura, peso, sexo y ciertos apellidos), lo que puede reducir su deteccion.
- Licencia Apache-2.0 para los pesos, heredada del modelo original; los datos de entrenamiento son CC BY 4.0 y no se redistribuyen en el repositorio.
- No se han publicado datos de sesgos, latencia ni throughput; conviene validar el modelo sobre el dominio concreto antes de usarlo en produccion.
- Uso comercial permitido por la licencia Apache-2.0, pero debe verificarse el cumplimiento de las condiciones de los conjuntos de datos de origen si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Timu-code/hahoe-ko-pii-ner
- Modelo base: https://huggingface.co/atonlee/koelectra-ko-pii-ner
- Repositorio del proyecto Hahoe: https://github.com/Timu-code/hahoe
- Codigo de entrenamiento: https://github.com/Timu-code/hahoe/tree/main/train
- Dataset KDPII: https://zenodo.org/records/10968609
- Dataset townboy/korean-pii-dataset: https://huggingface.co/datasets/townboy/korean-pii-dataset
- Dataset BCCard/privacy-filter-openpii-masking: https://huggingface.co/datasets/BCCard/privacy-filter-openpii-masking
- Dataset ai4privacy/pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
