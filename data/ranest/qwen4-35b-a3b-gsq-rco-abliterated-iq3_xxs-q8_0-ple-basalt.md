# ranest/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_XXS-Q8_0-PLE-Basalt

## Resumen

El modelo `ranest/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_XXS-Q8_0-PLE-Basalt` es un empaquetado en formato Basalt (`.basalt`) de Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario `ranest` como un repack que combina la variante abliterated cuantizada en IQ3_XXS de los expertos, la tabla PLE (n-gram / per-layer embedding) en Q8_0, el drafter MTP oficial en BF16, el drafter de bloques DFlash 2 y la torre de visión, todo integrado en un único archivo de 40.787.321.522 bytes (37,99 GiB) dividido en 19 secciones.

El interés práctico del pack reside en que agrupa en un solo contenedor los componentes necesarios para decodificación especulativa (MTP y DFlash 2), visión y una ventana de contexto configurable de hasta 262.144 tokens, con un motor de inferencia específico (Basalt v0.8.0) que permite offloading de expertos a RAM/SSD y caché KV en int8. El autor reporta 80,81% en GPQA-Diamond (T=0, presupuesto de 16k, razonamiento alto) y velocidades de decodificación de hasta 300 tok/s en una RTX 4080 con 32 GB de DDR5, lo que lo hace relevante para despliegues locales de modelos MoE de gran tamaño en hardware de consumo.

La licencia es Apache-2.0, heredada del modelo base Qwen/Qwen4-35B-A3B, y el formato de pesos es propietario del motor Basalt, no safetensors ni GGUF estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con hiper-conexiones (`hc8`), torre de visión y cabezal MTP; empaquetado en formato Basalt |
| Parametros totales | 35B (aproximado, segun nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun sufijo A3B) |
| Longitud de contexto | Hasta 262.144 tokens (`--max-context 262144` en la configuracion de ejemplo) |
| Tipos de cuantizacion | Expertos en IQ3_XXS; tabla PLE en Q8_0; mezcla interna de Q8_0 (381 tensores), BF16 (86), Q6_K (10), Q5_K (51), IQ4_XS (30), Q4_K (20), F32 (324); MTP en Q2_0 y BF16; proyecciones QSA en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (19 secciones, 40.787.321.522 B / 37,99 GiB); SHA-256 `a67677ebc6a82ea9890560c64894edf23c6e21bef0dd9800b0457e04e604e10e` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y un pool denso compartido, más hiper-conexiones (`hc8`, 0,351 GiB) y proyecciones de atención QSA (20 proyecciones en coma flotante redondeadas a Q8_0, error máximo 0,01012). El pack añade tres componentes de decodificación especulativa: el cabezal MTP oficial en BF16 reconstruido a partir de los 31 tensores originales de Qwen (con expertos enrutados `blk.40` en Q2_0), el drafter de bloques causales DFlash 2 de 7 tokens (0,512 GiB, procedente de RadixArk/Qwen4-35B-A3B-Dflash2) y un vocabulario de borrador de 106.056 ids. La torre de visión (`vision/mmproj`, 0,841 GiB) se copia byte a byte del pack base.

La variante está **abliterated**: los valores se editaron in-place en las capas L8–L33 (78 proyecciones de escritura residual), manteniendo formas y tipos de cuantización. El coste medido es un aumento de perplejidad en WikiText-2 de 6,501 frente a 6,007 de la versión GSQ-RCO IQ3_S sin abliterar. La cuantización GSQ-RCO proviene de ISTA-DASLab y la transferencia de abliteration de `onemunanoyo`. El pack descarta la capa `blk.40` next-n del GGUF original (`drop_nextn`) y toma el drafter de los tensores MTP oficiales del 7 de diciembre de 2026. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento de alto nivel (GPQA-Diamond 80,81% con presupuesto de 16k y razonamiento alto).
- Procesamiento de imagen y texto (`image-text-to-text`) mediante la torre de visión incluida.
- Decodificación especulativa con dos drafters seleccionables (`--drafter mtp` o `--drafter dflash2`) y ventana de verificación configurable (`--spec N`, por defecto 8 con MTP y 6 con DFlash 2).
- Soporte de contexto largo: hasta 262.144 tokens con caché KV residente de 20.480 tokens en int8.
- Modo de razonamiento extendido (el autor reporta GPQA-Diamond con "high reasoning").
- Gramática restringida (`--grammar on`) para salidas estructuradas.
- Capacidades multilingües: no disponible (el campo de idiomas no está poblado en la model card).
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente.

## Casos de uso

