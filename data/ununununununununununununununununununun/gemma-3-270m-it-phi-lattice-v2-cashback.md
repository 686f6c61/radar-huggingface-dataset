# ununununununununununununununununununun/gemma-3-270m-it-phi-lattice-v2-cashback

## Resumen

`gemma-3-270m-it-phi-lattice-v2-cashback` es un archivo de cuantización de dos flujos construido sobre `unsloth/gemma-3-270m-it`, un modelo conversacional de la familia Gemma 3 con 268.098.176 parámetros. Lo publica el usuario `ununununununununununununununununununun` bajo licencia Apache 2.0 y no se trata de un modelo nuevo, sino de un esquema de compresión que combina una corriente base de 4 bits (`phi-lattice v2`) con una segunda corriente de 4 bits que almacena el residuo exacto `R = W_bf16 - W_v2` de cada una de las 126 capas cuantizadas.

El problema que aborda es la pérdida de calidad típica de la cuantización agresiva: un único ajuste a 4 bits degrada la relación señal-ruido de cuantización (SQNR) hasta 19,48 dB y casi duplica la perplejidad del modelo original (de 90,82 a 161,27). La corriente de residuo o "cashback" recupera la señal hasta 39,17 dB con un coste efectivo de ~8,5 bits por peso, la mitad del tamaño de BF16, y devuelve la perplejidad a 90,59, prácticamente idéntica a la del modelo en BF16.

Es relevante ahora porque demuestra, con mediciones reproducibles en CPU y GPU (L4, MPS), que es posible archivar pesos casi indistinguibles del original en la mitad de espacio sin calibración ni GPU durante la construcción. Conviene subrayar, no obstante, que el modelo subyacente de 270M es débil por tamaño: la técnica elimina el daño de la cuantización, no las limitaciones del modelo pequeño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parámetros totales | 268.098.176 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits por flujo (dos flujos de 4 bits, ~8,5 bpw efectivos); el loader soporta `low_vram_4bit` y `unrolled_bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` empaquetado (`gemma3_270m_phi_v2_cashback_packed_4bit.pt`, 421,9 MiB, sha256 `a91fb6b5…`); también se publica GGUF del modelo base para comparación; carga vía `phi_loader.py` con `transformers` |
| Modelo base | `unsloth/gemma-3-270m-it` |
| Tamaño del repo | 1,0 GB |
| Descargas | 3237 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Gemma 3 en su variante de texto (`gemma3_text`) con 268 millones de parámetros, afinado para instrucciones (sufijo `-it`). Sobre él, este repositorio no reentrena nada: aplica una compresión post-entrenamiento de dos corrientes. La primera es la cuantización `phi-lattice v2` a 4 bits, publicada de forma byte-idéntica en el repo hermano `gemma-3-270m-it-phi-lattice-v2`. La segunda añade, para cada una de las 126 capas cuantizadas, un flujo de 4 bits con el residuo exacto entre los pesos BF16 y los reconstruidos por v2.

La construcción es *data-free*: no requiere calibración ni conjunto de datos, y se ejecutó en CPU y Mac sin GPU. El resultado se empaqueta en un único `.pt` de 421,9 MiB que, al descomprimirse y sumarse, reconstruye los pesos BF16 con 39,17 dB de SQNR. El autor indica que la misma técnica se verificó sobre embeddings de Qwen3-4B (39,28 dB) y embeddinggemma-2 (39,21 dB). El cargador `phi_loader.py` es retrocompatible: también carga archivos `phi_lattice_v2_packed_4bit` sin la clave `cashback_layers`.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste de instrucciones del modelo base.
- Razonamiento básico y respuesta a instrucciones; el autor advierte que a 270M el rendimiento en MMLU está cerca del azar y GSM8K en el suelo de ruido.
- Generación de código y matemáticas muy limitada por el tamaño del modelo (no se reportan mejoras específicas).
- No se documenta soporte de *tool calling* ni de *function calling*.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo *thinking*, visión ni audio.
- Capacidad destacable del artefacto: reconstrucción de pesos BF16 casi sin pérdida a ~8,5 bpw, útil como técnica de archivo y despliegue de bajo consumo de memoria.

## Casos de uso

- Archivado de pesos de bajo coste: usar el par de flujos para almacenar una versión casi indistinguible de BF16 (39,17 dB SQNR) ocupando la mitad de espacio, útil en repositorios con restricciones de almacenamiento.
- Despliegue en dispositivos con VRAM limitada: cargar en modo `low_vram_4bit` manteniendo ambos flujos empaquetados para ejecutar el modelo conversacional en GPU de gama baja o en Apple Silicon vía MPS.
- Prototipado de pipelines conversacionales: emplear el modelo como sustituto ligero en pruebas de integración de chatbots antes de escalar a modelos mayores, aprovechando su reducido footprint.
- Evaluación de técnicas de cuantización: servir como referencia reproducible para comparar SQNR, perplejidad y precisión en benchmarks frente a Q4_K_M y Q8_0 de llama.cpp.
- Investigación en compresión de modelos: replicar el esquema de residuo "cashback" sobre otros modelos pequeños (el autor lo validó en Qwen3-4B y embeddinggemma-2) para estudiar el compromiso tamaño-calidad.
- Generación de texto de baja latencia en CPU: al caber holgadamente en memoria de sistema y no requerir GPU para la carga, es adecuado para demos locales y entornos sin acelerador.
- Filtrado y clasificación de texto simple: tareas de etiquetado o resumen muy acotado donde la debilidad del modelo de 270M no sea crítica y prime el coste.

