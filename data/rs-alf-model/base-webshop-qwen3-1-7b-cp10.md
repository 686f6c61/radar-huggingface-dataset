# RS-ALF-Model/base-webshop-qwen3-1.7b-cp10

## Resumen

El modelo `RS-ALF-Model/base-webshop-qwen3-1.7b-cp10` es un checkpoint intermedio de ajuste fino (fine-tuning) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario RS-ALF-Model. Se trata de un artefacto de investigación procedente de un entrenamiento orientado a la tarea WebShop (navegación y compra en entornos web simulados), concretamente del paso de calentamiento (warmup) completo de los pasos 1 a 10, con una tasa de aprendizaje de 1e-6 aplicada sobre las cuatro réplicas del entrenamiento distribuido.

El repositorio no contiene un modelo listo para inferencia en el sentido convencional: aloja un único fichero de estado completo en FP32 (`model/model_world_size_4_rank_0.pt`) junto con un manifiesto de hashes de tensores. Su propósito declarado es servir como base verificable para reconstruir modelos dispersos (sparse models) en experimentos posteriores mediante un script `rebuild.py`, no como un modelo desplegable directamente.

Por tanto, esta ficha describe un checkpoint de entrenamiento de 1.700 millones de parámetros basado en la arquitectura Qwen3, con licencia Apache 2.0, pero sin pesos en formatos estándar (safetensors o GGUF) ni model card con especificaciones de inferencia. Su relevancia es acotada al ámbito de la reproducibilidad de experimentos de ajuste fino, no al despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-1.7B soporta contexto largo, pero el checkpoint no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publica estado FP32 en `.pt`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (pickle de PyTorch, estado FP32 completo); no hay safetensors ni GGUF |
| Revision del modelo base | `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` (Qwen/Qwen3-1.7B) |
| Tamano del repositorio | 8.1 GB |
| Paso de entrenamiento | warmup completo, pasos 1-10 |
| Tasa de aprendizaje | 1e-6 |
| Capas entrenadas | las 28 capas |
| Mundo distribuido | 4 ranks (world size 4) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. No se documenta en la información disponible ninguna modificación estructural respecto al base; el ajuste se realizó sobre las 28 capas del modelo con actualización de todos los parámetros (full-parameter warmup), no mediante adaptadores tipo LoRA.

El entrenamiento se ejecutó en un entorno distribuido de cuatro réplicas (world size 4), con una tasa de aprendizaje de 1e-6 aplicada de forma uniforme en los cuatro ranks. El checkpoint publicado corresponde únicamente a los pasos 1 a 10 (fase de calentamiento). El fichero `model/model_world_size_4_rank_0.pt` contiene el estado completo del modelo en FP32 sin reserialización, y `tensor_hashes.json` enumera cada tensor para permitir la verificación de integridad. No se incluyen estados del optimizador ni estados aleatorios, por lo que no constituye un bundle completo de reanudación de entrenamiento. La configuración de entrenamiento original está censurada (redactada) en la model card.

La innovación técnica destacable no es arquitectónica sino de trazabilidad: el archivo permite la reconstrucción exacta de modelos dispersos mediante un script `rebuild.py` que verifica los hashes de los tensores base antes de aplicar los tensores entrenados retenidos.

## Capacidades

- Generación de texto y razonamiento general: heredadas del modelo base Qwen3-1.7B, aunque no verificadas en este checkpoint.
- Ajuste orientado a la tarea WebShop: el entrenamiento apunta a navegación web y toma de decisiones en entornos de compra simulados, si bien el checkpoint solo cubre los pasos de warmup.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documentan capacidades multilingües específicas para este checkpoint.
- No se documenta modo thinking, visión ni audio en la información proporcionada.
- Capacidad de reconstrucción de modelos dispersos: el fichero sirve como base verificable para experimentos de sparse modeling.

## Casos de uso

- Reproducibilidad de experimentos de ajuste fino: usar el fichero `.pt` como argumento `--base` del script `rebuild.py` de cada repositorio de experimento disperso, verificando los hashes de los tensores antes de aplicar los tensores entrenados retenidos.
- Auditoría de integridad de checkpoints: comprobar el SHA256 del fichero contra `MANIFEST.json` y los hashes de `tensor_hashes.json` para validar que el estado publicado no ha sido alterado.
- Investigación en sparse modeling: servir de punto de partida para reconstruir variantes dispersas del modelo Qwen3-1.7B en experimentos académicos.
- Estudio de dinámica de entrenamiento: analizar el estado del modelo tras solo 10 pasos de warmup con lr 1e-6 para entender la evolución inicial de los pesos.
- Base para experimentos de WebShop: punto de partida para continuar el ajuste en tareas de navegación web, aunque requeriría reanudar el entrenamiento con los estados del optimizador no incluidos.
- Docencia y formación: ejemplo práctico de formato de checkpoint distribuido en FP32 y de verificación de integridad mediante hashes de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero publicado es FP32 (8.1 GB de repositorio), lo que requiere aproximadamente 6,8 GB solo para los pesos en FP32; no se ofrecen cuantizaciones, por lo que no hay estimaciones para FP16, INT8 o INT4.
- GPU recomendadas: no disponible; al no publicarse formatos de inferencia estándar, no se puede recomendar hardware específico.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 1.7B en FP16 cabría en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB o superiores), pero este checkpoint concreto no está empaquetado para ello.
- Opciones de despliegue: no aplicables directamente; el fichero `.pt` requiere carga con `torch.load(..., weights_only=True)` y no es compatible con vLLM, llama.cpp, Ollama o TGI sin conversión previa a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RS-ALF-Model/base-webshop-qwen3-1.7b-cp10 | 1.7B | no disponible | `.pt` FP32 | Apache 2.0 | Checkpoint de investigación, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible en esta ficha | safetensors | Apache 2.0 | Modelo público listo para inferencia |
| Otros checkpoints WebShop sobre Qwen3-1.7B | 1.7B | no disponible | variable | Apache 2.0 | no disponible |

La comparación con el modelo base es la más relevante: el checkpoint aquí descrito no añade capacidades de inferencia verificadas y carece de los formatos estándar del base.

## Limitaciones y advertencias

- No es un modelo listo para producción: solo contiene un estado FP32 en formato pickle (`.pt`), sin safetensors, GGUF ni cuantizaciones.
- El fichero `.pt` contiene metadatos de pickle; debe cargarse con `weights_only=True` y verificarse su SHA256, ya que la carga restringida reduce pero no elimina el riesgo de ejecución de código no confiable.
- No incluye estados del optimizador ni estados aleatorios, por lo que no permite reanudar el entrenamiento de forma completa.
- Solo cubre los pasos 1 a 10 (warmup); no es un modelo entrenado de forma completa para la tarea WebShop.
- La configuración de entrenamiento original está censurada, lo que limita la reproducibilidad exacta.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas de este checkpoint.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un artefacto de investigación sin garantías de rendimiento, no se recomienda su uso comercial directo.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RS-ALF-Model/base-webshop-qwen3-1.7b-cp10
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
