# psychometrics-ai/seedling-326m-a124m-moe-seed2015

## Resumen

`seedling-326m-a124m-moe-seed2015` es un modelo de generación de texto en inglés publicado por la organización `psychometrics-ai` dentro de la denominada "Seedling suite". El identificador indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 326 millones de parámetros totales y unos 124 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos pequeños con activación dispersa.

El modelo se distribuye a través de Hugging Face con `transformers` como librería de referencia, licencia MIT y etiqueta de compatibilidad con endpoints. Su relevancia, en el momento de esta ficha (25 de diciembre de 2026), es limitada: la model card indica que el entrenamiento sigue en curso y que la documentación se publicará cuando finalice, por lo que no existen descripciones de arquitectura detallada, datos de entrenamiento ni resultados de evaluación.

No hay descargas ni "likes" registrados en el repositorio, y su tamaño de repositorio es de 41,8 GB, un dato llamativo para un modelo de 326 millones de parámetros que sugiere que el repositorio puede contener múltiples checkpoints, estados de entrenamiento u otros artefactos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según el identificador del modelo; detalles no disponibles |
| Parametros totales | Aproximadamente 326 M (según el identificador) |
| Parametros activos | Aproximadamente 124 M (según el identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio con `transformers`; tamaño de 41,8 GB) |
| Libreria | `transformers` |
| Pipeline | `text-generation` |
| Region | `us` |
| Compatibilidad con endpoints | Sí (`endpoints_compatible`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura más allá de las etiquetas de Hugging Face (`transformers`, `text-generation`) y de la información implícita en el nombre del repositorio, que sugiere un transformer de mezcla de expertos con 326 millones de parámetros totales y 124 millones activos. Tampoco se detalla el número de expertos, el mecanismo de enrutamiento ni si emplea atención lineal o alguna otra variante de atención eficiente.

Respecto al entrenamiento, la única información disponible es que estaba en curso en el momento de publicación de la model card. No se especifican tokens de entrenamiento, composición del dataset, fases de ajuste (RLHF, DPO, SFT) ni innovaciones técnicas. Tampoco hay información sobre el significado del sufijo `seed2015`, que podría referirse a una semilla de inicialización o a la replicación de una configuración experimental.

## Capacidades

- Generación de texto en inglés, según la etiqueta `pipeline_tag: text-generation`.
- Funcionamiento bajo la librería `transformers`, con soporte declarado para Hugging Face Endpoints.
- Capacidad de activación dispersa por diseño MoE, que reduce el cómputo por token respecto a un modelo denso del mismo tamaño total.
- No consta soporte documentado de tool calling, function calling, agentes o razonamiento multi-paso.
- No consta modalidad de visión, audio ni modo de razonamiento explícito.
- No consta soporte multilingüe más allá del inglés.

## Casos de uso

- Experimentación en investigación sobre arquitecturas MoE de escala reducida: el modelo sirve como banco de pruebas para estudiar mecanismos de enrutamiento y eficiencia de parámetros activos en entornos con presupuesto de cómputo limitado.
- Evaluación comparativa de eficiencia de inferencia: con unos 124 M de parámetros activos, permite medir throughput y latencia frente a modelos densos de tamaño total comparable.
- Integración piloto en pipelines de generación de texto en inglés mediante `transformers` y Endpoints, siempre que el estado de entrenamiento en curso se considere aceptable para pruebas internas.
- Reproducción de experimentos: el sufijo `seed2015` sugiere que el modelo puede utilizarse como una ejecución concreta de una semilla dentro de una suite experimental, útil para comparar varianza entre semillas.
- Ajuste fino posterior sobre tareas específicas de generación de texto en inglés, aprovechando la licencia MIT y el tamaño reducido del modelo.
- Uso docente: ejemplo práctico de un modelo MoE pequeño para explicar conceptos de enrutamiento de expertos y parámetros activos en cursos de aprendizaje automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión FP16: aproximadamente 650 MB solo para pesos (326 M de parámetros), más memoria de activaciones y caché KV, no cuantificada en la documentación.
- VRAM estimada en cuantización de 8 bits: alrededor de 330 MB de pesos; en 4 bits, alrededor de 165 MB de pesos. Los tipos de cuantización concretos soportados no están documentados.
- Cabe con holgura en GPU de consumo: cualquier GPU con más de 2 GB de VRAM debería poder cargar los pesos, si bien el espacio de activaciones dependerá de la longitud de contexto, que no está disponible.
- GPU recomendadas: no hay recomendaciones del autor; por tamaño, el modelo es apto para RTX 3060, RTX 4090, A100 o H100, aunque en estas últimas el modelo estaría infrautilizado.
- Opciones de despliegue: `transformers` de forma nativa y Hugging Face Endpoints por la etiqueta `endpoints_compatible`; el soporte de vLLM, llama.cpp, Ollama o TGI no está documentado.
- Latencia y throughput: no disponibles.
- Advertencia: el repositorio ocupa 41,8 GB, muy por encima de los pesos del modelo, por lo que conviene revisar qué artefactos adicionales contiene antes de descargarlo.

## Comparativa con modelos similares

No hay datos de rendimiento publicados del modelo, por lo que la comparación cuantitativa no es posible. A continuación se comparan características estructurales con alternativas conocidas de la misma categoría.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| seedling-326m-a124m-moe-seed2015 | ~326 M | ~124 M | no disponible | MIT | Entrenamiento en curso |
| Switch Transformer (base, referencia MoE) | ~7 B | ~1 B | no disponible | Apache 2.0 | Publicado |
| Mixtral 8x7B (referencia MoE a mayor escala) | ~47 B | ~13 B | 32 768 tokens | Apache 2.0 | Publicado |
| Modelos densos ~300 M (p. ej., GPT-2 small 124 M) | 124 M | 124 M | 1024 tokens | MIT (GPT-2 small) | Publicado |

La comparación con Mixtral y Switch Transformer es únicamente estructural: aquellos son modelos de escala mucho mayor y con documentación completa, mientras que este modelo es una ejecución experimental sin resultados publicados.

## Limitaciones y advertencias

- El entrenamiento estaba en curso en el momento de la publicación de la ficha; los pesos pueden representar un checkpoint intermedio y no un modelo finalizado.
- Ausencia total de benchmarks, datos de entrenamiento y documentación de arquitectura: no es posible evaluar calidad, sesgos ni comportamiento esperado.
- Limitación idiomática estricta al inglés (`en`); no se declara soporte para castellano ni otros idiomas.
- No hay información sobre sesgos conocidos ni riesgos de alucinación, que deben presumirse presentes en cualquier modelo de lenguaje generativo.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas que requieran ventanas largas.
- El tamaño del repositorio (41,8 GB) es desproporcionado frente a los pesos del modelo, lo que puede implicar checkpoints intermedios, estados del optimizador u otros ficheros; conviene verificar antes de su descarga masiva.
- La licencia MIT permite uso comercial, modificación y redistribución sin más restricción que la inclusión del aviso de copyright y la exención de responsabilidad.
- Aunque la etiqueta `endpoints_compatible` está presente, no hay evidencia de que el modelo haya sido validado en producción.
- No se recomienda su uso en producción sin una evaluación propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2015
- Organización en Hugging Face: https://huggingface.co/psychometrics-ai
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
