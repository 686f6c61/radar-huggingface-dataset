# reezex00001/Muse-Glimmer-1.5-30B-DFlash2-KO-v4-QAT-GGUF

## Resumen

Muse-Glimmer-1.5-30B DFlash-2 KO-v4 QAT es un modelo borrador (*draft model*) de decodificación especulativa en formato GGUF, desarrollado por el usuario reezex00001 y orientado al idioma coreano. No es un modelo generativo completo: se trata de un derivado del asistente oficial de 2.772 millones de parámetros de meta-models/Muse-Glimmer-1.5-30B, ajustado para acelerar la decodificación especulativa DFlash-2 del modelo base de 30B.

El modelo parte de meta-models/Muse-Glimmer-1.5-30B-assistant (2,77B parámetros) y se somete a un fine-tuning completo (no LoRA) durante 3 épocas sobre 4.404 secuencias on-policy, aplicando cuantización consciente del entrenamiento (QAT) con estimador de gradiente directo (STE) para un esquema Uniform Q4_K de 1 escala por bloque de 256. El resultado es un archivo GGUF de 1,75 GiB con exactitud de esquema idéntica al stock de Meta, de modo que los motores con rutas rápidas INT8 para Q4_K uniforme (como Citri Vulkan) pueden ejecutarlo sin degradación por calibración post-entrenamiento.

