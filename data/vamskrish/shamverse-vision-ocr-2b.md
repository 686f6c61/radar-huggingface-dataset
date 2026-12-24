# vamskrish/shamverse-vision-ocr-2b

## Resumen

ShamVerse Vision OCR 2B es un adaptador LoRA de tipo research preview publicado por el usuario vamskrish sobre el modelo base Qwen/Qwen3-VL-2B-Instruct. Su objetivo no es construir un motor de OCR de pagina completa, sino un piloto de respuesta a preguntas sobre imagenes de documentos (document question answering) con referencias explicitas a la pagina y un formato de abstención cuando falta evidencia. El adaptador se aplica unicamente al decodificador de lenguaje; la torre de vision del modelo base permanece congelada y el backbone del lenguaje se entreno en NF4 con LoRA de rango 8 sobre las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`.

El modelo recibe una pregunta en ingles junto con entre 1 y 4 imagenes RGB de paginas ordenadas y devuelve una respuesta JSON estructurada con las paginas de evidencia. Se entreno con un presupuesto de secuencia total de 4.096 tokens, incluyendo tokens visuales, formateo de chat y una reserva de hasta 96 tokens generados; se trata de una configuracion probada, no del maximo arquitectonico. El interes practico reside en que el adaptador convierte a un VLM de 2B en un extractor verificable de campos con trazabilidad de pagina, algo relevante para pipelines de revision documental donde la abstención controlada importa mas que la cobertura.

La relevancia es metodologica: el autor documenta de forma reproducible el linaje (revision exacta del base, versiones de `transformers`, `peft`, `accelerate` y `bitsandbytes`), el esquema de entrada y salida, y las mediciones en un split sintetico pequeno. No obstante, se trata de un piloto de 128 candidatos de entrenamiento y 24 casos de evaluacion, sin datos reales de produccion ni evaluacion independiente de calidad OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer: torre de vision congelada de Qwen3-VL-2B-Instruct + decodificador causal de lenguaje con adaptador LoRA (rango 8) sobre `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros totales | 2B (heredados del base Qwen/Qwen3-VL-2B-Instruct); el adaptador LoRA no anade pesos base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de presupuesto total de secuencia (tokens visuales + formateo + hasta 96 tokens generados); maximo arquitectonico del base no disponible |
| Tipos de cuantizacion | Backbone de lenguaje congelado en NF4 durante el entrenamiento; el adaptador se distribuye en safetensors; FP16 usado en las pruebas de fusion y recarga |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); no incluye pesos base ni procesador |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-2B-Instruct en la revision `89644892e4d85e24eaac8bacfd4f463576704203`. El procesador del base formatea las entradas de chat e imagen, la torre de vision congelada genera las caracteristicas visuales y el decodificador de lenguaje causal produce la respuesta. La adaptacion se realizo en CUDA con computo FP16: backbone de lenguaje congelado en NF4 y LoRA de rango 8 con alpha 16 y dropout 0.03 sobre las proyecciones de atencion del decodificador. Solo los tokens objetivo del asistente contribuyen a la perdida. El optimizador es AdamW con tasa 8e-5, dos microbatches de ejemplo por paso de optimizador y hasta 48 pasos.

Los datos son completamente sinteticos: 128 candidatos de entrenamiento y 24 casos retenidos generados a partir de registros sinteticos y documentos renderizados. El split retenido varia entidades, estilos de render y desenfoque, y no comparte hashes exactos de paginas renderizadas con el entrenamiento. Cada conjunto cubre extraccion de codigos en pagina unica, reconocimiento de marcadores visuales, busqueda entre paginas y abstención ante evidencia ausente. No se emplearon conversaciones de produccion, documentos privados ni datasets externos. No se documenta RLHF ni DPO; el entrenamiento es de ajuste supervisado sobre el formato de respuesta objetivo.

