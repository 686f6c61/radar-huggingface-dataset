# SChaf09/dermafusion-v1-ruo

## Resumen

Dermafusion-v1-ruo es un modelo publicado por el usuario SChaf09 en Hugging Face, orientado a dermatología y procesamiento de imágenes médicas. El identificador incluye el sufijo "ruo", que corresponde a "research use only" (uso exclusivo en investigación), y el repositorio está marcado como de acceso restringido (gated), por lo que es necesario aceptar condiciones adicionales antes de descargarlo. El paquete ocupa aproximadamente 0,5 GB y se distribuye en formato ONNX.

La información pública disponible es muy limitada: no se especifica el pipeline, no se declaran idiomas soportados, no hay descargas ni interacciones registradas y no se han publicado resultados de benchmarks. Por tanto, la ficha se limita a lo que puede verificarse a partir de los metadatos del repositorio, y los apartados técnicos que dependen de la model card se marcan como no disponibles.

A pesar de la escasez de datos, el modelo resulta relevante como ejemplo de publicación de modelos médicos con licencia Apache-2.0 pero con acceso controlado y restricciones de uso clínico, una práctica habitual en el ecosistema de IA médica. Su formato ONNX y su tamaño moderado sugieren un despliegue orientado a inferencia en entornos de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo, el número de parámetros, la composición del dataset de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros). Los metadatos únicamente indican que el artefacto distribuido está en formato ONNX, lo que sugiere que el modelo se ha exportado para inferencia en entornos compatibles con ONNX Runtime. El tamaño del repositorio, de aproximadamente 0,5 GB, es compatible con un modelo de tamaño pequeño o mediano, pero no permite inferir la arquitectura ni el número de parámetros con rigor.

Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas. Cualquier afirmación al respecto sería especulativa y no se incluye en esta ficha.

## Capacidades

- Procesamiento de imágenes médicas dermatológicas, según la temática declarada en los tags del repositorio.
- Orientación a investigación ("research use only"), no a uso clínico directo.
- Formato ONNX, lo que permite su ejecución en runtimes compatibles con ONNX Runtime.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No se documentan capacidades de visión general más allá del dominio dermatológico declarado.
- No se documentan modos especiales como thinking mode, audio o vídeo.

## Casos de uso

- Investigación en dermatología computacional: el modelo puede utilizarse como componente de experimentos académicos sobre clasificación o análisis de imágenes de piel, siempre dentro del marco de uso exclusivo en investigación que declara el repositorio.
- Reproducibilidad de experimentos: la presencia del tag "reproducibility" sugiere que el modelo está pensado para replicar resultados de un estudio; podría integrarse en pipelines de evaluación comparativa entre modelos dermatológicos.
- Prototipado en entornos ONNX: al distribuirse en formato ONNX, puede desplegarse en entornos de inferencia ligeros (ONNX Runtime, servidores compatibles) para pruebas de concepto en laboratorio.
- Evaluación de sesgos en IA médica: al ser un modelo de dominio médico con acceso controlado, puede emplearse en estudios sobre equidad y sesgo en imágenes dermatológicas, comparando su comportamiento entre distintos tonos de piel.
- Docencia y formación: puede servir como ejemplo práctico en cursos sobre despliegue de modelos médicos con licencias permisivas pero con restricciones de uso clínico.
- Integración en herramientas de investigación con acceso gated: equipos que hayan aceptado las condiciones del repositorio pueden incorporarlo a cuadernos de experimentación o entornos de análisis de imagen médica.

En todos los casos, el uso clínico real queda fuera del alcance declarado por el propio repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,5 GB) sugiere que el modelo podría caber en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: ONNX Runtime es la opción natural dado el formato de pesos; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (dermatología, formato ONNX, uso exclusivo en investigación) con los que establecer una comparación rigurosa.

## Limitaciones y advertencias

- Uso exclusivo en investigación: el sufijo "ruo" y las condiciones de acceso restringido implican que el modelo no está validado para uso clínico ni diagnóstico.
- Acceso gated: es necesario aceptar condiciones adicionales en Hugging Face antes de descargar los pesos, lo que puede limitar la reproducibilidad por parte de terceros.
- Ausencia de documentación técnica: no se especifican arquitectura, datos de entrenamiento, métricas ni limitaciones conocidas, lo que dificulta evaluar su fiabilidad.
- Riesgo de sesgo: al no documentarse la composición del dataset, no puede descartarse sesgo demográfico o de tono de piel, un problema recurrente en modelos dermatológicos.
- Riesgo de alucinación o error de clasificación: sin benchmarks publicados, no puede estimarse la tasa de error en tareas reales.
- Licencia Apache-2.0: permite uso comercial según los términos de la licencia, pero las condiciones del repositorio gated y la etiqueta "research use only" prevalecen y restringen el uso clínico.
- Sin soporte declarado de idiomas ni de texto: no debe asumirse capacidad conversacional o multilingüe.
- Fecha de creación futura en los metadatos (2026-12-06), lo que conviene verificar antes de citar el modelo en publicaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SChaf09/dermafusion-v1-ruo
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos asociados al modelo.
