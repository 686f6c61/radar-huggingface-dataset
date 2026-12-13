# voxor-ai/gemma-4-e4b-it-gguf

## Resumen

Gemma 4 E4B instruct es un modelo de lenguaje desarrollado por Google, distribuido aquí en formato GGUF por el usuario voxor-ai. Se trata de la variante "E4B" de la familia Gemma 4, orientada a instrucciones ("it" de instruction-tuned), y este repositorio ofrece únicamente los pesos cuantizados listos para inferencia con llama.cpp y derivados. El modelo base es `google/gemma-4-E4B-it`, y el autor no aporta información adicional sobre arquitectura, tamaño o datos de entrenamiento más allá de lo que declara la model card.

La relevancia de este repositorio es práctica: facilita el despliegue del modelo en entornos con recursos limitados mediante cuantizaciones Q8_0 y Q4_0 (esta última generada con Quantization-Aware Training, según la model card). El paquete incluye además un fichero con el sufijo MTP, que en el ecosistema Gemma suele asociarse a Multi-Token Prediction, aunque el autor no lo desarrolla.

La información disponible es escasa: la model card se limita a listar los dos ficheros GGUF, indicar que los ficheros de más de 1 MB están comprimidos con zstd y remitir a la licencia Apache 2.0. Todo lo que no conste explícitamente en esa información se marca como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E4B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_0 (QAT), segun la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros `.gguf`, comprimidos como `.gguf.zst`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de su identificador (`google/gemma-4-E4B-it`). La model card del repositorio GGUF no detalla si se trata de un transformer denso, un modelo con mezcla de expertos o una arquitectura híbrida, ni tampoco el número de parámetros, la composición del dataset de entrenamiento, el volumen de tokens o las técnicas de alineación empleadas (RLHF, DPO u otras).

El único detalle técnico relevante que aporta el autor es que una de las cuantizaciones (Q4_0) se ha generado mediante Quantization-Aware Training, lo que en la práctica suele traducirse en una pérdida de calidad menor que la cuantización post-entrenamiento equivalente. También aparece un fichero con el sufijo MTP junto a la cuantización Q8_0, que podría corresponder a Multi-Token Prediction, pero el autor no lo explica y no debe darse por confirmado.

## Capacidades

- Generación de texto e instrucciones: el modelo está ajustado para seguir instrucciones ("it"), según su denominación.
- Cuantización lista para inferencia local: los ficheros GGUF permiten ejecución con llama.cpp, Ollama y otros motores compatibles.
- Cuantización Q4_0 con QAT: pensada para reducir el uso de memoria manteniendo calidad razonable.
- Posible soporte de Multi-Token Prediction: el nombre del fichero Q8_0 incluye el sufijo MTP, aunque no está documentado por el autor.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar en GGUF, el modelo puede cargarse con llama.cpp u Ollama en equipos sin GPU dedicada de gama alta, usando la cuantización Q4_0 (QAT) para minimizar el consumo de memoria.
- Prototipado rápido de asistentes conversacionales: la variante instruct permite integrar el modelo en un chatbot de pruebas sin necesidad de infraestructura de servidor, gracias a la distribución en un único fichero GGUF.
- Evaluación comparativa de cuantizaciones: al ofrecer Q8_0 y Q4_0 del mismo modelo base, el repositorio sirve para medir la degradación de calidad entre ambas en tareas concretas del equipo.
- Inferencia en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su incorporación en productos comerciales, siempre que se respeten las condiciones del aviso NOTICE incluido.
- Integración en pipelines de CI/CD para pruebas de regresión de prompts: un modelo local en GGUF puede ejecutarse en runners sin acceso a APIs externas, útil para validar cambios de plantillas o de lógica de agentes.
- Distribución offline o en redes aisladas: al no requerir conexión a servicios en la nube, el paquete GGUF es adecuado para entornos con restricciones de red, aunque hay que descomprimir los ficheros `.zst` antes de usarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, ya que no se conoce el número de parámetros del modelo. Como referencia, el repositorio completo ocupa 4,9 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño real del modelo y de la cuantización elegida.
- Opciones de despliegue: llama.cpp y cualquier motor compatible con GGUF (Ollama, entre otros). vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.
- Nota operativa: los ficheros de más de 1 MB están comprimidos con zstd (`.zst`) y deben descomprimirse antes de cargarlos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información muy limitada: la model card no documenta arquitectura, parámetros, contexto ni idiomas, lo que dificulta evaluar su idoneidad para producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos sobre tasas de error en este repositorio.
- Sesgos: no disponibles; no se ha publicado información sobre sesgos conocidos del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite expresamente a los ficheros `LICENSE` y `NOTICE` del repositorio, que deben revisarse antes de redistribuir.
- Ficheros comprimidos: es obligatorio descomprimir los `.zst` antes de la inferencia; algunos motores no gestionan esta compresión de forma nativa.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, por lo que no hay validación comunitaria del correcto funcionamiento de los ficheros.
- Cuantización Q4_0: aunque se generó con QAT, puede degradar tareas sensibles a precisión; conviene validar con el caso de uso concreto.
- Sufijo MTP sin documentar: no debe asumirse que el modelo implementa Multi-Token Prediction sin verificación adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/voxor-ai/gemma-4-e4b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