En cuanto a validacion de ingenieria, el autor verifico la equivalencia numerica de la fusion en FP16 en una Tesla T4: 8/8 secuencias greedy identicas, delta maximo de logit de 0,078125 y delta medio de 0,012147, con un pico de 4,029 GiB de memoria CUDA y 0,135 s de fusion. Tambien documento una recarga independiente de un checkpoint visual FP16 exportado temporalmente (4,26 GB en safetensors): 8/8 secuencias greedy identicas, diferencia de logit nula y tensores del procesador visual exactos, con 20,74 s de guardado y 1,39 s de recarga.

## Capacidades

- Respuesta a preguntas sobre imagenes de paginas (image-text-to-text) con salida JSON estructurada que incluye `answer` y `pages`.
- Extraccion de codigos de referencia OCR en pagina unica.
- Reconocimiento de marcadores visuales.
- Busqueda y correlacion de informacion entre varias paginas (hasta 4 imagenes ordenadas por lote, con numeracion 1-based).
- Abstención controlada: devuelve `{"answer":null,"pages":[]}` cuando falta evidencia.
- Trazabilidad de evidencia mediante citas de pagina explicitas.
- Procesamiento de imagenes RGB en formato PNG/JPEG (el esquema de referencia acepta bytes en base64; la validacion de tipo, limites de pixel y longitud de tokens debe implementarla la capa de servicio).
- No incluye tool calling, function calling, modo thinking, audio ni capacidades de agente multi-paso documentadas.

## Casos de uso

- Extraccion verificable de identificadores en formularios: el adaptador devuelve el codigo junto con la pagina donde aparece, lo que permite auditar la respuesta contra el documento original antes de escribir en un sistema downstream.
- Revision de expedientes de 1 a 4 paginas: busqueda entre paginas para localizar un valor que puede estar en cualquiera de las imagenes suministradas, con cita de la pagina correcta como control de calidad.
- Flujos con abstención obligatoria: en procesos donde una respuesta incorrecta es mas costosa que una ausencia de respuesta, el formato `answer: null` con lista de paginas vacia permite derivar el caso a revision humana de forma automatica.
- Prototipado de asistentes documentales: como research preview, sirve para evaluar la viabilidad de un pipeline VLM de 2B con LoRA antes de invertir en modelos mayores o en anotacion real.
- Validacion de esquemas en servidores: el contrato JSON de respuesta y el esquema de peticion permiten rechazar salidas que no parsean o que citan paginas no suministradas en la capa de servicio.
- Experimentacion academica reproducible: el linaje exacto (revision del base y versiones de librerias) y los scripts de paridad FP16 permiten reproducir el entrenamiento y la fusion en hardware modesto (una Tesla T4).
- Deteccion de campos ausentes en documentacion incompleta: el caso de abstención ante evidencia ausente esta cubierto explicitamente en el conjunto de evaluacion.

## Benchmarks y rendimiento

Resultados medidos en el split retenido de 24 casos (version privada de Kaggle `384006270`, 48 actualizaciones de optimizador en una Tesla T4; 432,2 s registrados por Kaggle, 413,1 s medidos por el script, pico de 6,64 GiB asignados por PyTorch, prompt evaluado mas largo de 1.996 tokens):

| Prueba retenida (24 casos) | Base sin adaptador | Adaptado |
|---|---:|---:|
| Claves JSON parseables | 13/24 | 24/24 |
| Respuesta exacta | 7/24 | 24/24 |
| Paginas de evidencia correctas | 0/24 | 24/24 |
| Acierto conjunto (respuesta + paginas) | 0/24 | 24/24 |

El acierto conjunto adaptado fue de 6/6 en cada una de las cuatro categorias: extraccion de codigo de referencia OCR, reconocimiento de marcadores visuales, busqueda entre paginas y abstención ante evidencia ausente. El propio autor advierte de que la mejora incluye el seguimiento del formato de salida y no demuestra una mejora del 100% en capacidad OCR o de razonamiento subyacente, y que el holdout, muy pequeno, comparte las estructuras de tareas del generador de datos.

