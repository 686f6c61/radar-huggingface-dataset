# Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-1.4-BCQ-M es una cuantización en formato BCQ-M (variante de tamaño medio del formato BCQ v3) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.4, un fine-tune sin censura del Qwen4-35B-A3B de arquitectura MoE. El desarrollo del modelo base corresponde a nokeep labs; el repositorio de Trecto solo modifica el formato de los pesos, no el modelo en sí.

El modelo base es un transformer MoE de tipo Qwen4 con atención completa y capas GDN (atención lineal), con 35B de parámetros totales y aproximadamente 3B activos por token. La versión Unbound 1.4 añade un adaptador DPO de rango 16–32 sobre las proyecciones de atención y expertos compartidos, mejorando el uso de herramientas, la generación de código a bajo esfuerzo y las respuestas cortas respecto a 1.3.

La relevancia de esta ficha reside en que BCQ no es GGUF: requiere el runtime PreonStar (`p36`) y está orientado a hardware AMD BC-250 con Vulkan. El paquete ocupa 47,3 GB en el repositorio, con 12,43 GiB de pesos residentes en GPU y una tabla PLE n-gram en host mmap de 10,13 GiB (q4) o 20,27 GiB (Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención completa y capas GDN (atención lineal); incluye MTP head |
| Parametros totales | 20.480.458.752 (metadatos Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (el benchmark de velocidad usa 2K de contexto) |
| Tipos de cuantizacion | BCQ-M: expertos enrutados a 2,836 bpw (XCOAL + escalas u8 + superescalas f16), trunk `q8r`/`q6r`, `lm_head` bucketizado (72.700 filas `q8r` + 175.620 `nf4b`), PLE n-gram en q4 o Q8_0 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | apache-2.0 (con NOTICE de nokeep y términos de atribución aplicables) |
| Formato de pesos | Safetensors (expertos por capa, trunk, head) + `bcq.json` / `bcq.q8_0.json` + PLE n-gram en `.bin` o `.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atención completa combinada con capas GDN (atención lineal) y hyper-connections. Incluye un router que selecciona expertos enrutados por capa, expertos compartidos, una tabla PLE (n-gram) para embeddings posicionales/lexicales, y un MTP head para decodificación especulativa. El fine-tune Unbound 1.4 de nokeep se construyó sobre 1.3 añadiendo un adaptador DPO de 110 MB (rango 16–32) sobre las proyecciones q/k/v/o de atención completa, `in_proj_qkv`/`in_proj_z`/`out_proj` de GDN y las proyecciones de expertos compartidos; los expertos enrutados, `lm_head`, embeddings, tablas PLE y MTP head no cambiaron.

Esta cuantización BCQ-M ejecutó el pipeline completo sobre los pesos BF16 de 1.4: los expertos enrutados se recuantizaron con GPTQ calibrado sobre las activaciones que atraviesan el trunk modificado. El trunk usa `q8r`/`q6r` y el `lm_head` está bucketizado (filas calientes en `q8r`, frías en `nf4b`), con `head.safetensors` byte-idéntico al build 1.3 BCQ-M. La tabla PLE n-gram se ofrece en dos variantes: q4 (10,13 GiB) y Q8_0 (20,27 GiB), ambas en host mmap.

## Capacidades

- Generación de texto y razonamiento en ocho idiomas (en, zh, pt, es, ja, ko, ru, ar) más multilingüe.
- Uso de herramientas (tool calling / function calling), con mejora explícita en la versión 1.4.
- Razonamiento agéntico y código multi-paso (dominio `agentic_code` evaluado en eval6).
- Matemáticas (dominio `math` evaluado en eval6).
- Modo de esfuerzo variable: nokeep reporta mejor código a bajo esfuerzo en 1.4.
- Decodificación especulativa mediante MTP head (hasta 154,2 t/s con `--mtp-draft 5 --mtp-margin 1.0` en BC-250).
- Modelo sin censura: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida.
- No dispone de capacidades de visión ni audio según la información disponible.

## Casos de uso

- Asistente de código en pipelines de CI/CD: el modelo soporta tool calling y razonamiento multi-paso, y la versión 1.4 mejora el código a bajo esfuerzo, lo que permite integrarlo como agente que ejecuta tests y aplica parches en un runner con GPU BC-250 o similar.
- Atención al cliente con moderación propia: al ser un modelo sin censura, requiere una capa de moderación externa; su soporte multilingüe (ocho idiomas) permite desplegarlo en conversaciones multi-turno en español, portugués, árabe, etc.
- Evaluación de robustez y red-teaming: útil para investigadores que necesitan un modelo que responda a prompts que los modelos alineados rechazan, con el fin de medir sesgos y riesgos de forma controlada.
- Inferencia en hardware de bajo presupuesto (AMD BC-250): con 12,43 GiB de pesos residentes en GPU y 99,3 t/s de decodificación (154,2 t/s con MTP), es viable en una placa BC-250 con Vulkan, un caso de uso poco cubierto por GGUF estándar.
- Generación de código y matemáticas en entornos aislados: los dominios `agentic_code` y `math` tienen KL bajo frente al profesor BF16 (0,0351 y 0,0458), lo que respalda su uso en tareas técnicas donde la fidelidad al modelo base importa.
- Procesamiento multilingüe en lote: la tabla PLE n-gram en host mmap permite mantener el modelo en memoria de sistema y liberar VRAM, adecuado para servidores con poca GPU y muchos idiomas.
- Investigación sobre cuantización: el repositorio documenta métricas eval6 (KL, top-1, top-5) frente al profesor BF16, lo que lo convierte en referencia para estudiar el impacto de BCQ-M en modelos MoE.

## Benchmarks y rendimiento

Calidad eval6 (tokens de turno de asistente, profesor BF16 de Unbound 1.4, top-4096, evaluador torch sin cuantización KV en runtime):

| Dominio | Tokens | BF16 PPL | BCQ-M PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,465 | 1,464 | 0,0162 | 97,74 % | 99,98 % |
| agentic_code | 10.013 | 2,481 | 2,487 | 0,0351 | 94,13 % | 99,78 % |
| math | 14.916 | 1,874 | 1,855 | 0,0458 | 95,99 % | 99,91 % |
| chat | 17.080 | 3,256 | 3,265 | 0,0587 | 92,04 % | 99,83 % |
| Todos los tokens de asistente | 47.398 | 2,359 | 2,355 | 0,0448 | 94,37 % | 99,86 % |

Comparación con el build 1.3 BCQ-M (cada uno frente a su propio profesor BF16): 1.3 obtuvo KL 0,0419, top-1 94,41 % y top-5 99,87 % en tokens de asistente; 1.4 obtiene KL 0,0448, top-1 94,37 % y top-5 99,86 %. La comprobación GPTQ independiente dio 0,1267 KLD y 89,0 % top-1. No se midieron eval6 en runtime `p36`, pass@1 ni la comprobación multilingüe del head.

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `393480d`, PLE Q8_0, 2026-12-19):

| Decodificación | Unbound 1.4 BCQ-M (1 ejecución) |
|---|---:|
| MTP off | 99,3 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 154,2 t/s |

Prefill: 904 t/s a 2K.

## Requisitos de hardware

- VRAM estimada: 12,43 GiB de pesos residentes en GPU (13.351.920.920 B) más overhead de KV cache y runtime; la tabla PLE n-gram (10,13 GiB en q4 o 20,27 GiB en Q8_0) se mapea en memoria de host, no en VRAM.
- GPU recomendadas: AMD BC-250 con Vulkan es el objetivo declarado y el único con cifras publicadas; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el requisito de 12,43 GiB de pesos residentes excede los 12 GB de una RTX 3060 de 12 GB y encaja en GPUs de 16 GB o más (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090), aunque no hay validación publicada en esas tarjetas.
- Opciones de despliegue: únicamente PreonStar (`p36`), commit `4882b3d` o posterior (head bucketizado) y `9c7d94e` o posterior para la tabla PLE Q8_0. No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que BCQ no es GGUF.
- Latencia y throughput: 99,3 t/s de decodificación sin MTP y 154,2 t/s con MTP; 904 t/s de prefill a 2K en BC-250. La medición es de una sola ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M (este) | 20,48B (metadatos Hub); ~3B activos | No disponible | KL 0,0448, top-1 94,37 % vs profesor; 99,3–154,2 t/s en BC-250 | apache-2.0 | HF, solo PreonStar |
| Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M | Mismo base 1.3 | No disponible | KL 0,0419, top-1 94,41 % vs su profesor; 99,2–100,4 t/s sin MTP | apache-2.0 | HF (archivado), solo PreonStar |
| Trecto/Qwen4-35B-A3B-BCQ-M | Qwen4-35B-A3B sin fine-tune Unbound | No disponible | No disponible | apache-2.0 | HF, solo PreonStar |
| nokeepai/Qwen4-35B-A3B-Unbound v1.4 (BF16) | 35B-A3B | No disponible | Profesor de referencia de esta cuantización | Ver NOTICE de nokeep | HF |

No hay datos publicados para comparar con modelos GGUF equivalentes en la información disponible.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza y no añade capa de seguridad; no debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación no cuantificado en la información disponible; el KL de 0,0448 frente al profesor indica fidelidad a la cuantización, no fiabilidad factual del modelo base.
- Restricción de licencia: apache-2.0, pero el NOTICE de nokeep impone términos de atribución que aplican a este build.
- Dependencia de runtime: BCQ no es GGUF y solo funciona en PreonStar (`p36`) con commits mínimos concretos; no hay soporte en ecosistemas estándar.
- Contexto máximo no documentado; las únicas cifras de velocidad son a 2K.
- La comprobación multilingüe del head y pass@1 no se han medido en este build.
- El modelo base es un fine-tune de terceros sobre Qwen4; los términos de atribución de nokeep deben respetarse en redistribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- LoRA DPO de 1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Formato BCQ: https://github.com/Trecto34/bcq-quant
- Documentación BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Build BCQ-M de 1.3: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M
- Build BCQ-S de 1.3: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ
- Build BCQ-M de Qwen4 sin fine-tune: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Web de nokeep: https://nokeep.ai
