# senaro/atlasv28-qwen4-35b-a3b-lora

## Resumen

Atlas v28 es un adaptador LoRA (PEFT) publicado por el usuario `senaro`, construido sobre el modelo base `senaro/atlasv27-trm-qwen4-35b-a3b`. El adaptador se entrenó con 3.431 conversaciones del dataset `kintsugicollective/atlas-dataset-v8-final` mediante LoRA de rango 16 aplicado únicamente a los módulos de atención, en precisión bf16, durante 3 épocas y con una longitud máxima de 4096 tokens. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se distribuyen solo los pesos del adaptador y no el modelo completo.

El modelo se presenta explícitamente como un checkpoint de investigación destinado a una cohorte concreta, sin evaluación de seguridad y no apto para uso clínico ni en situaciones de crisis. Por diseño, el autor indica que el modelo no ofrece líneas de ayuda en crisis. No se especifican la licencia, los idiomas soportados ni el tamaño exacto del modelo base más allá de lo que sugiere su nombre (Qwen4-35B-A3B, presumiblemente una arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos).

Su relevancia es limitada desde el punto de vista de producción: se trata de un adaptador de nicho con 33 descargas y sin métricas publicadas, útil únicamente como referencia para reproducir el pipeline de ajuste fino o para investigación sobre el comportamiento del modelo base en la cohorte objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base `senaro/atlasv27-trm-qwen4-35b-a3b`; arquitectura interna del base no disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el base se infiere de 35B-A3B en el nombre, no confirmado) |
| Parametros activos | No disponible (el nombre sugiere A3B, no confirmado) |
| Longitud de contexto | 4096 tokens (longitud máxima de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (adaptador en bf16; cuantizaciones del base no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema estándar de LoRA con rango r=16 aplicado a los módulos de atención del modelo base, entrenado en bf16 durante 3 épocas con una longitud máxima de secuencia de 4096 tokens. El dataset de entrenamiento es `kintsugicollective/atlas-dataset-v8-final`, compuesto por 3.431 conversaciones. No se documenta el número de tokens totales, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO.

No se dispone de información sobre innovaciones técnicas del modelo base (mecanismos de atención, decodificación especulativa, etc.). El autor indica que no se utiliza plantilla Jinja para el formato de chat y que debe emplearse el script `encoding_qwen4.py` incluido en el repositorio del adaptador para formatear las entradas correctamente.

## Capacidades

- Generación de texto conversacional en el dominio del dataset de entrenamiento (cohorte específica no detallada).
- Ajuste fino ligero sobre el modelo base mediante LoRA, sin modificar los pesos originales.
- Formato de chat personalizado mediante el script `encoding_qwen4.py` (no usa plantilla Jinja).
- Capacidades heredadas del modelo base `senaro/atlasv27-trm-qwen4-35b-a3b`: no documentadas en la información disponible.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre ajuste fino con LoRA: el adaptador sirve como referencia reproducible para estudiar cómo un LoRA de rango 16 sobre módulos de atención afecta al comportamiento del modelo base en una cohorte concreta.
- Reproducción de experimentos: al publicarse el dataset (3.431 conversaciones) y los hiperparámetros (r=16, bf16, 3 épocas, max length 4096), otros investigadores pueden replicar o variar el entrenamiento.
- Evaluación comparativa de checkpoints: útil para analizar diferencias entre versiones sucesivas (v27 → v28) del mismo linaje de adaptadores.
- Estudio de formatos de chat no estándar: el uso de `encoding_qwen4.py` en lugar de una plantilla Jinja permite investigar alternativas de serialización de conversaciones.
- Prototipado interno en entornos de investigación controlados: solo si se acepta que el modelo no ha sido evaluado en seguridad y no es apto para uso clínico.
- Análisis de riesgos en modelos sin evaluación de seguridad: el checkpoint puede emplearse como caso de estudio sobre modelos publicados sin controles de seguridad.

No se recomienda su uso en atención al cliente, generación de código en producción, agentes autónomos ni ninguna aplicación comercial, dado que no hay licencia declarada, ni benchmarks, ni evaluación de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende del modelo base (nombre sugiere 35B totales / 3B activos, no confirmado). Como referencia orientativa, un MoE de 35B en bf16 requeriría del orden de 70 GB, y en cuantización de 4 bits alrededor de 20 GB, pero estos valores son estimaciones no verificadas.
- GPU recomendadas: no disponible en la documentación. Para el adaptador en sí no se requiere hardware específico; los requisitos vienen determinados por el modelo base.
- Compatibilidad con GPU de consumo: no confirmada; dependería del modelo base y de la cuantización elegida.
- Opciones de despliegue: el adaptador es PEFT, por lo que debe cargarse junto con el modelo base mediante la librería `peft` de Hugging Face. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de investigación sobre modelos Qwen de 35B-A3B) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no ha sido evaluado en seguridad y que no es apto para uso en crisis ni en contextos clínicos.
- Por diseño, el modelo no ofrece líneas de ayuda en crisis, lo que supone un riesgo relevante si se emplea en aplicaciones de salud mental o atención a personas vulnerables.
- Licencia no disponible: no se puede asumir permiso para uso comercial ni redistribución.
- Idiomas soportados no documentados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad ni de rendimiento.
- Entrenado sobre un dataset pequeño (3.431 conversaciones) y para una cohorte concreta, lo que limita su generalización.
- Requiere un script específico (`encoding_qwen4.py`) para el formato de chat; no es compatible con plantillas Jinja estándar, lo que complica su integración en pipelines convencionales.
- Riesgo de alucinación: no evaluado; al ser un ajuste fino sobre un modelo base no documentado, no hay garantías.
- Sesgos conocidos: no documentados.
- Número muy bajo de descargas (33) y ausencia de likes: sin validación por parte de la comunidad.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/senaro/atlasv28-qwen4-35b-a3b-lora
- Modelo base: https://huggingface.co/senaro/atlasv27-trm-qwen4-35b-a3b
- Dataset de entrenamiento (referenciado en la model card): `kintsugicollective/atlas-dataset-v8-final` (sin URL directa proporcionada en la información disponible)
