# zafrem/privyscope-ko

## Resumen

PrivyScope-ko es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion y redaccion de informacion personal identificable (PII) en textos en coreano. Lo desarrolla el usuario zafrem y se distribuye bajo licencia Apache 2.0. El modelo parte de `beomi/kcbert-base`, un encoder BERT preentrenado especificamente para coreano, y se exporta en formato ONNX para facilitar su despliegue en entornos de produccion con requisitos de inferencia ligeros.

El problema que aborda es la necesidad de anonimizar o redactar datos personales en flujos de texto en coreano, un idioma con caracteristicas morfologicas y de escritura (hangul) que los modelos NER multilingues genericos suelen tratar con menor precision. Al estar basado en KcBERT, el modelo aprovecha un preentrenamiento nativo en coreano en lugar de depender de transferencia desde ingles.

La relevancia actual del modelo es limitada pero concreta: se trata de una pieza de infraestructura para pipelines de privacidad y cumplimiento normativo en aplicaciones que procesan texto coreano, como la redaccion automatica de documentos antes de su almacenamiento o envio a terceros. El repositorio ocupa 0,5 GB y no registra descargas ni interacciones en el momento de la consulta, lo que sugiere un proyecto incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), basado en beomi/kcbert-base |
| Parametros totales | no disponible (KcBERT-base, orden de 100 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (KcBERT-base soporta hasta 300 tokens) |
| Tipos de cuantizacion | no disponible; exportado a ONNX |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se construye sobre `beomi/kcbert-base`, un encoder de tipo BERT entrenado desde cero con corpus de coreano informal (comentarios web y texto de dominio general). Sobre esa base, PrivyScope-ko se ajusta para la tarea de NER orientada a PII, es decir, la identificacion de entidades como nombres, direcciones, numeros de telefono o identificadores en texto coreano. La model card no detalla el conjunto de datos de ajuste fino, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un modelo encoder de clasificacion por token.

La innovacion practica del modelo no reside en la arquitectura, sino en su empaquetado: la exportacion a ONNX permite ejecutar la inferencia con runtime de ONNX (o con backends compatibles) sin depender de PyTorch, lo que reduce el tamano del despliegue y facilita la integracion en servicios de redaccion de baja latencia. No se documentan innovaciones como atencion lineal o decodificacion especulativa, coherente con un modelo encoder discriminativo.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en texto coreano orientado a informacion personal identificable.
- Deteccion de entidades para su posterior redaccion o enmascaramiento en flujos de anonimizacion.
- Inferencia mediante ONNX, apta para despliegues sin PyTorch.
- Procesamiento de texto en un unico idioma: coreano.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Redaccion automatica de documentos: el modelo identifica entidades PII en textos coreanos antes de almacenarlos o compartirlos, permitiendo sustituirlas por marcadores genericos.
- Cumplimiento de proteccion de datos: integrado en pipelines de ingesta, filtra datos personales en registros y formularios en coreano antes de que lleguen a sistemas analiticos.
- Preprocesamiento para entrenamiento de modelos: elimina PII de corpus coreanos antes de usarlos en el ajuste de otros modelos, reduciendo riesgos de memorizacion de datos sensibles.
- Atencion al cliente: anonimiza transcripciones de conversaciones en coreano antes de enviarlas a sistemas de analitica o de terceros.
- Publicacion de datasets abiertos: actua como paso de saneamiento sobre textos coreanos recopilados de la web antes de su liberacion.
- Despliegue en el borde: al estar en ONNX y ser un encoder de tamano base, puede ejecutarse en servidores modestos o entornos con recursos limitados para tareas de redaccion en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al tratarse de un encoder de tamano base (orden de 100 M de parametros) en ONNX, la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; tambien es viable la ejecucion en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier modelo moderno (RTX 3060 en adelante), e incluso en CPU para cargas moderadas.
- Opciones de despliegue: ONNX Runtime, servidores de inferencia compatibles con ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| PrivyScope-ko | no disponible (base ~100 M) | no disponible | Coreano | Apache 2.0 | ONNX |
| beomi/kcbert-base | ~100 M | hasta 300 tokens | Coreano | no disponible en la informacion | PyTorch |
| Modelos NER multilingues genericos | variable | variable | Multiples | variable | variable |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa coreano; no es util para otros idiomas sin reentrenamiento.
- Al ser un modelo NER, puede producir falsos positivos y falsos negativos en la deteccion de PII; no debe usarse como unica barrera de privacidad en entornos criticos.
- No hay informacion sobre el dataset de ajuste, por lo que se desconoce su cobertura de tipos de entidad y posibles sesgos.
- El repositorio no registra descargas ni validacion de la comunidad, lo que implica un riesgo de madurez y mantenimiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documentan limites de contexto ni comportamiento con textos largos; KcBERT-base esta limitado a secuencias cortas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea de entidades.

## Enlaces

- Hugging Face: https://huggingface.co/zafrem/privyscope-ko
- Modelo base: https://huggingface.co/beomi/kcbert-base
