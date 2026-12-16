# shima-ai/Qwen4-35B-A3B-MLE-GSQ-RCO

## Resumen

Qwen4-35B-A3B-MLE-GSQ-RCO es una cuantización GGUF publicada por shima-ai que combina dos técnicas: la cuantización GSQ-RCO de ISTA-DASLab sobre el modelo base Qwen4-35B-A3B y un adaptador LoRA de rango 8 (denominado MLE) entrenado con Unsloth, fusionado de forma sin pérdida en los tensores de atención. El resultado son dos ficheros GGUF (`IQ2_S` e `IQ3_XXS`) de 12,80 GiB y 14,80 GiB respectivamente, pensados para ejecutarse en llama.cpp con presupuestos de VRAM de 16 GB o superiores.

El modelo es un transformer MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos por token, según la nomenclatura A3B. El adaptador MLE modifica únicamente 40 tensores de proyección de atención completa (`q_proj`, `k_proj`, `v_proj`, `o_proj` en las capas 3, 7, ..., 39), que se desquantizan a FP32, se fusionan con `(alpha / r) * (B @ A)` y se escriben en BF16, mientras que los 871 tensores restantes, incluidos todos los expertos MoE cuantizados con GSQ-RCO, se copian byte a byte sin recuantización.

Su relevancia radica en que mejora el rendimiento en tareas de código científico (DS-1000 y un suite propio de MLE) respecto al modelo base cuantizado, manteniendo prácticamente intacto el rendimiento en matemáticas (AIME 2025 y GSM8K), todo ello en un paquete que cabe en GPUs de consumo de 16 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura Qwen4-35B-A3B) |
| Parámetros totales | 20.480.458.752 (metadatos del Hub); 35B nominales según nombre del modelo |
| Parámetros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 256K en IQ2_S (16 GB VRAM); 128K–512K en IQ3_XXS |
| Tipos de cuantización | IQ2_S + atención fusionada en BF16; IQ3_XXS + atención fusionada en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp), sharded en 2 ficheros; shard 2 es la tabla ngram PLE en BF16 |
| Tamaño del repo | 93,3 GB |
| Tamaño de ficheros | IQ2_S: 12,80 GiB; IQ3_XXS: 14,80 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de la familia Qwen4, con 35B de parámetros totales y 3B activos. Sobre él se aplica la cuantización GSQ-RCO de ISTA-DASLab, que produce los expertos MoE cuantizados, y un adaptador LoRA de rango 8 (MLE) entrenado con Unsloth mediante entrenamiento directo sobre GGUF empaquetado (`gguf_packed=True`). La fusión se realiza de forma selectiva: solo los 40 tensores de proyección de atención completa se desquantizan a FP32, se fusionan con el factor `(alpha / r) * (B @ A)` y se escriben en BF16; los 871 tensores restantes, incluidos todos los expertos MoE, se copian sin modificar, evitando pérdida por recuantización.

El adaptador MLE v3 está orientado a tareas de código científico y análisis de datos (MLE, Machine Learning Engineering). El modelo emplea una tabla ngram PLE en BF16 como segundo shard, que debe emparejarse con el primer fichero GGUF. La inferencia se realiza con llama.cpp usando `--jinja`, `-fa on` (flash attention) y `--reasoning on` para activar el modo de razonamiento.

## Capacidades

- Generación de texto en inglés con modo de razonamiento activable (`--reasoning on`).
- Generación y ejecución de código científico: NumPy, Pandas, PyTorch, SciPy y Scikit-Learn (evaluado en DS-1000).
- Razonamiento matemático de competición (AIME 2024, 2025, 2026) y aritmética (GSM8K).
- Tareas de Machine Learning Engineering (MLE) con suite propio de 27 tareas en 9 dominios.
- Soporte de contexto largo: hasta 256K tokens en IQ2_S y 128K–512K en IQ3_XXS.
- Compatibilidad con llama.cpp y llama-server; no se documenta soporte explícito de tool calling ni de agentes multi-paso.
- Capacidades multilingües limitadas al inglés según los metadatos.

## Casos de uso

- Generación de código científico en producción: el modelo obtiene un 86,67% de Pass@1 en DS-1000 (ejecución real), con 100% en NumPy y PyTorch, lo que lo hace adecuado para asistentes de código que generan scripts de análisis de datos y pipelines de ML.
- Automatización de tareas de MLE: con un 28,40% de éxito en el suite `corpus_test` (frente al 11,11% del base) y un tiempo medio de evaluación de 13,0 s (4,4× más rápido), es útil en bucles de generación-ejecución de código de machine learning.
- Razonamiento matemático en entornos con VRAM limitada: mantiene 90,00% en AIME 2025 y 98,00% en GSM8K en cuantización IQ2_S, por lo que sirve para tutores o validadores matemáticos desplegados en GPUs de 16 GB.
- Despliegue local en estaciones de trabajo: el fichero IQ2_S (12,80 GiB) cabe en una GPU de 16 GB con contexto de hasta 256K, adecuado para análisis de documentos largos o repositorios de código extensos.
- Evaluación de modelos en investigación: al preservar byte a byte los expertos MoE cuantizados, es un punto de partida reproducible para estudiar el efecto de adaptadores LoRA sobre modelos cuantizados.
- Servicio de inferencia con llama-server: la configuración documentada (`--jinja -fa on --reasoning on`) permite exponer el modelo como API compatible con OpenAI para integrarlo en pipelines internos.
- Análisis de datos exploratorio: su rendimiento en Pandas (72,2%) y Scikit-Learn (88,9%) lo hace apto para generar y depurar notebooks de análisis.

## Benchmarks y rendimiento

DS-1000 (30 tareas estratificadas × 3 semillas = 90 evaluaciones por modelo, presupuesto 16K sin poda, razonamiento activado):