## Benchmarks y rendimiento

Datos publicados por el autor (PPL = perplejidad, menor es mejor; el resto son precisiones):

| Checkpoint | SQNR vs BF16 | PPL (6 textos, FP32) | HellaSwag acc_norm | MMLU acc | GSM8K strict | IFEval prompt_strict |
|---|---:|---:|---:|---:|---:|---:|
| BF16 `unsloth/gemma-3-270m-it` | — | 90,82 | 39,29% | 25,08% | 2,43% | 24,21% |
| `phi-lattice v2` (solo flujo base) | 19,48 dB | 161,27 | 37,93% | 25,94% | 0,61% | 17,74% |
| `Q4_K_M` (llama.cpp, ~4,5 bpw) | 26,80 dB | 99,30 | 39,12% | 24,88% | 1,36% | 17,56% |
| `Q8_0` (llama.cpp, 8,7 bpw) | 44,89 dB | 91,43 | 39,26% | 25,11% | 2,73% | 24,03% |
| **`v2 + cashback` (este repo, ~8,5 bpw)** | **39,17 dB** | **90,59** | 39,31% | 24,93% | 2,20% | 23,11% |

Notas del autor: la perplejidad se midió con `gecko_experiment.EVAL_TEXTS` en FP32; Q8_0 se midió en CPU desde el GGUF publicado el 23 de noviembre de 2026; las filas de lm-eval de cashback y Q4_K_M provienen de `evals/lm_eval_gemma_cashback/` y `evals/lm_eval_q4km_gemma/` (HellaSwag de cashback en MPS, el resto en L4); las cuatro celdas de Q8_0 son mediciones en L4. El autor reconoce que Q8_0 tiene mayor SQNR (44,89 dB frente a 39,17 dB) y que el cashback iguala la perplejidad de BF16 pero no supera la fidelidad de pesos de Q8_0.

## Requisitos de hardware

- VRAM estimada: el archivo empaquetado ocupa 421,9 MiB; en modo `low_vram_4bit` ambos flujos permanecen empaquetados, por lo que el consumo de pesos ronda los ~0,5 GB, más activaciones y overhead del runtime.
- En modo `unrolled_bf16` los pesos se despliegan a BF16 (≈0,54 GB para 268M parámetros), duplicando aproximadamente el uso de memoria frente al modo empaquetado.
- GPU recomendadas: el autor reporta ejecuciones en NVIDIA L4 y en Apple Silicon (MPS); cualquier GPU con ≥1 GB de VRAM libre es suficiente. También funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente con al menos ~1 GB de VRAM libre, y en Mac con MPS.
- Opciones de despliegue: carga mediante `phi_loader.py` + `transformers` (`AutoTokenizer` desde el repo); el autor publica además GGUF del modelo base para llama.cpp (`q8/gemma3_270m_q8.gguf`, 0,292 GB, 8,7 bpw) como referencia. No se documenta compatibilidad directa con vLLM, TGI u Ollama para el formato empaquetado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SQNR vs BF16 | PPL | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| `gemma-3-270m-it-phi-lattice-v2-cashback` | 268M | no disponible | 39,17 dB | 90,59 | Apache 2.0 | `.pt` empaquetado + loader |
| `phi-lattice v2` (solo flujo base) | 268M | no disponible | 19,48 dB | 161,27 | Apache 2.0 | `.pt` empaquetado |
| `Q4_K_M` (llama.cpp) | 268M | no disponible | 26,80 dB | 99,30 | Apache 2.0 (base) | GGUF |
| `Q8_0` (llama.cpp) | 268M | no disponible | 44,89 dB | 91,43 | Apache 2.0 (base) | GGUF |

La comparación relevante es contra los formatos de cuantización estándar del mismo modelo base: Q4_K_M ocupa menos espacio pero degrada más la señal; Q8_0 conserva mejor los pesos (44,89 dB) pero ocupa más (~8,7 bpw frente a ~8,5 bpw del cashback) y su perplejidad es ligeramente superior (91,43 frente a 90,59). No se dispone de comparación con otros modelos de 270M en la información proporcionada.

## Limitaciones y advertencias

- El modelo base de 270M es intrínsecamente débil: MMLU ≈ azar (24,93%) y GSM8K en el suelo de ruido (2,20%); el cashback elimina el daño de la cuantización, no mejora la capacidad del modelo.
- El autor reconoce que Q8_0 tiene mayor SQNR (44,89 dB) que este archivo (39,17 dB); el cashback iguala la perplejidad de BF16 pero no es la reconstrucción de pesos más fiel.
- Riesgo de alucinación elevado por el reducido tamaño del modelo; no apto para tareas que exijan fiabilidad factual sin verificación.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Longitud de contexto no disponible; no se debe asumir una ventana larga.
- El formato empaquetado requiere el cargador `phi_loader.py`; no es directamente compatible con runtimes estándar (vLLM, TGI, Ollama) salvo conversión.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/gemma-3-270m-it` y de la familia Gemma 3.
- El repositorio tiene 0 likes y un autor anónimo (`ununununununununununununununununununun`); la trazabilidad y el mantenimiento no están garantizados.
- No se documentan sesgos específicos; se heredan los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ununununununununununununununununununun/gemma-3-270m-it-phi-lattice-v2-cashback
- Repo hermano (flujo base v2): https://huggingface.co/ununununununununununununununununununun/gemma-3-270m-it-phi-lattice-v2
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- No se han encontrado papers, blogs, repos de código ni demos adicionales en la información proporcionada.
