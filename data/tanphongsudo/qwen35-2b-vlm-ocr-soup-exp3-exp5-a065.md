# tanphongsudo/qwen35-2b-vlm-ocr-soup-exp3-exp5-a065

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-soup-exp3-exp5-a065` es un modelo de vision y lenguaje (VLM) de 2.213 millones de parametros obtenido mediante la fusion de dos adaptadores LoRA sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario tanphongsudo y esta orientado a la extraccion estructurada de documentos vietnamitas, concretamente a la generacion de JSON guiado por esquema (Part 1 Schema-Guided JSON) y a la induccion de esquemas (Part 2 Schema Induction). El resultado es un checkpoint fusionado en `bfloat16` listo para inferencia con la libreria `transformers`.

La relevancia del modelo es acotada y muy especifica: se trata de un experimento publicado en Hugging Face sin descargas ni interacciones, con una model card minima que no documenta el dataset de entrenamiento, los resultados de evaluacion ni las condiciones de licencia. Su interes practico reside en la tecnica de construccion: un "model soup" en espacio delta sobre dos configuraciones LoRA distintas (r32 y r16), con pesos 0,35 y 0,30 respectivamente y un alpha efectivo de 0,65, lo que sugiere una busqueda de robustez combinando dos regimenes de ajuste.

El modelo hereda la arquitectura y el contexto del Qwen3.5-2B, pero no se aportan en la informacion disponible los detalles de la arquitectura interna ni la longitud exacta de contexto del base. La licencia no esta declarada, lo que impide su uso comercial sin aclaracion previa por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B, familia qwen3_5) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es bfloat16 fusionado) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged 16-bit, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` con la revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`. Sobre ese base se entrenaron dos adaptadores LoRA: Exp3, con rango r32 y semilla 3407, aplicado sobre el modelo completo (llm_full); y Exp5, con rango r16, configuracion "gentle" y semilla 2026, aplicado solo sobre la parte de lenguaje (llm_only). Ambos adaptadores se combinaron mediante un model soup en espacio delta con pesos 0,35 y 0,30, un alpha_sum efectivo de 0,65, y posteriormente se fusionaron en el modelo base para exportar un checkpoint unico en `bfloat16` de 4,4 GB.

La tecnica de soup en espacio delta implica promediar las diferencias (deltas) entre cada adaptador y el base antes de reaplicarlas, lo que suele producir una solucion mas estable que la fusion secuencial de adaptadores. El autor menciona "native 16.78MP S0", lo que apunta a un preprocesamiento de imagenes a resolucion nativa de hasta 16,78 megapixeles en la etapa S0, relevante para OCR de documentos densos. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- OCR sobre documentos, con enfasis en texto vietnamita.
- Extraccion estructurada de documentos en formato JSON guiado por esquema (schema-guided JSON).
- Induccion de esquemas: derivar la estructura de un documento a partir de su contenido.
- Procesamiento a resolucion nativa alta (hasta 16,78 MP en la etapa S0), adecuado para escaneos densos.
- Soporte bilingue vietnamita-ingles.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la libreria `transformers`.
- No se documenta soporte de tool calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de facturas vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con campos como numero de factura, fecha, importe e IVA, ajustado al esquema definido por el integrador.
- Extraccion de datos de formularios administrativos: dado un formulario escaneado en vietnamita, genera la estructura de campos rellenados, util para pipelines de back-office.
- Induccion de esquema para documentos desconocidos: cuando no existe un esquema previo, el modelo puede proponer la estructura de campos del documento, facilitando la creacion de plantillas de extraccion.
- Procesamiento de recibos y tickets de compra: con resolucion nativa alta, maneja documentos con texto pequeno y multiples columnas, devolviendo lineas de detalle en JSON.
- Enriquecimiento de archivos documentales: integrado en un pipeline ETL, convierte lotes de PDFs escaneados en registros estructurados listos para base de datos.
- Prototipado rapido de OCR estructurado en entornos de investigacion: al ser un checkpoint fusionado de 2,2B en bfloat16, permite experimentar con extraccion guiada por esquema en una sola GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5 GB solo para pesos (2,21B parametros x 2 bytes), mas overhead de activaciones y del codificador visual; en la practica, entre 6 y 10 GB segun resolucion de imagen y longitud de secuencia.
- Cabe en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) si se limita la resolucion de imagen; con imagenes a 16,78 MP el consumo de activaciones puede crecer de forma notable.
- GPUs de datacenter recomendadas para lotes grandes: A100 40/80 GB, H100, L40S.
- Despliegue: `transformers` de forma nativa; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible (al ser un VLM con componentes visuales, la compatibilidad con llama.cpp/Ollama es dudosa).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-soup-exp3-exp5-a065 | 2,21B | no disponible | vi, en | no disponible | OCR y extraccion JSON de documentos vietnamitas |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | multiple | segun Qwen | VLM generalista |
| Alternativas OCR-VLM de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La licencia no esta declarada: no se puede asumir uso comercial sin consultar al autor.
- No hay benchmarks publicados, por lo que el rendimiento real en extraccion estructurada es desconocido.
- El modelo esta especializado en vietnamita e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser un fine-tune sobre un base de 2B, la capacidad de razonamiento complejo y de manejar documentos muy largos es limitada en comparacion con modelos mayores.
- Riesgo de alucinacion en campos JSON: puede inventar valores o claves no presentes en el documento, especialmente con imagenes de baja calidad.
- La resolucion nativa de 16,78 MP puede disparar el consumo de memoria y la latencia en GPUs de consumo.
- Modelo con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos y cobertura.
- No se confirma soporte de tool calling ni de modo agente.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-soup-exp3-exp5-a065
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