| Modelo | Pass@1 ejecución | NumPy | Pandas | PyTorch | SciPy | Scikit-Learn |
|---|---:|---:|---:|---:|---:|---:|
| Base (IQ2_S) | 75,55% ± 5,66% (68/90) | 77,8% | 72,2% | 88,9% | 55,6% | 83,3% |
| Qwen4-35B-A3B-MLE (v3) | 86,67% ± 2,72% (78/90) | 100,0% | 72,2% | 100,0% | 72,2% | 88,9% |

Suite MLE `corpus_test` (27 tareas / 9 dominios × 3 semillas = 81 evaluaciones por modelo):

| Modelo | Sandbox superado | AST válido | Sin fuga | Tokens medios | Tiempo medio |
|---|---:|---:|---:|---:|---:|
| Base (IQ2_S) | 11,11% ± 3,02% (9/81) | 79,01% | 96,30% | 8.394 | 57,8 s |
| Qwen4-35B-A3B-MLE (v3) | 28,40% ± 3,49% (23/81) | 87,66% | 98,77% | 2.317 | 13,0 s (4,4× más rápido) |

Retención matemática (razonamiento activado, temperature=0,6, top_p=0,95, seed=42):

| Benchmark | Precisión de evaluación | Base | MLE v3 | Delta |
|---|---|---:|---:|---:|
| AIME 2026 (n=30, 64K) | Q8_0 | 100,00% (30/30) | 80,00% (24/30) | -20,00 pp (23/25 = 92% sin truncar) |
| AIME 2025 (n=30, 64K) | Q8_0 | 90,00% (27/30) | 90,00% (27/30) | 0,00 pp |
| AIME 2024 (n=30, 64K) | Q8_0 | 96,67% (29/30) | 86,67% (26/30) | -10,00 pp |
| GSM8K (n=50) | IQ2_S | 98,00% (49/50) | 98,00% (49/50) | 0,00 pp (12% menos tokens) |

Resultados con presupuesto de 32K en IQ2_S (temperature=0,6, top_p=0,95, max_tokens=32768, seed=42):

| Modelo (IQ2_S) | AIME 2024 (n=30) | Truncamientos AIME 32K | GSM8K (n=50) | Tokens medios GSM8K |
|---|---:|---:|---:|---:|
| Qwen4-35B-A3B Base | 90,00% (27/30) | 3 | 98,00% (49/50) | 228,1 |
| Qwen4-35B-A3B-MLE v2 (solo código) | 63,33% (19/30) | 10 | 96,00% (48/50) | 223,4 |
| Qwen4-35B-A3B-MLE v3 (esta versión) | 76,67% (23/30) | 6 | 98,00% (49/50) | 199,9 |

## Requisitos de hardware

- VRAM estimada: 12,80 GiB para IQ2_S (cabe en GPU de 16 GB con contexto de hasta 256K); 14,80 GiB para IQ3_XXS (contexto de 128K–512K).
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM para IQ2_S; 16 GB o más con mayor margen para IQ3_XXS. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB como la RTX 4080 o superiores (según el tamaño de fichero declarado por el autor).
- Opciones de despliegue: llama.cpp y llama-server (configuración documentada con `--jinja -fa on --reasoning on`); requiere emparejar el shard 2 con la tabla ngram PLE en BF16 (`ngram/Qwen4-35B-A3B-ngram-BF16.gguf`) o pasar `--ple`.
- Latencia y throughput: no se publican cifras de throughput; el suite MLE reporta un tiempo medio de evaluación de 13,0 s frente a 57,8 s del base (4,4× más rápido) y un consumo medio de 2.317 tokens frente a 8.394.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLE-GSQ-RCO (este) | 35B totales / 3B activos | 256K (IQ2_S) | DS-1000 86,67%; AIME 2025 90,00%; GSM8K 98,00% | No disponible | GGUF en Hugging Face |
| Qwen4-35B-A3B Base (IQ2_S) | 35B totales / 3B activos | 256K | DS-1000 75,55%; AIME 2025 90,00%; GSM8K 98,00% | No disponible | GGUF (ISTA-DASLab) |
| Qwen4-35B-A3B-MLE v2 (solo código) | 35B totales / 3B activos | No disponible | AIME 2024 63,33%; GSM8K 96,00% | No disponible | No disponible en esta ficha |
| Qwen4-35B-A3B-MLE (BF16 safetensors) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face (shima-ai) |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Qwen4 y de la cuantización GSQ-RCO antes de desplegarlo en producción.
- Solo inglés: los metadatos declaran únicamente `en`; el rendimiento en otros idiomas no está documentado.
- Caída en matemáticas de competición: AIME 2026 baja 20 pp (100% → 80%) y AIME 2024 baja 10 pp (96,67% → 86,67%) respecto al base; parte de la caída se debe a truncamientos (23/25 sin truncar en AIME 2026).
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasa de alucinación.
- Dependencia de dos ficheros: el shard 2 (tabla ngram PLE en BF16) debe obtenerse de otro repositorio (ISTA-DASLab) o pasarse con `--ple`; un empaquetado incorrecto provoca fallos de carga.
- Sesgos: no se documentan análisis de sesgos del adaptador MLE ni del modelo base.
- El adaptador solo modifica 40 tensores de atención; capacidades fuera del dominio de código científico y matemáticas no se han evaluado en esta ficha.
- Los benchmarks provienen del propio autor del modelo; no hay evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GSQ-RCO
- Modelo base: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE
- Adaptador LoRA: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-LoRA
- Cuantizaciones GGUF estándar: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GGUF
- Cuantización GSQ-RCO original (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset DS-1000: https://huggingface.co/datasets/xlangai/DS-1000
- Unsloth: https://github.com/unslothai/unsloth
