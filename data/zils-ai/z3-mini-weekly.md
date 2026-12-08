# zils-ai/z3-mini-weekly

## Resumen

z3-mini-weekly es un modelo de fusión de pesos ("model soup") publicado por zils-ai como base de minería semanal para el pool d3-mini. No se trata de un lanzamiento de producto de z3-mini, sino de un artefacto intermedio: el promedio plano de los pesos de dos cuerpos entrenados por mineros (malkolm777/zils-mini-m24-teacher-mlp y joamCriff123/zils-mini-m1124a), seleccionado por el juez del validador sobre un conjunto privado y sellado. Los mineros parten de estos pesos para seguir entrenando; el entrenamiento y el servicio a clientes permanecen en el modelo publicado oficialmente.

El modelo se distribuye con la librería transformers bajo la arquitectura declarada qwen3_5, con 4.539.265.536 parámetros totales según los safetensors del repositorio, y un tamaño de repo de 9,1 GB. La licencia es Apache-2.0 y cada ingrediente conserva su propia licencia permisiva (Apache-2.0, MIT o BSD), requisito que el validador exige a todos los cuerpos.

Su relevancia es acotada y muy específica: sirve como punto de partida reproducible para el ciclo de minería semanal del pool d3-mini, con verificación criptográfica del hash del soup y una temperatura ajustada sobre el conjunto sellado. Para desarrolladores e investigadores ajenos a ese ecosistema, su interés es principalmente documental: muestra un esquema de federación de pesos con validación por hash y licencias permisivas encadenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del repositorio); transformer con código personalizado |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un "model soup": un promedio plano (media aritmética) de los pesos de dos cuerpos, malkolm777/zils-mini-m24-teacher-mlp en el commit 6d12f2c y joamCriff123/zils-mini-m1124a en el commit aae5f87. La arquitectura subyacente se etiqueta como qwen3_5 y requiere código personalizado (custom_code) para cargarse con transformers. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en los ingredientes.

El proceso de selección lo realiza el juez del validador sobre un conjunto privado y sellado, que eligió este soup para la semana posterior a 2026-w50. Se incluye una temperatura de 1,1220184543019638 ajustada sobre ese conjunto sellado y almacenada en los metadatos. El hash del soup es 8b4228b7906f59afe851c607740f386f335f3f2ebd1a902fc387fafd21771335, verificable mediante la herramienta zils-miner. La ronda asociada es d3-mini-2026-12-07 y el juez mantuvo el soup de 2026-w49, por lo que estos pesos coinciden con los de la semana anterior.

## Capacidades

- El pipeline declarado es feature-extraction, no generación de texto; el modelo está pensado para extraer representaciones, no para decodificar secuencias de forma directa.
- Etiquetado como decision-model, orientado a tareas de decisión dentro del ecosistema de minería del pool d3-mini.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües; el campo de idiomas no está disponible.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Punto de partida para minería federada: los mineros descargan la base semanal con `zils-miner weekly-base --pool d3-mini --week 2026-w50`, verifican el hash del soup y continúan el entrenamiento desde estos pesos, garantizando que todos parten de la misma referencia reproducible.
- Auditoría de fusión de pesos: investigadores pueden reproducir el promedio plano de los dos ingredientes en sus commits exactos y comprobar que el hash resultante coincide con 8b4228b7906f59afe851c607740f386f335f3f2ebd1a902fc387fafd21771335, validando la trazabilidad del proceso.
- Extracción de características: al declararse como feature-extraction, puede emplearse para obtener embeddings de texto en pipelines de clasificación o recuperación, siempre que se valide su comportamiento en el dominio objetivo.
- Estudio de dinámicas de model soup: comparar el rendimiento de este promedio con el de cada ingrediente por separado permite analizar si la fusión aporta mejoras o degradaciones en tareas concretas.
- Base para ajuste fino supervisado: equipos que quieran adaptar un modelo de 4,5 mil millones de parámetros a una tarea de decisión pueden usarlo como inicialización con licencia Apache-2.0, sin restricciones de uso comercial.
- Verificación de linaje de licencias: sirve como ejemplo práctico de cadena de licencias permisivas (Apache-2.0, MIT o BSD) exigida por un validador, útil para diseñar esquemas de cumplimiento en proyectos de pesos fusionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 18 GB solo para pesos (4,54 mil millones de parámetros × 4 bytes), más overhead de activaciones y contexto.
- En fp16/bf16: alrededor de 9 GB para pesos, lo que encaja en GPUs consumer con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090).
- En cuantización de 8 bits: unos 4,5 GB de pesos; en 4 bits, unos 2,3 GB, aunque no se documentan ficheros GGUF ni cuantizaciones oficiales en el repositorio.
- GPU recomendadas para servicio: A100 o H100 para despliegues con concurrencia; RTX 4090 para desarrollo y pruebas locales.
- Opciones de despliegue: transformers con carga de código personalizado (custom_code); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (model soup semanal para minería federada) ni datos de rendimiento que permitan una comparación rigurosa con alternativas de tamaño similar.

## Limitaciones y advertencias

- No es un lanzamiento de z3-mini: el propio autor indica que el entrenamiento y el servicio a clientes permanecen en el modelo publicado oficialmente, por lo que no debe tratarse como versión de producción.
- Los pesos son idénticos a los del soup de 2026-w49, según la model card; no hay mejora incremental respecto a la semana anterior.
- El pipeline es feature-extraction, no text-generation: usarlo para generar texto requeriría una cabeza y un proceso adicionales no documentados.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser una media de pesos, puede heredar los sesgos de ambos ingredientes sin que exista una evaluación pública.
- La licencia Apache-2.0 permite uso comercial, pero cada ingrediente conserva su propia licencia (Apache-2.0, MIT o BSD); conviene revisar los repositorios de origen antes de redistribuir.
- Requiere código personalizado para cargarse, lo que añade riesgo de incompatibilidad con versiones futuras de transformers.
- El ajuste de temperatura sobre un conjunto sellado privado no es verificable externamente; su valor solo tiene sentido dentro del pipeline del validador.
- El repositorio tiene 44 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zils-ai/z3-mini-weekly
- Ingrediente 1: https://huggingface.co/malkolm777/zils-mini-m24-teacher-mlp/tree/6d12f2c7adfd868707000c650dca22b723613d91
- Ingrediente 2: https://huggingface.co/joamCriff123/zils-mini-m1124a/tree/aae5f87d7686546495f7fef09a8046bba2bab83f
