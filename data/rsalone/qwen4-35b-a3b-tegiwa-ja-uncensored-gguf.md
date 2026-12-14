# rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-GGUF

## Resumen

El modelo identificado como `rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-GGUF` es una publicación alojada en Hugging Face por el usuario rSalone. Por la nomenclatura del identificador, se trataría de una variante del supuesto modelo Qwen4 con arquitectura de mezcla de expertos (MoE), 35.000 millones de parámetros totales y unos 3.000 millones de parámetros activos por token, ajustada para el idioma japonés (sufijo JA) y con un proceso de "uncensoring" que busca eliminar restricciones de rechazo en las respuestas. El sufijo GGUF indica que los pesos se distribuyen en formato cuantizado para inferencia con llama.cpp y compatible con endpoints.

La model card pública es prácticamente inexistente: únicamente contiene la nota "Work in progress. Private. Model card to be added.", lo que implica que no hay información oficial sobre entrenamiento, datos, licencia, idiomas ni evaluación. Los metadatos del Hub sí aportan datos objetivos: el repositorio ocupa 99,1 GB, se creó el 12 de diciembre de 2026 y se actualizó el 14 de diciembre de 2026, acumula 197 descargas y ningún "like", y los metadatos de pesos completos registran 56.376.690.560 parámetros, cifra que no concuerda con los 35B que sugiere el nombre.

La relevancia de esta ficha es limitada y fundamentalmente cautelar: se trata de un artefacto sin documentación, sin licencia declarada y con posible discrepancia entre el nombre y los metadatos. Cualquier evaluación técnica debe partir de esa base y tratar el modelo como no verificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), según nomenclatura A3B del identificador; no confirmado en model card |
| Parámetros totales | 56.376.690.560 según metadatos del Hub; el nombre indica 35B (discrepancia no resuelta) |
| Parámetros activos | Aproximadamente 3B según el sufijo A3B del identificador; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repositorio incluye cuantizaciones; niveles concretos no disponibles) |
| Idiomas soportados | no disponible (el sufijo JA sugiere enfoque en japonés) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay información oficial sobre la arquitectura más allá de lo que se deduce del identificador. El patrón "35B-A3B" es la convención habitual para describir modelos MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, pero los metadatos del Hub registran 56,38 mil millones de parámetros, lo que introduce una contradicción que no puede resolverse con la información disponible. Tampoco se especifica el número de expertos, el mecanismo de enrutamiento, la longitud de contexto nativa ni si se emplea atención lineal o decodificación especulativa.

Respecto al entrenamiento, no se documenta el número de tokens, la composición del dataset, la existencia de RLHF, DPO u otras fases de alineamiento, ni el procedimiento de "uncensoring" aplicado. El tag `imatrix` sugiere que las cuantizaciones GGUF se generaron con matrices de importancia, una técnica habitual para preservar calidad en cuantizaciones agresivas, pero no aporta información sobre el entrenamiento original.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que el modelo está orientado a diálogo multi-turno, aunque no se detallan capacidades específicas.
- Enfoque en japonés: el sufijo JA del identificador apunta a un ajuste o especialización para ese idioma, sin confirmación documental.
- Modo sin censura: el sufijo "uncensored" indica que se ha reducido o eliminado el filtrado de rechazos, lo que afecta al comportamiento en temas sensibles.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede desplegarse mediante la infraestructura de inference endpoints de Hugging Face.
- Tool calling, function calling, agentes, razonamiento multi-paso, visión, audio y modo thinking: no disponible.

## Casos de uso

- Experimentación con modelos MoE cuantizados: el formato GGUF y el tag `imatrix` permiten probar el modelo en llama.cpp u Ollama para estudiar el comportamiento de arquitecturas MoE con pocos parámetros activos en hardware de consumo.
- Investigación sobre alineamiento y censura: al tratarse de una variante "uncensored", puede emplearse en estudios comparativos sobre tasas de rechazo y sesgos frente al modelo base, siempre en entornos controlados y con revisión ética.
- Procesamiento de texto en japonés: si el ajuste JA es real, podría usarse para tareas de generación y resumen en ese idioma, aunque la falta de evaluación impide garantizar calidad.
- Pruebas de despliegue en endpoints: el tag `endpoints_compatible` permite evaluar la integración con la infraestructura de Hugging Face para cargas conversacionales.
- Prototipado de chatbots internos sin requisitos de licencia comercial: solo si se aclara previamente la licencia, ya que actualmente no está declarada.
- Benchmarking de cuantizaciones GGUF: comparar distintas cuantizaciones del mismo modelo para medir la pérdida de calidad en tareas de generación libre.
- Docencia y formación: como ejemplo de artefacto sin documentación para enseñar a evaluar riesgos de modelos publicados en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Con 56,38 mil millones de parámetros en GGUF, una cuantización Q4 requeriría del orden de 30-35 GB, Q5 en torno a 38-42 GB y Q8 cerca de 60 GB; estas cifras son estimaciones por tamaño, no datos del autor.
- GPU recomendadas: para cuantizaciones Q4/Q5, una A100 40 GB o una RTX 6000 Ada 48 GB; para Q8, una A100 80 GB o H100 80 GB.
- GPU de consumo: una RTX 4090 de 24 GB no albergaría el modelo completo; sería necesario el offloading parcial a RAM del sistema, con la consiguiente caída de throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere también inference endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-GGUF | 56,38B según metadatos (35B según nombre) | no disponible | no disponible | GGUF | Hugging Face, 197 descargas |
| Qwen2.5-32B-Instruct | 32,5B | 131.072 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente documentado |
| Mixtral 8x7B Instruct | 46,7B (12,9B activos) | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, muy extendido |
| DeepSeek-V2-Lite | 15,7B (2,4B activos) | 32.768 tokens | licencia propia permisiva | safetensors | Hugging Face, documentado |

La comparación es estructural: los tres modelos de referencia cuentan con model card completa, licencia clara y evaluaciones publicadas, condiciones que no se cumplen en el modelo analizado.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre entrenamiento, datos, evaluación ni uso previsto, lo que impide validar cualquier afirmación sobre capacidades.
- Licencia no declarada: no puede determinarse si el uso comercial está permitido; en la práctica, debe considerarse no apto para producción hasta que el autor la especifique.
- Discrepancia entre nombre y metadatos: el identificador indica 35B y los metadatos registran 56,38B, lo que sugiere que el nombre puede ser engañoso o que los pesos no corresponden a lo anunciado.
- Riesgo de alucinación: sin benchmarks ni evaluación, no puede acotarse; en modelos sin censura el riesgo de afirmaciones no verificadas suele aumentar.
- Sesgos: no documentados; la ausencia de filtrado puede amplificar sesgos y contenido dañino en temas sensibles.
- Idiomas: solo se infiere japonés por el sufijo JA; el resto de coberturas lingüísticas es desconocido.
- Contexto: no disponible, lo que impide planificar cargas con ventanas largas.
- Repositorio de 99,1 GB: el tamaño y la falta de documentación dificultan la verificación de integridad de las cuantizaciones.
- Sin "likes" y con 197 descargas: la adopción es muy baja, lo que reduce la probabilidad de que existan reportes independientes de calidad o fallos.

## Enlaces

- Hugging Face: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-GGUF
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
