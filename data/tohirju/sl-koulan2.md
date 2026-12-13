# Tohirju/sl-koulan2

## Resumen

Tohirju/sl-koulan2 es un modelo publicado en Hugging Face por el usuario Tohirju bajo una licencia de tipo "other" y con acceso restringido (gated), lo que obliga a aceptar condiciones adicionales antes de poder descargar los pesos. El repositorio ocupa 4,5 GB y contiene pesos en formato safetensors, lo que sitúa el modelo, por volumen de almacenamiento, en el rango de los 7-8 mil millones de parámetros en precisión de 16 bits, aunque el dato exacto no está confirmado en la información disponible.

La model card pública no proporciona información sobre arquitectura, datos de entrenamiento, idiomas soportados ni resultados de benchmarks. El pipeline no está declarado y no consta ningún uso previsto documentado por el autor. Esto limita seriamente cualquier evaluación técnica rigurosa: la ficha que sigue refleja únicamente lo que puede inferirse de los metadatos del repositorio y marca explícitamente como "no disponible" todo aquello que no ha sido publicado.

El modelo resulta relevante únicamente como objeto de estudio o experimentación controlada, dado que su carácter gated y la ausencia de documentación impiden recomendarlo para producción sin una validación previa por parte del equipo que lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (estimado en el rango de 7-8 mil millones por el tamano del repo de 4,5 GB en safetensors) |
| Parametros activos | no disponible (no se ha confirmado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se confirma safetensors como formato de pesos) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. El repositorio contiene únicamente pesos en safetensors y no incluye documentación sobre si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura híbrida o cualquier otra variante. Tampoco consta el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

El tamaño del repositorio (4,5 GB) es compatible con pesos en fp16 de un modelo de aproximadamente 7-8 mil millones de parámetros, pero esta inferencia no debe tomarse como un dato confirmado. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa y, por tanto, se omite.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No se ha confirmado el soporte multilingüe ni la lista de idiomas.
- No se ha confirmado la existencia de modo de razonamiento, visión, audio u otras capacidades especiales.
- El pipeline no está declarado, por lo que no puede confirmarse que sea un modelo de generación de texto.

## Casos de uso

Dado que no se ha publicado documentación funcional, los siguientes casos son escenarios genéricos condicionados a que el modelo resulte ser un modelo de lenguaje causal estándar, algo que no está confirmado:

- Evaluación interna de modelos: un equipo puede solicitar acceso al repositorio gated y ejecutar una batería de pruebas propias (perplejidad, generación, seguimiento de instrucciones) para determinar si el modelo es utilizable antes de considerarlo en un proyecto.
- Investigación sobre modelos poco documentados: útil para estudiar cómo se comportan pesos sin model card detallada y comparar su calidad con modelos de referencia del mismo tamaño.
- Experimentación con cuantización: al estar en safetensors, puede convertirse a GGUF y probarse en llama.cpp u Ollama para medir la degradación de calidad en distintos niveles de cuantización.
- Fines educativos: servir como ejemplo práctico de flujo de trabajo con repositorios gated en Hugging Face, incluyendo la gestión de tokens de acceso y la aceptación de condiciones.
- Pruebas de integración de infraestructura: validar pipelines de despliegue (vLLM, TGI) con un modelo de tamaño medio antes de migrar a modelos en producción.
- Análisis de licencias: estudiar las implicaciones de una licencia "other" con acceso restringido en un contexto de cumplimiento normativo.

En ningún caso se recomienda su uso en producción sin una evaluación previa completa, dado que se desconoce su comportamiento, sus sesgos y sus restricciones legales concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: si el modelo tiene ~7-8 mil millones de parámetros, en fp16 requeriría aproximadamente 14-16 GB de VRAM; en cuantización de 8 bits, unos 7-9 GB; en 4 bits, unos 4-5 GB. Estas cifras son estimaciones basadas en el tamaño del repositorio y no en especificaciones confirmadas.
- GPU recomendadas: no disponible. Como referencia para ese rango de tamaño, una RTX 4090 (24 GB) o una A100 (40/80 GB) permitirían inferencia en fp16 sin problemas; una RTX 3090 o 4080 también serían suficientes.
- Compatibilidad con GPU de consumo: probablemente sí en cuantización de 4 u 8 bits, pero no confirmado.
- Opciones de despliegue: no disponible. Al ser safetensors, sería compatible con vLLM, TGI o transformers tras una conversión a GGUF para llama.cpp u Ollama, siempre que la arquitectura sea estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se ha identificado ningún modelo comparable porque se desconoce la arquitectura, el tamaño exacto y las capacidades del modelo. Tampoco se dispone de benchmarks que permitan situarlo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card con arquitectura, datos de entrenamiento, idiomas ni uso previsto, lo que impide evaluar su idoneidad para cualquier tarea.
- Acceso restringido: el repositorio es gated, por lo que es necesario aceptar condiciones en Hugging Face y disponer de un token de acceso para descargar los pesos.
- Licencia "other": las condiciones concretas no están detalladas en la información disponible; es imprescindible revisarlas antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: desconocidos, al no haberse publicado evaluaciones.
- Sin garantías de mantenimiento: el autor no ha documentado el modelo y no se conocen actualizaciones planificadas más allá del último cambio de metadatos.
- No apto para producción sin validación: cualquier despliegue debería ir precedido de una evaluación propia de calidad, seguridad y cumplimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tohirju/sl-koulan2
- No se han encontrado papers, blogs, repositorios de código ni demos asociados en la información disponible.
