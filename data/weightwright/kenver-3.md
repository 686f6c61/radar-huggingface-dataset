# WEIGHTWRIGHT/kenver-3

## Resumen

Kenver 3 es un adaptador LoRA de investigación desarrollado por WEIGHTWRIGHT sobre el modelo base Qwen/Qwen4-35B-A3B (un modelo de mezcla de expertos de 35.000 millones de parámetros totales). Su propósito es concreto: transformar un brief escrito (audiencia, mensaje de la diapositiva, datos de apoyo y guía de estilo) en una descripción estructurada en JSON de una sola diapositiva, eligiendo el layout y describiendo los objetos que debe contener. A diferencia del Kenver original, no requiere una imagen de referencia de la diapositiva terminada.

El adaptador es de rango 16 (alpha 32, dropout 0) con 19.169.280 parámetros entrenables distribuidos en 250 módulos, y se distribuye como 500 tensores FP32 en formato Safetensors (76.755.200 bytes). No es un exportador de PowerPoint: el modelo emite descripciones JSON conformes al esquema `ww8-scene-v3`, y un validador y un escritor externos (no incluidos en el repositorio) convierten esas descripciones en objetos editables de PowerPoint.

Su relevancia actual es limitada pero específica: demuestra que un adaptador pequeño sobre un MoE grande puede especializarse en salida estructurada para generación de presentaciones, un caso de uso donde la consistencia del esquema importa más que la fluidez del texto. Es una vista previa de investigación con 0 descargas y 0 likes en el momento de la consulta, y no incluye los pesos base, los ejemplos de entrenamiento ni el arnés de evaluación completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B (mezcla de expertos, según la model card) |
| Parametros totales | 19.169.280 parámetros entrenables en el adaptador (250 módulos); parámetros del modelo base no disponibles |
| Parametros activos | no disponible (el modelo base es MoE, pero no se detalla el número de expertos activos) |
| Longitud de contexto | 40.960 tokens en la pila de evaluación (vLLM con LoRA) |
| Tipos de cuantizacion | no disponible (evaluación con base en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (500 tensores FP32, 76.755.200 bytes) + adapter_config.json |
| Rango LoRA | 16 (alpha 32, dropout 0) |
| Revisión del base | 849378c8db0d4537b7c6731738147378729d8920 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Kenver 3 es un adaptador LoRA de rango 16 con alpha 32 y dropout 0, aplicado sobre el modelo base Qwen/Qwen4-35B-A3B, que la model card describe como un modelo de mezcla de expertos. El adaptador modifica 250 módulos con 19.169.280 parámetros entrenables y se guarda como 500 tensores FP32 en Safetensors. El objetivo de entrenamiento es la generación de JSON conforme al esquema `ww8-scene-v3`, que describe una diapositiva individual: layout, objetos, textos y posiciones.

La entrada durante el estudio de diapositivas combina el contexto de la presentación (deck), el brief de una diapositiva, la guía de diseño y las reglas de salida. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La model card menciona que el adaptador se entrenó con datos sintéticos (etiqueta `synthetic-data`) y que la guía de estilo editorial usada en la evaluación se mantuvo fuera del entrenamiento. La evaluación se realizó con vLLM, LoRA habilitado, rango máximo 16, contexto de 40.960 tokens y tres tokens de decodificación especulativa.

## Capacidades

- Generación de descripciones estructuradas de diapositivas en JSON conforme al esquema `ww8-scene-v3`.
- Selección de layout a partir de un brief escrito (audiencia, mensaje, datos de apoyo y guía de estilo).
- Descripción de objetos de diapositiva (barras, bloques de nota, diagramas de etapas, líneas de rejilla) sin necesidad de imagen de referencia.
- Salida de una diapositiva por petición, con niveles de esfuerzo de razonamiento mapeados a `off`, `low` y `high`.
- Generación de texto en inglés únicamente.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito más allá de los niveles de esfuerzo.

## Casos de uso

- Generación automática de presentaciones corporativas: el adaptador recibe el brief de cada diapositiva y devuelve un JSON de layout y objetos que un escritor externo convierte en formas editables de PowerPoint; es adecuado porque separa la decisión de diseño de la exportación y permite validar el esquema antes de renderizar.
- Comparativas de métricas con unidades distintas: como muestra la model card, el modelo separa dos tiempos de respuesta en un gráfico de barras y el porcentaje en un bloque aparte para no mezclar unidades en el mismo eje; útil en informes técnicos y de rendimiento.
- Mapas de sistemas y diagramas de etapas: a partir de un brief de cinco etapas, el modelo elige un esquema de contorno para destacar el punto de decisión; aplicable a documentación de arquitectura y flujos de decisión.
- Pipelines de generación de contenido con validación previa: el JSON producido se pasa por un validador (`ww8-accept-v3`) que comprueba estructura de layout, ajuste de texto y números antes de exportar; encaja en flujos donde un layout inválido debe detectarse antes de producir el fichero final.
- Prototipado rápido de diapositivas a partir de notas de reunión: el modelo transforma un brief breve en una descripción de diapositiva con objetos concretos, lo que acelera la creación de borradores en equipos que ya tienen un escritor de PowerPoint.
- Evaluación de adaptadores LoRA sobre MoE en tareas de salida estructurada: el repositorio incluye un protocolo reproducible (revisión fijada, hashes SHA-256 de los ficheros, comparación con un control Qwen4 de LoRA con cero actualizaciones) útil para investigación sobre especialización de adaptadores.

## Benchmarks y rendimiento

La model card publica una evaluación del 7 de diciembre de 2026 frente a un control Qwen4 con LoRA de cero actualizaciones en el mismo servidor vLLM, con prompts idénticos, temperatura cero y una guía de estilo editorial no vista en entrenamiento. Se realizó una petición por diapositiva, esfuerzo, modelo y formato; las tablas cubren las 30 peticiones de escena (no las 30 de SVG).

| Modelo | Esfuerzo | Layout válido | Sin desbordamiento marcado | Sin números extra marcados |
|---|---|---:|---:|---:|
| Kenver 3 | Low | 2/5 | 2/5 | 4/5 |
| Qwen4 control | Low | 5/5 | 1/5 | 3/5 |
| Kenver 3 | Medium | 4/5 | 5/5 | 5/5 |
| Qwen4 control | Medium | 2/5 | 5/5 | 5/5 |
| Kenver 3 | High | 5/5 | 5/5 | 5/5 |
| Qwen4 control | High | 5/5 | 5/5 | 5/5 |

| Modelo | Esfuerzo | Mediana de segundos por diapositiva | Mediana de tokens de finalización |
|---|---|---:|---:|
| Kenver 3 | Low | 58 | 4.463 |
| Qwen4 control | Low | 40 | 2.802 |
| Kenver 3 | Medium | 83 | 7.592 |
| Qwen4 control | Medium | 89 | 8.359 |
| Kenver 3 | High | 159 | 17.979 |
| Qwen4 control | High | 186 | 22.381 |

Interpretación recogida en la model card: el control produjo más layouts válidos en esfuerzo Low; Kenver 3 produjo más en Medium; ambos pasaron los cinco en High. Los siete fallos estructurales correspondieron a geometría de líneas de rejilla (un eje plano con extensión de un píxel donde el formato exigía cero). Una diapositiva cambia una tasa en 20 puntos porcentuales. La propia model card advierte de que se trata de un diagnóstico sobre un brief sintético y no de evidencia de una ventaja general ni de preferencia humana. El coste estimado del trabajo completo de 60 peticiones fue de 0,80 dólares, no un precio por diapositiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador ocupa 0,1 GB en disco, pero la inferencia requiere cargar el modelo base Qwen4-35B-A3B; con 35.000 millones de parámetros totales, la VRAM depende de la cuantización del base, que no se documenta.
- GPU recomendadas: no disponibles en la información proporcionada. La evaluación se ejecutó con base en BF16 y vLLM, lo que implica GPUs de centro de datos, pero no se especifica el modelo concreto.
- ¿Cabe en GPU de consumo? No disponible. Con 35B de parámetros totales, solo sería viable en GPUs de consumo mediante cuantización agresiva del base, dato no confirmado.
- Opciones de despliegue: vLLM con LoRA habilitado (pila usada en la evaluación); cualquier runtime que soporte el modelo MoE Qwen4 fijado y los objetivos LoRA del adaptador.
- Latencia y throughput: medianas de evaluación de 58 s (Low), 83 s (Medium) y 159 s (High) por diapositiva para Kenver 3, con peticiones concurrentes y sin incluir el renderizado; la model card advierte de que no son predicciones de latencia para un solo usuario.
- Configuración de evaluación: rango máximo 16, contexto de 40.960 tokens y tres tokens de decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Base | Parámetros del adaptador | Contexto | Layout válido (Medium) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Kenver 3 | Qwen/Qwen4-35B-A3B | 19.169.280 | 40.960 tokens (evaluación) | 4/5 | no disponible | Hugging Face, 0 descargas |
| Qwen4 control (LoRA cero) | Qwen/Qwen4-35B-A3B | 0 actualizaciones | 40.960 tokens (evaluación) | 2/5 | no disponible | No distribuido como modelo |
| Kenver original | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (WEIGHTWRIGHT/kenver) |

No se dispone de datos de otros adaptadores comparables de generación de diapositivas en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere cargar Qwen/Qwen4-35B-A3B en la revisión fijada y un runtime que soporte el MoE y los objetivos LoRA.
- No es un exportador de PowerPoint: produce JSON de una diapositiva; el validador y el escritor que lo convierten en objetos editables no están incluidos en el repositorio.
- Los pesos base, los ejemplos de entrenamiento, las guías de estilo, el arnés de evaluación completo y el escritor de PowerPoint no se distribuyen.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo de alucinación y de números incorrectos: la model card señala que un layout válido puede contener texto recortado, solapado o engañoso, y que la comprobación de números no garantiza que estén todos los valores solicitados; una diapositiva cambió una tasa en 20 puntos porcentuales.
- Fallos estructurales conocidos: los siete fallos de layout de la evaluación se debieron a geometría de líneas de rejilla (extensión de un píxel donde el formato exigía cero).
- Evaluación limitada: un único brief sintético, 30 peticiones de escena, sin evidencia de preferencia humana ni de ventaja general; los tiempos son de peticiones concurrentes y no predicen latencia de un solo usuario.
- Vista previa de investigación: 0 descargas y 0 likes en el momento de la consulta; no debe tratarse como modelo listo para producción.
- Los ejemplos de la model card (Helix) son ficticios y los números de las diapositivas provienen del brief, no son mediciones de Kenver 3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WEIGHTWRIGHT/kenver-3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Artículo de investigación: https://weightwright.com/blog/introducing-kenver
- Kenver original: https://huggingface.co/WEIGHTWRIGHT/kenver
