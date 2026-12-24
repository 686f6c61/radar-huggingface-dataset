# VoidOSS/Cosmic-v0.7-4B-100-min

## Resumen

Cosmic v0.7 `4B-100-min` es un modelo de lenguaje de tipo Sparse MoE entrenado desde cero por VoidOSS (autoría de Talmeez Ahmad, 2026) y publicado bajo licencia Apache 2.0. Su característica técnica principal es que prescinde por completo de la autoatencion clásica `Q × K^T` y de la caché KV: implementa un mecanismo propio denominado `ScopedAttention v2` con estado lento de 1.024 tokens, junto con una pila de expertos dispersos de tipo `Block-64 INT8-SR` sobre un tronco compartido en BF16.

El checkpoint corresponde a 100 minutos de entrenamiento real sobre una única GPU de consumo NVIDIA GeForce RTX 4060 Ti de 8 GB (742 pasos, aproximadamente 6,08 millones de tokens), lo que lo convierte en una demostración de viabilidad de entrenamiento *from scratch* en hardware doméstico con una pila escrita íntegramente en Rust y CUDA nativa, sin PyTorch. El modelo tiene 4,13B parámetros totales con 499,41M activos por token.

Resulta relevante para investigadores interesados en alternativas a la atención cuadrática, en el entrenamiento de modelos desde cero con presupuestos de cómputo mínimos y en arquitecturas MoE cuantizadas con estado recurrentes sin caché KV. La etapa `--aligned` corrige la deriva de estado entre ejemplos y reduce el `val_BPC` inicial de 1,8659 a 0,6910.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE con `ScopedAttention v2` (sin `Q × K^T`, sin caché KV) y estado lento de 1.024 tokens; tronco compartido BF16 y expertos `Block-64 INT8-SR` |
| Parametros totales | 4.132.721.664 (4,13B); configuración `L=20, D=1536, F_exp=1792, 24E/Top-2` |
| Parametros activos | 499,41M por token (MoE top-2 sobre 24 expertos) |
| Longitud de contexto | 1.024 tokens de estado lento (`ScopedAttention v2`); ventanas de entrenamiento de 512 tokens; longitud máxima declarada no disponible |
| Tipos de cuantizacion | Checkpoint de despliegue `cosmic-cb` de 4 bits (3,85 GB frente a 7,70 GB en BF16, RMSE 0,00127); expertos internos `Block-64 INT8-SR` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `ccosmic-cb` (checkpoint de despliegue 4-bit, 3,85 GB), `ccosmic` (checkpoint CSM7 completo, 8,21 GB), tokenizador `cbpe` (BPE-6144) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido modificado que elimina la autoatención clásica: `ScopedAttention v2` sustituye `Q × K^T` por un mecanismo con estado lento de 1.024 tokens que elimina la necesidad de caché KV en inferencia. El cuerpo del modelo combina un tronco compartido en BF16 con 24 expertos por capa de tipo `Block-64 INT8-SR`, activando dos expertos por token (`Top-2`) con dimensión de experto `F_exp=1792`. El modelo tiene 20 capas (`L=20`) y dimensión oculta 1536, lo que da lugar a los 4,13B parámetros totales y 499,41M activos.

El entrenamiento es íntegramente *from scratch*, sin PyTorch, sin FineWeb-Edu, sin datos de DeepSeek y sin destilación de otros LLM. La etapa 4 (`--aligned`, de 75 a 100 minutos) entrena los 4,13B parámetros con ejemplos que comienzan siempre en `t=0` (`state=0`, coincidiendo bit a bit con la inferencia en vivo) y con pérdida de entropía cruzada enmascarada solo en la respuesta (`0xFFFF` enmascara el prompt `User:` y el relleno). Esta corrección elimina la deriva de estado entre ejemplos que afectaba a los checkpoints `50-min` y `75-min`, donde las ventanas aleatorias de 512 tokens se cortaban a mitad de documento sin reiniciar el estado de `ScopedAttention v2` en `<|eot|>`. El resultado es una caída de `val_BPC` en `t=0` de 1,8659 a 0,6910 en una sola etapa de 25 minutos. El optimizador propietario es `Cosmic Optimizer v4`, con memoria fijada (pinned RAM).

## Capacidades

