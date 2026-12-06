# ununununununununununununununununununun/gemma-3-270m-it-phi-lattice-v2-gptq

## Resumen

Este repositorio contiene una cuantización experimental de 4 bits del modelo `unsloth/gemma-3-270m-it`, un ajuste fino conversacional del Gemma 3 de 270 millones de parámetros de Google. El autor publica bajo el seudónimo `ununununununununununununununununununun` y aplica un esquema propio denominado "phi-lattice": una asignación de pesos sobre una escalera de 15 niveles basada en la proporción áurea, empaquetada en un archivo de 371 MiB. La novedad de esta versión (v2-GPTQ) es que la asignación de lattice se optimiza por columnas mediante realimentación de error al estilo GPTQ, ponderada por la descomposición de Cholesky de la inversa de la matriz de Hessiano.

El modelo no es un modelo nuevo en sentido estricto, sino un artefacto de compresión: el Gemma 3 270M original mantiene su arquitectura y pesos subyacentes, y lo que cambia es el formato de almacenamiento y la reconstrucción de pesos. Resulta relevante para quienes investigan técnicas de cuantización alternativas a las estándar (GPTQ, AWQ, GGUF) y quieran evaluar el compromiso entre tasa de bits efectiva y calidad. Según la model card, el archivo ocupa 371 MiB con unos 4,02 bits efectivos por peso en capas lineales, frente a los 4,88 bits efectivos de Q4_K_M.

La principal advertencia es que, según los propios datos del autor, esta cuantización queda por detrás de Q4_K_M en perplejidad (139,85 frente a 99,3) y no ofrece GGUF ni soporte para Ollama. Es un experimento de investigación, no una opción de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, `gemma3_text`) |
| Parametros totales | 270 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits empaquetado con phi-lattice y realimentacion de error GPTQ; modos de carga `unrolled_bf16`, `low_vram_4bit`, `triton_4bit` |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | `.pt` empaquetado propio (`gemma3_270m_phi_gptq_v2_packed_4bit.pt`); sin GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 de 270 millones de parámetros en su variante de texto, un transformer decoder-only ajustado para instrucciones (`-it`). Sobre ese modelo, el autor aplica un cuantizador propio, `PhiLatticeQuantizer`, que asigna cada peso a uno de 15 niveles de una escalera basada en la proporción áurea. En esta versión v2-GPTQ, la asignación de niveles se optimiza columna a columna contra activaciones de calibración, incorporando realimentación de error ponderada por la inversa del Hessiano (Cholesky), con amortiguamiento de 1e-2. La calibración emplea 60 textos de unos 1000 tokens en total, sin solapamiento con el conjunto de evaluación.

El empaquetado mantiene el mismo tamaño que la versión v2 sin GPTQ (371,0 MiB) y se reconstruye verificando `codebook[idx] * scales`. No se detalla el proceso de entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada. La innovación técnica destacable es el uso de realimentación de error para redistribuir el error de cuantización hacia direcciones favorables a las activaciones, en lugar de minimizar el error cuadrático medio de reconstrucción.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste de instrucciones de Gemma 3 270M.
- Razonamiento básico y respuesta a instrucciones simples, limitado por el tamaño del modelo base.
- Generación de código y matemáticas elementales, con fiabilidad reducida por el tamaño.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo thinking, visión ni audio en esta variante de texto.
- Carga mediante `phi_loader.py` con modos de inferencia en CPU (`unrolled_bf16`), baja VRAM (`low_vram_4bit`) y Triton en CUDA (`triton_4bit`).

## Casos de uso

- Investigación en cuantización: servir como referencia reproducible para comparar esquemas de lattice con GPTQ frente a Q4_K_M, usando el archivo `provenance.json` y el SHA-256 para verificar la procedencia del artefacto.
- Evaluación de reconstrucción de pesos: validar que el desempaquetado reproduce `codebook[idx] * scales` con cualquier cargador que compruebe la escalera de 15 niveles.
- Experimentos en CPU: el modo `unrolled_bf16` permite ejecutar el modelo en CPU sin GPU, útil para entornos de laboratorio con hardware limitado.
- Pruebas de despliegue con baja VRAM: el modo `low_vram_4bit` reduce la huella de memoria, adecuado para prototipos en GPUs de gama media.
- Docencia y divulgación: ilustrar cómo la realimentación de error GPTQ mejora la perplejidad de un formato de cuantización alternativo a coste cero de tamaño.
- Comparación de perplejidad controlada: usar el corpus local de 6 textos de `evals/` para reproducir las cifras de la model card (PPL 90,8 en FP32, 161,5 en v2, 139,85 en v2-GPTQ).

