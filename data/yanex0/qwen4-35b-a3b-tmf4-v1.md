# yanex0/Qwen4-35B-A3B-TMF4-v1

## Resumen
Qwen4-35B-A3B-TMF4-v1 es un modelo publicado en Hugging Face por el usuario yanex0 bajo licencia Apache 2.0. Su nombre y la etiqueta `qwen4_moe` indican que se trata de una variante de tipo Mixture of Experts (MoE) de la familia Qwen4, con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones de parámetros activos por token, según la convención de nomenclatura "A3B". El repositorio contiene pesos en formato safetensors con un tamaño total de 14,8 GB, lo que sugiere una cuantización o conversión respecto al modelo base (los pesos en precisión completa de un modelo de 35B ocuparían del orden de 70 GB en BF16).

El modelo no incluye información en su model card más allá de la licencia, por lo que no hay datos públicos sobre arquitectura detallada, contexto, idiomas soportados, datos de entrenamiento ni benchmarks. Su relevancia actual es limitada y debe tratarse con cautela: es un repositorio recién creado (28 de diciembre de 2026) sin descargas ni interacciones, y sin documentación que verifique qué modificaciones introduce el sufijo "TMF4-v1" ni si los pesos son funcionales o proceden de un proceso experimental.

Para desarrolladores e investigadores, este tipo de publicaciones sin model card completa deben considerarse material no verificado hasta que el autor documente el origen de los pesos, el proceso de conversión aplicado y los resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiqueta `qwen4_moe`; detalles internos no disponibles) |
| Parametros totales | ~35.000 millones (según nombre del modelo; dato no confirmado en card) |
| Parametros activos | ~3.000 millones (según nombre del modelo; dato no confirmado en card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en safetensors, 14,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La única señal arquitectónica disponible es la etiqueta `qwen4_moe`, que apunta a un transformer con capas de mezcla de expertos y enrutamiento disperso, donde cada token activa un subconjunto reducido de parámetros. El patrón de nombre "35B-A3B" sugiere 35.000 millones de parámetros totales con 3.000 millones activos. No se ha publicado información sobre el número de expertos, el mecanismo de enrutamiento, la atención utilizada (estándar, GQA o lineal), ni la profundidad de la red.

Tampoco hay información sobre el entrenamiento: número de tokens, composición del corpus, uso de RLHF, DPO o post-entrenamiento, ni sobre el proceso de conversión o cuantización que da lugar al sufijo "TMF4-v1". El tamaño del repositorio (14,8 GB para 35B parámetros) implicaría aproximadamente una precisión media de 3 a 4 bits por parámetro, lo cual es coherente con una cuantización agresiva, pero el autor no lo documenta.

## Capacidades
- Generación de texto y razonamiento: esperable por herencia de la familia Qwen, pero no documentada ni verificada en este repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (campo de idiomas vacío en la ficha de Hugging Face).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Capacidades de código y matemáticas: no disponibles.

Dado que el autor no aporta ninguna descripción funcional, no es posible confirmar qué tareas resuelve el modelo ni si las capacidades del modelo base se conservan tras la supuesta conversión.

## Casos de uso
Los casos de uso que se enumeran a continuación son hipotéticos y se basan únicamente en la naturaleza MoE de ~35B con ~3B activos; no están respaldados por evaluación publicada:

- Inferencia local con presupuesto de VRAM moderado: un MoE de 35B totales y 3B activos permitiría, en principio, ejecutarse en GPUs de consumo de 24 GB con cuantización de 3-4 bits, aprovechando que solo una fracción de pesos se activa por token. Adecuado para prototipado offline, aunque sin benchmarks no se puede garantizar calidad.
- Evaluación comparativa en investigación: útil como punto de partida para pruebas de cuantización y de impacto del sufijo "TMF4" frente al modelo Qwen4 original, si el autor publica la metodología.
- Experimentos de destilación o fine-tuning: el formato safetensors y la licencia Apache 2.0 permiten adaptar los pesos sin restricciones comerciales, siempre que se validen antes.
- Despliegue en servidores de inferencia con vLLM o TGI: la arquitectura MoE es compatible con backends que soportan expertos dispersos, lo que permitiría servir el modelo en entornos con memoria limitada por token.
- Desarrollo de pipelines con tool calling: solo si se confirma que el modelo base conserva el tokenizador y la plantilla de chat de Qwen4; actualmente no verificable.
- Investigación sobre riesgos de repositorios no verificados: el propio repositorio sirve como caso de estudio de publicaciones sin documentación, sin evaluación y con trazas mínimas de uso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: si el modelo tiene 35B parámetros, en BF16 requeriría ~70 GB; en el formato actual del repositorio (14,8 GB) requeriría al menos ~15-16 GB para cargar pesos, más overhead de contexto KV y activaciones (estimación orientativa, no verificada).
- GPU recomendadas: A100 80 GB o H100 80 GB para precisión completa con contexto largo; L40S 48 GB o RTX 6000 Ada 48 GB para cuantizaciones; RTX 4090 24 GB podría ser viable con cuantización de ~3-4 bits si la arquitectura MoE se implementa con enrutamiento eficiente, dato no confirmado.
- Cabe en GPU de consumo: probablemente en RTX 4090 24 GB con cuantización agresiva; no garantizado sin documentación del autor.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI si existe soporte para la arquitectura `qwen4_moe`; el autor no indica ninguno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Estado |
|---|---|---|---|---|---|
| yanex0/Qwen4-35B-A3B-TMF4-v1 | ~35B totales / ~3B activos (según nombre) | no disponible | Apache 2.0 | Hugging Face | Sin descargas ni documentación |
| Qwen4 base (no publicado en la info disponible) | no disponible | no disponible | no disponible | no disponible | Referencia hipotética |
| Otros MoE de rango 30-40B (p. ej., Qwen3-30B-A3B) | 30,5B totales / ~3,3B activos | no disponible en la info | Apache 2.0 | Hugging Face | No comparable por falta de datos de este repositorio |

No se dispone de resultados comparativos porque el autor no publica benchmarks ni documentación de arquitectura.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles, al no haber evaluación ni información de datos de entrenamiento.
- Riesgo de alucinación: no evaluado; sin benchmarks ni pruebas de robustez.
- Limitaciones de contexto o idioma: no documentadas; el campo de idiomas está vacío.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero la ausencia de información sobre el modelo base y sobre el proceso de conversión (TMF4) impide verificar la procedencia de los pesos.
- Repositorio recién creado (28 de diciembre de 2026) con 0 descargas y 0 likes: sin comunidad que haya validado los pesos.
- Origen no verificado: el autor yanex0 no es el propietario de la familia Qwen; el sufijo "TMF4-v1" no está explicado. Existe riesgo de pesos corruptos, incompletos o de una conversión fallida.
- No hay model card funcional más allá de la licencia: no se puede confirmar tokenizador, plantilla de chat, contexto máximo ni si soporta tool calling o modo thinking.
- Para producción, no utilizar sin validación previa en cargas de trabajo reales y sin comprobar la integridad de los pesos frente al modelo base de Qwen4.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/yanex0/Qwen4-35B-A3B-TMF4-v1
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
