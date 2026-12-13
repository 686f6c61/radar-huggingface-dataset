# suraj-ranganath/sys1-extract-4b-v1

## Resumen

sys1-extract-4b-v1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B orientado a la extraccion de informacion guiada por esquema, es decir, la conversion de documentos e transcripciones en JSON estructurado que respeta un esquema proporcionado en el propio prompt. Lo desarrolla el usuario independiente suraj-ranganath y se publica bajo licencia Apache 2.0. El modelo parte de la arquitectura multimodal image-text-to-text de Qwen3.5-4B, con 4.539.265.536 parametros totales y pesos en BF16 (repo de 9,1 GB).

La propuesta es concreta: un modelo pequeno (4B) que prioriza la generacion "sistema 1", es decir, respuestas directas sin cadena de razonamiento por defecto, para tareas de extraccion donde prima la latencia y el cumplimiento estricto del esquema. La plantilla de chat desactiva el modo de pensamiento salvo que se solicite explicitamente mediante etiquetas think.

Es relevante para equipos que necesitan un extractor desplegable en hardware modesto, con soporte de entrada imagen+texto y salida JSON, como alternativa a modelos mayores en pipelines de digitalizacion de documentos, procesamiento de facturas o transcripcion estructurada. La informacion publicada es escasa: no hay benchmarks, idiomas declarados ni validacion del contexto nativo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card indica que la ventana nativa completa no se ha validado) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-4B, un transformer multimodal que acepta imagen y texto como entrada (pipeline image-text-to-text). El autor indica que los pesos del modelo de lenguaje se actualizaron mediante LoRA sobre documentos y transcripciones sinteticas, y que el resultado se fusiono (merged) en BF16. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; solo se menciona el uso de datos sinteticos.

La innovacion principal es de comportamiento mas que de arquitectura: la plantilla de chat esta configurada para generacion sin razonamiento explicito por defecto, respetando la configuracion de pensamiento cuando se activa mediante etiquetas think. El autor recomienda temperatura cero, incluir documento, pregunta y esquema JSON en el prompt, y usar generacion restringida por esquema cuando la infraestructura lo permita. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de informacion guiada por esquema: genera JSON que sigue un esquema proporcionado en el prompt a partir de documentos y transcripciones.
- Entrada multimodal: acepta imagenes y texto (pipeline image-text-to-text), lo que permite procesar documentos escaneados o capturas ademas de texto plano.
- Generacion sin razonamiento por defecto ("sistema 1"), con modo de pensamiento activable mediante etiquetas think.
- Salida estructurada: compatible con generacion restringida por esquema cuando el motor de inferencia lo soporta.
- Conversacional: la model card declara la etiqueta conversational, por lo que admite interacciones multi-turno.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas; el diseno prioriza respuestas directas.
- Capacidades multilingues: no disponibles (no se declaran idiomas).

## Casos de uso

- Digitalizacion de facturas y recibos: se envia la imagen del documento junto con un esquema JSON de campos (importe, fecha, emisor, lineas de detalle) y el modelo devuelve el objeto estructurado; el autor advierte de verificar los calculos monetarios de forma independiente.
- Extraccion de datos de contratos: con el texto del contrato y un esquema de clausulas, el modelo rellena campos como partes, vigencia y obligaciones, reduciendo el post-procesado frente a un LLM generico.
- Estructuracion de transcripciones: a partir de transcripciones de reuniones o llamadas, extrae acuerdos, asistentes y acciones en un JSON con esquema fijo, aprovechando el ajuste sobre datos de transcripciones.
- Pipelines de ingestion documental: al ser un modelo de 4B en BF16, puede desplegarse en una unica GPU y encadenarse en colas de procesamiento por lotes donde el coste por documento es critico.
- Formularios y documentos escaneados: la entrada image-text-to-text permite pasar la imagen directamente y obtener campos estructurados sin una etapa OCR separada, aunque la calidad OCR no esta validada en la informacion disponible.
- Prototipado de APIs de extraccion: con temperatura cero y decodificacion restringida por esquema, sirve como base para servicios internos de extraccion antes de escalar a modelos mayores.
- Preprocesado para RAG estructurado: convertir documentos no estructurados en registros JSON facilita indexar metadatos y campos filtrables en bases de datos vectoriales o relacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 12 y 16 GB para inferencia comoda con contexto moderado.
- Cuantizacion: no se publican variantes GGUF, AWQ ni GPTQ; seria necesario generarlas a partir de los safetensors. En 8 bits los pesos rondarian los 4,5 GB y en 4 bits unos 2,3 GB, estimaciones teoricas no verificadas.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues de alto throughput; L40S o RTX 6000 Ada para servidores; RTX 4090 (24 GB) para BF16 sin problemas.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion, en tarjetas de 8-12 GB como RTX 4070 o RTX 3060 de 12 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM o TGI para servidores con decodificacion restringida por esquema; llama.cpp/Ollama solo si se generan pesos GGUF, que no se proporcionan.
- Latencia y throughput: no disponibles; al ser un modelo de 4B sin cadena de razonamiento por defecto, se espera una latencia baja por token en comparacion con modelos mayores, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| sys1-extract-4b-v1 | 4,54B | no disponible | Si (image-text-to-text) | Apache 2.0 | Fine-tune para extraccion JSON guiada por esquema |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Si | no disponible en la informacion | Modelo generalista del que deriva; sin ajuste a extraccion |
| Alternativas especializadas en extraccion JSON de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan comparar rendimiento con alternativas; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card advierte explicitamente de verificar los calculos monetarios y las entradas largas de forma independiente; no hay garantia de exactitud en aritmetica.
- El contexto nativo completo no ha sido validado: el rendimiento con documentos muy largos es incierto.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion inherente a un modelo de 4B ajustado con datos sinteticos: puede inventar campos o valores si el esquema no se restringe.
- El ajuste se realizo sobre datos sinteticos, lo que puede producir una brecha de dominio frente a documentos reales.
- Sin benchmarks publicados ni validacion externa; 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de evidencia de uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones que conviene revisar.
- No se ofrecen pesos cuantizados ni variantes GGUF, lo que limita el despliegue en hardware muy restringido sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suraj-ranganath/sys1-extract-4b-v1
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
