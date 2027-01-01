# Trinity-Inference/GLM-OCR-UD-MXFP4-GPTQ

## Resumen

GLM-OCR-UD-MXFP4-GPTQ es una cuantización de precisión mixta en formato OCP MXFP4 del modelo vision-language zai-org/GLM-OCR, publicada por Trinity-Inference. El checkpoint emplea el formato estándar `compressed-tensors` con safetensors, cuantiza 145 capas lineales tanto del codificador de visión CogViT como del decodificador de lenguaje GLM y mantiene 86 tensores sensibles en BF16. El resultado ocupa 1.556,2 MiB frente a los 2.527,8 MiB del modelo BF16 original, una compresión del 38,4 % (1,62x).

El problema que resuelve es la pérdida de precisión típica de las cuantizaciones 4-bit rápidas (round-to-nearest minmax) en modelos OCR pequeños: en lugar de una cuantización sin datos, aplica compensación GPTQ con Hessiano en `float64` sobre cada matriz MXFP4, reduciendo el error ponderado por Hessiano del 9,75 % (RTN) al 3,80 % (GPTQ). Según la model card, el resultado iguala o mejora ligeramente la precisión del BF16 original (CER micro del 4,813 % frente al 4,832 %) y acelera la inferencia en vLLM sobre RTX 5090.

Es relevante porque permite desplegar un modelo OCR de documentos con más de 1,5 GB en GPU de consumo con mayor rendimiento que el original sin cuantizar, y porque es compatible de forma nativa con vLLM (kernel `MarlinMxFp4LinearKernel`, verificado en vLLM 0.36.0) y con SGLang. La model card indica además que está destinado al sector `image-to-text`, con soporte declarado de inglés, chino y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model: codificador de visión CogViT + decodificador de lenguaje GLM, con cuantización mixta OCP MXFP4 (`mxfp4-pack-quantized`, grupo 32) y 86 tensores protegidos en BF16 |
| Parametros totales | No disponible en la información proporcionada (el recuento de parámetros del repo figura como no verificado) |
| Parametros activos | No aplica (no se describe arquitectura MoE) |
| Longitud de contexto | No disponible como dato de arquitectura; el ejemplo de despliegue en vLLM usa `--max-model-len 8192` |
| Tipos de cuantizacion | MXFP4 con GPTQ de compensación Hessiana (`float64`), `weight_packed` (E2M1 empaquetado en `uint8`) + `weight_scale` (E8M0 en `uint8`), activaciones en BF16 (pesos cuantizados solo, `input_activations = null`); 145 capas cuantizadas y 86 tensores en BF16 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | MIT |
| Formato de pesos | `compressed-tensors` en safetensors (`model.safetensors`, 1.631.825.112 bytes) |

## Arquitectura y entrenamiento

El checkpoint deriva de zai-org/GLM-OCR, un modelo de visión-lenguaje orientado a OCR y análisis de documentos, con un codificador visual CogViT y un decodificador de lenguaje GLM. La cuantización cubre 145 capas lineales repartidas entre el codificador de visión y el decodificador de lenguaje, manteniendo atómicos los grupos lineales fusionados que emplean vLLM y SGLang (`qkv_proj`, `gate_up_proj`). Quedan en BF16, byte a byte idénticos al modelo original, los bloques de visión sensibles a valores atípicos, el patch merger, los embeddings, `lm_head` y la capa MTP.

La innovación técnica principal es la compensación GPTQ en doble precisión: cada matriz MXFP4 se resuelve contra su covarianza de activaciones completa (`H = X^T X` acumulada en `float64`), desplazando el error de redondeo hacia columnas correlacionadas dentro de la misma capa. La resolución de Cholesky en `float64` se mantiene exacta (residuo máximo 4,3e-16, sin fallbacks) incluso en bloques de visión con valores atípicos de canal superiores a 4.000x. La model card no proporciona detalles sobre datos de entrenamiento del modelo base (número de tokens, composición del dataset ni fases de RLHF o DPO); el proceso de cuantización sí se describe como calibrado y validado sobre un conjunto held-out de 252 imágenes (8 suites) disjunto de los datos de calibración y validación.

## Capacidades