## Benchmarks y rendimiento

Datos publicados en la model card sobre un corpus local de 6 textos, con perplejidad de referencia FP32 de 90,8:

| Archivo | SQNR | PPL | Tamano |
|---|---|---|---|
| Referencia FP32 | — | 90,8 | 1,07 GB |
| v2 (lattice simple) | 19,48 dB | 161,5 | 371,0 MiB |
| v2-GPTQ (este repo) | 16,17 dB | 139,85 | 371,0 MiB |
| Q4_K_M (llama.cpp, referencia) | 26,80 dB | 99,3 | 0,25 GB |

Lectura según el autor: la realimentación de error mejora la perplejidad un 13,4 % (161,5 a 139,85) sin coste de tamaño, a cambio de reducir el SQNR (esperado, porque el error se redistribuye en direcciones favorables a las activaciones). Q4_K_M sigue liderando en calidad bruta a 4 bits y ocupa menos espacio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el autor indica que la evaluación con lm-eval está pendiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita para el modelo de 270M; el autor menciona una huella de ~2,6 GB en el modo `low_vram_4bit` para el hermano de 4B, no para este.
- GPU recomendadas: no disponibles; el modo `triton_4bit` requiere CUDA y Triton.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base y el archivo de 371 MiB, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: solo PyTorch mediante `phi_loader.py` y `transformers`; sin GGUF, sin Ollama, sin vLLM, sin TGI ni llama.cpp en esta versión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (corpus local) | Licencia | Formato |
|---|---|---|---|---|---|
| Este repo (v2-GPTQ) | 270M | no disponible | 139,85 | Gemma | `.pt` empaquetado |
| v2 (lattice simple) | 270M | no disponible | 161,5 | Gemma | `.pt` empaquetado |
| Q4_K_M (llama.cpp) | 270M | no disponible | 99,3 | Gemma | GGUF |
| Gemma 3 270M IT FP32 | 270M | no disponible | 90,8 | Gemma | safetensors |

La comparación relevante es contra otras cuantizaciones del mismo modelo base, no contra modelos distintos. Q4_K_M ofrece mejor perplejidad y menor tamaño, pero este esquema compite en tasa de bits efectiva (~4,02 bpw frente a ~4,88) y en trazabilidad de procedencia.

## Limitaciones y advertencias

- Calidad base limitada: el modelo de 270M restringe el rendimiento independientemente de la cuantización.
- Perplejidad superior a Q4_K_M (139,85 frente a 99,3): no es la mejor opción a 4 bits en calidad bruta.
- SQNR inferior al lattice simple (16,17 dB frente a 19,48 dB), por diseño del esquema de realimentación de error.
- Sin GGUF ni soporte para Ollama; solo PyTorch con `phi_loader.py`.
- Calibración escasa: 60 textos y ~1k tokens, con amortiguamiento de 1e-2; el autor señala que ampliar la calibración es la siguiente palanca.
- Evaluación limitada a un corpus local de 6 textos; benchmarks estándar pendientes.
- Riesgo de alucinación y sesgos heredados del modelo base Gemma 3, no documentados específicamente en esta model card.
- Restricciones de licencia: sujeta a los términos de la licencia Gemma de Google; verificar condiciones para uso comercial.
- Repositorio con pocas descargas (89) y sin likes, lo que sugiere escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ununununununununununununununununununun/gemma-3-270m-it-phi-lattice-v2-gptq
- Versión v2 sin GPTQ: https://huggingface.co/ununununununununununununununununununun/gemma-3-270m-it-phi-lattice-v2
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Repositorio del autor: https://github.com/unununununununun/bio-neural-architectures
- Documento comparativo Q4_K_M vs phi-lattice: `docs/Q4KM_VS_PHI_LATTICE.md` en el repositorio anterior
