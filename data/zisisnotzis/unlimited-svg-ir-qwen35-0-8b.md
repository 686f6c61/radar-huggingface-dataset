# zisisnotzis/unlimited-svg-ir-qwen35-0.8b

## Resumen

Unlimited SVG IR — Qwen3.5-0.8B es un checkpoint de investigación de tipo image-to-SVG desarrollado por el usuario independiente zisisnotzis. Se trata de un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, orientado a convertir imágenes rasterizadas en gráficos vectoriales SVG. La innovación principal no reside en el modelo en sí, sino en la representación intermedia: el modelo no genera SVG directamente, sino una representación intermedia tipada de 1024 tokens (IR) que un serializador determinista expande a SVG válido.

El modelo emplea una arquitectura transformer multimodal heredada de Qwen3.5, con un procesador de imagen Qwen3-VL que tokeniza la entrada a 256 tokens visuales a partir de imágenes de 256×256 píxeles. El vocabulario de la IR está compuesto por 32 tokens estructurales y 992 tokens numéricos, lo que permite codificar coordenadas de 10 bits sobre un viewBox fijo de 1024×1024.

Es relevante ahora porque explora una vía poco habitual para la generación de vectores: en lugar de entrenar un modelo grande para emitir SVG textual verboso, reduce el problema a un vocabulario cerrado y compacto que un serializador puede convertir de forma determinista. Con solo 599,7 millones de parámetros, sirve como banco de pruebas para investigar la viabilidad de modelos pequeños en tareas de vectorización de iconos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-0.8B) con proyector visual Qwen3-VL |
| Parametros totales | 599.754.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (la tarea es image-to-SVG, no lingüística) |
| Licencia | MIT (código); pesos liberados para investigación y evaluación; modelo base Qwen3.5-0.8B sujeto a su propia licencia |
| Formato de pesos | safetensors (modelo fusionado en raíz; adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer multimodal con un codificador visual y un proyector (`visual.merger`) que integra las características de imagen en el espacio del modelo de lenguaje. Sobre esta base se aplicó un ajuste fino con LoRA de rango 16 dirigido a las proyecciones q/k/v/o, gate/up/down y las proyecciones específicas `in_proj_qkv`, `in_proj_z` y `out_proj`. Se dejaron sin congelar `visual.merger`, `embed_tokens` y `lm_head`, lo que permite adaptar tanto la proyección visual como el vocabulario de salida al espacio de la IR.

El entrenamiento utilizó 80.000 iconos renderizados, con una partición de 68.349 para entrenamiento y 1.710 para validación. Cada imagen se procesa a 256×256 píxeles y se tokeniza en 256 tokens visuales. El checkpoint final corresponde al paso 18.000, con una pérdida de entrenamiento de ~1,67 y una pérdida de validación de 1,65. La evaluación con 30 imágenes en modo greedy y penalización de repetición 1,1 arrojó 21 de 30 salidas parseables, con una longitud media generada de 392 tokens. La IR fija un viewBox de 1024×1024, codifica coordenadas con 10 bits y define comandos de trazado (`PATH`, `E p` para esquinas de superelipse, `C` para cúbicas, `M` para subrutas y `Z` para cierre), además de rellenos y trazos `NONE | SOLID | LINEAR | RADIAL` con marcadores `STOP` repetidos para gradientes.

## Capacidades

- Conversión de imágenes de iconos a SVG mediante una representación intermedia tipada de 1024 tokens.
- Generación de trazados vectoriales con líneas, curvas cúbicas, esquinas de superelipse, subrutas y cierres.
- Soporte de relleno y trazo con modos sólido, lineal y radial, incluidos gradientes con paradas múltiples.
- Codificación de coordenadas de 10 bits sobre un lienzo fijo de 1024×1024.
- Serialización determinista de la IR a SVG mediante el serializador del repositorio.
- Entrada multimodal: procesa imágenes de 256×256 tokenizadas en 256 tokens visuales.
- No soporta tool calling, function calling ni razonamiento multi-paso documentado.
- No se documentan capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Vectorización de iconos de interfaz: el modelo recibe un icono rasterizado y emite la IR que el serializador convierte a SVG escalable, útil para pipelines de diseño que necesitan activos vectoriales a partir de capturas o PNG.
- Generación de assets para sistemas de diseño: integrado en un flujo que convierte lotes de iconos a SVG con viewBox fijo de 1024×1024, facilitando la normalización de tamaños y coordenadas.
- Prototipado rápido de gráficos vectoriales: dado que la IR es compacta (392 tokens de media), permite iterar sobre representaciones intermedias antes de serializar, lo que simplifica la depuración de geometrías.
- Investigación en representaciones intermedias para generación de vectores: el checkpoint sirve como base para experimentar con vocabularios cerrados y serializadores deterministas en lugar de generación de SVG textual.
- Evaluación de modelos pequeños en tareas multimodales: con 599,7 M de parámetros, es adecuado para estudiar el equilibrio entre tamaño, calidad de reconstrucción y tasa de parseo en entornos con recursos limitados.
- Filtrado y limpieza de corpus de iconos: puede emplearse para reconstruir versiones vectoriales de iconos simples y comparar con originales, ayudando a detectar duplicados o variantes en un catálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta métricas internas de entrenamiento y evaluación:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento | ~1,67 |
| Perdida de validacion | 1,65 |
| Checkpoint | 18.000 |
| Imagenes de validacion (evaluacion) | 30 |
| Salidas parseables (greedy, repetition penalty 1,1) | 21/30 |
| Longitud media generada | 392 tokens |
| Datos de entrenamiento | 68.349 imagenes |
| Datos de validacion | 1.710 imagenes |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 599,7 M de parámetros (~1,2 GB en fp16 y ~0,6 GB en int8), la inferencia en fp16 requiere aproximadamente 1,5-2 GB de VRAM incluyendo el codificador visual y el procesador de imagen.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. En entornos de servidor, A100 o H100 no son necesarias pero son compatibles.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, incluidas las integradas con memoria compartida suficiente.
- Opciones de despliegue: el autor documenta el uso mediante `transformers` y el script `training/infer_ir.py` del repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el tokenizador personalizado de la IR complica el uso con servidores de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. El autor menciona como inspiración el trabajo "Unlimited SVG Works" de Baidu, pero no se aportan métricas comparativas. Se indica a continuación una comparación cualitativa limitada:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited SVG IR — Qwen3.5-0.8B | 599,7 M | no disponible | Image-to-SVG via IR de 1024 tokens | MIT (pesos para investigación) | Hugging Face |
| Unlimited SVG Works (Baidu) | no disponible | no disponible | Generación de SVG (referencia citada por el autor) | no disponible | no disponible |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Modelo multimodal generalista | según Qwen | Hugging Face |

## Limitaciones y advertencias

- Modelo pequeño: los detalles finos, el texto pequeño y las superposiciones densas de trazos fallan con frecuencia, según el propio autor.
- Fuera de alcance: filtros, máscaras, clip paths, patrones, imágenes embebidas, CSS, marcadores y grafos arbitrarios de `<use>` no están soportados por la IR.
- Entrenado sobre arte vectorial tipo icono, no sobre fotografías ni ilustraciones generales; su uso en imágenes reales producirá resultados deficientes.
- Checkpoint de investigación, no listo para producción; la tasa de parseo reportada es de 21/30 en la evaluación interna.
- Requiere un tokenizador personalizado de la IR; no funciona con el tokenizador estándar de Qwen, lo que limita su integración con herramientas convencionales.
- Licencia: el código es MIT, pero los pesos se liberan para investigación y evaluación; el modelo base Qwen3.5-0.8B tiene su propia licencia que debe consultarse para uso comercial.
- Las imágenes de entrenamiento no se redistribuyen.
- Riesgo de alucinación geométrica: puede generar coordenadas o comandos inconsistentes que el serializador no pueda interpretar.
- No se documentan sesgos lingüísticos ni de otro tipo, pero al no ser un modelo de lenguaje generalista, su evaluación en ese sentido no aplica.

## Enlaces

- [Hugging Face: zisisnotzis/unlimited-svg-ir-qwen35-0.8b](https://huggingface.co/zisisnotzis/unlimited-svg-ir-qwen35-0.8b)
- [Repositorio GitHub: ZisIsNotZis/usvg](https://github.com/ZisIsNotZis/usvg)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