- Extracción de texto en imágenes (OCR) en inglés y chino, además de lectura multilingüe.
- Análisis de documentos: prosa densa, tablas, fórmulas LaTeX y listados de código o terminales.
- Reconocimiento sobre fotografías reales de pantallas, con ruido y degradación.
- Preservación de indentación en código (92,7 % frente al 90,3 % del BF16 en la suite `kvm_code_term`).
- Salida de texto a partir de imagen (`image-to-text`), con tasa de terminación EOS del 100,0 % en el benchmark held-out.
- Compatibilidad nativa con los servidores vLLM y SGLang en formato `compressed-tensors`.
- No se describen en la información disponible capacidades de tool calling, function calling, agentes ni modo de pensamiento.

## Casos de uso

- Digitalización masiva de archivos: el modelo procesa lotes de imágenes de documentos con un throughput medido de 20,4 imágenes/s en batch de 16 sobre RTX 5090, adecuado para pipelines de conversión de PDF e imágenes a texto indexable.
- Extracción de tablas para inteligencia empresarial: la suite de tablas (`doc_table`) obtiene un CER del 7,48 % en esta cuantización, por lo que el modelo puede alimentar pipelines de extracción de tablas fiscales, inventarios o informes con revisión posterior.
- Conversión de fórmulas matemáticas a LaTeX: la suite `doc_formula` alcanza un CER del 26,64 % (ligeramente mejor que el 27,38 % del BF16), de modo que el modelo es utilizable como primer paso de transcripción de apuntes científicos o libros técnicos con validación humana.
- Captura de código desde capturas de pantalla o terminales: con un CER del 0,76 % y preservación de indentación del 92,7 %, sirve para reconstruir snippets de código de tutoriales o grabaciones antes de ejecutarlos o versionarlos.
- Extracción de texto de fotografías de pantallas en movilidad: la suite `real5_screen` obtiene un CER del 9,79 %, lo que permite digitalizar carteles, tickets o presentaciones fotografiados con el móvil.
- Procesamiento de documentos degradados o con ruido: la suite `stress_degraded` obtiene un CER del 0,60 %, útil para escaneos de baja calidad o con artefactos de compresión.
- Despliegue en servidores de inferencia con GPU de consumo: al ocupar 1,556,2 MiB en safetensors y validarse en vLLM 0.36.0, encaja en entornos con 24 GB o menos de VRAM para OCR como servicio de baja latencia (p50 de 74,9 ms en stream único).

## Benchmarks y rendimiento

Datos de la model card, evaluados en vLLM 0.36.0 (`dtype=bfloat16`, `MarlinMxFp4LinearKernel`, temperatura 0,0) sobre 252 imágenes held-out, RTX 5090:

| Checkpoint | Tamano de pesos | CER micro | NED macro | Delta vs BF16 (IC 95 % / p95) | EOS | Batched (bs=16) | Stream unico (bs=1) |
|---|---:|---:|---:|---|---:|---:|---:|
| Upstream BF16 | 2.527,8 MiB | 4,832 % | 6,116 % | Referencia | 99,6 % | 2.846 tok/s (16,3 img/s) | 91,2 ms p50 (646 tok/s) |
| UD-MXFP4-GPTQ (este checkpoint) | 1.556,2 MiB | 4,813 % | 6,130 % | -0,018 pp [-0,170, +0,105] / +0,088 | 100,0 % | 3.561 tok/s (20,4 img/s, +25 %) | 74,9 ms p50 (765 tok/s, -18 %) |

Desglose por suite (CER micro, BF16 frente a cuantizado):

| Suite | Imagenes | BF16 (2.528 MiB) | UD-MXFP4-GPTQ (1.556 MiB) |
|---|---:|---:|---:|
| Prosa documental (`doc_text`) | 45 | 7,64 % | 7,43 % |
| Tablas (`doc_table`) | 30 | 7,13 % | 7,48 % |
| Formulas LaTeX (`doc_formula`) | 35 | 27,38 % | 26,64 % |
| Fotos de pantalla (`real5_screen`) | 30 | 9,85 % | 9,79 % |
| Codigo y terminales (`kvm_code_term`) | 40 | 0,79 % (90,3 % indent) | 0,76 % (92,7 % indent) |
| Diapositivas de examen (`kvm_exam_slide`) | 30 | 0,63 % | 0,65 % |
| Texto degradado (`stress_degraded`) | 30 | 0,62 % | 0,60 % |
| Alucinaciones en blanco/ruido | 12 | 2/12 | 2/12 |