Su relevancia radica en que la decodificación especulativa es matemáticamente sin pérdida: solo se aceptan tokens validados por el modelo objetivo, por lo que mejorar la tasa de aceptación del borrador se traduce directamente en más tokens por segundo sin alterar la calidad del output del modelo 30B. En pruebas sobre AMD RX 7900 XTX (24 GiB, Citri Vulkan Rev 11), el modelo logra hasta un +20,6 % en velocidad sobre el stock en código coreano y un +3,3 % en la media ponderada coreana a temperatura 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa DFlash-2 (derivado del asistente Muse-Glimmer-1.5-30B) |
| Parametros totales | 2.772.159.744 (2,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en la configuración de ejemplo (llama-server) |
| Tipos de cuantizacion | Uniform Q4_K (1 escala/256) con STE QAT; 36 capas Q4_K + 13 BF16 + 32 F32 |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash-2 de 2,77B parámetros con 81 tensores en su archivo GGUF: 36 capas lineales cuantizadas en Uniform Q4_K, 13 tensores en BF16 (conv_proj y selector) y 32 en F32. Esta composición replica byte a byte el esquema stock de Meta (1.883.987.232 bytes), lo que permite aprovechar las rutas rápidas INT8 de motores compatibles sin necesidad de recalibración posterior. La modalidad de cuantización aplicada durante el entrenamiento usa un factor de corte MSE de 9 pasos, con una diferencia máxima absoluta de 4,66e-10 frente a la descompresión GGML.

El entrenamiento consistió en un ajuste completo de todos los 2,77B parámetros (máster FP32) frente al enrutamiento LoRA r=160 de la versión anterior KO-v3, durante 3 épocas sobre 4.404 secuencias on-policy sin solapamiento con el conjunto de evaluación de 16 secuencias. La función de pérdida combinó Top-32 Soft-KL (T=1,0), 0,10 de entropía cruzada, D-PACE y una pérdida de selector estricta al 100 %. El modelo base declarado es meta-models/Muse-Glimmer-1.5-30B-assistant, derivado de meta-models/Muse-Glimmer-1.5-30B.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa DFlash-2 sobre el modelo objetivo Muse-Glimmer-1.5-30B.
- Especialización en coreano (prosa, textos técnicos, código y agentes) y soporte secundario de inglés.
- Compatible con el protocolo de borrador de llama.cpp (`--spec-type draft-dflash2`, `--spec-draft-n-max`, `--spec-draft-p-min`, `--spec-draft-sampling`).
- Diseñado para ejecutarse junto a un modelo objetivo de 30B en motores con ruta rápida Uniform Q4_K (por ejemplo, Citri Vulkan).
- Perfil de muestreo probado: temperatura 1.0, top_p 0,95, top_k 64, confianza 0,35.
- Aceleración matemáticamente sin pérdida de calidad: los tokens aceptados pasan siempre por validación del modelo objetivo.
- No dispone de capacidades autónomas de herramientas, visión, audio ni razonamiento multi-paso como modelo independiente; esas capacidades las aporta el modelo objetivo de 30B.

## Casos de uso

- Aceleración de servicio de chat en coreano con llama-server: el modelo se configura como borrador con `--spec-type draft-dflash2` y `--spec-draft-n-max 7`, elevando el rendimiento en producción de 57,86 a 59,77 t/s en media ponderada coreana (+3,3 %) a temperatura 1.0 sobre RX 7900 XTX.
- Servicio de generación de código coreano de baja latencia: en la categoría ko_code el borrador mejora un +20,6 % (de 71,44 a 86,16 t/s), con picos medidos de 107,3 t/s, lo que reduce el tiempo de primera respuesta efectivo en asistentes de programación.
- Textos técnicos y documentación en coreano: ko_tech sube un +7,2 % (de 60,46 a 64,84 t/s) con precisión del borrador incrementada del 28,66 % al 36,05 %.
- Pipelines de generación con temperatura 0 (gríedy): en modo greedy el modelo rinde 64,95 t/s frente a 62,21 t/s del stock (+4,4 %) con +10,3 puntos porcentuales de precisión, adecuado para extracción estructurada y clasificación.
- Agentes con salida JSON en coreano: en la categoría ko_agent la mejora es marginal en velocidad (70,17 vs 70,11 t/s), pero el acierto JSON se eleva de 83,3 a 92,7, lo que reduce reintentos en pipelines de agentes.
- Despliegue rápido en producción con contexto largo: la configuración de ejemplo usa 131.072 tokens de contexto con flash-attention activada, permitiendo atender conversaciones extensas manteniendo la latencia controlada mediante el borrador.
- Evaluación conjunta de modelos cuantizados: el borrador sirve como referencia para validar el impacto real de la cuantización Uniform Q4_K en la ruta especulativa antes de desplegar el modelo objetivo en nuevos aceleradores.

## Benchmarks y rendimiento

Evaluación offline de 16 ejemplos con cuantización Uniform Q4_K real y L=8:

| Checkpoint | KO walk_len (t=0.0) | KO t1_exp_len (t=1.0) | KO unif_len | KO bb1 / bb16 | ko_creative (walk / t=1.0) | EN code (walk / t=1.0) |
|---|---:|---:|---:|---:|---:|---:|
| Stock (Uniform Q4_K) | 1,252 (17,89 %) | 1,677 | 1,872 | 33,6 % / 56,6 % | 0,50 / — | 4,524 / 4,863 |
| KO-v4 QAT Ep 3 (Final) | 1,354 (19,35 %, +8,1 %) | 1,728 (+3,0 %) | 2,018 (+7,8 %) | 36,0 % / 61,3 % | 0,696 / 0,930 | 4,692 / 4,793 |

Benchmark real en AMD RX 7900 XTX 24 GiB con Citri Vulkan Rev 11, contexto 256K y 14 prompts. Configuración de producción (t=1.0, top_p=0.95, CONFIDENCE=0.35):

| Categoria | Stock Uniform Q4_K | KO-v4 QAT Uniform Q4_K | Cambio |
|---|---:|---:|---|
| KO media ponderada | 57,86 t/s (31,03 %) | 59,77 t/s (39,85 %) | +3,3 % (+8,8 pp de precisión) |
| ko_prose | 52,37 t/s (27,85 %) | 50,87 t/s (33,67 %) | -2,9 % (+5,8 pp) |
| ko_tech | 60,46 t/s (28,66 %) | 64,84 t/s (36,05 %) | +7,2 % |
| ko_creative | 50,49 t/s (29,58 %) | 50,91 t/s (39,10 %) | +0,8 % (+9,5 pp) |
| ko_code | 71,44 t/s (35,50 %) | 86,16 t/s (51,44 %) | +20,6 % (pico 107,3 t/s) |
| ko_agent | 70,11 t/s (36,32 %) | 70,17 t/s (42,06 %) | +0,1 % (JSON 92,7 vs 83,3) |
| en_code | 162,78 t/s (71,85 %) | 115,58 t/s (56,02 %) | -29,0 % |

Modo greedy (t=0.0):

| Categoria | Stock Uniform Q4_K | KO-v4 QAT Uniform Q4_K | Cambio |
|---|---:|---:|---|
| KO media ponderada | 62,21 t/s (34,15 %) | 64,95 t/s (44,44 %) | +4,4 % (+10,3 pp) |
| ko_prose / ko_tech | 57,94 / 61,13 | 61,32 / 65,10 | +5,8 % / +6,5 % |
| ko_code / ko_agent | 84,48 / 75,32 | 88,75 / 79,11 | +5,1 % / +5,0 % |
| en_code | 162,74 t/s (67,41 %) | 160,75 t/s (70,19 %) | equivalente (+2,8 pp) |

## Requisitos de hardware

- El borrador pesa 1,75 GiB (1.883.987.232 bytes) en disco; la memoria de trabajo es muy inferior a los 2,77B parámetros en FP16 porque la mayor parte está en Q4_K.
- Hardware de referencia del autor: AMD RX 7900 XTX con 24 GiB de VRAM, Citri Vulkan Rev 11, contexto 256K y 14 prompts.
- El despliegue combina un modelo objetivo Q4_K_XL de 30B (aproximadamente 17-18 GB de pesos) más el borrador, por lo que conviene disponer de al menos 24 GiB de VRAM en el equipo de pruebas.
- Cabe en GPU de consumo de gama alta: RTX 4090 (24 GiB), RTX 5090 (32 GiB) o AMD RX 7900 XTX con 24 GiB, siempre que el modelo objetivo de 30B quepa con margen.
- Opciones de despliegue: llama.cpp con soporte DFlash-2 (llama-server) y Citri Vulkan; no se han publicado pruebas con vLLM, TGI, Ollama ni otros motores.
- Throughput medido: hasta 86,16 t/s en ko_code en producción y 107,3 t/s de pico en RX 7900 XTX; no hay datos publicados para otras GPU.
- La configuración de ejemplo usa `--ctx-size 131072`, `--flash-attn on`, `--jinja`, `--temp 1.0 --top-p 0.95 --top-k 64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento coreano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stock Uniform Q4_K (Meta) | 2,77B | 131.072 (config. de ejemplo) | 57,86 t/s media ponderada t=1.0 | Apache-2.0 | GGUF oficial en Hub |
| Muse-Glimmer-1.5-30B-DFlash2-KO-v3-GGUF | no disponible | no disponible | version anterior, -99 MiB y foco en inglés coding t=1.0 | Apache-2.0 | GGUF en Hub |
| KO-v4 QAT Uniform Q4_K (este modelo) | 2,77B | 131.072 (config. de ejemplo) | 59,77 t/s media ponderada t=1.0; +20,6 % en ko_code | Apache-2.0 | GGUF en Hub |

La v3 está pensada para builds de llama.cpp exclusivos y prioriza el equilibrio en codificación en inglés a temperatura 1.0; la v4 prioriza coreano, código y textos técnicos, a costa de una caída del 29 % en en_code a t=1.0.

## Limitaciones y advertencias

- No es un modelo para uso autónomo: se ejecuta como borrador y su salida solo se acepta tras validación del modelo objetivo.
- Trade-off declarado por el autor: en inglés a temperatura 1.0 el rendimiento cae de 162,78 a 115,58 t/s (-29 %), porque el inglés solo representó aproximadamente el 8 % de los anchos en el fine-tuning completo de 4.404 secuencias.
- Precisión del borrador limitada: en producción ronda el 39,85 % de aceptación en la media coreana; por debajo de ese porcentaje la ganancia especulativa puede anularse con contextos muy cortos o fuera de distribución.
- Contexto máximo declarado: la información disponible solo muestra 131.072 tokens en el ejemplo de llama-server; no se publica el máximo real del modelo base.
- Riesgo de alucinación: las métricas de aceptación son estadísticas y no equivalen a calidad factual; el modelo objetivo de 30B sigue siendo responsable de la fidelidad del texto.
- Sesgos: no se documentan sesgos específicos, pero el conjunto de entrenamiento de 4.404 secuencias on-policy no está caracterizado en composición temática.
- Licencia: Apache-2.0 declarada en los metadatos de reezex00001; se recomienda verificar los términos del modelo base antes de uso comercial en producción.
- Requiere una compilación de llama.cpp con soporte DFlash-2 (`--spec-type draft-dflash2`) y, para las rutas rápidas Uniform Q4_K, un motor con fastpath INT8 compatible (por ejemplo, Citri Vulkan).
- Solo tiene sentido con el objetivo Muse-Glimmer-1.5-30B y su archivo de modelo compatible; no se prueba con modelos genéricos.

## Enlaces

- Hugging Face: https://huggingface.co/reezex00001/Muse-Glimmer-1.5-30B-DFlash2-KO-v4-QAT-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- GGUF oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Versión anterior KO-v3: https://huggingface.co/reezex00001/Muse-Glimmer-1.5-30B-DFlash2-KO-v3-GGUF
