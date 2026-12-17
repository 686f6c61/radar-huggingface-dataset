# shima-ai/Qwen4-35B-A3B-MLE

## Resumen

Qwen4-35B-A3B-MLE es un checkpoint especializado en Machine Learning Engineering (MLE) obtenido al fusionar el adaptador LoRA `shima-ai/Qwen4-35B-A3B-MLE-LoRA` (v3) sobre el modelo base `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `shima-ai` y su objetivo es mejorar el rendimiento en tareas de ciencia de datos y competiciones de Kaggle (generación de código con NumPy, PyTorch, Pandas, Scikit-learn y SciPy, además de razonamiento de tipo Grandmaster).

La arquitectura es un transformer MoE (Mixture of Experts) con 56.823.261.843 parámetros totales según los metadatos del Hub, aunque el nombre comercial indica 35B-A3B (35B totales, 3B activos por token). El adaptador LoRA se aplicó únicamente a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) de las 10 capas de atención completa, dejando intactos los pesos de los expertos MoE y los pesos multimodales.

Es relevante porque demuestra que un ajuste fino de solo 1,72M de parámetros entrenables (0,014% del total) puede producir mejoras sustanciales en benchmarks de MLE (+11,1 pp en DS-1000, +17,3 pp en `corpus_test` con 4,4× menos latencia) manteniendo el rendimiento en matemáticas (GSM8K, AIME) y todo ello entrenado en una única GPU de consumo de 16 GB (RTX 5060 Ti) gracias a las herramientas de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, `qwen4_moe`) con capas de atención completa y expertos dispersos |
| Parametros totales | 56.823.261.843 (56,8B) según metadatos del Hub; nombre comercial 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo; no disponible detalle por capa) |
| Longitud de contexto | No disponible en la información proporcionada (las evaluaciones usan ventanas de 2K a 64K tokens) |
| Tipos de cuantizacion | BF16 (este repo), GGUF dinámico Unsloth 2.0, GSQ-RCO, IQ2_S (target de despliegue en benchmarks), Q8_0, F16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, repo de 113,7 GB), GGUF, LoRA PEFT |
| Pipeline | text-generation (con soporte image-text-to-text según tags) |
| Libreria | transformers |
| Tamano del repo | 113,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer de tipo Mixture of Experts con 10 capas de atención completa y pesos multimodales (visión). Sobre ese base se entrenó un adaptador LoRA de solo atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango `r=8`, `alpha=16` (escala 2,0), 1,72M de parámetros entrenables (0,014% del total), tasa de aprendizaje `4e-5`, 200 pasos y `max_seq_len=2048`. La pérdida de validación bajó de 2,3925 a 0,9430. La fusión se realizó como delta exacto en BF16 (`W_merged = W_base + (alpha / r) * (B @ A)`) sobre los 40 tensores de atención (10 capas × 4 proyecciones) repartidos en los shards `model-00031` a `model-00033` del modelo base. Los pesos de los expertos MoE y los pesos de visión/multimodal no se modificaron.

El conjunto de entrenamiento consta de 4.501 ejemplos SFT de MLE curados, con licencias permisivas y verificados contra contaminación: 2.001 ejemplos de destilación verificados en sandbox, 2.000 ejemplos de código estrictamente limpios y 500 bundles de razonamiento/ablación de competiciones Kaggle de primer puesto. El entrenamiento se realizó con Unsloth (fine-tuning directo a GGUF) en una RTX 5060 Ti de 16 GB. No se menciona RLHF ni DPO; se trata de SFT puro.

## Capacidades

- Generación de código de ciencia de datos y machine learning (NumPy, PyTorch, Scikit-learn, Pandas, SciPy).
- Razonamiento matemático y de competición (AIME 2024/2025/2026, GSM8K) con modo de razonamiento activado.
- Modo de razonamiento (reasoning ON/OFF) con presupuestos de tokens amplios (hasta 64K en evaluaciones).
- Capacidades multimodales de entrada imagen-texto (heredadas del modelo base, según los tags `image-text-to-text` y la mención a pesos de visión intactos).
- Generación de texto general en inglés.
- Capacidad de ablación y resolución de problemas tipo Kaggle (datasets, selección de modelo, feature engineering).
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Generación de código de análisis de datos en producción: el modelo produce scripts de NumPy, Pandas y Scikit-learn con alta tasa de ejecución correcta (86,67% Pass@1 en DS-1000), adecuado para asistentes de notebooks y pipelines de ciencia de datos.
- Automatización de competiciones Kaggle: los bundles de entrenamiento incluyen razonamiento de tipo Grandmaster, por lo que el modelo puede proponer estrategias de validación, selección de features y ablaciones en flujos de trabajo de competición.
- Asistente de MLE en entornos de desarrollo: integrable vía transformers o GGUF en IDEs para sugerir código de entrenamiento, depuración de métricas y comparación de modelos.
- Evaluación de soluciones de código con verificación en sandbox: la mejora de AST válido (87,66% frente a 62,96% del base) lo hace útil en pipelines que generan y validan código automáticamente antes de ejecutarlo.
- Razonamiento matemático asistido: mantiene el rendimiento del base en GSM8K (98%) y AIME 2025 (90%), por lo que sirve para tareas de resolución de problemas numéricos en inglés.
- Despliegue en hardware de consumo con GGUF cuantizado (IQ2_S, Q8_0): la versión GGUF permite ejecutar el modelo en GPUs de 16 GB para prototipado y pruebas locales de generación de código MLE.
- Análisis multimodal básico: al conservar los pesos de visión del modelo base, puede utilizarse para tareas de descripción de imágenes o extracción de información de gráficos, aunque no se documentan benchmarks específicos.

## Benchmarks y rendimiento

Evaluación con `temperature=0.6`, `top_p=0.95`, `max_tokens=16384`, razonamiento activado, 3 semillas (42, 1337, 2026), target de despliegue `IQ2_S`:

| Modelo | DS-1000 Pass@1 | `corpus_test` Exec Pass | `corpus_test` AST Valid | Latencia media (`corpus_test`) |
|---|---:|---:|---:|---:|
| Qwen4-35B-A3B Base (`IQ2_S`) | 75,55% ± 5,66% | 11,11% ± 3,02% | 62,96% | 57,8 s/eval |
| Qwen4-35B-A3B-MLE v3 (`IQ2_S`) | 86,67% ± 2,72% | 28,40% ± 3,49% | 87,66% | 13,0 s/eval (4,4× más rápido) |

Desglose de DS-1000 por librería (v3): NumPy 100,0%, PyTorch 100,0%, Scikit-learn 88,9%, Pandas 72,2%, SciPy 72,2%.

Retención de matemáticas y razonamiento (razonamiento activado, `temperature=0.6`, `top_p=0.95`, `seed=42`):

| Benchmark | Precisión de evaluación | Base | MLE v3 | Delta |
|---|---|---:|---:|---:|
| AIME 2026 (n=30, 64K) | Q8_0 | 100,00% (30/30) | 80,00% (24/30) | -20,00 pp (23/25 = 92% sin truncamiento) |
| AIME 2025 (n=30, 64K) | Q8_0 | 90,00% (27/30) | 90,00% (27/30) | 0,00 pp |
| AIME 2024 (n=30, 64K) | Q8_0 | 96,67% (29/30) | 86,67% (26/30) | -10,00 pp |
| GSM8K (n=50) | IQ2_S | 98,00% (49/50) | 98,00% (49/50) | 0,00 pp (12% menos tokens) |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 113,7 GB de pesos, por lo que requiere múltiples GPUs (por ejemplo, 2× H100 80 GB o 4× A100 40 GB) o descarga en CPU.
- Cuantizaciones GGUF (IQ2_S, Q8_0, F16): permiten ejecución en GPUs de consumo; el propio autor entrenó con una RTX 5060 Ti de 16 GB usando Unsloth, y los benchmarks se ejecutaron con `IQ2_S`.
- GPU recomendadas: H100/A100 para BF16 en producción; RTX 4090, RTX 5060 Ti o similares con 16-24 GB para cuantizaciones GGUF.
- Opciones de despliegue: transformers (safetensors), llama.cpp/Ollama (GGUF), vLLM (para BF16 en multi-GPU). No se documenta TGI ni endpoints específicos.
- Latencia y throughput: 13,0 s/eval en `corpus_test` con `IQ2_S` (4,4× más rápido que el base a 57,8 s/eval); no se proporcionan tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DS-1000 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLE (este) | 56,8B totales / 3B activos | No disponible | 86,67% | Apache 2.0 | HF (safetensors, GGUF, LoRA) |
| Qwen4-35B-A3B Base | 56,8B totales / 3B activos | No disponible | 75,55% | Apache 2.0 | HF |
| Otros especialistas MLE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría (especialistas MLE) en la información proporcionada. La única comparación directa disponible es contra el modelo base Qwen4-35B-A3B.

## Limitaciones y advertencias

- El ajuste se centra exclusivamente en MLE y ciencia de datos; el rendimiento en otras tareas (conversación general, generación creativa) no se ha evaluado y puede degradarse respecto al base.
- Regresión en matemáticas de competición: AIME 2026 cae 20 pp y AIME 2024 cae 10 pp respecto al base; conviene tenerlo en cuenta si se usa para razonamiento matemático avanzado.
- Solo soporta inglés (`en`); no se documenta multilingüismo.
- Riesgo de alucinación en generación de código: aunque la tasa de ejecución correcta mejora, sigue siendo del 28,40% en `corpus_test`, por lo que el código generado debe validarse antes de usarse en producción.
- El tamaño del repo (113,7 GB) y los 56,8B de parámetros dificultan el despliegue en entornos con recursos limitados; las cuantizaciones agresivas (IQ2_S) pueden degradar la calidad.
- Licencia Apache 2.0 heredada del base, con datos de entrenamiento filtrados a licencias permisivas; no se documentan restricciones adicionales para uso comercial.
- La fusión se aplicó solo a las capas de atención completa; el comportamiento en capas de atención lineal o en los expertos MoE no se ha modificado ni evaluado específicamente.
- No se documenta soporte de tool calling, agentes ni function calling; su uso en pipelines agénticos requeriría validación adicional.
- Los benchmarks se realizaron con 3 semillas y tamaños de muestra pequeños (n=30 en AIME, n=50 en GSM8K), por lo que la incertidumbre estadística es notable.

## Enlaces

- Repositorio principal: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE
- Adaptador LoRA: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-LoRA
- GGUF dinámico Unsloth 2.0: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GGUF
- GGUF GSQ-RCO: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GSQ-RCO
- Colección completa: https://huggingface.co/collections/shima-ai/qwen4-35b-a3b-mle-specialist-6b1ed3fce518af92e688a1ff
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Unsloth: https://github.com/unslothai/unsloth