No se han publicado otros benchmarks comparativos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 1.556,2 MiB (aproximadamente 1,52 GB), por lo que la inferencia cabe holgadamente en GPU de consumo con 8 GB o más, considerando el contexto (`--max-model-len 8192`) y los buffers de activación.
- GPU recomendadas: la model card reporta pruebas en RTX 5090. Dado el tamaño del modelo, se espera que funcione en RTX 4090, RTX 3090, L40S, A100 y H100, aunque no se publican mediciones en esas tarjetas.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 8 GB de VRAM según el tamaño del checkpoint; los datos de rendimiento solo están disponibles para RTX 5090.
- Opciones de despliegue: vLLM 0.36.0 con `--dtype bfloat16` (kernel `MarlinMxFp4LinearKernel`) y SGLang; el repositorio hermano GGUF (`Trinity-Inference/GLM-OCR-UD-MXFP4-Q6-GPTQ-GGUF`) ofrece una variante para llama.cpp con soporte de CPU (`CPU_REPACK`).
- Latencia y throughput: en RTX 5090 y vLLM, 3.561 tok/s (20,4 imagenes/s) en batch de 16 y 74,9 ms p50 (765 tok/s) en stream único; no hay datos para otras GPU.
- Nota de ejecución: la model card advierte de que, al ser `input_activations = null` (pesos cuantizados solo), vLLM ejecuta las activaciones en BF16.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Contexto | Precisión OCR (CER micro) | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zai-org/GLM-OCR (BF16, base) | 2.527,8 MiB | no disponible (ejemplo vLLM con 8192) | 4,832 % (held-out de 252 imágenes) | 2.846 tok/s en batch 16; 91,2 ms p50 en RTX 5090 | MIT | Hugging Face |
| Trinity-Inference/GLM-OCR-UD-MXFP4-GPTQ (este) | 1.556,2 MiB | no disponible (ejemplo vLLM con 8192) | 4,813 % (mismo conjunto) | 3.561 tok/s en batch 16; 74,9 ms p50 en RTX 5090 | MIT | Hugging Face |
| Trinity-Inference/GLM-OCR-UD-MXFP4-Q6-GPTQ-GGUF (hermano) | 855,7 MiB | no disponible | no disponible | no disponible | MIT | Hugging Face |

No hay otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación concreto: en el benchmark held-out, 2 de 12 imágenes en blanco o ruido produjeron texto alucinado, tanto en BF16 como en la cuantización; conviene filtrar o validar entradas sin contenido.
- La extracción de fórmulas LaTeX es la suite de peor rendimiento (CER del 26,64 % en el cuantizado), muy por encima del resto de tareas; requiere revisión humana o una segunda pasada.
- La cuantización degrada ligeramente la suite de tablas (CER 7,48 % frente al 7,13 % del BF16), aunque el delta global del micro CER es favorable y estadísticamente dentro del umbral p95 de +0,50 pp.
- La model card indica que el recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización es solo de pesos (`input_activations = null`), con activaciones en BF16; no se beneficia de kernels de cuantización de activaciones.
- El modelo base declara inglés, chino y multilingüe, sin lista detallada de idiomas ni evaluación por idioma; no se garantiza el rendimiento en castellano.
- La presión de precisión de MXFP4 (7 niveles E2M1 positivos por escala E8M0 compartida de grupo 32) se mitiga con GPTQ y protecciones BF16, pero los bloques de visión con valores atípicos superiores a 4.000x siguen siendo la zona más sensible.
- Compatibilidad verificada en vLLM 0.36.0 y con SGLang; no hay datos sobre otras versiones o motores de inferencia.
- Licencia MIT en el checkpoint y en las etiquetas del repo; verificar la licencia y los términos del modelo base zai-org/GLM-OCR antes de uso comercial en producción.

## Enlaces

- Checkpoint: https://huggingface.co/Trinity-Inference/GLM-OCR-UD-MXFP4-GPTQ
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Repositorio hermano GGUF: https://huggingface.co/Trinity-Inference/GLM-OCR-UD-MXFP4-Q6-GPTQ-GGUF
- Documentación de `compressed-tensors` (formato MXFP4): no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
