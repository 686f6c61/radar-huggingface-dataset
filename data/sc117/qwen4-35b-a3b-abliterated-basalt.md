# SC117/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es una variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B-Basalt, publicado por el usuario SC117 en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, construido sobre la base Qwen/Qwen4-35B-A3B y que incorpora ademas vision, una tabla PLE de 20.500 millones de parametros en cuantizacion IQ4_NL y decodificacion especulativa MTP (RadixArk DFlash 2). El modelo acepta entradas de imagen y texto (pipeline image-text-to-text).

La modificacion principal consiste en una "abliteracion" mediante transplante de tensores nativo en formato BASALTMF v2, aplicada in-place sobre los pesos del modelo base. Segun la model card, solo se modifican los 78 escritores del flujo residual en las capas L8-L33 (52 matrices dense_i8 y 6.656 expertos enrutados en down_proj y s_down en NVFP4), mientras que el resto de secciones y capas permanecen byte-identicas. El objetivo es eliminar los rechazos y la censura del modelo original para tareas de red-teaming y generacion sin restricciones.

El modelo es relevante ahora por su enfoque tecnico poco habitual: cuantizacion nativa NVFP4, dependencia exclusiva de hardware NVIDIA Blackwell (sm_120/sm_121, RTX 50-series), licencia Apache 2.0 y un volumen de descargas superior a 550.000 en pocos dias desde su publicacion. Su biblioteca de ejecucion propia (basalt) y su formato de pesos no estandar lo alejan de los flujos convencionales de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con vision y MTP; biblioteca basalt |
| Parametros totales | 35B (aproximado, segun denominacion) |
| Parametros activos | 3B (aproximado, segun denominacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 nativo (v0.7.1), MXFP8 (v0.7.2); tabla PLE en IQ4_NL; variantes GGUF en repositorios asociados |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | BASALTMF v2 (formato propietario de la libreria basalt); GGUF en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B parametros totales y 3B activos, e incorpora componentes adicionales: un modulo de vision, una tabla PLE (probablemente "per-layer embeddings") de 20.500 millones de parametros cuantizada en IQ4_NL y un cabezal MTP (multi-token prediction) para decodificacion especulativa, descrito como RadixArk DFlash 2. La model card menciona que el modelo base jesdga/Qwen4-35B-A3B-Basalt fue sincronizado el 2026-12-07 (commit 9d50f2fa) actualizando unicamente el drafter MTP: 23 tensores mtp/dense, 256 expertos Q2_0 en mtp/experts y 6 tensores mtp.* en hc_fp8.

La abliteracion se realiza mediante un "tensor transplant" in-place con la receta Rank-2 P3 partiendo de pesos BF16 sin perdida. Solo se modifican 78 escritores del flujo residual en las capas L8-L33: 52 matrices dense_i8 y 6.656 expertos enrutados en down_proj y s_down en NVFP4. Las 14 capas de expertos no objetivo (L0-L7 y L34-L39), las proyecciones gate_proj, up_proj, s_gate y s_up, y los ceros de cola permanecen byte-identicos. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales sobre la ablacion.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen4-35B-A3B base, con modo de razonamiento segun la etiqueta "reasoning".
- Procesamiento de imagen y texto: pipeline image-text-to-text, admite entrada multimodal.
- Generacion sin censura: la abliteracion elimina los rechazos del modelo original, orientado a red-teaming.
- Decodificacion especulativa MTP: cabezal multi-token prediction para acelerar la inferencia.
- Capacidades multilingues: ingles y chino (en, zh) segun la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve como generador de contenido sin restricciones para probar filtros, clasificadores y salvaguardas de otros sistemas, aprovechando su naturaleza abliterated.
- Investigacion sobre alineacion: permite estudiar que comportamientos emergen al eliminar los mecanismos de rechazo, comparando respuestas contra el modelo base sin ablacionar.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas sin rechazos, aunque con supervision humana obligatoria.
- Analisis de imagenes en entornos controlados: al ser image-text-to-text, permite describir o extraer informacion de imagenes en pipelines internos de investigacion.
- Despliegue en hardware Blackwell: con cuantizacion NVFP4 nativa, se puede ejecutar en GPUs RTX 50-series para prototipos locales de alto rendimiento.
- Pruebas de robustez de guardarrailes: generar prompts adversariales y respuestas para auditar sistemas de moderacion en produccion.
- Benchmarking de cuantizacion: comparar el rendimiento de NVFP4 frente a MXFP8 y las variantes GGUF en tareas de razonamiento multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 146,7 GB en formato nativo; la variante GSQ-RCO-GGUF se anuncia para 12-16 GB de VRAM.
- GPU recomendadas: exclusivamente NVIDIA Blackwell (sm_120 / sm_121, RTX 50-series) para el formato nativo; la libreria basalt rechaza arquitecturas anteriores al arranque.
- Cabe en consumer GPU: si, en GPUs RTX 50-series con suficiente VRAM para el formato nativo; para RTX 40/30-series, AMD o Apple Silicon deben usarse los repositorios GGUF asociados (UD-GGUF con 8 niveles y LoRA Rank-2, o GSQ-RCO-GGUF).
- Opciones de despliegue: libreria basalt (v0.7.1+ para NVFP4, v0.7.2+ para MXFP8); llama.cpp u Ollama a traves de las variantes GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, requiere Blackwell para formato nativo |
| jesdga/Qwen4-35B-A3B-Basalt (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido sin censura: al ser abliterated, el modelo puede generar contenido ofensivo, ilegal o danino; requiere supervision humana y no deberia exponerse directamente a usuarios finales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el proceso de ablacion puede degradar la coherencia en tareas factuales.
- Dependencia de hardware: el formato nativo solo funciona en NVIDIA Blackwell; en otras arquitecturas es obligatorio usar las variantes GGUF.
- Formato propietario: los pesos en BASALTMF v2 requieren la libreria basalt, lo que limita la portabilidad frente a safetensors o GGUF estandar.
- Idiomas limitados: solo ingles y chino; el rendimiento en castellano no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- Contexto desconocido: no se especifica la longitud de ventana, lo que impide planificar cargas de contexto largo.
- Trazabilidad de la ablacion: la model card detalla que solo se modifican ciertas capas, pero no se aportan metricas de degradacion respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante UD-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt/blob/main/README.zh-CN.md
