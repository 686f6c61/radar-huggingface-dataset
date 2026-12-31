# Uzhi-AI/Uzhi-OCR-Luma-3.3

## Resumen

Uzhi-OCR-Luma-3.3 es un modelo vision-language de tipo image-text-to-text desarrollado por KingdomAI (优智科技) para el análisis y la conversion de documentos. Con 0,85 mil millones de parámetros en BF16 (1,7 GB en un único fichero de pesos `model.safetensors`, sin adaptadores LoRA), esta construido sobre la clase `Qwen3_5ForConditionalGeneration` de la librería transformers y se distribuye bajo licencia Apache-2.0.

La propuesta diferencial del modelo es el "1.5-Stage parsing": un pipeline que combina un modelo de layout externo (`PP-DocLayoutV4` en formato ONNX) con la inferencia del VLM en dos fases, diseñado para funcionar sobre imagenes crudas de captura física (escaneos, fotos de pantalla, iluminacion desigual, inclinacion) sin aplicar preprocesado de pixeles ni canonizacion de exportacion, tal como se documenta con las banderas `--disable-stage0-preproc` y `--disable-export-canon`.

Es relevante porque demuestra que un modelo de menos de 1.000 millones de parámetros puede alcanzar puntuaciones cercanas al 95 % en Real5-OmniDocBench (protocolo de evaluacion con cinco escenarios de degradacion sobre 6.775 imagenes) y en torno al 97 % en OmniDocBench v1.6, compitiendo en tareas de OCR estructurado y conversion de PDF a Markdown con modelos mucho mayores. El modelo soporta ingles y chino, y esta pensado para despliegue con vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en `Qwen3_5ForConditionalGeneration` (transformer), pipeline de parsing adaptativo de 1,5 etapas con layout backend `PP-DocLayoutV4` |
| Parámetros totales | 852.985.920 (0,85B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor recomendado en el comando de vLLM del autor: `--max-model-len 32768`) |
| Tipos de cuantización | No disponible (los pesos publicados están en BF16; el autor no documenta GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16, 1.706.030.528 bytes, 473 claves, 0 adaptadores LoRA), SHA-256 `baaba640defe13a0569b6344ef52284804b26c86fb104045dcf091d90d22ed6d` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de los vision-language models tipo Qwen 3.5, con un codificador de imagen acoplado a un decodificador de lenguaje de 0,85B parámetros. El autor describe un pipeline de "1.5 etapas" en el que la deteccion de layout se delega en un modelo externo `PP-DocLayoutV4` (ejecutado en ONNX Runtime) y la etapa 1 corre sobre el VLM, usando un modo adaptativo (`--pipeline-mode adaptive_1p5`). La decodificacion puede ejecutarse con decodificacion por lotes invariante (`VLLM_BATCH_INVARIANT=1`) para garantizar reproduccion determinista bit a bit.

El entrenamiento se ha realizado de forma nativa sobre imagenes crudas, con toda la etapa 0 de preprocesado deshabilitada (`uvdoc`, `uzhi_physrect`, `optical_deskew` y `flat_field_shadow_restore` desactivados) y sin canonizacion de exportacion. El autor declara cero solapamiento con los conjuntos de evaluacion: 0 de 1.688 muestras coincidentes entre OmniDocBench y Real5-OmniDocBench respecto a los corpus de entrenamiento. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Conversion de documentos a Markdown estructurado, con parseo de tablas, formulas y orden de lectura.
- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos crudas, sin preprocesado de imagen.
- Robustez a las cinco degradaciones de Real5-OmniDocBench: escaneo, deformacion geometrica, fotografia de pantalla, iluminacion desigual e inclinacion.
- Extraccion de estructura de tablas (metrica TEDS de referencia).
- Reconocimiento de formulas matematicas en documentos (metrica CDM de referencia).
- Deteccion de orden de lectura de paginas complejas.
- Soporte conversacional (`pipeline_tag: image-text-to-text`).
- Integracion con endpoints compatibles con OpenAI mediante vLLM.
- Idiomas: ingles y chino.
- No se documenta soporte de tool calling, function calling, agentes, audio ni vision general (más alla de OCR de documentos).

## Casos de uso

- Digitalizacion masiva de archivos escaneados: el modelo procesa imagenes de documentos directamente, sin etapa de preprocesado, y las convierte a Markdown con tablas y formulas preservadas, lo que simplifica pipelines de digitalizacion donde la calidad de captura es heterogenea.
- Conversion de PDF fotografiado a Markdown: con robustez medida de 94,92 % en escenario de fotografia de pantalla, es adecuado para usuarios que capturan documentos con el movil y necesitan una transcripcion estructurada.
- Extraccion de tablas financieras y tecnicas: la metrica TEDS de 93,70 de media en Real5 indica que puede emplearse para extraer tablas de informes y facturas en pipelines de ingestion de datos.
- Procesamiento de articulos cientificos con formulas: la metrica CDM de 94,22 permite extraer formulas LaTeX de papers escaneados o fotografiados.
- Orquestacion en pipelines de datos con vLLM: el modelo se sirve con `vllm serve` en modo API compatible con OpenAI, lo que permite integrarlo en arquitecturas existentes de procesamiento de documentos sin adaptadores propietarios.
- Evaluacion y benchmarking reproducible: el autor publica scripts de evaluacion (`scripts/eval_real5.py`) y una configuracion de despliegue vLLM determinista, adecuada para equipos que necesitan verificar el rendimiento de un OCR antes de adoptarlo en produccion.
- Procesamiento de documentos en entornos con recursos limitados: con 0,85B parámetros y 1,7 GB en BF16, es viable en GPUs de consumo para cargas por lotes, algo relevante para startups o equipos con presupuesto de hardware reducido.
- Busqueda y recuperacion en corpus documentales en ingles y chino: la conversion a Markdown estructurado facilita la indexacion posterior en motores de busqueda o RAG.

