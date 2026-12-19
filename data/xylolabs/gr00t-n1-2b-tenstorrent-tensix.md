# Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix

## Resumen

GR00T-N1-2B-Tenstorrent-Tensix es una versión cuantizada en formatos de bloque de punto flotante (BFP8 y BFP4) del modelo fundacional de robótica nvidia/GR00T-N1-2B, preparada por Xylolabs para su uso sobre la arquitectura Tensix de Tenstorrent. Se trata de un modelo visión-lenguaje-acción (VLA) de 2.000 millones de parámetros que combina un backbone VLM Eagle-2 con una cabeza de acción DiT de 16 capas entrenada mediante flow matching, orientado a la generación de trayectorias de manipulación robótica a partir de observaciones visuales e instrucciones en lenguaje natural.

La relevancia de esta publicación radica en que traslada los pesos del modelo a las rejillas nativas `[in, out]` de TT-NN mediante calibración OBS/GPTQ, reduciendo el repositorio a 8,8 GB en dos variantes (`bfp8/` y `bfp4/`, 4,38 GB cada una) con pérdidas de precisión muy contenidas frente a la referencia BF16. No obstante, el propio autor advierte de que el runtime `tensix-runner` todavía no ejecuta GR00T sobre silicio Blackhole, por lo que la validación disponible es de precisión numérica y no de despliegue cerrado en hardware Tenstorrent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA: backbone VLM Eagle-2 + cabeza de acción DiT de 16 capas con flow matching |
| Parámetros totales | 2B (según el modelo base nvidia/GR00T-N1-2B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP8 y BFP4 (block floating point sobre rejilla TT-NN `[in, out]`, calibración OBS/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-license (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors (BF16 con pesos precalibrados a rejillas BFP8/BFP4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del GR00T-N1-2B de NVIDIA: un backbone de visión-lenguaje Eagle-2 que procesa observaciones visuales e instrucciones textuales, acoplado a una cabeza de acción DiT (Diffusion Transformer) de 16 capas que genera acciones mediante flow matching. El checkpoint base corresponde a la revisión `fc879581ca32` de nvidia/GR00T-N1-2B.

La modificación introducida por Xylolabs consiste en la cuantización de ambos componentes (backbone VLM y cabeza de acción) a formatos de bloque BFP8 y BFP4, calibrados con OBS/GPTQ sobre la rejilla nativa `[in, out]` de TT-NN. La variante `bfp8/` empaqueta los pesos en carga (packed on load), mientras que `bfp4/` aplica OBS/GPTQ y alcanza coincidencia exacta en las 345/345 operaciones `[in, out]` evaluadas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales e instrucciones en lenguaje natural (pipeline `robotics`).
- Comprensión visión-lenguaje mediante el backbone Eagle-2, evaluada con métricas de similitud de representaciones (VLM Cosine y VLM Rel-L2).
- Planificación de trayectorias de acción mediante flow matching en la cabeza DiT de 16 capas.
- Ejecución en bucle cerrado en entornos de simulación tipo LIBERO (validado en el checkpoint hermano GR00T-N1.7-LIBERO).
- Soporte de tool calling, agentes multi-paso, modo thinking, audio u otras capacidades conversacionales: no disponible en la información proporcionada.

## Casos de uso

- Manipulación robótica en simulación: evaluación de políticas VLA sobre suites LIBERO (Spatial, Object, Goal, Long) para comparar el impacto de la cuantización BFP8/BFP4 frente a BF16 antes de trasladar la política a hardware real.
- Despliegue en aceleradores Tenstorrent: preparación de pesos ya empaquetados en la rejilla TT-NN `[in, out]` para reducir el trabajo de compilación y calibración cuando el runtime `tensix-runner` incorpore soporte para GR00T sobre Blackhole.
- Investigación en cuantización de modelos VLA: el repositorio incluye `quant_report.json`, `BENCHMARKS.md` y `MANIFEST`, lo que permite reproducir y auditar la receta OBS/GPTQ sobre un modelo de robótica de 2B.
- Integración en pipelines de robótica industrial con restricciones de memoria: la variante `bfp4/` ocupa 4,38 GB y mantiene una PCC de acción de 0,9964 frente a BF16, adecuada para entornos con presupuesto de memoria ajustado.
- Benchmarking de precisión numérica: comparación directa entre RTN `bfloat4_b` nativo y OBS/GPTQ sobre las mismas 40 tramas de LIBERO, útil para decidir el esquema de cuantización en producción.
- Base para fine-tuning posterior: al conservar los pesos en safetensors BF16 precalibrados, el checkpoint puede servir como punto de partida para ajuste específico de tareas antes de volver a cuantizar.

## Benchmarks y rendimiento

Evaluación sobre 40 tramas de manipulación LIBERO retenidas, medida en NVIDIA H200 (PyTorch 2.9.0+cu128, transformers 4.57.3) frente a la referencia BF16:

| Variante | Carpeta / Bytes | Action PCC | Action Cosine | Action nRMSE (/std) | Action MSE | VLM Cosine | VLM Rel-L2 | TT-NN `[in, out]` Exact |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | - | 1,000000 | 1,000000 | 0,00000 | 0,000000 | 1,000000 | 0,00000 | - |
| Xylolabs `bfp8/` (TT-NN packed) | `bfp8/` (4,38 GB) | 0,998891 | 0,998890 | 0,04711 | 0,001588 | 0,997141 | 0,07577 | packed on load |
| RTN `bfloat4_b` nativo `[in, out]` | comparador | 0,987171 | 0,987166 | 0,16012 | 0,018344 | 0,834097 | 0,59229 | 345/345 |
| Xylolabs `bfp4/` (OBS/GPTQ) | `bfp4/` (4,38 GB) | 0,996389 | 0,996390 | 0,08498 | 0,005167 | 0,973849 | 0,22727 | 345/345 |

Evaluación en bucle cerrado de la receta OBS/GPTQ `[in, out]` sobre el checkpoint hermano nvidia/GR00T-N1.7-LIBERO en MuJoCo:

| Suite | Episodios por brazo | Resultado OBS/GPTQ | Referencia BF16 |
|---|---:|---:|---:|
| LIBERO-Spatial | 100 | 98,0 % | - |
| LIBERO-10 Long | 50 | 96,0 % | - |
| Combinado | 150 | 146/150 | 143/150 |

## Requisitos de hardware

- VRAM estimada para inferencia: cada variante (`bfp8/` o `bfp4/`) ocupa 4,38 GB en disco; el repositorio completo son 8,8 GB. La carga en memoria depende del runtime y del empaquetado, no disponible en detalle.
- GPU recomendadas: la evaluación de precisión se realizó en NVIDIA H200; no se especifican requisitos mínimos de GPU para inferencia.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: pesos en safetensors BF16 precalibrados a rejillas TT-NN; el runtime de referencia es `XylolabsInc/tensix-runner`, que según el autor todavía no ejecuta GR00T sobre silicio Blackhole. No se documentan opciones vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix | 2B | no disponible | nvidia-license | Hugging Face, 0 descargas | Cuantizado BFP8/BFP4, orientado a TT-NN |
| nvidia/GR00T-N1-2B | 2B | no disponible | nvidia-license | Hugging Face (modelo base) | Referencia BF16 sin cuantizar |
| nvidia/GR00T-N1.7-LIBERO | no disponible | no disponible | no disponible | Hugging Face | Checkpoint hermano usado para evaluación en bucle cerrado |
| RTN `bfloat4_b` nativo `[in, out]` | 2B | no disponible | nvidia-license | Comparador interno | PCC de acción 0,9872; peor que OBS/GPTQ |

## Limitaciones y advertencias

- El runtime `tensix-runner` no ejecuta GR00T sobre silicio Tenstorrent Blackhole todavía; el modelo no es desplegable de extremo a extremo en ese hardware con la información disponible.
- La evaluación de precisión se limita a 40 tramas de LIBERO en H200; no hay validación en bucle cerrado sobre GR00T-N1-2B (la del bucle cerrado corresponde al checkpoint hermano GR00T-N1.7-LIBERO).
- La cuantización BFP4 introduce degradación medible en el backbone VLM (VLM Cosine 0,9738 y VLM Rel-L2 0,2273 frente a 1,0 y 0,0 en BF16), mayor que en la cabeza de acción.
- La licencia nvidia-license impone restricciones de uso comercial que deben revisarse en el archivo LICENSE antes de cualquier despliegue en producción.
- Proyecto comunitario independiente, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se proporcionan datos sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base.
- El modelo está orientado a robótica y no a generación de texto general; su uso fuera de tareas VLA no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1-2B
- Revisión upstream: https://huggingface.co/nvidia/GR00T-N1-2B/tree/fc879581ca32
- Checkpoint hermano: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Repositorio del runtime: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: BENCHMARKS.md (en el repositorio de Hugging Face)
- Informe de cuantización: quant_report.json (en el repositorio de Hugging Face)
- Manifiesto: MANIFEST (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
