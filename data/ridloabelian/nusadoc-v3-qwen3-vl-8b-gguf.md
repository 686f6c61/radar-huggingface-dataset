# ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf

## Resumen

NusaDoc v3.0 Multimodal GGUF es la version cuantizada en formato GGUF del modelo NusaDoc v3.0, un modelo multimodal de tipo imagen-a-texto especializado en OCR y extraccion estructurada de documentos en indonesio. Lo desarrolla el autor ridloabelian y se construye a partir del modelo base Qwen/Qwen3-VL-8B-Instruct, sobre el que se ha aplicado un LoRA de ajuste fino (ridloabelian/nusadoc-v3-qwen3-vl-8b-lora) orientado a tareas de extraccion de datos de documentos.

El repositorio distribuye dos artefactos: el modelo de lenguaje cuantizado en Q4_K_M (4,68 GB) y un proyector visual mmproj en F16 (1105,3 MB), exportados con llama.cpp release b13097. Incluye un Modelfile para Ollama y un archivo de prueba en vivo (gguf_smoke_test.json) generado con llama-mtmd-cli.

Su relevancia actual radica en que ofrece un modelo multimodal de 8.190 millones de parametros listo para ejecucion local en consumer hardware, con licencia Apache 2.0, orientado a un caso de uso muy concreto: digitalizacion y extraccion de informacion de documentos administrativos indonesios (formularios, documentos manuscritos, multiples generos documentales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-8B-Instruct) con proyector de vision mmproj |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (proyector visual mmproj) |
| Idiomas soportados | indonesio (especializado); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo de lenguaje) + GGUF mmproj (proyector de vision) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal de 8.190 millones de parametros con capacidad de procesamiento de imagen y texto. Sobre esta base se aplica un ajuste fino mediante LoRA (ridloabelian/nusadoc-v3-qwen3-vl-8b-lora) orientado a OCR y extraccion estructurada de documentos en indonesio. La exportacion final se realiza con llama.cpp release b13097, generando el modelo de lenguaje en Q4_K_M y el proyector visual en F16.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO. El modelo forma parte del suite NusaStack v2.4 y de los benchmarks NusaBench 1.0, descritos en un informe tecnico en arXiv (2612.31735). La evaluacion reportada sobre un conjunto no visto (n = 432) indica una mejora en exactitud de registro completo del 3,01% al 95,14% y en exactitud de campo del 70,91% al 99,52% tras el ajuste.

## Capacidades

- Generacion de texto multimodal a partir de imagenes de documentos (pipeline image-text-to-text).
- OCR y extraccion de datos estructurados (salida en JSON) de documentos en indonesio.
- Procesamiento de documentos manuscritos y formularios, segun la prueba en vivo incluida (test_clean__formulario_tulisan_tangan__0108).
- Extraccion de registros completos con alta exactitud de campo (99,52% reportado en evaluacion no vista).
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints y despliegue local via Ollama y llama.cpp (llama-mtmd-cli).
- No se detalla soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de formularios administrativos: el modelo extrae los campos de formularios escaneados o fotografiados y los devuelve como un objeto JSON, aprovechando su ajuste especifico en documentos indonesios y la alta exactitud de campo reportada (99,52%).
- Procesamiento de documentos manuscritos: la prueba en vivo sobre un formulario manuscrito con 100% de exactitud de campo y registro valido respalda su uso en la conversion de manuscritos a datos estructurados.
- Automatizacion de entrada de datos en back office: integrado via Ollama, permite convertir lotes de documentos en registros JSON para su carga en bases de datos o ERP, reduciendo la transcripcion manual.
- Pipelines de OCR con validacion JSON: la salida estructurada y la comprobacion de validez JSON (json_valid=1.0 en la prueba) facilitan la integracion en procesos automatizados con control de calidad.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp u Ollama y pesar 4,68 GB en Q4_K_M, es adecuado para procesar documentos sensibles sin enviarlos a la nube.
- Clasificacion y extraccion por genero documental: la evaluacion cubre 12 generos documentales, lo que lo hace util para sistemas que deben identificar el tipo de documento y extraer sus campos especificos.
- Prototipado rapido de soluciones de vision documental: el formato GGUF con Modelfile de Ollama permite poner en marcha un servicio de extraccion documental con pocos comandos.

## Benchmarks y rendimiento

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Overall Exact Record (12 generos, n = 432) | 3,01% | 95,14% |
| Field Accuracy | 70,91% | 99,52% |

Prueba en vivo con llama-mtmd-cli sobre test_clean__formulario_tulisan_tangan__0108: json_valid = 1,0; field_acc = 100,00%; exact_record_ok = 100,00%; tiempo 139,12 s.

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,68 GB para el modelo Q4_K_M mas 1105,3 MB del proyector mmproj F16 (en torno a 5,8 GB de pesos en total), mas overhead de contexto y activaciones.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPUs consumer con 8 GB o mas de VRAM.
- Cabe en consumer GPU: si, en tarjetas con al menos 8 GB de VRAM (por ejemplo, RTX 3060 8 GB en adelante), segun el tamano de los pesos.
- Opciones de despliegue: Ollama (mediante Modelfile incluido) y llama.cpp (llama-mtmd-cli con --mmproj).
- Latencia y throughput: la unica referencia es la prueba en vivo, que tardo 139,12 s en un caso de extraccion con -n 512; no se detallan throughput ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDoc v3.0 GGUF (este) | 8.190 M | no disponible | OCR/extraccion documental indonesio | Apache 2.0 | GGUF, Ollama, llama.cpp |
| Qwen/Qwen3-VL-8B-Instruct | 8.190 M | no disponible | multimodal general | no disponible en la informacion | Hugging Face |
| ridloabelian/nusadoc-v3-qwen3-vl-8b-lora | no disponible | no disponible | LoRA de ajuste documental | no disponible en la informacion | Hugging Face (adaptador) |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino esta orientado al indonesio y a documentos indonesios; el rendimiento en otros idiomas o dominios no esta documentado.
- La evaluacion reportada (n = 432) se centra en 12 generos documentales; puede no generalizar a tipos de documento fuera de ese conjunto.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La longitud de contexto no esta especificada, lo que dificulta planificar el procesamiento de documentos muy extensos o conversaciones largas.
- La cuantizacion Q4_K_M introduce una perdida de precision respecto al modelo en precision completa; conviene validar la exactitud en el dominio concreto antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct tiene sus propios terminos que deben revisarse.
- El tiempo de inferencia observado en la prueba en vivo (139,12 s para un documento) puede ser elevado para cargas de alto volumen.
- El repositorio tiene pocas descargas (478) y 0 likes, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