## Requisitos de hardware

- VRAM estimada: el entrenamiento en NF4 con LoRA registro un pico de 6,64 GiB asignados por PyTorch en una Tesla T4 (16 GB). La fusion en memoria en FP16 registro un pico de 4,029 GiB. La exportacion temporal de pesos en safetensors ocupo 4,26 GB en disco.
- GPU recomendadas: el autor valido todo el flujo en una Tesla T4; no hay mediciones publicadas en A100, H100 ni RTX 4090.
- GPU de consumo: no se documentan pruebas en GPUs de consumo; por el tamano (2B, pico inferior a 7 GiB en cuantizacion NF4) es razonable esperar que quepa en GPUs de consumo con al menos 8 GB, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: la ruta de carga documentada es `transformers==5.3.0`, `peft==0.18.1`, `accelerate==1.12.0` y `bitsandbytes==0.49.2`; el adaptador requiere el modelo base y el procesador por separado. No se documentan despliegues con vLLM, llama.cpp ni Ollama, y el formato LoRA de PEFT no es directamente compatible con GGUF sin fusion previa.
- Latencia y throughput: no publicados. Solo se conocen los tiempos de ingenieria de la fusion (0,135 s), el guardado (20,74 s) y la recarga (1,39 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Vision OCR 2B (adaptador) | 2B (base Qwen3-VL-2B-Instruct) | 4.096 tokens de presupuesto probado | Q&A documental con citas de pagina y abstención | Apache 2.0 | Hugging Face, research preview |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | No disponible en la informacion proporcionada | VLM instructivo generalista | Apache 2.0 | Hugging Face |
| Otros modelos de document understanding de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa realmente medida es contra el propio base sin adaptador, cuyos resultados figuran en la tabla de benchmarks. No se dispone de datos de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Piloto sintetico: entrenado con 128 candidatos y evaluado con 24 casos generados por el mismo generador de tareas; no sustituye a DocVQA, InfographicVQA, evaluacion sobre escaneos reales ni evaluacion multilingue.
- No es un motor de OCR de pagina completa ni un parser de PDF; el rasterizado de PDFs debe hacerse aguas arriba en orden de pagina.
- Solo ingles: no hay soporte multilingue documentado.
- Contexto efectivo no demostrado: el prompt evaluado mas largo fue de 1.996 tokens, por lo que no hay evidencia de recuperacion con el presupuesto completo de 4.096 tokens.
- Limite de 4 paginas: no establece capacidad de recuperacion en documentos largos.
- Riesgo de alucinacion y de inyeccion de instrucciones: el autor indica que no se ha realizado una revision red team de instrucciones embebidas en documentos.
- Validacion en servidor necesaria: la validez del JSON no verifica la respuesta; la capa de servicio debe rechazar salidas que incumplan el esquema o citen paginas no suministradas, y debe validar tipo de archivo, tamano decodificado y numero de paginas.
- Calidad OCR, seguridad, derechos y servicio listo para produccion sin verificar de forma independiente segun el propio autor.
- Recuento de descargas minimo (50) y sin likes, coherente con un research preview reciente.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial en produccion queda condicionado por las advertencias del autor sobre ausencia de evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vamskrish/shamverse-vision-ocr-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Informe de paridad de fusion FP16: FOLIO-FP16-MERGE-PARITY.md (en el repositorio del modelo)
- Driver de reproduccion de la fusion: folio_merge_parity.py (en el repositorio del modelo)
- Informe de exportacion y recarga FP16: FOLIO-FP16-EXPORT-RELOAD.md (en el repositorio del modelo)
- Esquema de peticion: request.schema.json (en el repositorio del modelo)
- Esquema de respuesta: schema.json (en el repositorio del modelo)
