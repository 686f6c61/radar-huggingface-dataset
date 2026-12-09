# patrickamadeus/scienceworld_Llama-3.2-3B_IWM_bs32_WM.4963.4963_ILallturns.465.465

## Resumen

El modelo `scienceworld_Llama-3.2-3B_IWM_bs32_WM.4963.4963_ILallturns.465.465`, publicado por el usuario patrickamadeus en Hugging Face, es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta. Por la nomenclatura del identificador ("scienceworld", "IWM", "WM", "ILallturns") y por el tamaño del checkpoint, se trata con alta probabilidad de un experimento de investigación orientado a entornos interactivos tipo *ScienceWorld* (razonamiento científico en mundos simulados), posiblemente en el marco de entrenamiento de modelos de mundo (*world models*) o de imitación de trayectorias por turnos. No obstante, la model card publicada no incluye descripción funcional, dataset ni hiperparámetros, por lo que la mayoría de los detalles técnicos deben considerarse no disponibles.

El modelo conserva la arquitectura y el tokenizador del Llama 3.2 3B Instruct original: un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros, con ventana de contexto de 128.000 tokens (heredada del modelo base, aunque no se documenta si el fine-tuning la preserva). El repositorio ocupa 7,2 GB en formato safetensors y acumula 31 descargas y 0 likes en el momento de la consulta, lo que lo sitúa como un artefacto de investigación de nicho más que como un modelo listo para producción.

Su relevancia es limitada fuera del contexto experimental del autor: no hay benchmarks publicados, no se especifican idiomas ni composición del dataset, y la licencia es la Llama 3.2 Community License, que impone restricciones de uso comercial y de redistribución. Aun así, resulta útil como referencia para quienes investigan fine-tuning de Llama 3.2 3B sobre tareas de razonamiento interactivo o agentes en entornos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), heredada del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precisión original; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés, pero el fine-tuning no documenta idiomas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Autor | patrickamadeus |
| Fecha de creacion | 2026-12-03 |
| Ultima actualizacion | 2026-12-04 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante SFT y RLHF/DPO; el fine-tuning de patrickamadeus parte de ese checkpoint ya alineado.

No se dispone de información sobre el dataset de ajuste, el número de tokens de entrenamiento, la composición de las trayectorias ni si se empleó RL, DPO o simple SFT supervisado. El identificador sugiere un entrenamiento por lotes (bs32) sobre trayectorias interactivas completas ("ILallturns") en el entorno ScienceWorld, con algún tipo de modelado de mundo ("IWM", "WM") y un paso de entrenamiento concreto (4963.4963 / 465.465). No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá de la del modelo base.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del Llama 3.2 3B Instruct.
- Razonamiento científico y de sentido común en entornos simulados tipo ScienceWorld (presunción por el nombre del checkpoint; no verificado en la model card).
- Soporte de conversaciones multi-turno, dado que el modelo base es Instruct.
- Posible soporte de tool calling y function calling heredado del modelo base, aunque no se documenta explícitamente en este fine-tuning.
- Capacidades multilingües del modelo base (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés), sin garantía de que el fine-tuning las preserve.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en agentes sobre entornos simulados: usar el modelo como política para resolver tareas de ScienceWorld y comparar su rendimiento frente al Llama 3.2 3B Instruct sin ajustar.
- Reproducción de experimentos de modelado de mundo: el checkpoint permite replicar el pipeline de entrenamiento descrito en el identificador (lotes de 32, trayectorias completas por turnos).
- Generación de trayectorias sintéticas para *data augmentation* en tareas de razonamiento científico paso a paso.
- Evaluación de fine-tuning de bajo coste: con 3,6B parámetros cabe en una GPU de 24 GB en fp16 y sirve como banco de pruebas para metodologías de ajuste.
- Estudio de degradación de capacidades tras fine-tuning: comparar el modelo con su base en benchmarks estándar para medir olvido catastrófico.
- Prototipado de asistentes conversacionales de dominio científico en investigación académica, siempre que se respete la licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización 8 bits: en torno a 4 GB; en 4 bits (si se generan pesos GGUF/AWQ, no publicados): aproximadamente 2,5 GB.
- GPU recomendadas: NVIDIA A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4070 Ti (12 GB) en fp16 con contexto corto; en 4 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: transformers (PyTorch), vLLM y TGI para serving; llama.cpp y Ollama si se convierten los pesos a GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IWM (este) | 3,6B | No documentado (base: 128k) | Llama 3.2 | Hugging Face, 31 descargas | Fine-tuning de investigación sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | Llama 3.2 | Hugging Face, ampliamente usado | Base oficial de Meta, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,1B | 32k (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa permisiva con buen rendimiento multilingüe |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa permisiva con foco en razonamiento |

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe dataset, hiperparámetros, métricas ni limitaciones, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo elevado de alucinación y de comportamiento fuera de distribución, ya que se desconoce el alcance del fine-tuning y si se preservaron las salvaguardas del modelo base.
- Posible olvido catastrófico de las capacidades originales del Llama 3.2 3B Instruct tras el ajuste sobre trayectorias de ScienceWorld.
- Idiomas soportados no documentados; el fine-tuning podría haber degradado el multilingüismo del modelo base.
- Licencia Llama 3.2 Community License: restricciones de uso comercial, obligación de atribución ("Built with Llama") y límite de 700 millones de usuarios mensuales para el licenciatario, además de cláusulas de uso aceptable.
- No hay versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware limitado requiere conversión manual.
- El identificador del modelo incluye fechas futuras (2026) y metadatos atípicos; conviene verificar la procedencia antes de usarlo en producción.
- Sesgos conocidos del modelo base (Llama 3.2) no mitigados de forma explícita en este fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IWM_bs32_WM.4963.4963_ILallturns.465.465
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno ScienceWorld (referencia del dominio): https://github.com/allenai/scienceworld
