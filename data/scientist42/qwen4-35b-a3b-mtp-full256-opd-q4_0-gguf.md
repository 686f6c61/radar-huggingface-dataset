# Scientist42/Qwen4-35B-A3B-mtp-full256-opd-Q4_0-GGUF

## Resumen
Qwen4-35B-A3B-mtp-full256-opd-Q4_0-GGUF es un drafter de Multi-Token Prediction (MTP) de una sola capa para el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Scientist42 en formato GGUF para llama.cpp. Su función no es generar texto de forma autónoma, sino acelerar la decodificación especulativa del modelo objetivo: propone tokens candidatos que después se verifican con rechazo exacto contra la distribución del modelo base, de modo que la salida final conserva la distribución original (TVD = 0).

La aportación técnica es que cuantiza los 256 expertos MoE del drafter a Q4_0 manteniendo la cabeza de salida en Q8_0 o Q6_K, tras un proceso de destilación on-policy sobre rollouts reales del modelo objetivo. El resultado son ficheros de 1,3 GiB (outQ8) y 1,2 GiB (outQ6K) frente a los 1,9 GiB del drafter estándar Q8_0, con una reducción del 32 % en disco.

Es relevante porque el ahorro de memoria es crítico en GPUs de 24 GB: con Qwen4-35B-A3B en UD-IQ4_XS ocupando 19,06 GiB, el drafter de 1,3 GiB libera 384 MiB de VRAM a 112K de contexto (601 MiB libres frente a 217 MiB del stock) y mejora el throughput medido en una RTX 3090 entre un 13,45 % en contexto corto y un 4,76 % en 64K respecto al drafter Q8_0 original. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-Token Prediction (drafter MTP de 1 capa para decodificación especulativa) |
| Parámetros totales | no disponible (se indica que retiene los 256 expertos MoE del drafter) |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica de forma independiente: hereda el contexto del modelo objetivo Qwen4-35B-A3B; verificado hasta 112K tokens |
| Tipos de cuantización | Q4_0 en expertos MoE + cabeza de salida Q8_0 (variante outQ8) o Q6_K (variante outQ6K); KV cache Q8_0 en las pruebas |
| Idiomas soportados | etiquetas de la model card: en, de (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El artefacto es un drafter MTP de una sola capa que acompaña al modelo Qwen4-35B-A3B. Conserva los 256 expertos MoE del drafter original en lugar de podarlos, y se ha destilado con un procedimiento on-policy sobre rollouts generados por el propio modelo objetivo (de ahí el sufijo opd, on-policy distillation) y con un ajuste full256 que mantiene la totalidad de expertos.

La innovación principal es la combinación de cuantización selectiva y destilación: los expertos MoE del drafter se cuantizan a Q4_0 mientras la cabeza de salida permanece en Q8_0 o Q6_K, y la decodificación especulativa posterior aplica verificación por rechazo exacto, de modo que la distribución de salida del modelo objetivo no se modifica (TVD = 0 declarado por el autor). El autor reporta además un mecanismo de parada con dos umbrales y el uso de FlashAttention con KV en Q8_0, QSA KPool y ventana KV solo para el drafter en su build de llama.cpp.

## Capacidades
- Aceleración de la decodificación del modelo base Qwen4-35B-A3B mediante especulación MTP con verificación exacta (lossless).
- Propuesta de tokens candidatos en bloques de hasta K = 3 tokens por ronda de borrador (-spec-draft-n-max 3).
- Mantenimiento de la distribución de salida del modelo objetivo: paridad greedy bit-exacta de 1.024/1.024 tokens en contexto corto, según el autor.
- Funcionamiento en modo híbrido CPU-MoE (por ejemplo, con ncmoe = 20 capas MoE en CPU).
- Integración con llama.cpp y llama-server mediante --spec-type draft-mtp.
- Soporte de contexto largo: pruebas hasta 112K tokens con KV en Q8_0 y sin swap de host (VmSwap = 0 kB).
- Idiomas: inglés y alemán según las etiquetas de la model card; ninguna otra capacidad generativa propia, ya que no genera texto final por sí solo.

## Casos de uso
- Servir Qwen4-35B-A3B en una única GPU de 24 GB: el drafter de 1,3 GiB deja 601 MiB libres a 112K de contexto, frente a los 217 MiB del drafter Q8_0 de 1,9 GiB, lo que permite mantener contextos largos sin recurrir a swap de host.
- Decodificación interactiva en local con llama-server: en RTX 3090 el autor mide 359,10 tok/s con K = 3 y parada de dos umbrales, frente a 203,50 tok/s de decodificación simple (1,76x) y 316,53 tok/s del drafter Q8_0 original.
- Procesamiento de documentos largos en contexto extendido: el throughput se mantiene plano de 128 a 32,8K tokens (334 -> 337 -> 331 tok/s) y logra 298,4 tok/s en estado estacionario a 65,5K, útil en pipelines de resumen o extracción sobre entradas de decenas de miles de tokens.
- Despliegue en máquinas con GPU de consumo y limitación de VRAM: la variante outQ6K (1,2 GiB) ahorra 100 MiB adicionales respecto a outQ8, pensada para configuraciones donde la fuga de memoria es el cuello de botella.
- Inferencia híbrida GPU/CPU con MoE en host: con ncmoe = 20 el autor reporta 84,07 tok/s frente a 62,02 tok/s de decodificación simple, aplicable a estaciones de trabajo sin GPU de gran capacidad.
- Verificación de reproducibilidad en entornos de evaluación: la paridad bit-exacta frente a la decodificación sin drafter permite comparar resultados entre ejecuciones con y sin especulación sin introducir variación en la salida.

## Benchmarks y rendimiento

Resultados reportados por el autor en una NVIDIA RTX 3090 de 24 GB, KV Q8_0 y VmSwap = 0 kB.

Contexto corto, par contrabalanceado de 6 pares AB/BA, 8 dominios y 128 tokens, full-GPU (ncmoe = 0):

| Configuración | Throughput | Aceleración | Paridad greedy |
|---|---:|---:|---|
| Decodificación simple (B = 1, sin drafter) | 203,50 tok/s | 1,00x | Referencia |
| Drafter Q8_0 estándar 1,9 GiB (K = 3) | 316,53 tok/s | 1,56x | Verificada |
| Este artefacto (1,3 GiB Q4_0-outQ8, parada con 2 umbrales) | 359,10 tok/s | 1,76x (+13,45 % vs. stock) | 1.024/1.024 (100,00 %) bit-exacta |

Escalera de contexto largo en servidor (K = 3 fijo, --spec-draft-n-ubatch 32):

| Contexto | Simple B = 1 (tok/s) | Este artefacto 1,3 GiB (tok/s) | Drafter Q8_0 1,9 GiB (tok/s) | Aceleración | VRAM pico (pico propio vs. stock) |
|---:|---:|---:|---:|---|---|
| 128 | 214,17 | 334,27 (borrador 1,19 ms) | 336,25 (borrador 1,41 ms) | 1,56x vs. simple; paso de borrador 15,6 % más rápido | 21.700 vs. 22.300 MiB |
| 16,4K | 202,10 | 337,28 (E[tau] = 3,34) | no disponible | 1,67x vs. simple; SHA bit-exacta | 22.100 MiB |
| 32,8K | 195,61 | 331,28 (E[tau] = 3,26) | no disponible | 1,69x vs. simple | 22.400 MiB |
| 65,5K (bruto / estacionario) | prefill colgado | 207,82 / 298,4 (E[tau] = 3,53) | 198,37 / 279,1 (E[tau] = 3,53) | +4,76 % bruto / +6,9 % estacionario vs. stock | 23.197 vs. 23.297 MiB |
| 112K (ajuste en VRAM) | prefill colgado | cabe (601 MiB libres) | cabe (217 MiB libres) | 384 MiB de VRAM ahorrados | 23.509 vs. 23.893 MiB |

Modo híbrido con ncmoe = 20 (20 capas MoE en CPU): 84,07 tok/s, un 13,53 % por encima de K = 3 estático (74,05 tok/s) y un 35,6 % por encima de la decodificación simple (62,02 tok/s).

Tamaños y checksums: mtp-Qwen4-35B-A3B-full256-opd-Q4_0-outQ8.gguf (1,3 GiB, SHA-256 fd294e37c27ac985aef569a595d9f8cc1bb88550fb47507c46ecc0a3cac7f717) y mtp-Qwen4-35B-A3B-full256-opd-Q4_0-outQ6K.gguf (1,2 GiB, SHA-256 53bc3bce1c8a1591cd1c10703989d721ababb85eb2b25d080fd39c9b7b3de311).

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares: el artefacto no se evalúa como modelo generativo, sino por throughput y paridad de salida).

