# Outlier-Ai/Outlier-150B-V3.2

## Resumen

Outlier-150B-V3.2 es un checkpoint de investigación publicado por Outlier-Ai en Hugging Face, consistente en un adaptador de tipo mixture-of-experts (MoE) ternario cuantizado montado sobre el modelo base Qwen/Qwen2.5-72B-Instruct. La model card indica que no se distribuye en la aplicación Outlier y que los datos incluidos proceden de experimentos internos, no de las pruebas de publicación. El repositorio ocupa 127,9 GB y está orientado a la ejecución local en Apple Silicon, con etiquetas que mencionan on-device, edge-ai y eficiencia energética.

El modelo se conserva como artefacto histórico y de reproducibilidad, y el propio autor lo marca como reemplazado (superseded) por las variantes más recientes de la línea Outlier: Nano 4B, Lite 9B, Quick 26B y Core 27B. La licencia declarada es Apache 2.0 y la card enumera 15 idiomas.

Su relevancia actual es, por tanto, limitada: sirve para reproducir resultados previos de investigación sobre cuantización ternaria con arquitecturas MoE sobre un backbone Qwen2.5-72B, no como descarga recomendada para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) ternario cuantizado, adaptador sobre Qwen/Qwen2.5-72B-Instruct (tipo `outlier_150b_rexmoe` en la librería transformers, con `custom_code`) |
| Parametros totales | 150B segun el nombre del modelo; no se detalla la descomposicion en la informacion disponible |
| Parametros activos | No disponible (la card no indica número de expertos activos ni top-k) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (tag `ternary`) y variantes cuantizadas; se mencionan variantes MLX 4bit en los modelos que lo reemplazan, no para este checkpoint |
| Idiomas soportados | 15: inglés (en), chino (zh), francés (fr), español (es), portugués (pt), alemán (de), italiano (it), ruso (ru), japonés (ja), coreano (ko), árabe (ar), vietnamita (vi), tailandés (th), neerlandés (nl) y polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | Repositorio de 127,9 GB con pesos de transformers; se requiere `trust_remote_code` para la arquitectura personalizada (`custom_code`). No se declaran exportaciones GGUF en la card |

## Arquitectura y entrenamiento

La arquitectura es una variante MoE con pesos ternarios (`outlier_150b_rexmoe`) implementada como adaptador (`base_model_relation: adapter`) sobre Qwen2.5-72B-Instruct. La card emplea términos como "sparse", "overlay" y "experimental adapters" para describir la construcción, pero no desglosa número de expertos, rutado, top-k ni el proceso de destilación o entrenamiento. Tampoco indica el número de tokens de entrenamiento, la composición del dataset (el campo `datasets` está vacío) ni si se aplicó RLHF o DPO.

La innovación técnica destacable, según las etiquetas, es la combinación de cuantización ternaria con una estructura MoE para reducir huella de memoria y facilitar ejecución local en Apple Silicon. No obstante, la model card advierte explícitamente que cualquier afirmación de revisiones anteriores de la ficha debe considerarse provisional y que no hubo pruebas de publicación (release tests) para este checkpoint.

## Capacidades

- Generación de texto con la familia de capacidades heredadas de Qwen2.5-72B-Instruct.
- Razonamiento paso a paso: la card incluye ejemplos de widget, problema de palabras y lógica, con "show reasoning step by step", lo que sugiere soporte de cadenas de razonamiento (no se documenta un modo think dedicado).
- Razonamiento matemático y problemas de lógica tipo grid (ejemplos de la card).
- Capacidad multilingüe declarada en 15 idiomas.
- Potencial para tool calling / function calling: no se documenta de forma explícita en la card, solo se etiqueta `endpoints_compatible`.
- Ejecución local o en el borde (edge), con soporte orientado a Apple Silicon/Mac según las etiquetas.
- No se documentan capacidades de visión, audio ni generación multimodal.

## Casos de uso