- **Razonamiento científico y QA de dominio experto**: con 80,81% en GPQA-Diamond y 16k de presupuesto de razonamiento, el modelo es adecuado para responder preguntas de nivel posgrado en física, química y biología en entornos locales sin conexión.
- **Asistente multimodal en escritorio**: la torre de visión integrada permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas técnicos desde una estación de trabajo con GPU de consumo.
- **Servidor de inferencia local de alto rendimiento**: con decodificación especulativa MTP/DFlash 2 y offloading de expertos a RAM/SSD, puede servir a varios usuarios concurrentes en una RTX 4080 16 GB con 32 GB de DDR5 a 172–263 tok/s de decodificación.
- **Procesamiento de documentos largos**: la ventana de 262.144 tokens y la caché KV en int8 permiten analizar contratos, informes o bases de código extensas en una sola pasada sin truncar.
- **Generación de salidas estructuradas**: el modo gramática (`--grammar on`) lo hace apto para extraer JSON, llenar formularios o generar consultas SQL con formato garantizado.
- **Investigación sobre abliteration y cuantización extrema**: el pack documenta el impacto de la abliteration (PPL 6,501 vs 6,007) y de la cuantización IQ3_XXS, sirviendo como referencia reproducible para estudios de compresión de MoE.
- **Despliegue en portátil con GPU modesta**: el autor reporta 120 tok/s de decodificación y 3k de prefill en una RTX 5060 de portátil con 16 GB de DDR5 y offloading de expertos a SSD, lo que habilita uso en equipos de gama media.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GPQA-Diamond | 80,81% (160/198) | T=0, presupuesto de 16k, razonamiento alto |
| WikiText-2 PPL | 6,501 | Variante abliterated; 6,007 en GSQ-RCO IQ3_S sin abliterar |
| Decodificación (RTX 4080 16 GB) | 172–263 tok/s | `--spec 8 --drafter mtp`, prompts de 45–129K, caché caliente |
| Aceptación de borrador | 64–65% | Misma configuración |
| Longitud media de borrador | 2,2–2,8 tokens | Misma configuración |
| Prefill (RTX 4080) | 7,1–8,0K tok/s | Misma configuración |
| TTFT en caliente | 0,14–1,3 s | Misma configuración |
| Decodificación máxima (RTX 4080, 32 GB DDR5) | 300 tok/s | Configuración recomendada, `ple-io direct` |
| Prefill máximo (RTX 4080, 32 GB DDR5) | 8k tok/s | Configuración recomendada |
| Decodificación máxima (RTX 5060 portátil, 16 GB DDR5) | 120 tok/s | Offloading de expertos a SSD, `ple-io direct` |
| Prefill máximo (RTX 5060 portátil) | 3k tok/s | Misma configuración |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el pack completo ocupa 37,99 GiB en disco; con offloading de expertos y `--resident-experts`, el autor lo ejecuta en una RTX 4080 de 16 GB con 32 GB de DDR5 y en una RTX 5060 de portátil con 16 GB de DDR5 y SSD para los expertos.
- **GPU recomendadas**: RTX 4080 16 GB (configuración recomendada por el autor) y RTX 5060 de portátil 16 GB (configuración mínima). No se reportan pruebas en A100, H100 ni RTX 4090.
- **Cabe en GPU de consumo**: sí, en RTX 4080 y RTX 5060 con 16 GB de VRAM, siempre que se disponga de RAM del sistema (32 GB DDR5 recomendados) y, en el caso mínimo, SSD para offloading de expertos.
- **Opciones de despliegue**: motor Basalt v0.8.0 (`basalt serve`), con flags `--resident-experts`, `--vram-reserve-mib 256`, `--ram-reserve-mib 1024`, `--spec 8`, `--drafter dflash2`, `--checkpoint-pool-mib 512`, `--ple-io direct`, `--kv-resident 20480`, `--kv int8`, `--vision`, `--grammar on`, `--max-context 262144`. No es compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato `.basalt`.
- **Latencia y throughput**: decodificación 172–263 tok/s en RTX 4080 con MTP y `--spec 8`; TTFT en caliente 0,14–1,3 s; prefill 7,1–8,0K tok/s; máximos de 300 tok/s y 8k prefill en la configuración recomendada, y 120 tok/s y 3k prefill en la configuración mínima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ranest/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_XXS-Q8_0-PLE-Basalt` | 35B totales / 3B activos | 262.144 tokens | GPQA-Diamond 80,81%; 172–263 tok/s en RTX 4080 | Apache-2.0 | Hugging Face, formato `.basalt` |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face, pesos originales |
| `onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF` | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face, GGUF en 2 shards |
| `reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt` | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face, formato `.basalt` |

El pack de `ranest` se diferencia de los anteriores por incluir el drafter MTP oficial en BF16, DFlash 2 y la torre de visión en un único archivo, además de la tabla PLE en Q8_0. No se dispone de datos comparativos de rendimiento para las alternativas.

## Limitaciones y advertencias

- **Abliteration**: la edición in-place de 78 proyecciones residuales en L8–L33 degrada la perplejidad en WikiText-2 de 6,007 a 6,501, lo que puede afectar a la calidad en tareas sensibles.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; el modelo base es de diciembre de 2026 y su conocimiento tiene corte temporal.
- **Cuantización agresiva**: los expertos están en IQ3_XXS (11,277 GiB) y el drafter MTP en Q2_0, lo que introduce pérdida de precisión adicional frente a los pesos originales.
- **Idiomas**: el campo de idiomas no está poblado; no se garantiza un rendimiento multilingüe equilibrado más allá del inglés.
- **Compatibilidad de motor**: el formato `.basalt` solo es compatible con Basalt v0.8.0; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- **Licencia**: Apache-2.0 permite uso comercial, pero las obligaciones de atribución y la ausencia de garantías se aplican a todos los componentes derivados.
- **Hardware**: el despliegue requiere offloading de expertos a RAM o SSD en GPUs de 16 GB, con impacto en latencia según el ancho de banda de memoria y el almacenamiento.
- **Fecha de creación**: el repositorio está fechado el 16 de diciembre de 2026, por lo que su ecosistema y soporte pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ranest/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_XXS-Q8_0-PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF abliterated de origen: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF
- Pack Basalt de referencia: https://huggingface.co/reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Pack Basalt oficial: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
