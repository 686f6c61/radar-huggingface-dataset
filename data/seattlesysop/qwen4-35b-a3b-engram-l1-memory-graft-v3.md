# SeattleSysop/Qwen4-35B-A3B-Engram-L1-Memory-Graft-V3

## Resumen

Qwen4-35B-A3B-Engram-L1-Memory-Graft-V3 es un parche de pesos publicado por el usuario SeattleSysop que implementa lo que el autor denomina un "injerto de memoria condicional" (conditional-memory graft) sobre el modelo base Qwen/Qwen4-35B-A3B. En lugar de reentrenar el modelo, el injerto añade una tabla de memoria n-grama Engram de nivel 1 procedente de DeepSeek-V4.1-Flash-1214 (384.006.168 filas en IQ4_NL) y la conecta a la corriente residual mHC dominante de la capa 1 de Qwen4 mediante un adaptador ligero clave/valor con compuerta sigmoide de ReLU desplazada.

El artefacto principal ocupa 48,04 MiB en formato safetensors (0,1 GB de repositorio) y añade 62,7 MiB de VRAM en inferencia, sin modificar los pesos nativos de Qwen4 ni duplicar en disco la tabla donante cuando se lee directamente de un paquete `.basalt` de DeepSeek-V4.1. La relevancia es práctica: permite inyectar memoria factual externa en un MoE de 35B con un coste de memoria mínimo y un conmutador exacto (`alpha = 0.0` produce identidad bit a bit).