- Reproducibilidad de investigación en cuantización ternaria: usar este checkpoint como referencia para estudios comparativos sobre MoE de baja precisión sobre un backbone Qwen2.5-72B.
- Evaluación de cuantización extrema: medir pérdida de precisión al pasar de pesos FP16 del base a representaciones ternarias en tareas de razonamiento matemático.
- Ejecución en Mac con memoria unificada amplia: prototipar inferencia local en Apple Silicon aprovechando la estructura MoE dispersa frente a un 72B denso coercial.
- Pruebas de decodificación personalizada en transformers: validar el `trust_remote_code` y la clase `outlier_150b_rexmoe` en pipelines de evaluación propios.
- Investigación sobre routing de expertos: inspeccionar el comportamiento de adaptadores y overlays sobre un modelo base fijo.
- Benchmarking interno de eficiencia energética: emplear tags de "energy-efficient" como hipótesis a verificar frente a versiones cuantizadas estándar.
- No se recomienda como base para despliegues de atención al cliente, CI/CD, agentes en producción o aplicaciones comerciales en general, dado el estado experimental y la vigencia del aviso de reemplazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La card menciona una etiqueta `mmlu-verified`, pero no incluye puntuaciones numéricas ni tablas comparativas. Cualquier número que apareciese en revisiones anteriores debe tratarse como provisional según el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con pesos ternarios y 150B de parámetros nominales, cabría esperar un rango entre decenas y decenas y media de GB, pero la card no lo confirma y el desglose de parámetros activos no está publicado.
- GPU recomendadas: no documentadas. Las etiquetas apuntan a Apple Silicon (Mac) con memoria unificada amplia; no se citan A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no confirmada. Dado el tamaño del repositorio (127,9 GB), una GPU consumer estándar no puede almacenar el checkpoint completo en memoria.
- Opciones de despliegue: transformers con `trust_remote_code`. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI. Las etiquetas `apple-silicon` y `mac` sugieren ejecución local, probablemente con adaptadores MLX en la línea actual, no en este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Outlier-150B-V3.2 | 150B (nominal, MoE ternario) | No disponible | Apache 2.0 | Hugging Face, research checkpoint | Marcado como superseded por el autor |
| Qwen2.5-72B-Instruct (base) | 72B denso | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face | Modelo base sobre el que se construye el adaptador |
| Outlier Quick 26B, Core 27B | 26B-27B | No disponible | No disponible en la informacion proporcionada | Hugging Face (variantes MLX 4bit) | Niveles vigentes en la app Outlier |
| Outlier Nano 4B, Lite 9B | 4B-9B | No disponible | No disponible en la informacion proporcionada | Hugging Face | Variantes gratuitas y ligeras de la misma línea |

Los modelos comparables provienen de la propia línea Outlier o del backbone Qwen2.5. No se aportan cifras de rendimiento para ninguno de ellos en la información disponible, por lo que la comparativa se limita a parámetros, licencia y estado de mantenimiento.

## Limitaciones y advertencias

- Checkpoint de investigación sin pruebas de publicación: la card advierte de que los números citados proceden de experimentos internos.
- Estado superseded: ya no se recomienda su descarga y se remite a las versiones vigentes (Nano 4B, Lite 9B, Quick 26B, Core 27B, Vision 3.8 27B).
- Posibles adaptadores, overlays o variantes cuantizadas experimentales que no llegaron al producto final.
- Riesgo de alucinación estándar en modelos de texto; no hay evaluación pública que lo cuantifique.
- Huella de 127,9 GB en el repositorio, lo que descarta comercialización en muchos entornos y complica el despliegue reproducible.
- Requiere `custom_code` y `trust_remote_code=enabled`, con el riesgo de seguridad asociado a ejecutar código remoto.
- Idiomas: se declaran 15, pero no hay verificación pública por idioma.
- Licencia Apache 2.0 aparentemente permisiva para uso comercial, aunque el autor advierte de que este artefacto no es de producción; no se detallan restricciones adicionales de terceros derivadas del modelo base Qwen2.5-72B-Instruct.
- No se documenta un modo de razonamiento dedicado ni configuración de prompt recomendada.
- Los enlaces de la card contienen parámetros de seguimiento de marketing, un detalle a considerar si se citan como fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-150B-V3.2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Variante Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Variante Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Variante Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Variante Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Variante Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
- Resultados de búsqueda web con nombres similares pero no relacionados: https://outlier.ai/, https://www.outlier.org/, https://playoutlier.com/
