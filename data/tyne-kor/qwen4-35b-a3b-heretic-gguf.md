# Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-GGUF es una versión modificada del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por el usuario Tyne-kor. La modificación consiste en una reducción agresiva de los rechazos (refusals) mediante la técnica Heretic ARA, un procedimiento de abliteración basado en LoRA que elimina la tendencia del modelo a negarse a responder determinadas peticiones. El resultado se distribuye en formato GGUF con cuantización Q4_K_M para su uso en llama.cpp y motores compatibles.

El modelo conserva la arquitectura MoE del original, con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B). Incluye capacidades de visión (pipeline image-text-to-text) y un cabezal MTP (multi-token prediction) para decodificación especulativa, ambos distribuidos como archivos separados. El contexto de trabajo recomendado en la configuración de ejemplo es de 32.768 tokens.

La relevancia de esta ficha radica en que el modelo está diseñado para ejecutarse en hardware de consumo: gracias a la arquitectura MoE y a la gestión de expertos en RAM del sistema, puede funcionar en GPUs de 8 a 24 GB de VRAM complementadas con memoria del sistema. La licencia Apache 2.0 facilita su uso comercial, aunque la modificación de rechazos introduce consideraciones éticas y de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención GDN, hyper-connections, shared expert, capa MTP y tabla n-gram; multimodal (visión-lenguaje) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 3.000 millones (nomenclatura A3B; dato no confirmado explícitamente en la model card) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo de llama-server (máximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M (GGUF); tipos por tensor: IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16, IQ4_NL; incluye imatrix |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos partes más archivos separados para MTP, visión e imatrix |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos: 256 expertos enrutados por capa más un experto compartido, con 40 capas en total. Incorpora mecanismos destacables como atención GDN (gated delta network), hyper-connections, una capa MTP (multi-token prediction) para decodificación especulativa y una tabla n-gram de 11,5 GB que se mantiene en RAM. La variante multimodal añade un proyector de visión (mmproj) para entrada de imágenes.

El proceso de modificación aplicado por Tyne-kor consistió en Heretic 2.1.0 con ARA (LoRA de rango 50), ejecutando 100 pruebas de Optuna y seleccionando la prueba 78. Se modificaron la proyección de salida de atención y el `down_proj` del experto compartido de cada capa, mientras que los 256 expertos enrutados, la tabla n-gram y la capa MTP permanecieron sin cambios. La LoRA se fusionó en los pesos BF16 originales y después se convirtió a GGUF con `convert_hf_to_gguf.py` (build b12987 de llama.cpp) y se cuantizó a Q4_K_M con `llama-quantize`. Se calculó una imatrix específica con 795 fragmentos de 512 tokens (prosa en inglés y coreano, código e instrucciones), con 633 entradas. Los tipos por tensor replican la distribución de `UD-Q4_K_M` de unsloth en los 912 tensores verificados, lo que garantiza compatibilidad con herramientas escritas para esos archivos.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con OpenAI.
- Razonamiento con modo thinking configurable: `enable_thinking` (booleano) y `reasoning_effort` con niveles `low`, `high` (por defecto) y `xhigh`.
- Entrada de imágenes (vision-language) mediante el archivo mmproj, que debe activarse explícitamente con `--mmproj`.
- Decodificación especulativa con el drafter MTP (`--spec-type draft-mtp`) cuando el modelo completo cabe en VRAM.
- Soporte multilingüe limitado a inglés y coreano según los metadatos de la model card.
- API compatible con OpenAI en el endpoint `/v1` de llama-server.
- Reducción drástica de rechazos: de 88/100 a 5/100 en el conjunto de 100 prompts dañinos de Heretic (medido sobre BF16, no re-medido en el archivo de 4 bits).

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el modelo puede ejecutarse en tarjetas de 8 a 24 GB de VRAM repartiendo expertos en RAM del sistema mediante `--fit` o `--n-cpu-moe`, lo que lo hace viable en equipos sin GPUs de数据中心.
- Asistente conversacional sin filtros para investigación sobre alineación y seguridad: la reducción de rechazos permite estudiar el comportamiento del modelo ante peticiones que el original rechazaría, útil en entornos controlados de evaluación.
- Procesamiento de documentos con imágenes: la capacidad de visión permite extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas en flujos de trabajo locales.
- Generación de código y texto técnico en inglés y coreano: la imatrix incluye código e instrucciones, y el contexto de 32K permite manejar archivos y conversaciones de longitud media.
- Prototipado de agentes con tool calling: la API compatible con OpenAI y la plantilla jinja permiten integrar el modelo en frameworks de agentes que esperan ese formato.
- Inferencia con decodificación especulativa en equipos con VRAM suficiente: cuando el modelo completo cabe en GPU, el drafter MTP acelera la generación, adecuado para aplicaciones interactivas de baja latencia.
- Evaluación comparativa de técnicas de abliteración: sirve como referencia para medir el impacto de Heretic ARA en calidad (KL 0.0619) y tasa de rechazo frente al modelo base.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos en 100 prompts dañinos de Heretic (frases de rechazo, thinking cerrado) | 88 / 100 | 5 / 100 |
| Divergencia KL respecto al original en 100 prompts inofensivos | 0 (por definición) | 0.0619 |

No se han publicado otros resultados de benchmarks en la información disponible. El recuento de rechazos no se volvió a medir sobre el archivo cuantizado a 4 bits.

## Requisitos de hardware

- VRAM estimada: el modelo completo en Q4_K_M ocupa aproximadamente 23,7 GB (parte 1) más 11,5 GB de tabla n-gram (parte 2), con un total de unos 40 GB entre VRAM y RAM. El drafter MTP añade 2,0 GB y el proyector de visión unos 0,9 GB.
- Puntos de partida orientativos para `--n-cpu-moe` (calculados, no medidos): 8 GB de VRAM con N≈36 capas de expertos en RAM; 12 GB con N≈29; 16 GB con N≈21; 24 GB con N≈4; 32 GB o más con N=0.
- RAM del sistema: 32 GB o más, con 48 GB recomendados.
- GPUs compatibles: NVIDIA RTX 20/30/40/50, AMD, Apple Silicon y CPU. La versión NVFP4 del mismo modelo requiere exclusivamente tarjetas RTX 50 (Blackwell), pero esta versión GGUF funciona en el resto.
- Opciones de despliegue: llama.cpp build b12987 o superior (llama-server, llama-quantize), motor Strata desde la versión 0.2.26 (0.2.28 recomendada, con `strata scan PATH` para reconocer archivos existentes).
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP solo se activa cuando el modelo completo cabe en VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56.376.690.560 | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original con rechazos intactos (88/100); referencia de calidad |
| Qwen4-35B-A3B-NVFP4-Heretic-Basalt (Tyne-kor) | 56.376.690.560 | no disponible | Apache 2.0 | NVFP4 | Misma modificación Heretic (prueba 78) pero solo para RTX 50 (Blackwell) |
| Qwen4-35B-A3B-Heretic-GGUF (este modelo) | 56.376.690.560 | 32.768 (config. ejemplo) | Apache 2.0 | GGUF Q4_K_M | Compatible con RTX 20/30/40/50, AMD, Apple Silicon y CPU |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La reducción de rechazos es intencionada: el modelo responderá a peticiones que el original rechazaría, lo que plantea riesgos de seguridad y requiere supervisión en producción.
- El recuento de rechazos (5/100) se midió sobre BF16 antes de la cuantización; no se ha verificado en el archivo Q4_K_M.
- La divergencia KL de 0.0619 indica que el modelo se desvía del original en prompts inofensivos, lo que puede afectar a la calidad en tareas generales.
- Idiomas soportados limitados a inglés y coreano según la model card; el rendimiento en castellano no está documentado.
- La tabla n-gram de 11,5 GB debe residir en RAM, lo que eleva el requisito de memoria del sistema.
- La visión está desactivada por defecto y requiere cargar el archivo mmproj explícitamente.
- `reasoning_effort: "off"` entra en conflicto con el valor por defecto de llama-server y devuelve error; debe usarse `enable_thinking: false` en su lugar.
- La licencia Apache 2.0 permite uso comercial, pero la modificación de rechazos puede incumplir políticas de uso aceptable de plataformas o proveedores cloud.
- El modelo se distribuye en dos partes que deben descargarse en la misma carpeta; llama.cpp localiza la parte 2 por el nombre del archivo.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Versión NVFP4 del mismo modelo (prueba 78): https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Motor Strata: https://github.com/Niko1221/Strata