## Benchmarks y rendimiento

Resultados declarados en Real5-OmniDocBench (protocolo equipado con cinco escenarios, 1.355 paginas por escenario, 6.775 imagenes en total, sin preprocesado de imagen ni canonizacion de exportacion, evaluador oficial OmniDocBench v1.5):

| Escenario (n=1.355 cada uno) | Overall↑ | Text Edit↓ | Formula CDM↑ | Table TEDS↑ | Reading Order Edit↓ |
|---|---:|---:|---:|---:|---:|
| Scanning | 95,20 | 0,0304 | 94,44 | 94,18 | 0,0331 |
| Warping | 94,71 | 0,0285 | 93,62 | 93,37 | 0,0326 |
| Screen-Photography | 94,92 | 0,0339 | 94,74 | 93,41 | 0,0366 |
| Illumination | 95,15 | 0,0293 | 94,38 | 93,98 | 0,0325 |
| Skew | 94,97 | 0,0261 | 93,93 | 93,57 | 0,0302 |
| Macro-5 | 94,99 | 0,0296 | 94,22 | 93,70 | 0,0330 |

Datos adicionales declarados:

- OmniDocBench v1.6 (evaluacion de comprobacion, imagen cruda): 97,27 % global (1.651/1.651, sin errores).
- Uzhi-OCR-Luma-3.1 (version anterior): 97,52 % en OmniDocBench v1.6 y 94,15 % en Real5-OmniDocBench.

No se comparan en la model card resultados con modelos de la competencia.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,7 GB para los pesos BF16 mas el coste del codificador de imagen y la cache KV. Para servir con vLLM y contexto de 32.768 tokens se recomienda prever entre 4 y 8 GB de VRAM adicionales segun el tamaño de lote.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en produccion con vLLM y decodificacion por lotes invariante. Compatible con el backend de atencion FlashAttention.
- GPU de consumo: dado el tamaño de 0,85B, cabe fisicamente en GPU de consumo como RTX 4090 o RTX 3090; el autor no publica pruebas especificas de latencia o throughput en estas tarjetas.
- Opciones de despliegue: vLLM 0.17.1 (comando documentado por el autor), transformers con `trust_remote_code`. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Dependencias del pipeline: ONNX Runtime (para `PP-DocLayoutV4`), OpenCV (`cv2`) y `pdflatex` (para formulas), que deben estar presentes en el entorno de ejecucion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en OmniDocBench | Licencia | Disponibilidad en HF |
|---|---|---|---|---|---|
| Uzhi-OCR-Luma-3.3 | 0,85B | 32.768 tokens | 97,27 % (v1.6) / 94,99 % (Real5) | Apache-2.0 | Si (`Uzhi-AI/Uzhi-OCR-Luma-3.3`) |
| Uzhi-OCR-Luma-3.1 | No disponible | No disponible | 97,52 % (v1.6) / 94,15 % (Real5) | Cuando menos en HF, disponible como versión previa | Si (`Uzhi-AI/Uzhi-OCR-Luma-3.1`) |
| Uzhi-OCR-Luma-3.2 | No disponible | No disponible | No disponible | No disponible | Si (`Uzhi-AI/Uzhi-OCR-Luma-3.2`) |
| Otros modelos OCR-VLM de tamaño similar | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

No se proporcionan en la model card datos comparativos frente a otros modelos de la competencia (PaddleOCR, GOT-OCR, MinerU, Monkey OCR, etc.), por lo que no se puede establecer una comparativa de rendimiento cruzada.

## Limitaciones y advertencias

- Solo se declaran capacidades en ingles y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas, y los casos de uso en producción deben restringirse a esos dos idiomas o validarse antes.
- El modelo esta especializado en documentos; no es un VLM generalista para descripcion de imagenes, VQA abierta o generacion de texto libre.
- El pipeline de 1,5 etapas depende de un modelo externo (`PP-DocLayoutV4` en ONNX) y de utilidades del SDK `uzhi-ocr-luma` en version v3.2.5; la reproducibilidad de los benchmarks requiere esas dependencias exactas (`commit 292506e`), ademas de ONNX Runtime, OpenCV y `pdflatex`.
- Los resultados de Real5-OmniDocBench se han obtenido con un protocolo experimental muy especifico (sin preprocesado, sin canonizacion de exportacion). Esos numeros no son directamente comparables con los que publican otros autores bajo protocolos distintos.
- No se documentan sesgos conocidos ni tasas de alucinacion en la model card; como todo VLM, existe riesgo de alucinacion en la transcripcion de tablas y formulas, especialmente con imagenes degradadas.
- El modelo no esta acompañado de pesos cuantizados ni de integracion con llama.cpp/Ollama, lo que limita el despliegue sin GPU fuera de entornos con ONNX Runtime.
- El modelo se publica con 0 descargas y 0 likes en el momento de la ficha; su madurez en produccion y la comunidad de usuarios es muy reducida, por lo que conviene validar exhaustivamente antes de adoptarlo en entornos criticos.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricciones, no se documentan datos de entrenamiento ni su procedencia, lo que puede ser relevante para la evaluacion de riesgo legal en empresas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.3
- Repositorio de la organizacion en GitHub: https://github.com/Uzhi-AI
- SDK y scripts de evaluacion (`uzhi-ocr-luma` v3.2.5): https://github.com/Uzhi-AI/uzhi-ocr-luma
- Version anterior 3.1: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.1
- Version anterior 3.2: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.2
