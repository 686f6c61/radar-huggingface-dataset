# Smilyai-labs/StarBurst-1220

## Resumen

StarBurst-1220 es un ajuste fino completo de DeepSeek-V4.1-Flash-1214 orientado a trabajo espacial: autoría 3D mediante scripts de Blender/bpy, uso de ordenador, tareas agénticas y generación de código. Lo publica Smilyai-labs bajo una licencia propia denominada starburst-attribution, que se suma a la licencia MIT del modelo base. El checkpoint se distribuye como safetensors denso en fp16, con un adaptador LoRA de rango 32 ya fusionado en los pesos, de modo que se carga con un loader estándar sin PEFT ni configuración de cuantización.

La arquitectura es un transformer de mezcla de expertos (MoE) de 40 capas, dimensión oculta 5120, 64 cabezas de atención con una sola cabeza KV y head_dim 512, 384 expertos enrutados más uno compartido (6 activos por token), vocabulario de 129.280 tokens y una ventana de contexto de 1.048.576 tokens. El recuento de parámetros a partir de las cabeceras de los 48 shards da 763,2 B en fp16, de los cuales 545,0 B corresponden a expertos, 196,7 B a tablas de engram y 14,2 B a cabeceras MTP. El modelo es multimodal texto-imagen, con 259 tensores de visión.

Su relevancia actual radica en el nicho: los modelos generales fallan al escribir programas que construyan escenas 3D reales o al completar flujos agénticos de varios pasos. StarBurst-1220 eleva la tasa de aprobación en el benchmark SBB (construcción de escenas en Blender) del 3,3 % del base al 15,6 %, una mejora de 12,22 puntos porcentuales con intervalo de confianza del 95 % de [+5,06, +19,69] puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), 40 capas, hidden 5120, 64 cabezas / 1 KV head / head_dim 512, 384 expertos enrutados + 1 compartido, 6 activos |
| Parametros totales | 763,2 B (expertos 545,0 B; tablas de engram 196,7 B; cabeceras MTP 14,2 B; atención MLA 5,4 B; embed+head 1,3 B; visión + aligner 0,5 B) |
| Parametros activos | 6 de 384 expertos enrutados más el compartido (recuento exacto no disponible) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | No disponible en el checkpoint publicado (se distribuye en fp16; no incluye configuración de cuantización) |
| Idiomas soportados | No disponible |
| Licencia | starburst-attribution (pesos derivados del base MIT) |
| Formato de pesos | safetensors fp16 denso, 48 shards, ~1,5 TB, 48.496 tensores |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214 y conserva su arquitectura MoE con atención MLA, tablas de engram y cabeceras de predicción multi-token (MTP, 1.224 tensores en fp16). Sobre esa base se entrenó un LoRA de rango 32 y alpha 32 a escala 1,0, con 46.374 pares A/B y 11,056 B de parámetros entrenables, de los que el 99,0 % (10,947 B) recae en los expertos enrutados. El conjunto de entrenamiento fue una mezcla curada de 10.137 filas: 700 tareas de Blender/bpy, 3.000 filas de matemáticas, 1.404 ventanas de acción agéntica y datos generales de instrucción previos. Se ejecutaron 900 pasos de optimizador con un límite de 480 tokens y una pérdida final de 0,7547.

El adaptador se fusionó en los pesos mediante W' = W_base_dequantised + (α/r)·B @ A, calculado en fp32 y almacenado en fp16, descartando las escalas de cuantización del base. El autor advierte de que la fusión no es sin pérdidas: frente a un recálculo exacto en fp32, la similitud coseno medida es de 0,918 en `wkv`, 0,733 en `wq_b`, 0,920 en el experto `w2`, 0,338 en `w1` y 0,183 en `w3`. La atención y los expertos con mayor delta conservan la mayor parte de la actualización; los tensores con delta más pequeño solo retienen una proyección parcial. El resultado es un checkpoint aproximadamente tres veces mayor que el base, pero cargable sin capas de compatibilidad.

## Capacidades

- Generación de texto y razonamiento general, con base en DeepSeek-V4.1-Flash.
- Generación de código, en particular scripts de Blender/bpy para construir escenas 3D reales.
- Capacidades multimodales texto-imagen: torre de visión ViT con patch embed 14×14×3 a 1024 y aligner de 4 tensores a 5120.
- Soporte de uso de ordenador (computer use) y automatización de software.
- Tareas agénticas de varios pasos, entrenadas con 1.404 ventanas de acción.
- Capacidades de CAD y modelado 3D declaradas en las etiquetas del modelo.
- Razonamiento matemático reforzado con 3.000 filas específicas.
- Predicción multi-token (MTP) mediante cabeceras dedicadas, útil para decodificación especulativa.
- Idiomas soportados: no disponible.

## Casos de uso

