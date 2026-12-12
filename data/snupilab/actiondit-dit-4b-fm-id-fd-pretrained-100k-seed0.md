# snupilab/ActionDiT-DiT-4B-FM-ID-FD-Pretrained-100k-seed0

## Resumen

ActionDiT-DiT-4B-FM-ID-FD-Pretrained-100k-seed0 es un modelo de investigación publicado por el laboratorio snupilab en Hugging Face, orientado a robótica y etiquetado con las familias `actiondit` y `rep4act`. Se trata de un modelo de difusión con arquitectura transformer (DiT, Diffusion Transformer) destinado a la generación de acciones motoras, no a la generación de texto: el pipeline declarado es `robotics` y los tags apuntan a preentrenamiento sobre 100.000 episodios o muestras con una semilla fija (seed0). El nombre codifica variantes de configuración (FM, ID, FD) que no están documentadas en la información disponible.

El checkpoint contiene 5.792.993.313 parámetros reales en formato safetensors (unos 5,8 mil millones, pese a la etiqueta "4B" del identificador), con un repositorio de 19,5 GB. Fue creado el 12 de noviembre de 2026 y actualizado el 12 de diciembre de 2026. El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es acotada y experimental: no hay model card pública con detalles de entrenamiento, benchmarks ni licencia, y no registra descargas ni likes en el momento de la consulta. Debe tratarse como un artefacto de investigación para políticas de acción en robótica, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para generación de acciones; detalles no disponibles |
| Parametros totales | 5.792.993.313 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Tamano del repositorio | 19,5 GB |
| Acceso | restringido (gated) |
| Fecha de creacion / actualizacion | 2026-11-12 / 2026-12-12 |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que se trata de un modelo de difusión con arquitectura transformer (DiT) aplicado a robótica, con pesos en safetensors y 5,8 mil millones de parámetros. El identificador sugiere un preentrenamiento sobre 100.000 muestras o episodios con semilla 0, y los sufijos FM, ID y FD probablemente distinguen configuraciones experimentales del pipeline `rep4act`, pero no hay documentación que lo confirme.

No se dispone de datos sobre el número de tokens o pasos de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco probable en un modelo de acciones), ni innovaciones técnicas como decodificación especulativa o atención lineal. Todo ello debe considerarse no disponible.

## Capacidades

- Generación de acciones motoras para control robótico mediante difusión (inferido del pipeline `robotics` y la arquitectura DiT).
- Preentrenamiento base susceptible de ajuste fino para políticas de manipulación o navegación (no confirmado en documentación).
- No hay evidencia de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No se documenta soporte de agentes, multi-step reasoning ni capacidades multilingües.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en políticas de acción: usar el checkpoint como inicialización para ajuste fino en tareas de manipulación con datasets propios, aprovechando su preentrenamiento a gran escala.
- Reproducción de experimentos: la semilla fija (seed0) y el tamaño del preentrenamiento (100k) permiten replicar configuraciones de referencia en estudios comparativos.
- Baseline en robótica de imitación: emplearlo como punto de partida frente a políticas entrenadas desde cero para medir la ganancia del preentrenamiento.
- Evaluación de arquitecturas DiT: analizar el comportamiento de un DiT de 5,8B parámetros en espacios de acción continuos frente a alternativas más pequeñas.
- Generación de trayectorias en simulación: integrarlo en entornos simulados (por ejemplo, MuJoCo o Isaac) para generar secuencias de acción antes de transferir a hardware real.
- Estudio de escalado en robótica: comparar el rendimiento de este tamaño (4B/5,8B) con variantes menores del mismo pipeline para analizar leyes de escalado en políticas de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 12 GB solo para pesos (5,8B × 2 bytes), más memoria para activaciones y el estado de difusión; presupuesto realista de 16-24 GB.
- En fp32: aproximadamente 23 GB solo para pesos, lo que exige GPUs de 40 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con margen limitado.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) en precisión reducida; en GPUs de 16 GB requeriría cuantización, no documentada.
- Opciones de despliegue: no se documentan; al ser un modelo de robótica con safetensors, lo habitual sería cargarlo con PyTorch/Hugging Face Transformers o un runtime propio del proyecto, no con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia ni se dispone de datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card: sin licencia, sin datos de entrenamiento y sin evaluación publicada; no es apto para producción.
- Licencia no disponible: no puede asumirse uso comercial; el acceso gated implica condiciones adicionales que deben revisarse.
- Riesgo de sobreajuste o sesgos del dataset de preentrenamiento desconocido, imposible de auditar sin documentación.
- El identificador "4B" no coincide con los 5,8B parámetros reales, lo que puede inducir a error en estimaciones de memoria.
- Sin garantías de generalización a robots, morfologías o entornos distintos de los usados en el preentrenamiento.
- Cero descargas y cero likes: sin validación comunitaria ni reportes de uso.
- No debe interpretarse como modelo de lenguaje: no genera texto ni responde a prompts en lenguaje natural salvo que el proyecto lo especifique (no documentado).

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/ActionDiT-DiT-4B-FM-ID-FD-Pretrained-100k-seed0
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