## Requisitos de hardware
- VRAM del drafter: 1,3 GiB (outQ8) o 1,2 GiB (outQ6K) en disco; en las pruebas, 21.700 MiB de pico total a 128 tokens y 23.509 MiB a 112K con el modelo objetivo en UD-IQ4_XS y KV Q8_0.
- Presupuesto mínimo realista: el modelo base consume 19,06 GiB antes de cargar drafter o KV cache, por lo que el conjunto completo requiere una GPU de 24 GB para contextos medios-altos.
- GPU recomendadas: NVIDIA RTX 3090 de 24 GB (la configuración medida por el autor); por encima de 24 GB (A6000, A100, H100) el margen de VRAM deja de ser restrictivo y el beneficio principal pasa a ser la velocidad.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB; en GPU con menos de 24 GB solo con la variante híbrida CPU-MoE (ncmoe > 0), con caída de rendimiento a 84,07 tok/s en el caso ncmoe = 20.
- Opciones de despliegue: llama.cpp y llama-server con --spec-type draft-mtp, --spec-draft-n-max 3, --spec-draft-p-min 0, --spec-draft-n-ubatch 32, -ngl 99 -ngld 99, -fa on, -ctk q8_0 -ctv q8_0 -ctkd q8_0 -ctvd q8_0. No se menciona soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: paso de borrador de 1,19 ms (frente a 1,41 ms del stock) a contexto corto; 334-359 tok/s hasta 32K y 298,4 tok/s en estado estacionario a 65,5K en RTX 3090.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño en disco | Contexto verificado | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este artefacto (Q4_0-outQ8) | Drafter MTP para Qwen4-35B-A3B | 1,3 GiB (1,2 GiB en outQ6K) | 112K (ajuste en VRAM) | 359,10 tok/s a contexto corto; 298,4 tok/s estacionario a 65,5K | apache-2.0 | Hugging Face, GGUF |
| Drafter Q8_0 estándar de Qwen4-35B-A3B | Drafter MTP para el mismo modelo base | 1,9 GiB | 112K (ajuste en VRAM) | 316,53 tok/s a contexto corto; 279,1 tok/s estacionario a 65,5K | apache-2.0 (según modelo base) | citado en la model card, disponible en GGUF |
| Qwen4-35B-A3B sin drafter | Decodificación simple | depende de cuantización del modelo principal | 112K | 203,50 tok/s a contexto corto | apache-2.0 | Hugging Face |
| Drafter MTP alternativo para otra arquitectura | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El artefacto solo funciona emparejado con Qwen4-35B-A3B y con una build de llama.cpp compatible con --spec-type draft-mtp; no es un modelo autónomo.
- La verificación long-context de la variante outQ6K (1,2 GiB) no está completa según el propio autor, que la señala como uno de los puntos más débiles de la evidencia.
- Todos los benchmarks proceden de una única configuración (RTX 3090 de 24 GB, KV Q8_0) y un único entorno; no hay mediciones en otras GPU ni comparaciones independientes.
- A 65,5K de contexto el autor observa un pico de resincronización del borrador en ambos artefactos (183,2 ms propio frente a 179,3 ms stock), y el prefill simple de referencia se cuelga a esa longitud, lo que invalida las cifras de "decodificación simple" en contextos muy largos.
- Riesgo de alucinación: técnicamente no añade ninguno, porque la verificación por rechazo conserva la distribución del objetivo; el riesgo heredado es el del modelo base.
- Idiomas: las etiquetas solo declaran inglés y alemán; no hay cobertura verificada de castellano.
- Sesgos: no hay evaluación de sesgos ni de seguridad en la información disponible.
- Licencia Apache 2.0 permisiva para uso comercial, aunque conviene revisar también las condiciones del modelo base Qwen4-35B-A3B y de la build de llama.cpp utilizada.
- Artefacto de autor individual con 0 descargas y 0 likes en el momento de la consulta, publicado el mismo día de su creación: no hay validación de la comunidad ni madurez de mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/Scientist42/Qwen4-35B-A3B-mtp-full256-opd-Q4_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