- Generación de escenas 3D en Blender: el modelo escribe scripts bpy que construyen escenas completas con geometría, materiales, jerarquías de padres y pilas de modificadores, y el resultado se valida ejecutando el script y abriendo el `.blend` generado. Es el caso para el que se entrenó y donde el benchmark SBB muestra la mejora.
- Automatización de pipelines de contenido 3D: generación de variaciones de escenas o assets parametrizados a partir de descripciones textuales, aprovechando la ventana de 1.048.576 tokens para mantener el contexto de un proyecto completo.
- Agentes de uso de ordenador: el modelo puede ejecutar secuencias de acciones sobre aplicaciones de escritorio, con ventanas de acción de varios pasos, adecuado para tareas de automatización repetitivas.
- Asistentes de CAD y modelado paramétrico: interpretación de requisitos en lenguaje natural y traducción a código de construcción de geometría.
- Generación de código en producción: integración en pipelines de CI/CD para escribir y revisar scripts, con soporte de tool calling heredado del base.
- Análisis de imágenes con salida estructurada: descripción de capturas o renders y generación de código que reproduzca o modifique la escena observada.
- Resolución de problemas matemáticos y de razonamiento técnico: el ajuste incluye 3.000 filas de matemáticas que refuerzan esta capacidad sin sacrificar el rendimiento general.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Benchmark SBB (Smilyai Blender Bench): 90 tareas de construcción de escenas Blender/bpy en 44 clústeres de generador, evaluadas por ejecución contra 867 aserciones de propiedades, decodificación greedy con límite de 480 tokens y una sola muestra.

| Modelo | Aprobadas | Tasa | Filas sin escena generada |
|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 3/90 | 3,3 % | 54 |
| StarBurst-1220 | 14/90 | 15,6 % | 32 |

Mejora: +12,22 puntos porcentuales (de 3,3 % a 15,6 %), con intervalo de confianza del 95 % de [+5,06, +19,69] puntos (bootstrap por clúster, 10.000 remuestreos, semilla 7). El autor indica que el test de mutación de propiedad única rechaza 867/867 referencias corruptas, que los controles negativos dirigidos se rechazan 4/4, que las referencias gold pasan 90/90 y que ninguna consigna puntuada ni respuesta gold aparece literalmente en el corpus de entrenamiento (165.665 documentos). No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros conjuntos estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en fp16 ocupa ~1,5 TB, por lo que requiere un nodo multi-GPU de gran tamaño; no se dispone de estimaciones para cuantizaciones de 8 o 4 bits porque el autor no publica versiones cuantizadas.
- GPU recomendadas: clústeres con GPUs de centro de datos (H100, A100 de 80 GB) en configuración multi-nodo; el tamaño de 763,2 B parámetros en fp16 excede con mucho cualquier GPU individual.
- GPU de consumo: no cabe en ninguna GPU de consumo en fp16; no hay datos sobre si una cuantización agresiva permitiría ejecutarlo en hardware de consumo.
- Opciones de despliegue: carga estándar con transformers y safetensors (sin PEFT ni parches de runtime); el autor no documenta integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SBB (pass rate) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StarBurst-1220 | 763,2 B (MoE, 6 activos) | 1.048.576 | 15,6 % | starburst-attribution | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (base) | ~503 B citados por el autor | 1.048.576 | 3,3 % | MIT | Hugging Face |
| Otros modelos de autoría 3D/Blender | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con su modelo base, sobre el que mejora 12,22 puntos porcentuales en SBB. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La fusión del LoRA en fp16 no es sin pérdidas: los expertos con delta pequeño (`w1`, `w3`) conservan solo una proyección parcial de la actualización (coseno 0,338 y 0,183 frente al merge exacto en fp32).
- El ajuste es deliberadamente estrecho: el autor lo describe como un post-entrenamiento orientado a trabajo espacial, por lo que el rendimiento en tareas generales fuera de ese dominio no está documentado en la ficha.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación; el modelo puede generar scripts que se ejecutan pero no satisfacen la intención del usuario.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe.
- Licencia: starburst-attribution se añade a la MIT del base; el uso comercial exige revisar los términos del archivo LICENSE-STARBURST.md, que no se detallan en la información disponible.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; el tamaño efectivo de muestra del SBB es cercano a 44 clústeres, no 90, lo que amplía los intervalos de confianza.
- El tamaño de ~1,5 TB en fp16 y la ausencia de cuantizaciones publicadas limitan el despliegue a infraestructura de centro de datos.
- La ficha no documenta sesgos conocidos ni comportamiento en contextos muy largos más allá de la ventana declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smilyai-labs/StarBurst-1220
- Licencia StarBurst: https://huggingface.co/Smilyai-labs/StarBurst-1220/blob/main/LICENSE-STARBURST.md
- Dataset del benchmark SBB: https://huggingface.co/datasets/Smilyai-labs/SBB
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
