# tanphongsudo/qwen35-2b-vlm-ocr-soup-exp10-050-exp11b-050

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-soup-exp10-050-exp11b-050` es un ajuste fino (fine-tune) de tipo vision-language model (VLM) construido sobre `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario de Hugging Face tanphongsudo y esta especializado en extraccion estructurada de documentos vietnamitas, combinando dos tareas: extraccion guiada por esquema (schema-guided JSON) y induccion de esquema (schema induction). Se distribuye como un modelo fusionado en `bfloat16` de 16 bits, con 2.213.241.664 parametros reales (aproximadamente 2,2 mil millones) y un repositorio de 4,4 GB.

El modelo parte de la arquitectura Qwen3.5 en su variante de 2B, que combina procesamiento de texto e imagen (pipeline `image-text-to-text`), y ha sido adaptado para leer documentos escaneados o fotografias y devolver JSON estructurado segun un esquema dado, o bien inferir el esquema a partir del propio documento. Los idiomas declarados son vietnamita (vi) e ingles (en). Es relevante para quienes necesitan digitalizar y estructurar documentos en vietnamita con un modelo pequeno que pueda desplegarse en hardware modesto.

La nomenclatura del repositorio indica que se trata de un "soup" (mezcla de pesos) de dos experimentos: una combinacion al 50 % de Exp10 y Exp11b-StructLoss sobre 96 modulos de atencion y MLP, con configuracion S0 y 16,78 MP de resolucion de imagen. No se dispone de informacion sobre licencia, datos de entrenamiento detallados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, image-text-to-text); detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (aproximadamente 2,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16 (merged-16bit); otras cuantizaciones no disponibles |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del VLM `Qwen/Qwen3.5-2B` (revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`), por lo que hereda la arquitectura multimodal de Qwen3.5 en su variante de 2B, capaz de procesar entradas de imagen y texto y generar texto. El ajuste se centra en dos tareas de extraccion documental: la parte 1 corresponde a extraccion JSON guiada por esquema y la parte 2 a induccion de esquema a partir del documento.

El checkpoint publicado es el resultado de una mezcla de pesos ("delta soup") entre dos experimentos: 0,50 de Exp10 y 0,50 de Exp11b-StructLoss, aplicada sobre 96 modulos de atencion y MLP, con configuracion S0 y una resolucion de imagen de 16,78 MP. Se desconoce el volumen de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO y cualquier innovacion adicional de decodificacion. El repositorio incluye un `submission_config.json` con metadatos de la entrega.

## Capacidades

- Extraccion estructurada de documentos: genera JSON conforme a un esquema proporcionado (schema-guided extraction) a partir de imagenes de documentos.
- Induccion de esquema: infiere la estructura o esquema de un documento cuando no se le proporciona uno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): lectura de documentos escaneados o fotografias.
- OCR orientado a documentos vietnamitas, con soporte declarado de vietnamita e ingles.
- Generacion de texto conversacional (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue como servicio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio o thinking mode: no disponible.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y un esquema JSON y devuelve los campos estructurados (importes, fechas, proveedor), lo que permite alimentar sistemas de contabilidad sin transcripcion manual.
- Extraccion de datos de formularios administrativos: a partir de fotografias de formularios en vietnamita, el modelo rellena un JSON con los campos definidos, adecuado para tramites y back office.
- Procesamiento de documentos de identidad y contratos: con un esquema predefinido, extrae nombres, numeros de identificacion y clausulas, facilitando la verificacion automatizada (KYC basico).
- Induccion de esquema para documentos desconocidos: cuando no se conoce la estructura de un tipo de documento nuevo, el modelo propone un esquema que despues puede usarse para extracciones guiadas.
- Pipeline de ingestion documental: integrado via `transformers` o endpoints compatibles, puede procesar lotes de imagenes y emitir JSON para almacenamiento en bases de datos o motores de busqueda.
- Prototipado en hardware modesto: con 2,2 B de parametros y pesos bfloat16 de 4,4 GB, cabe en GPU de consumo para pruebas y desarrollo de productos de extraccion documental en vietnamita.
- Traduccion asistida de documentos: al soportar vietnamita e ingles, puede usarse para extraer contenido y presentarlo en ingles en flujos bilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB solo para pesos, mas memoria para activaciones y procesamiento de imagen (la resolucion de 16,78 MP puede incrementar el consumo). Estimar 8-12 GB en funcion del tamano de imagen y del lote.
- Cuantizacion a 8 bits: alrededor de 2,5-3 GB de pesos; a 4 bits, alrededor de 1,5-2 GB, aunque no se han publicado versiones cuantizadas de este checkpoint.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090 para desarrollo; A100 o H100 para lotes grandes o alta concurrencia.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en bfloat16, y en 4-6 GB con cuantizacion, siempre que se gestione la resolucion de imagen.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-soup-exp10-050-exp11b-050 | 2,2 B | no disponible | vi, en | no disponible | Fine-tune OCR/extraccion documental vietnamita |
| Qwen/Qwen3.5-2B (modelo base) | aproximadamente 2 B | no disponible | multilingue | no disponible en la informacion | Modelo base generalista; el fine-tune hereda su arquitectura |
| Alternativas OCR/VLM de 2-3 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; es necesario contactar con el autor antes de desplegarlo en produccion.
- Modelo de nicho: ajustado a documentos vietnamitas; el rendimiento fuera de ese dominio o en otros idiomas no esta documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores en el JSON si la imagen es de baja calidad o el esquema es ambiguo; conviene validar la salida contra el esquema.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precision en extraccion, por lo que debe evaluarse con un conjunto propio antes de usarlo.
- Contexto y limites de imagen no documentados: se desconoce la ventana de contexto y el comportamiento con documentos muy extensos o imagenes de muy alta resolucion.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni informes de uso.
- Mezcla de pesos ("soup") poco documentada: la combinacion de experimentos puede introducir comportamientos no previstos respecto a los checkpoints individuales.
- Sin soporte confirmado de tool calling ni agentes: no disenado para flujos agenticos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-soup-exp10-050-exp11b-050
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Configuracion de la entrega: `submission_config.json` dentro del repositorio
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
