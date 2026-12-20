# nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C2-Lite-95B-A7B es una cuantización GGUF mixta no oficial del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI (revisión `9cd610c3`), desarrollada por Nived Rajendran (@nivhypyr) como parte del proyecto independiente Contour. El modelo base es un transformer MoE (Mixture of Experts) de 95B parámetros totales con aproximadamente 7B activos por token, preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition.

La contribución principal de esta ficha es la compresión: el archivo pesa 29,40 GB (2,3878 bits por peso), lo que permite ejecutarlo en un Mac Apple Silicon de 64 GB con menos de 30 GB de RAM residente en contexto de 4K, manteniendo 76,37 tokens/s de decodificación en un Apple M5 Max. Incluye la cabeza MTP (multi-token prediction) embebida en el mismo archivo (1,13 GB), evitando descargas separadas.

Es relevante ahora porque demuestra que un MoE de ~95B puede caber en memoria unificada de hardware de consumo con calidad de divergencia KL inferior a cuantizaciones comparables más pesadas (APEX-I-Mini de 39,51 GB, DMix-IQ3_XXS de 36,28 GB, Contour C1 de 37,52 GB). Se trata de una Research Preview v0.1 con resultados preliminares de una sola máquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con cabeza MTP embebida |
| Parametros totales | 98,49B almacenados (95,19B en el tronco principal) |
| Parametros activos | 6,76B |
| Longitud de contexto | No disponible (evaluado a 4K en la model card) |
| Tipos de cuantizacion | Mixta: IQ2_XXS, IQ2_XS, IQ3_XXS, IQ1_S, Q2_K, Q4_K, Q5_K, Q6_K, Q8_0, IQ4_XS, F32 |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI con 95B parámetros totales y ~7B activos, preentrenado conjuntamente con NVIDIA en el marco de la Nemotron Coalition. La cuantización Contour C2-Lite aplica una asignación de precisión guiada por sensibilidad: los expertos enrutados usan IQ2_XXS (34 tensores, 54,76B parámetros, 14,12 GB), IQ2_XS (11 tensores, 17,72B, 5,12 GB) e IQ3_XXS (7 tensores, 11,27B, 4,32 GB), mientras que las proyecciones compartidas y del tronco retienen mayor precisión (Q5_K, Q6_K, Q8_0, F32).

El pipeline de compresión incluye: requantización MXFP4 independiente desde los pesos de referencia originales; balanceo de signo con ceros exactos antes de la cuantización IQ de ggml para mitigar el sesgo DC documentado en `ggml-org/llama.cpp#35179`; refinamiento de código por descenso de coordenadas consciente de activaciones en proyecciones up enrutadas y down activas (sin bytes adicionales); y una cabeza MTP de 27 tensores (`blk.40`, 1,13 GB) embebida en el mismo archivo. El informe técnico completo y el pipeline están en preparación y no se han publicado, por lo que la reproducibilidad desde cero no está garantizada.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y capacidades de lenguaje heredadas del modelo base MoE de Mistral.
- Multi-token prediction (MTP) integrada en el mismo GGUF, lo que permite decodificación especulativa nativa con llama.cpp.
- Ejecución local en Apple Silicon con llama.cpp (build `b13448` / `3ea58b1`+).
- Compatible con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Modo thinking / visión / audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac de 64 GB: el modelo cabe en menos de 30 GB de RAM residente con contexto de 4K (29,80–29,89 GB medidos, 3/3 réplicas, sin crecimiento de swap), lo que permite ejecutar un MoE de ~95B en un Apple M5 Max a 76,37 tok/s.
- Asistentes conversacionales en local sin conexión: el pipeline `text-generation` con tag `conversational` y la ventana de contexto suficiente para diálogos multi-turno permiten desplegar un chatbot privado en hardware de consumo.
- Decodificación especulativa acelerada: la cabeza MTP embebida (1,13 GB, 27 tensores) permite usar la decodificación especulativa de llama.cpp sin descargar un archivo MTP separado, reduciendo latencia en generación larga.
- Prototipado de investigación en compresión de modelos: el layout de tensores está documentado y la cuantización es reproducible byte a byte (SHA-256 verificable), lo que sirve como referencia para estudiar asignación de precisión por sensibilidad en MoE.
- Evaluación de calidad bajo compresión agresiva: útil para comparar divergencia KL en held-out frente a otras cuantizaciones (APEX-I-Mini, DMix-IQ3_XXS, Contour C1) en entornos con presupuesto de memoria estricto.
- Servicio de generación de texto en estaciones de trabajo con memoria unificada: el tamaño de 29,40 GB permite coexistir con otros procesos en máquinas de 64 GB, algo inviable con cuantizaciones de 36–40 GB.
- Integración en pipelines de llama.cpp: al ser un GGUF estándar con MTP, se puede cargar directamente en servidores `llama-server` para exponer una API compatible con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta métricas de eficiencia y calidad de compresión:

