# ppkk12/neuromesh-qwen35-4b-q4_0

## Resumen

NeuroMesh Qwen3.5-4B Q4_0 es un paquete de pesos del modelo huihui-ai/Huihui-Qwen3.5-4B-abliterated, una versión del Qwen3.5-4B de Alibaba a la que se le han eliminado los mecanismos de rechazo (abliteration). Lo publica el usuario ppkk12 y no es un checkpoint en formato transformers ni GGUF, sino una conversión al formato propietario NeuroMesh: pesos cuantizados a Q4_0 divididos en shards por capa, acompañados de un `manifest.json` que fija el SHA-256 de cada fragmento.

El paquete está pensado para el runtime de navegador y de nodo de NeuroMesh, que descarga los shards desde la URL `resolve/main/` del repositorio y reparte las capas entre varios dispositivos. Según la model card, el caso de uso previsto es la inferencia distribuida entre dos dispositivos (un PC de 8 GB y un teléfono) con un total de aproximadamente 2,5 GB de shards Q4_0.

Su relevancia es doble: por un lado, demuestra un patrón de distribución de modelos en el que la verificación de integridad por shard sustituye al checkpoint monolítico; por otro, al estar abliterado, elimina las negativas del modelo original, lo que lo hace inadecuado para despliegues sin control de contenido. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico formato incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Shards Q4_0 por capa en formato NeuroMesh + `manifest.json` con SHA-256 por shard; no es transformers ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.000 millones de parametros. Sobre esa base, huihui-ai aplicó abliteration, una técnica que identifica la dirección de activación asociada al rechazo y la proyecta fuera de los pesos, de modo que el modelo deja de negarse a responder ciertas peticiones. La model card del paquete no documenta el proceso de entrenamiento original, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de este repositorio no está en el entrenamiento sino en el empaquetado: los pesos Q4_0 se dividen en 36 archivos que suman 2,21 GiB, cada uno con su hash SHA-256 fijado en el manifiesto. El runtime de NeuroMesh valida cada shard al cargarlo y distribuye las capas entre varios dispositivos, lo que permite ejecutar un modelo de 4B en hardware heterogéneo de gama baja. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-4B.
- Generación de código y matemáticas, presumiblemente en línea con el modelo original (no verificado en la información disponible).
- Respuesta sin rechazos: al estar abliterado, atiende peticiones que el modelo original denegaría.
- Ejecución distribuida entre varios dispositivos mediante el runtime NeuroMesh.
- Verificación de integridad de pesos por shard en tiempo de carga.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local distribuida en hardware heterogéneo: repartir las 36 shards entre un PC de 8 GB y un teléfono permite ejecutar un modelo de 4B sin una GPU con VRAM suficiente para el checkpoint completo, gracias al particionado por capas del formato NeuroMesh.
- Despliegue en navegador: el runtime de NeuroMesh carga los pesos desde la URL `resolve/main/` del repositorio, lo que habilita aplicaciones web que ejecutan el modelo en el cliente sin backend de inferencia.
- Investigación sobre abliteration: el paquete permite comparar el comportamiento del modelo con y sin mecanismos de rechazo sobre el mismo checkpoint base, útil para estudiar cómo la eliminación de la dirección de rechazo afecta a la calidad y a la calibración.
- Pruebas de robustez y red teaming: al carecer de negativas, sirve como caso controlado para evaluar filtros de contenido externos y políticas de moderación en pipelines propios.
- Prototipado de asistentes conversacionales sin restricciones editoriales: en entornos internos de investigación donde el contenido generado se revisa a posteriori, el modelo evita las interrupciones por rechazo en conversaciones multi-turno.
- Validación de infraestructura de distribución de modelos: el manifiesto con SHA-256 por shard permite probar mecanismos de verificación de integridad y reanudación de descargas en sistemas de despliegue de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB para los shards Q4_0, más el overhead del runtime y del contexto.
- El escenario documentado por el autor es de 2 dispositivos: un PC de 8 GB de memoria y un teléfono, con reparto de capas entre ambos.
- GPU recomendadas: no disponible; el formato está orientado a ejecución distribuida y en navegador más que a GPU de datacenter.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño de 2,21 GiB de pesos, aunque el runtime NeuroMesh no es compatible con las pilas habituales.
- Opciones de despliegue: exclusivamente el runtime NeuroMesh (navegador o nodo). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un checkpoint transformers ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ppkk12/neuromesh-qwen35-4b-q4_0 | 4B | no disponible | Shards Q4_0 NeuroMesh | Apache-2.0 | Abliterado; solo runtime NeuroMesh; verificación SHA-256 por shard |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated | 4B | no disponible | transformers (presumiblemente safetensors) | Apache-2.0 | Modelo base de este paquete; abliterado; requiere pila transformers |
| Qwen3.5-4B (original) | 4B | no disponible | transformers | no disponible | Modelo sin abliterar; mantiene los mecanismos de rechazo |

## Limitaciones y advertencias

- Modelo abliterado: no rechaza peticiones que el original denegaría, lo que implica riesgo de generar contenido dañino, ilegal o sexualmente explícito sin filtro interno.
- No es un checkpoint transformers ni GGUF: no se puede cargar con `from_pretrained`, llama.cpp, Ollama, vLLM ni TGI; solo funciona con el runtime NeuroMesh.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso ni de validación por parte de la comunidad.
- El autor del paquete (ppkk12) no es el desarrollador del modelo base; la calidad de la conversión a Q4_0 no está verificada más allá de los hashes del manifiesto.
- La cuantización Q4_0 introduce pérdida de precisión frente a los pesos originales, con posible degradación en tareas de razonamiento y código.
- Idiomas soportados, longitud de contexto y composición del entrenamiento no están documentados en la model card del paquete.
- Riesgo de alucinación inherente a los modelos de 4B, agravado por la cuantización a 4 bits.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado sin rechazos recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ppkk12/neuromesh-qwen35-4b-q4_0
- Manifiesto: https://huggingface.co/ppkk12/neuromesh-qwen35-4b-q4_0/resolve/main/manifest.json
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