- Generación de texto en inglés con modo de continuación de conversación multi-turno mediante etiquetas `User:` y delimitadores de fin de turno (`<|eot|>`).
- Generación de código, con énfasis en Python (casos verificados como palíndromos en cadenas tipadas), JavaScript y Three.js (escenas con `Scene`, `PerspectiveCamera`, `PCFSoftShadowMap` y `OrbitControls`).
- Razonamiento matemático básico (resolución de problemas aritméticos de tipo "apples math").
- Ingesta de estado sin caché KV: la inferencia arranca siempre desde `state=0` sin necesidad de almacenar claves y valores, lo que reduce drásticamente el footprint de memoria.
- Cumplimiento de causalidad estricta verificado: `past_diff = 0.00e0`, `future_diff = 12.1550`.
- Capacidad de continuación multi-window sobre ventanas de 512 tokens en entrenamiento.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Investigación sobre atención sin producto `Q × K^T`: sirve como referencia reproducible para comparar `ScopedAttention v2` frente a alternativas con caché KV, medindo `val_BPC`, causalidad y uso de memoria con `past_diff` y `future_diff`.
- Inferencia en GPU de 8 GB para demostraciones locales: el checkpoint 4-bit de 3,85 GB ocupa 5,21 GB activos y 5,78 GB de pico en VRAM, permitiendo ejecutar el modelo completo en una RTX 4060 Ti sin desbordamiento a WDDM.
- Generación de código de utilidad en pipelines educativos: los casos verificados de Python y Three.js permiten usar el modelo como asistente de snippets en entornos de aprendizaje sin necesidad de infraestructura de servidor.
- Reproducción de entrenamiento from-scratch en hardware doméstico: el código fuente en Rust y CUDA nativa (`src/`, `cuda/cosmic_gpu.cu`, `build.rs`) permite a un investigador reentrenar el modelo 742 pasos en una GPU de consumo y comparar curvas de pérdida y BPC.
- Estudio de la deriva de estado y alineación de ventanas: la técnica `--aligned` de reinicio de estado en `t=0` y la pérdida enmascarada solo en respuesta sirven como caso de estudio para corregir drift en modelos recurrentes.
- Compresión de checkpoints de precisión reducida: la cuantización `ccosmic-cb` a 4 bits logra 2,00× de reducción con penalización de `val_BPC` de +0,0059 y RMSE de 0,00127, un caso útil para evaluar métodos de empaquetado con pérdida acotada.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| `val_BPC` en `t=0` (final alineado) | 0,6910 | 742 pasos acumulados, 0 WIPEs |
| Mejora de `val_BPC` en Stage 4 | -1,1749 | De 1,8659 a 0,6910 en 25 minutos |
| Pasos de entrenamiento | 742 | 100 minutos de reloj en RTX 4060 Ti 8 GB |
| Tokens totales de entrenamiento | ~6,08M | Entrenamiento from-scratch |
| Causalidad QA | `past_diff = 0.00e0`, `future_diff = 12.1550` | Verificado |
| Compresión 4-bit | 3,85 GB vs 7,70 GB BF16 | 2,00× de reducción, RMSE 0,00127 |
| `val_BPC` post-compresión | 0,6969 | Delta de +0,0059 |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,85 GB en disco para el checkpoint 4-bit (`ccosmic-cb`); en ejecución, 5,21 GB activos y 5,78 GB de pico en VRAM.
- GPU recomendadas: NVIDIA GeForce RTX 4060 Ti de 8 GB es el objetivo verificado; cualquier GPU CUDA con al menos 6 GB de memoria libre en la práctica debería acomodar el checkpoint 4-bit, aunque solo la 4060 Ti está verificada.
- Cabe en GPU de consumo: sí, de forma verificada en RTX 4060 Ti 8 GB con 91-100 % de utilización, 57-70 °C y sin desbordamiento a WDDM.
- Opciones de despliegue: pila propia en Rust con CUDA nativa (`build_cosmic_gpu.bat`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- El checkpoint completo CSM7 (`ccosmic`, 8,21 GB) está pensado para reanudar entrenamiento, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmic v0.7-4B-100-min | 4,13B | 499,41M (MoE top-2, 24 expertos) | Estado de 1.024 tokens; ventanas de 512 en entrenamiento | Apache 2.0 | Hugging Face (`VoidOSS/Cosmic-v0.7-4B-100-min`) |
| Cosmic v0.7-4B-75-min | 4,13B | 499,41M | Igual | Apache 2.0 | Hugging Face (`VoidOSS/Cosmic-v0.7-4B-75-min`) |
| Cosmic v0.7-4B-50-min | 4,13B | 499,41M | Igual | Apache 2.0 | Hugging Face (`VoidOSS/Cosmic-v0.7-4B-50-min`) |
| Modelos MoE de 4B con atención clásica (p. ej., arquitecturas tipo Mixtral o Qwen-MoE) | No disponible en la información de esta ficha | No disponible | No disponible | No disponible | No disponible |

La información disponible no incluye comparativas externas publicadas por el autor; las únicas referencias comparables documentadas son los checkpoints previos `50-min` y `75-min` de la misma familia.

## Limitaciones y advertencias

- Entrenamiento extremadamente limitado: 742 pasos y unos 6,08 millones de tokens desde cero implican un conocimiento factual mínimo y alta probabilidad de producciones incoherentes fuera de los dominios vistos; no es comparable a LLM preentrenados con billones de tokens.
- Solo inglés: el tokenizador BPE-6144 y los datos de entrenamiento son exclusivamente en inglés.
- Ventana efectiva de 1.024 tokens de estado lento y ventanas de entrenamiento de 512 tokens; el contexto máximo declarado no está especificado, por lo que no debe asumirse soporte más allá de este estado.
- Riesgo elevado de alucinación en tareas factuales y de razonamiento complejo, dado el volumen de entrenamiento.
- Sin soporte documentado de tool calling, function calling, agentes, visión ni audio.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el modelo `Legacy` no tiene garantías de exactitud ni soporte.
- Checkpoint marcado como `Legacy` y con 0 descargas en el momento de la ficha; no hay evidencia de la comunidad sobre estabilidad ni de una integración mantenida.
- Dependencia de la pila propietaria en Rust y CUDA nativa: no hay soporte para runtimes de inferencia estándar, lo que impide desplegarlo en infraestructuras habituales tipo TGI o vLLM sin trabajo de adaptación.
- El modo `--aligned` depende de arrancar en `state=0`; usar ventanas intermedias sin reinicio de estado reproduce la deriva documentada en los checkpoints anteriores.
- La cuantización 4-bit introduce una penalización medible de `val_BPC` (+0,0059) y un RMSE de 0,00127; no es exactamente equivalente al BF16.
- El "lossless 4-bit" del autor corresponde a la compresión del checkpoint con pérdida acotada, no a una equivalencia matemática sin error.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-100-min
- Código fuente: https://github.com/TerminalDev-1/Cosmic
- Checkpoint anterior `50-min`: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-50-min
- Checkpoint anterior `75-min`: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-75-min
- License: Apache 2.0 (https://www.apache.org/licenses/LICENSE-2.0)
