# yumada/LightOnOCR-2-1B-1025-ft-peraturan-vllm

## Resumen

LightOnOCR-2-1B-1025-ft-peraturan-vllm es un ajuste fino (fine-tune) del modelo LightOnOCR-2-1B-base de LightOn, un modelo de aproximadamente 1.000 millones de parametros orientado a la generacion de texto a partir de documentos, presumiblemente en el ambito de reconocimiento optico de caracteres (OCR). El autor del ajuste es el usuario yumada, que lo publica en Hugging Face bajo licencia Apache 2.0. El nombre del repositorio sugiere que el ajuste se ha realizado sobre datos relacionados con "peraturan" (termino indonesio y malayo para "reglamento" o "normativa") y que el resultado se ha validado o exportado para su uso con vLLM.

El modelo emplea la arquitectura Mistral 3 (tag `mistral3` en Hugging Face) con pesos en formato safetensors y una longitud total de 1.005.647.872 parametros. Se distribuye como un modelo conversacional de generacion de texto dentro del ecosistema transformers, lo que facilita su integracion en pipelines existentes. El repositorio ocupa 7,3 GB, un tamano coherente con pesos en precision completa o media para ese numero de parametros.

La relevancia de este modelo es acotada: se trata de un ajuste fino comunitario con cero descargas y cero "likes" en el momento de la consulta, sin model card detallada (la mayoria de secciones dicen "More information needed") y sin resultados de benchmarks declarados. Su interes practico reside en que demuestra el flujo de especializacion de un modelo OCR base hacia un dominio concreto (documentos normativos), aunque su adopcion en produccion exigiria una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (tag `mistral3`; transformer decoder-only) |
| Parametros totales | 1.005.647.872 (aprox. 1,0 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF) |
| Idiomas soportados | no disponible (el nombre del ajuste sugiere indonesio/malayo, sin confirmacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es lightonai/LightOnOCR-2-1B-base, un transformer decoder-only de la familia Mistral 3 con unos 1.000 millones de parametros. El ajuste fino se realizo con el Trainer de Hugging Face y los siguientes hiperparametros: learning rate 5e-05, batch de entrenamiento 4 con 4 pasos de acumulacion de gradiente (batch efectivo 16), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con 17 pasos de calentamiento y 4 epocas. El seed fue 42 y el tamano de batch de evaluacion 8.

El conjunto de datos de entrenamiento no se especifica ("unknown dataset"). El entrenamiento consta de 168 pasos en total, con una perdida de entrenamiento que desciende de 0,1541 a 0,0883 y una perdida de validacion que baja de 0,1450 a 0,1090 al final de la cuarta epoca. Las versiones de framework empleadas fueron Transformers 5.24.1, PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3. No se documentan innovaciones tecnicas adicionales ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline `text-generation`, tag `conversational`).
- Procesamiento de documentos orientado a OCR, heredado del modelo base LightOnOCR-2-1B (extraccion de texto a partir de imagenes o documentos, segun la naturaleza del modelo base).
- Especializacion presumible en documentos normativos o reglamentarios ("peraturan"), aunque no se detalla el alcance exacto.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`) y con el ecosistema transformers.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible mas alla de la orientacion OCR del modelo base.

## Casos de uso

- Extraccion de texto de documentos normativos: dado que el ajuste se ha realizado sobre datos presumiblemente reglamentarios, puede emplearse para digitalizar y estructurar normativa en formato texto, siempre que se valide la calidad del ajuste sobre el corpus objetivo.
- Digitalizacion de expedientes administrativos: el modelo puede integrarse en un pipeline de OCR para convertir documentos escaneados de tipo reglamentario en texto editable, reduciendo la revision manual en flujos de gestion documental.
- Preprocesamiento para sistemas de busqueda documental: la salida del modelo puede alimentar un indice de busqueda (por ejemplo, Elasticsearch) para hacer consultable una normativa interna o publica.
- Prototipado rapido con vLLM: el nombre del repositorio indica compatibilidad con vLLM, lo que permite desplegar el modelo en un servidor de inferencia de alto rendimiento para pruebas de concepto de extraccion de texto.
- Ajuste adicional sobre dominios concretos: al ser un modelo pequeno (1 B) y con licencia Apache 2.0, sirve como punto de partida para fine-tunes especificos de sectores regulados (finanzas, sanidad, administracion publica).
- Investigacion sobre OCR especializado: util como referencia en experimentos academicos que comparen el rendimiento de un modelo base frente a un ajuste fino de dominio en tareas de reconocimiento de texto.

## Benchmarks y rendimiento

El model-index de la model card no incluye resultados de benchmarks (lista `results` vacia). Los unicos datos de evaluacion disponibles son las perdidas de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento final | 0,0883 |
| Perdida de validacion final | 0,1090 |
| Perdida de validacion minima | 0,1083 (epoca 3,82) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 8 GB segun longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). En cuantizacion de 8 bits o 4 bits cabria en GPUs consumer de 4-6 GB, aunque el repositorio no publica versiones cuantizadas.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 8 GB o mas.
- Opciones de despliegue: transformers (nativo), vLLM (indicado por el nombre del repositorio), y potencialmente TGI. No se incluyen pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| yumada/LightOnOCR-2-1B-1025-ft-peraturan-vllm | 1,0 B | no disponible | Apache 2.0 | Ajuste fino comunitario de dominio normativo |
| lightonai/LightOnOCR-2-1B-base | 1,0 B | no disponible | no disponible en la informacion | Modelo base del que deriva este ajuste |
| Otros modelos OCR de ~1 B | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificables |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Model card incompleta: la mayoria de secciones ("Model description", "Intended uses", "Training and evaluation data") contienen "More information needed", por lo que se desconoce el dataset de entrenamiento y el alcance real del ajuste.
- Sin benchmarks: no hay resultados de evaluacion estandar que permitan estimar la calidad del modelo en tareas de OCR o generacion.
- Riesgo de alucinacion: al ser un modelo de generacion de texto, puede producir contenido inventado, especialmente en documentos con estructura compleja o baja calidad de imagen.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos linguisticos o de dominio.
- Limitaciones de idioma: no se declaran idiomas soportados; el nombre sugiere indonesio/malayo, pero no esta confirmado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales que conviene verificar antes de desplegarlo en produccion.
- Madurez: cero descargas y cero "likes" en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.
- Formato: solo se publican pesos safetensors, sin versiones GGUF ni cuantizadas, lo que limita el despliegue en entornos de bajos recursos sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/yumada/LightOnOCR-2-1B-1025-ft-peraturan-vllm
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-2-1B-base
