# tanphongsudo/qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-035

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-035` es un ajuste fino de tipo vision-lenguaje (VLM) construido sobre `Qwen/Qwen3.5-2B` y orientado a la extraccion estructurada de documentos en vietnamita. Lo publica el usuario independiente tanphongsudo en Hugging Face y combina dos tareas concretas: extraccion guiada por esquema (Part 1 Schema-Guided JSON) e induccion de esquema (Part 2 Schema Induction), es decir, tanto rellenar un JSON conforme a un esquema dado como inferir la estructura del propio documento.

Se distribuye como un checkpoint fusionado en `bfloat16` (merged 16-bit) de 2.213.241.664 parametros, con un repositorio de 4,4 GB y pipeline `image-text-to-text`. El modelo base es Qwen3.5-2B, una arquitectura hibrida de la familia Qwen 3.5 que combina atencion clasica con capas DeltaNet (atencion lineal), y este ajuste aplica un injerto quirurgico ("surgical DeltaNet-only graft") que modifica selectivamente capas DeltaNet y capas de atencion/MLP.

La relevancia es acotada pero clara: es un modelo pequeno (2B) especializado en OCR y extraccion de documentos vietnamitas, un nicho poco cubierto por los modelos generalistas, y con un enfoque de investigacion (variantes Exp10, Exp10b, ponderaciones 1.00/0.35) que sugiere un experimento de fusion de expertos o de modulos. La licencia no esta declarada y las descargas son cero, por lo que debe tratarse como un artefacto de investigacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (familia Qwen 3.5) con capas de atencion y DeltaNet (atencion lineal); ajuste con injerto DeltaNet-only |
| Parametros totales | 2.213.241.664 (2,21 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es bfloat16 fusionado; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged 16-bit, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` en la revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`. La model card describe un "surgical DeltaNet-only graft": se combinan dos variantes de experimento, Exp10 (96 modulos de atencion/MLP) con peso 1,00 y Exp10b (54 modulos exclusivamente DeltaNet, sin solapamiento) con peso 0,35, partiendo de un estado S0 y con 16,78 MP (millones de parametros, presumiblemente los modulos injertados). El resultado se exporta como checkpoint fusionado en `bfloat16`, lo que implica que las ponderaciones ya estan aplicadas en los pesos finales y no requieren cargar adaptadores por separado.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o preferencias. Tampoco se especifica el esquema de congelacion de capas ni los hiperparametros del ajuste. La innovacion tecnica destacable es precisamente el injerto selectivo sobre capas DeltaNet, una tecnica que permite modificar el comportamiento del modelo sin reentrenar la totalidad de los pesos, algo coherente con un presupuesto de computo limitado (el nombre del repositorio menciona A100 y dn10b).

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen3.5-2B.
- Comprension de imagenes de documentos (pipeline `image-text-to-text`) orientada a OCR.
- Extraccion estructurada guiada por esquema: genera JSON conforme a un esquema proporcionado (Part 1 Schema-Guided JSON).
- Induccion de esquema: infiere la estructura de campos de un documento sin esquema previo (Part 2 Schema Induction).
- Soporte bilingue vietnamita-ingles, con enfasis en vietnamita para documentos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio o vision general mas alla de OCR de documentos: no disponible.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos del esquema (numero de factura, fecha, importe, proveedor), lo que permite alimentar un ERP o un sistema contable sin transcripcion manual.
- Extraccion de datos de formularios administrativos: dado un formulario escaneado con un esquema conocido, el modelo rellena los campos y marca los ausentes, adecuado por su tamano reducido para desplegarse en servidores modestos.
- Induccion de esquema en documentos desconocidos: cuando no existe un esquema previo, el modelo propone la estructura de campos del documento, util para catalogar lotes heterogeneos de documentos antes de disenar un extractor especifico.
- Procesamiento por lotes de archivos escaneados: al ser un modelo de 2B en bfloat16 (unos 4,4 GB de pesos), puede ejecutarse en una sola GPU consumer para pipelines offline de digitalizacion masiva.
- Enriquecimiento de bases de datos documentales: extraer metadatos estructurados de contratos o certificados vietnamitas para indexacion y busqueda posterior.
- Prototipado rapido de pipelines OCR+LLM: sirve como componente de extraccion en un prototipo de investigacion donde se necesita un modelo pequeno y ajustable, antes de escalar a un modelo mayor.
- Evaluacion comparativa de tecnicas de injerto: por su naturaleza experimental, es util como referencia para estudiar el efecto de los injertos DeltaNet en tareas de extraccion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB solo para pesos, mas memoria para el procesador de vision y el KV cache; en la practica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,5-3 GB de pesos (estimacion, no confirmada por el autor).
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1,5-2 GB de pesos (estimacion, no confirmada por el autor).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; para inferencia, RTX 4090, RTX 3090, A10G o L4 son suficientes por el tamano del modelo.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070/4080/4090 y similares, siempre que se disponga de soporte para la arquitectura Qwen3.5 en el runtime elegido.
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM o TGI si soportan la arquitectura `qwen3_5`; llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-035 | 2,21 B | no disponible | OCR y extraccion documental en vietnamita | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (modelo base) | ~2 B | no disponible | VLM generalista | no disponible en esta ficha | Hugging Face |
| Otros VLM de ~2B para OCR (p. ej. variantes de Qwen2-VL-2B) | ~2 B | no disponible | OCR y documentos multilingues | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a parametros y enfoque.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar el repositorio antes de cualquier despliegue productivo.
- Modelo de investigacion con cero descargas y sin validacion externa: no hay evidencia publica de calidad ni de robustez.
- Sesgos conocidos: no documentados; al entrenarse sobre documentos vietnamitas, puede presentar sesgos hacia formatos y dominios concretos de ese corpus.
- Riesgo de alucinacion: alto en tareas de extraccion, ya que el modelo puede inventar campos o valores ausentes en el documento, especialmente en la induccion de esquema.
- Limitaciones de idioma: solo se declaran vietnamita e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: no se especifica la ventana; documentos largos o de muchas paginas pueden exceder la capacidad efectiva.
- Dependencia de la arquitectura `qwen3_5`: requiere versiones de transformers y runtimes que soporten esta arquitectura; puede no funcionar en herramientas estandar sin actualizacion.
- El checkpoint es un merged 16-bit sin adaptadores separados, lo que dificulta auditar que partes del modelo base se han modificado.
- No se documentan procedimientos de evaluacion, conjunto de validacion ni metricas, lo que impide verificar las afirmaciones de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-035
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del modelo base: `15852e8c16360a2fea060d615a32b45270f8a8fc`
- Configuracion de la submission: `submission_config.json` en el repositorio del modelo
- Papers, blogs, repos o demos adicionales: no disponible en la informacion proporcionada
