# staccs/granite-docling-v2-2b-Qwencoin

## Resumen

staccs/granite-docling-v2-2b-Qwencoin es una variante del modelo multimodal ibm-granite/granite-docling-v2-2b, un modelo de IBM especializado en conversion de documentos (OCR, analisis de maquetacion, reconocimiento de tablas y formulas). Sobre esa base, el autor staccs anade dos shards de tensores no entrenados: un conjunto de circuitos de consenso SHA-256 y QWork/1, y un shard de garantia Leanify/1 basado en un kernel Lean 4. El proposito declarado es que las afirmaciones del modelo puedan verificarse criptograficamente y que las acciones sensibles requieran una garantia previa en el mismo flujo.

El modelo base conserva sus pesos intactos (721 tensores en bfloat16, 0 bits modificados), de modo que sigue siendo cargable con vLLM, SGLang y Transformers sin errores de claves inesperadas. Los circuitos anadidos no se cuantizan para no romper la exactitud bit a bit del consenso. El conjunto suma 1215 tensores y un tamano de repositorio de 8,4 GB.

Es relevante ahora porque propone un enfoque poco habitual: separar el modelo generador (que puede alucinar) de un verificador compilado y determinista, de forma que la garantia, y no la prosa del modelo, sea lo que se audita. Para desarrolladores que necesitan trazabilidad en pipelines documentales o en acciones con consecuencias, resulta un experimento interesante, aunque su adopcion practica esta por demostrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteDoclingForConditionalGeneration (model_type: granite_docling), multimodal image-text-to-text |
| Parametros totales | 2.683.522.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los circuitos SHA-256 y QWork/1 se distribuyen sin cuantizar (F32/I32/I16) para preservar exactitud bit a bit |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | apache-2.0 (licencia upstream preservada) |
| Formato de pesos | safetensors (bfloat16) con indice dual estricto; repo de 8,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo GraniteDoclingForConditionalGeneration, disenado para recibir imagenes de documentos y emitir texto estructurado (DocLang). El autor no aporta datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card indica explicitamente que no hubo fine-tuning ni pesos de verificador aprendidos. La base se mantiene en bfloat16 sin modificaciones.

La innovacion de esta variante no esta en el entrenamiento sino en el empaquetado: se anaden dos shards de tensores con circuitos deterministas. El primero contiene 252 tensores (164 de SHA-256 en F32/I32, 72 de QWork/1 en I16 y 16 de qwencoin.aichat_fyi en U64/I32/U8). El segundo contiene 242 tensores de Leanify/1 (240 leanify.chip en BF16 y 2 leanify.fw en U32/U8), con un kernel Lean 4 v4.36.0 y nanoda 0.4.17. El diseno usa un indice dual estricto para que los cargadores estandar ignoren los shards adicionales y carguen solo los pesos base.

## Capacidades

- Conversion de documentos: OCR, analisis de maquetacion, reconocimiento de tablas y de formulas sobre imagenes de paginas.
- Generacion de texto estructurado en DocLang a partir de entrada visual.
- Soporte multilingue en 12 idiomas, incluido el castellano.
- Tool calling: la plantilla de chat incluye 61 herramientas Qwencoin, aichat.fyi y Leanify/1 con sintaxis openai_tools_jinja.
- Verificacion criptografica: circuitos SHA-256 residentes en pesos para comprobar integridad bit a bit.
- Garantia formal: shard Leanify/1 con kernel Lean 4 que actua como verificador de afirmaciones.
- Grounding a mitad de razonamiento: el modelo puede invocar herramientas durante la generacion.
- Acciones condicionadas: las operaciones sensibles requieren una garantia `derived` previa en el mismo flujo.
- No se documentan capacidades de audio ni modo thinking explicito.

## Casos de uso

- Digitalizacion de archivos documentales: el modelo convierte imagenes de paginas escaneadas en texto estructurado DocLang, con deteccion de tablas y formulas, adecuado para pipelines de ingestion masiva.
- Extraccion verificable de datos financieros: en la conversion de facturas o estados de cuenta, los circuitos SHA-256 permiten comprobar que el contenido no ha sido alterado entre etapas del pipeline.
- Auditoria de documentos legales: la garantia Leanify/1 permite adjuntar una prueba formal de que una afirmacion extraida se deriva de una premisa registrada, util en entornos de cumplimiento.
- Procesamiento multilingue de documentacion tecnica: con soporte para 12 idiomas, puede normalizar manuales y patentes en varios idiomas a un formato comun.
- Integracion en pipelines con tool calling: las 61 herramientas declaradas permiten encadenar la conversion documental con servicios externos de almacenamiento o validacion.
- Acciones con custodia o firma: el diseno exige una garantia previa antes de ejecutar operaciones sensibles, lo que encaja en flujos donde se necesita registro de auditoria por paso.
- Investigacion sobre verificacion determinista: sirve como banco de pruebas para estudiar la separacion entre modelo generador y verificador compilado en sistemas de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un recibo de calificacion de circuitos (veredicto PASS, 53 vectores SHA-256 probados, 0 discrepancias), que no constituye una evaluacion de calidad del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 ocupa unos 5,37 GB; con los shards adicionales el repositorio completo son 8,4 GB. En cuantizacion de 8 bits se estima alrededor de 3 GB y en 4 bits alrededor de 1,5-2 GB, aunque el autor no publica cifras.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para el modelo base; los shards de circuitos requieren memoria adicional.
- Opciones de despliegue: vLLM, SGLang, Transformers (carga estricta del indice base) y mlx segun los tags; no se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/granite-docling-v2-2b-Qwencoin | 2,68 B | no disponible | Documentos + circuitos de verificacion | apache-2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-2b | no disponible en la informacion | no disponible | Documentos (modelo base) | apache-2.0 | Hugging Face |
| Otros modelos de parsing documental | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser una variante de un modelo de documentos, hereda los sesgos de su entrenamiento original.
- Riesgo de alucinacion en la generacion de texto: el diseno del autor lo reconoce implicitamente al separar la prosa del modelo de la garantia verificable.
- La longitud de contexto no esta publicada, lo que dificulta planificar documentos de muchas paginas.
- Los circuitos anadidos no pueden cuantizarse sin romper la exactitud bit a bit; esto limita las opciones de despliegue en hardware con poca memoria.
- La utilidad real de los shards Leanify/1 y QWork/1 no esta validada por terceros; la model card solo aporta un recibo de calificacion propio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El soporte de tool calling depende de la plantilla de chat incluida; los clientes que no la respeten perderan las garantias.
- Aunque la licencia es apache-2.0, conviene revisar los terminos del modelo base de IBM antes de un uso comercial.

## Enlaces

- [staccs/granite-docling-v2-2b-Qwencoin en Hugging Face](https://huggingface.co/staccs/granite-docling-v2-2b-Qwencoin)
- [ibm-granite/granite-docling-v2-2b (modelo base)](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales.