| Metrica | Valor |
|---|---|
| Tamano del archivo | 29,40 GB (29.397.340.000 bytes) |
| Bits por peso (global) | 2,3878 BPW |
| Bits por peso (tronco principal) | 2,3758 BPW |
| RAM residente a 4K contexto | 29,80–29,89 GB (3/3 replicas) |
| Crecimiento de swap | 0 |
| Velocidad de decodificacion (Apple M5 Max, 64 GB) | 76,37 tok/s |
| Divergencia KL en held-out | Inferior a APEX-I-Mini (39,51 GB), DMix-IQ3_XXS (36,28 GB) y Contour C1 (37,52 GB) |

Los resultados son preliminares, de una sola máquina (Apple M5 Max, 64 GB) y con subconjuntos emparejados en lugar de suites completas.

## Requisitos de hardware

- VRAM/RAM estimada: ~30 GB para el archivo GGUF más overhead de contexto; la model card mide 29,80–29,89 GB de RAM residente a 4K de contexto.
- GPU recomendadas: Apple M5 Max con 64 GB de memoria unificada (configuración evaluada). Para GPUs NVIDIA/AMD no hay datos en la información proporcionada.
- Cabe en GPU de consumo: sí en Apple Silicon de 64 GB (M5 Max verificado); no hay datos para RTX 4090 (24 GB) ni otras GPUs de consumo, que por capacidad de VRAM no podrían cargar el archivo completo sin offload.
- Opciones de despliegue: llama.cpp (build `b13448` / `3ea58b1`+), `llama-server` (compatible con endpoints). vLLM, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: 76,37 tok/s de decodificación en Apple M5 Max, 64 GB, contexto 4K.

## Comparativa con modelos similares

| Modelo | Tamano | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Contour C2-Lite-95B-A7B-MTP | 29,40 GB | 98,49B (6,76B activos) | No disponible | mistral-5-ecosystem-open-weight-license | MTP embebida; KL inferior a comparadores |
| APEX-I-Mini | 39,51 GB | No disponible | No disponible | No disponible | Comparador local; KL superior a C2-Lite |
| DMix-IQ3_XXS (`dfe5881b`) | 36,28 GB | No disponible | No disponible | No disponible | Comparador histórico de Me-Daniel |
| Contour C1 | 37,52 GB | No disponible | No disponible | No disponible | Generación anterior de Contour |
| Contour C2 (Regular, en desarrollo) | ~37,4 GB | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Versión completa pendiente |
| Contour C2-UltraLite (planificado) | TBD | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Sin MTP, presupuestos de memoria más ajustados |

## Limitaciones y advertencias

- Research Preview v0.1: resultados preliminares de una sola máquina; los números de tareas downstream provienen de subconjuntos emparejados, no de suites completas.
- Proyecto no oficial: no está afiliado ni respaldado por Mistral AI ni por NVIDIA.
- Reproducibilidad: el informe técnico y el pipeline completo no se han publicado; la compresión no es reproducible desde cero con la información actual.
- Licencia `mistral-5-ecosystem-open-weight-license` (other): es necesario revisar `LICENSE.md` para restricciones de uso comercial y redistribución.
- Riesgo de alucinación: no cuantificado en la información disponible; las cuantizaciones agresivas (IQ1_S, IQ2_XXS) pueden degradar la fidelidad en tareas sensibles.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe.
- Contexto máximo no especificado: las mediciones de memoria son a 4K; contextos mayores incrementarán la RAM residente y pueden superar el presupuesto de 30 GB.
- Hardware evaluado limitado a Apple M5 Max: no hay datos de rendimiento en GPUs NVIDIA/AMD ni en configuraciones con offload.
- Versiones futuras (Regular C2, UltraLite) cambiarán respecto al candidato interno C2-RC0 mostrado en gráficas.

## Enlaces

- Hugging Face: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor: https://huggingface.co/nivhypyr
- Issue de llama.cpp sobre sesgo DC en cuantización IQ: https://github.com/ggml-org/llama.cpp/issues/35179
- Especificaciones del layout de tensores: `LITE_SPECS_MODEL_CARD.md` (en el repositorio de Hugging Face)
- Sumas de verificación: `SHA256SUMS` (en el repositorio de Hugging Face)
- Licencia: `LICENSE.md` (en el repositorio de Hugging Face)
