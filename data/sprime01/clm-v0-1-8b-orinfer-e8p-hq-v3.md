# sprime01/CLM-v0.1-8B-Orinfer-E8P-HQ-v3

## Resumen

CLM-v0.1-8B-Orinfer-E8P-HQ-v3 es una cuantización de 8 bits del modelo Contrastive-LM/CLM-v0.1-8B, construido sobre el backbone Qwen/Qwen3-8B con cabezas de proyección contrastivas de estado y acción. Lo publica el usuario sprime01 en Hugging Face y está optimizado específicamente para ejecutarse de forma nativa en NVIDIA Jetson AGX Orin de 64 GB (arquitectura SM87) mediante el runtime Orinfer.

El modelo no es un generador de texto: la cabeza generativa `lm_head` (622,33 M de parámetros) se ha eliminado, y el pipeline declarado es `feature-extraction`. Su función es producir representaciones vectoriales normalizadas L2 de tokens (pooling causal del último token) para alimentar cabezas de decisión contrastivas. El paquete pesa 5,108 GB en formato nativo SM87, con 5,400 bits por peso efectivos (2,96 veces más pequeño que BF16), y se distribuye con licencia Apache-2.0.

Su relevancia radica en que demuestra una cuantización consciente de la arquitectura para hardware de borde: el autor documenta mecanismos de fallo específicos de CLM (asignación empírica de sensibilidad por capa, eliminación de cancelación catastrófica en attention sinks mediante W8A16 selectivo, signos óptimos por bloque y ponderación Hessiana en el extremo causal) y reporta métricas medidas en un Jetson AGX Orin físico frente a un GGUF comunitario de tamaño comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (decoder-only) con cabezas de proyección contrastivas de estado y acción |
| Parametros totales | 7.568.405.504 en el encoder (sin `lm_head`, 622,33 M omitidos) + 18.887.681 en las cabezas (FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (según el paquete de ejecución `qwen3_embed`) |
| Tipos de cuantizacion | E8P-HQ v3 nativo SM87: E8P-Q4A8 en 28 capas, W8 activaciones-orden Hessian-GPTQ en 8 capas sensibles, W8 `o_proj` y `embed_tokens` rotados, W8A16 en 4 proyecciones `down_proj`; 5,400 bpw efectivos |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete nativo Orinfer SM87 (safetensors como formato de repositorio), librería `orinfer` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B (commit `b968826d9c46dd6066d109eabc6255188de91218`) como backbone y añade las cabezas originales de Contrastive-LM/CLM-v0.1-8B (`CLM_v0.1-8B.pt`, commit `e939398d4556fcd9400c76fa8c5a513202f42b0a`). Las cabezas `state_head` y `action_head` tienen 18.887.681 parámetros en FP32 con la estructura `4096 → 1536 → 1536 [LN+GELU] → 512`, con `exp(logit_scale)` limitado a 100,0. La tokenización es la de Qwen3 sin tokens especiales (`add_special_tokens=False`, sin BOS/EOS ni prefijo de recuperación), con pooling causal del último token y normalización L2 en FP32.

La cuantización se construye sobre el esquema upstream iMMIQ/orinfer E8P-HQ v3 (lattice E8P `spread29`, rotación Hadamard con bloques con signo de 128, cuantización online A8 de activaciones, LDLQ Mahalanobis en bloques de 8, descenso de coordenadas cíclico con Hessiano exacto, pulido de escalas FP16 y SwiGLU calibration gain) y añade cuatro mejoras específicas de CLM: asignación empírica de sensibilidad en 36 capas (protegiendo las capas `[0, 1, 2, 3, 6, 16, 34, 35]`), W8A16 selectivo en cuatro `down_proj` (capas 6, 16, 34 y 35, el 1,6 % de las proyecciones, sin bytes extra) para evitar la cancelación catastrófica de attention sinks, signos óptimos por bloque de 128 con 64 pruebas por capa, y ponderación Hessiana 4,0× en los últimos 4 tokens con dos barridos de CD Hessiano exacto. No se documenta información sobre datos de entrenamiento, número de tokens, RLHF o DPO del modelo base.

## Capacidades

- Extracción de características: genera embeddings normalizados L2 mediante pooling causal del último token, orientados a tareas de decisión contrastiva.
- Proyección de estado y acción: las cabezas producen representaciones de 512 dimensiones para estados y acciones candidatas (por ejemplo, acciones de 1 a 4 tokens como `"JUMP"`, `"stadium"` o `"train"`).
- Razonamiento y decisión en múltiples dominios: el benchmark de cualificación sellado cubre 2.053 preguntas de varios dominios, incluidas 950 estrictamente fuera de distribución.
- Multilingüe: no disponible; solo inglés.
- Generación de texto: no soportada (la cabeza `lm_head` se ha eliminado del paquete).
- Tool calling, agentes y visión: no disponibles en la información proporcionada.
- Ejecución nativa en SM87 mediante el runtime Orinfer (`orinfer serve --cuda-graph full`) con kernels TileLang.

## Casos de uso

- Clasificación y enrutamiento de decisiones en el borde: el modelo produce embeddings de estado y acción que alimentan cabezas contrastivas para elegir entre acciones candidatas discretas en dispositivos Jetson AGX Orin, con 53,9 ms por codificación de estado individual.
- Servicio de inferencia concurrente en robótica o vehículos autónomos: con 39,2 req/s en 8 workers concurrentes y 873 mJ por petición concurrente (GPU+SoC), es adecuado para bucles de decisión de baja latencia en plataformas embebidas con presupuesto energético limitado.
- Búsqueda semántica y recuperación sobre corpus en inglés: los embeddings L2-normalizados permiten indexar documentos o consultas y recuperar vecinos por similitud coseno, siempre que las entradas no superen los 4096 tokens de contexto.
- Detección de anomalías y filtrado de contenido: la comparación de embeddings de estado frente a prototipos conocidos permite puntuar desviaciones; el modelo reporta 99,55 % de retención de ground-truth en el benchmark de cualificación.
- Sistemas de recomendación y ranking de acciones: las cabezas de acción puntúan candidatos de 1 a 4 tokens, útil para seleccionar opciones en interfaces de voz o menús jerárquicos.
- Investigación en cuantización de modelos contrastivos: el paquete sirve como referencia reproducible de E8P-HQ v3 con mejoras específicas de arquitectura, con digest de ejecución documentado (`88bd9b07554683c783f41af19eb3aef1319e7eca0c304436c701ee4692576ab0`).

## Benchmarks y rendimiento

Resultados de cualificación sellada (2.053 preguntas, 950 estrictamente OOD), evaluados una sola vez contra el servidor nativo SM87 Orinfer:

| Metrica | Resultado |
|---|---|
| Retención de ground-truth | 99,55 % (cabezas originales sin tocar) |
| Acuerdo con profesor en margen alto (>1 nat) | 99,21 % (cabezas originales); 99,52 % con cabezas destiladas del profesor |
| Divergencia KL | 0,0230 (cabezas destiladas); 0,0668 en el GGUF comunitario |
| Calibración (ECE) | -0,51 pp mejor con cabezas destiladas; -1,93 pp con destilación supervisada por resultado (101,35 % retención GT) |

Comparativa medida en Jetson AGX Orin 64 GB (MAXN) frente a `czl/CLM-v0.1-8B-GGUF` `Q4_K_M-outq2` (5,03 GB):

| Metrica | Orinfer E8P-HQ v3 | GGUF Q4_K_M-outq2 | Mejora |
|---|---|---|---|
| Arranque en frío | 2,25 s | 6,56 s | 2,92× |
| Memoria pico (VmRSS) | 5,62 GiB | 17,05 GiB | 3,03× |
| Codificación de un estado | 53,9 ms | 87,9 ms | 1,63× |
| Throughput 8 workers | 39,2 req/s | 13,0 req/s | 3,01× |
| Energía por petición concurrente | 873 mJ | 2.331 mJ | 2,67× |
| Divergencia KL | 0,0230 | 0,0668 | 2,90× |

## Requisitos de hardware

- VRAM estimada: el paquete nativo ocupa 5,108 GB en pesos; la memoria pico medida en Jetson AGX Orin es de 5,62 GiB VmRSS.
- GPU objetivo: NVIDIA Jetson AGX Orin de 64 GB con arquitectura SM87 (MAXN). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el paquete está compilado específicamente para SM87.
- Despliegue: runtime Orinfer (`orinfer serve --cuda-graph full`) con la extensión `qwen3_embed` y kernels TileLang; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,25 s de arranque en frío, 53,9 ms por codificación de estado, 39,2 req/s con 8 workers concurrentes y 873 mJ por petición concurrente, medidos en hardware físico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLM-v0.1-8B-Orinfer-E8P-HQ-v3 | 7,57 B encoder + 18,9 M cabezas | 4096 | KL 0,0230; 39,2 req/s; 5,62 GiB pico | Apache-2.0 | Hugging Face, runtime Orinfer SM87 |
| czl/CLM-v0.1-8B-GGUF Q4_K_M-outq2 | No disponible | No disponible | KL 0,0668; 13,0 req/s; 17,05 GiB pico | No disponible | Hugging Face, formato GGUF |
| Contrastive-LM/CLM-v0.1-8B (BF16) | No disponible | No disponible | Referencia de precisión completa | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (backbone) | 8 B (aprox.) | No disponible en la información | No aplica (modelo generativo) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo solo declara inglés como idioma.
- Riesgo de alucinación: no aplica directamente al ser un extractor de características, pero las cabezas de decisión pueden producir puntuaciones mal calibradas fuera de distribución; el autor reporta ECE y KL como métricas de control.
- Limitaciones de contexto e idioma: ventana de 4096 tokens y soporte exclusivo de inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3-8B y las cabezas CLM también son Apache-2.0; conviene verificar las condiciones del runtime Orinfer, cuya licencia no se detalla en la información disponible.
- Caveats de producción: el paquete está compilado para SM87 (Jetson AGX Orin) y no es portable a otras GPU sin recompilación; la cabeza `lm_head` está eliminada, por lo que no puede generar texto; el nivel de evidencia se declara "experimental"; el recuento de parámetros está marcado como no verificado por Hugging Face; el modelo tiene 0 descargas y 0 likes, sin validación comunitaria; el benchmark de cualificación es sellado y propio del autor, sin comparación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sprime01/CLM-v0.1-8B-Orinfer-E8P-HQ-v3
- Modelo base contrastivo: https://huggingface.co/Contrastive-LM/CLM-v0.1-8B
- Backbone: https://huggingface.co/Qwen/Qwen3-8B
- GGUF comunitario comparado: https://huggingface.co/czl/CLM-v0.1-8B-GGUF
- Runtime upstream iMMIQ/orinfer: no disponible como enlace directo en la información proporcionada
