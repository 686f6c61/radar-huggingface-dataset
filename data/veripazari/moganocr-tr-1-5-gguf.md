# veripazari/MoganOCR-TR-1.5-GGUF

## Resumen

MoganOCR-TR-1.5-GGUF es la version cuantizada en formato GGUF del modelo MoganOCR-TR-1.5, un modelo de vision-lenguaje (VLM) de aproximadamente 2.390 millones de parametros disenado especificamente para OCR y analisis de documentos en turco. El modelo original fue desarrollado por moganai, y esta variante GGUF ha sido compilada y archivada por VeriPazari para su uso con llama.cpp.

La tarea principal del modelo es recibir la imagen de una pagina de documento y transcribirla integramente en formato Markdown, respetando el orden de lectura, convirtiendo tablas a HTML y formulas matematicas a LaTeX. Esta orientado a documentos turcos, aunque tambien soporta ingles, lo que lo convierte en una herramienta relevante para digitalizacion de archivos, pipelines de extraccion de datos y procesamiento documental en entornos donde el OCR clasico falla con estructuras complejas.

Su relevancia actual reside en que combina un tamano relativamente contenido (2,39B parametros) con capacidad de salida estructurada (Markdown/HTML/LaTeX) y despliegue local via llama.cpp, lo que permite ejecutarlo en hardware de consumo con cuantizaciones de 4 a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de vision-lenguaje (VLM) para image-text-to-text; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 2.390.384.448 (aproximadamente 2,39B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor de `-c` usado en el ejemplo de llama-server); longitud nativa no confirmada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, BF16 (mas el proyector visual mmproj en F16) |
| Idiomas soportados | Turco (tr), Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); incluye archivo separado `mmproj-MoganOCR-TR-1.5-F16.gguf` como codificador visual |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion, composicion del dataset de entrenamiento ni si se empleo RLHF o DPO). Se sabe que es un modelo de vision-lenguaje de tipo image-text-to-text con un codificador visual separado (`mmproj`) que se carga junto con los pesos principales, un esquema habitual en modelos VLM empaquetados para llama.cpp.

La innovacion tecnica destacable es su especializacion en salida estructurada: el modelo transcribe la pagina completa en Markdown respetando el orden de lectura, renderiza tablas como HTML y formulas como LaTeX. El ejemplo de despliegue recomienda `--image-max-tokens 4096` y una ventana de 16.384 tokens, lo que sugiere que el modelo puede procesar imagenes de documento con una densidad de tokens visuales considerable.

## Capacidades

- OCR de documentos completos: transcribe una imagen de pagina a Markdown en orden de lectura.
- Conversion de tablas a HTML y de formulas matematicas a LaTeX.
- Modelo de vision-lenguaje (image-text-to-text) con codificador visual dedicado.
- Soporte multilingue limitado a turco e ingles.
- Conversacional (tag `conversational`) y compatible con endpoints.
- Indicado para document parsing y pipelines de extraccion estructurada.
- No se documenta soporte explicito de tool calling, function calling, modo thinking, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos turcos: el modelo convierte imagenes de paginas escaneadas en Markdown estructurado, adecuado para digitalizar expedientes, contratos o formularios en turco con tablas y formulas.
- Extraccion de tablas financieras: al renderizar tablas como HTML, permite downstream parsing de estados de cuenta o informes contables sin post-procesado OCR tradicional.
- Procesamiento de documentos cientificos o tecnicos: la salida LaTeX de formulas facilita la reutilizacion en publicaciones y bases de conocimiento matematicas.
- Pipelines de ingestao para RAG: la transcripcion a Markdown en orden de lectura produce texto limpio y estructurado, ideal para indexar documentos en sistemas de recuperacion.
- Automatizacion de back-office en entornos turcos: integrable via llama-server para procesar lotes de facturas, albaranes o expedientes con hardware modesto.
- Despliegue local y on-premise: gracias a las cuantizaciones GGUF (desde Q4_K_M de 1,56 GB), puede ejecutarse en equipos sin GPU de datacenter, util para entornos con requisitos de privacidad.
- Archivado y preservacion documental: su licencia Apache 2.0 y su empaquetado en llama.cpp facilitan su integracion en proyectos de digitalizacion a largo plazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un espacio llamado TurkishOCR-Bench, pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni metricas de OCR en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de archivo): BF16 aproximadamente 4,8 GB; Q8_0 aproximadamente 2,55 GB; Q6_K aproximadamente 1,97 GB; Q5_K_M aproximadamente 1,76 GB; Q4_K_M aproximadamente 1,56 GB. A esto hay que sumar el proyector visual `mmproj` F16 de 0,67 GB y la memoria de contexto (hasta 16.384 tokens).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores) en cuantizaciones Q4 a Q8.
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M a Q8_0 con margen para el proyector visual y el contexto.
- Opciones de despliegue: llama.cpp (llama-server), con ejemplo oficial `llama-server -hf moganai/MoganOCR-TR-1.5-GGUF:Q8_0 --image-max-tokens 4096 -c 16384`. No se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo se posiciona en la categoria de VLM de ~2-3B especializados en OCR documental con salida Markdown, un nicho donde las alternativas genericas suelen ser modelos de mayor tamano y sin especializacion en turco.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoganOCR-TR-1.5-GGUF | 2,39B | 16.384 (configuracion de ejemplo) | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar especializado en turco, el rendimiento en otros idiomas distintos de turco e ingles no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir transcripciones incorrectas o inventar contenido en documentos de baja calidad; se recomienda temperatura 0 y validacion en produccion.
- Limitaciones de contexto o idioma: solo turco e ingles; la longitud de contexto nativa no esta confirmada y el ejemplo usa 16.384 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y avisos de licencia; conservar el aviso de licencia y las referencias al modelo original.
- Caveat de produccion: esta variante es una cuantizacion de terceros (VeriPazari) del modelo original de moganai; para maxima fidelidad conviene contrastar con el modelo base. Requiere cargar el archivo `mmproj` junto con los pesos; sin el, el modelo no procesa imagenes.
- El prompt recomendado es `Sayfayı markdown olarak yaz.` con temperatura 0 y una sola imagen por peticion.

## Enlaces

- Hugging Face (esta variante GGUF): https://huggingface.co/veripazari/MoganOCR-TR-1.5-GGUF
- Modelo base: https://huggingface.co/moganai/MoganOCR-TR-1.5
- GGUF original del autor: https://huggingface.co/moganai/MoganOCR-TR-1.5-GGUF
- Benchmark TurkishOCR-Bench: https://huggingface.co/spaces/moganai/TurkishOCR-Bench
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Plataforma compiladora: https://veripazari.com.tr
- Apoyo al autor: https://buymeacoffee.com/moganai