El autor reporta mejoras en perplejidad sobre WikiText (PPL 9,32 a 7,71 en la configuración por defecto) y en exactitud de un conjunto estratificado de 100 preguntas (de 59% a 63% en Unbound v1.4). La información disponible es la model card del propio autor, sin revisión independiente; todos los números proceden de ese documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Injerto condicional de memoria sobre transformer MoE (Qwen4-35B-A3B, mHC de 4 corrientes residuales); tabla Engram n-grama de 24 cabezas hash de 4-gramas con proyección de 6.144 dimensiones |
| Parametros totales | No disponible para el injerto; el modelo base se denomina 35B-A3B, pero el tamaño exacto de parámetros no se detalla |
| Parametros activos | No disponible (el modelo base es MoE; no se especifican parámetros activos en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El injerto es safetensors en precisión de entrenamiento; se verifica sobre bases con PLE en IQ4_NL y Q8_0, y ejecución con KV en nvfp4 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (48,04 MiB), integrable en paquetes `.basalt` |

## Arquitectura y entrenamiento

El injerto (`bline-engram-graft-v1`) actúa tras la capa 1 nativa PLE de Qwen4, en la corriente residual `s3` del tensor mHC `R[T, hc=4, E=2048]`, que el autor midió con RMS 0,1089 frente a 0,0095/0,0193/0,0104 de las corrientes `s0`/`s1`/`s2`. El flujo es: normalización RMS de la salida Engram, proyección mediante `W_key` y `W_val`, puntuación de relevancia por producto escalar normalizado con `gate_bias`, y compuerta `g = keep * max(0, sigmoid(z) - tau)`; la inyección final es `h_s3 += (alpha * gamma * g) * v`. El puente de tokenización mapea la salida del tokenizador de Qwen4 (ventana de 16 bytes UTF-8 finales) al vocabulario BPE donante (`joyai-llm`) para indexar las 24 cabezas hash.

El entrenamiento fue "clean-room" sobre Qwen/Qwen4-35B-A3B-FP8 congelado: 300 actualizaciones, `batch_size=8`, 256 tokens por secuencia, 614.400 tokens totales, currículo anti-colapso en dos fases con `KL=0.08` y supresión de hash aleatorizado (`shuf_w=0.60`), sin saltos por valores no finitos. La calibración se realizó sobre 48 secuencias no vistas de WikiText (12.288 tokens, NLL base 2,23195 / PPL 9,32). La compuerta presenta selectividad de 876,0× en la configuración por defecto (`tau=0.95`, `alpha=10.0`, 7,13% de activación verdadera frente a 0,0081% con hash aleatorizado) y el corte `alpha=0.0` da `max_dlogit = 0.0`.

## Capacidades

- Inyección de memoria factual y entidad-índice mediante hash de n-gramas rodantes, sin reentrenar los pesos base de Qwen4.
- Conmutador exacto de apagado (`alpha = 0.0`) con identidad bit a bit, lo que permite A/B en producción.
- Funciona sobre cuantizaciones y fine-tunes distintos de Qwen4-35B-A3B (verificado con IQ4_NL y Q8_0, y con distintos LoRA como Hermes).
- Mejora de la aceptación de borradores en decodificación especulativa DFlash2: +5,7 pp en Swift-Qwen4 (68,7% a 74,4%) y +5,9 pp en Unbound Q8 (50,4% a 56,3%).
- El modelo base Qwen4-35B-A3B es un MoE con capacidades generales, pero esta ficha no dispone de especificaciones independientes de tool calling, agentes ni multilingüismo.
- Capacidad diferencial del injerto: memoria externa condicional con selectividad de compuerta de 876× y coste de VRAM de 62,7 MiB.

## Casos de uso

- Atencion factual en dominios cerrados: el injerto añade una tabla Engram indexada por hash de 4-gramas que aporta entidades y hechos externos a la corriente `s3` de la capa 1, útil cuando el corpus de hechos cambia con frecuencia y no conviene reentrenar el MoE.
- Servicio de reconocimiento de entidades en texto conversacional: el puente tokenizador de Qwen4 hacia el vocabulario BPE `joyai-llm` permite consultar entidades con una ventana de 16 bytes UTF-8, lo que encaja en consultas cortas de incremento de memoria.
- Evaluación A/B en producción: gracias al conmutador `alpha = 0.0` con `max_dlogit = 0.0`, se puede comparar el modelo con y sin injerto sin recolocar pesos de base, reduciendo el riesgo de regresión silenciosa.
- Aceleración de decodificación especulativa: los +5,7 pp y +5,9 pp de aceptación en DFlash2 hacen que la decodificación con injerto en caliente pueda ser más rápida que la base sin injerto en despliegues con `--spec 8`.
- Integración en despliegues Basalt: si el entorno ya dispone de un paquete `.basalt` de DeepSeek-V4.1, leer las filas con `O_DIRECT` evita duplicar en disco los 55 GB de la tabla donante.
- Fine-tuning con memoria: al inyectarse sobre el modelo congelado, los LoRA (Hermes) siguen funcionando; útil en pipelines de personalización donde la memoria factual se mantiene fija y los adaptadores cambian.

## Benchmarks y rendimiento

Resultados de calibración sobre WikiText (48 secuencias no vistas, 12.288 tokens; NLL base 2,23195, PPL 9,32):

| `tau` | `alpha` | `delta_true` (NLL) | Held-Out PPL | `delta_shuf` (NLL) | Active True | Active Shuf | Selectivity |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,75 | 2,5 | -0,22622 | 7,43 | -0,00162 | 11,00% | 0,0814% | 135,2× |
| 0,85 | 6,0 | -0,22911 | 7,41 | -0,00080 | 9,58% | 0,0244% | 392,3× |
| 0,90 | 9,0 | -0,22594 | 7,43 | -0,00114 | 8,60% | 0,0163% | 528,5× |
| 0,95 | 10,0 | -0,19004 | 7,71 | -0,00032 | 7,13% | 0,0081% | 876,0× |
| 0,95 | 14,0 | -0,20620 | 7,58 | -0,00114 | 7,13% | 0,0081% | 876,0× |
| 0,95 | 18,0 | -0,21359 | 7,53 | +0,00022 | 7,13% | 0,0081% | 876,0× |

Evaluación estratificada de 100 preguntas (56 MMLU-Pro, 24 MMLU factual, 20 TruthfulQA; `temperature = 0`, `reasoning_effort = off`):

| Receptor Qwen4 | Base (/100) | + Memory Graft V3 (/100) | Δ | MMLU-Pro | MMLU-Fact | TruthfulQA |
|---|---:|---:|---:|---:|---:|---:|
| Unbound v1.4 Q8 | 59% | 63% | +4 pp | 29 → 30 | 19 → 19 | 11 → 14 (+15 pp) |
| Swift-Qwen4 Heretic/Cyber | 63% | 62% | -1 pp (ruido) | 30 → 30 | 18 → 18 | 15 → 14 |

Control causal en servicio con 16 sondas factuales (`tau = 0.95, alpha = 10.0`): ambos receptores obtienen 16/16 con inyección verdadera (5/16 enriquecimientos factuales), frente a 0/16 diferencias con hash aleatorizado y con `alpha = 0.0`.

Rendimiento (RTX 5090 32 GiB + Ryzen 9 9950X3D 64 GiB, `basalt-bench --seed 42 -r 2`, KV nvfp4, PLE-IO en RAM, `--spec 8 --suffix-draft 3 --lora hermes`, `cache_rows = 33554432`): la información disponible corta la tabla tras mostrar `pp16384` de Swift-Qwen4 Base (38.248–40.973 t/s) y las columnas `tg conv`/`tg struct`/`tg prose` sin valores; no se dispone del resto de cifras de throughput.

## Requisitos de hardware

- VRAM adicional del injerto: 62,7 MiB (48,04 MiB de safetensors más buffers de ejecución). La inferencia añade esta cantidad sobre el requisito del modelo base Qwen4-35B-A3B.
- Almacenamiento: 0 GB adicionales de donante si se lee directamente de un paquete `.basalt` de DeepSeek-V4.1 mediante `O_DIRECT`; en otro caso habría que disponer de la tabla Engram de 55 GB (384.006.168 filas × 144 B en IQ4_NL).
- GPU mencionada en las mediciones: RTX 5090 de 32 GiB (no cabe el modelo base completo en su VRAM sin cuantización; el injerto en sí cabe en cualquier GPU consumer con 64 MiB libres).
- Opciones de despliegue: inferencia vía Basalt con parche suministrado (`basalt-bench`, KV `nvfp4`, PLE-IO en RAM, decodificación especulativa DFlash2 con `--spec 8 --suffix-draft 3`). No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI para este injerto.
- Rendimiento y latencia: la aceptación de borradores en DFlash2 aumenta +5,7 pp (Swift-Qwen4) y +5,9 pp (Unbound Q8), lo que según el autor hace que la decodificación con injerto caliente sea más rápida que la base sin injertar.
- CPU/RAM de referencia: Ryzen 9 9950X3D con 64 GiB de RAM, configurado con PLE en RAM.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano relevante | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | MoE transformer | 35B-A3B (activos no disponibles) | No disponible | No disponible en la información | Hugging Face |
| Qwen4-35B-A3B-FP8 (usado para entrenar el injerto) | MoE transformer en FP8 | 35B-A3B | No disponible | No disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (donante Engram) | Base con tabla Engram L1 de 384.006.168 × 144 B | Tabla de 55 GB | No disponible | No disponible | Paquete `.basalt` (referido en la model card) |
| **Qwen4-35B-A3B-Engram-L1-Memory-Graft-V3** | Injerto condicional de memoria (48,04 MiB) | Sobre 35B-A3B | Heredado de la base | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |

La comparación cuantitativa directa no está disponible: la model card no publica resultados de MMLU, HumanEval o GSM8K de los modelos base ni de terceros. Los únicos datos comparativos son los pares base frente a injertado en la evaluación de 100 preguntas.

## Limitaciones y advertencias

- Todos los resultados provienen de la model card del propio autor y no se ha localizado revisión independiente; trate las cifras de PPL, selectividad y exactitud como no auditadas.
- En Swift-Qwen4 Heretic/Cyber la evaluación estratificada empeora ligeramente (-1 pp); el autor lo atribuye a ruido, pero supone un riesgo de regresión en ese receptor concreto.
- En el punto de operación `tau = 0.85, alpha = 6.0` (mejor NLL, PPL 7,41) el autor advierte de "ligero sangrado de espaciado en puntuación de WikiText"; el valor por defecto `tau = 0.95, alpha = 10.0` sacrifica NLL (PPL 7,71) por formato más limpio.
- El injerto depende de la tokenización exacta del donante (`joyai-llm` BPE) y de la ventana de 16 bytes UTF-8; cambios en el tokenizador o aplicaciones fuera de esa ventana no están verificados.
- La calidad del injerto está atada al modelo base y a su estructura mHC de 4 corrientes: no es portátil a otros modelos sin redesplegar el pipeline de identificación de la corriente dominante.
- Requiere un parche de ejecución específico ("Included Patch") y el runtime Basalt; no se documenta compatibilidad con el ecosistema estándar de Transformers, llama.cpp o Ollama.
- Uso comercial: la licencia del injerto es Apache-2.0, pero no se especifican las licencias del modelo base ni del donante en la información disponible, lo que conviene verificar antes de su empleo comercial.
- No se especifican sesgos conocidos, idiomas soportados ni longitud de contexto, por lo que la evaluación de riesgos de idioma y alucinación queda pendiente.
- El repositorio muestra 0 descargas y 0 likes en la fecha de consulta (24 de diciembre de 2026), lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SeattleSysop/Qwen4-35B-A3B-Engram-L1-Memory-Graft-V3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de curvas Pareto: `charts/engram-l1-v3-overhaul.png` (relativa al repositorio, no se ha podido verificar como URL pública)
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
