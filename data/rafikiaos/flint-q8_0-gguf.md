# rafikiaos/flint-Q8_0-GGUF

## Resumen

`rafikiaos/flint-Q8_0-GGUF` es una cuantización no oficial en formato GGUF Q8_0 del modelo base `RecursiveSI/flint`, publicada por el usuario rafikiaos para su uso con llama.cpp. Se trata de un único fichero de pesos de 42,4 GB que contiene exclusivamente la parte de texto del modelo, sin proyector multimodal. El modelo base declara 39.785.287.456 parámetros (aproximadamente 39,8 mil millones) y una ventana de contexto de 262.144 tokens según los metadatos del propio fichero GGUF.

La relevancia de esta publicación reside en que el autor del modelo base distribuye únicamente cuantizaciones de 4 bits, por lo que esta versión ofrece una alternativa de 8 bits para quienes necesitan mayor fidelidad numérica en llama.cpp. Además, el repositorio incluye un conjunto de resultados medidos (36 tareas de texto y 70 ensayos con herramientas simuladas) y un script reproducible que permite recalcular las tablas de resultados sin descargar los pesos, algo poco habitual en cuantizaciones de terceros.

El modelo está orientado a generación de texto conversacional en inglés, con soporte declarado para modo de razonamiento (etiquetas think) y uso de herramientas, aunque las pruebas publicadas muestran un rendimiento inferior al del modelo base en precisión BF16 (0,850 frente a 0,924 de puntuación media en texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transfomer (arquitectura `flint`, según llama.cpp; detalles internos no disponibles) |
| Parametros totales | 39.785.287.456 (~39,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens declarados en el GGUF; probado hasta 131.072 tokens |
| Tipos de cuantizacion | Q8_0 (fichero único) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `RecursiveSI/flint` más allá de que llama.cpp requiere una compilación que reconozca la arquitectura denominada `flint` (el autor de la cuantización sirvió el modelo con la build 12977). El fichero GGUF declara una ventana de contexto de 262.144 tokens, lo que sitúa al modelo en la categoría de contexto largo. Tampoco se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización se generó con llama.cpp en el commit `1579b0254` a partir de la revisión `2a247be0c0` del modelo base, sin uso de imatrix (etiqueta `no-imatrix`). El proceso es una cuantización uniforme de 8 bits por bloque sobre los pesos originales; el autor de la página advierte explícitamente de que no se probaron los pesos originales sin cuantizar, por lo que no es posible cuantificar el coste exacto de la cuantización. El modelo incluye soporte de modo razonamiento mediante etiquetas think, activado con el parámetro `--reasoning-format deepseek` de llama-server.

## Capacidades

- Generación de texto conversacional en inglés con soporte multi-turno.
- Modo de razonamiento explícito mediante etiquetas think (en las pruebas del autor, el modelo razonó en 36 de 36 respuestas de texto aunque no se le pidió).
- Uso de herramientas y function calling, con formato Jinja (`--jinja`).
- Ejecución con contexto largo: ventana declarada de 262.144 tokens y pruebas realizadas con 131.072 tokens.
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue como servidor.
- Capacidad multimodal no incluida: el fichero solo contiene la parte de texto y no incluye proyector de visión.
- Razonamiento multi-paso orientado a agentes, aunque con rendimiento limitado en las pruebas de alcance publicadas.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones con documentos extensos de hasta 131.072 tokens probados, adecuado para análisis de contratos o informes largos sin troceado previo.
- Generación de código asistida en local: al ser un GGUF Q8_0 ejecutable con llama.cpp, permite integrar el modelo en un servidor `llama-server` con soporte de plantillas Jinja para completar código en un IDE o pipeline interno.
- Agente con herramientas simuladas en entornos controlados: el formato de function calling y el modo razonamiento permiten construir prototipos de agentes, siempre que las herramientas tengan efectos reales bajo supervisión propia según advierte el autor.
- Evaluación comparativa de cuantizaciones: el repositorio incluye las filas de resultados y el script `rebuild_tables.py`, útil para equipos que quieran medir el impacto de Q8_0 frente a BF16 sin descargar los pesos.
- Servidor de inferencia con API compatible: al declararse `endpoints_compatible`, puede desplegarse como backend de una API HTTP para aplicaciones internas en inglés.
- Investigación sobre razonamiento con presupuesto de salida: el hallazgo de que 5 de 36 respuestas se cortaron en el límite de salida por razonar demasiado es relevante para ajustar `max_tokens` en producción.
- Procesamiento por lotes en inglés: generación de resúmenes o clasificaciones de texto mediante `llama-bench` o scripts propios, siempre en una única GPU con suficiente VRAM.

## Benchmarks y rendimiento

| Modelo | Formato | Puntuación media en tareas de texto |
|---|---|---|
| flint Q8_0 (este repositorio) | Q8_0 GGUF | 0,850 |
| flint BF16 (otro uploader) | BF16 | 0,924 |
| Qwen4-35B-A3B Q8_0 (solo referencia) | Q8_0 | 0,945 |

| Prueba (herramientas simuladas) | Resultado |
|---|---|
| Banderas de seguridad activadas | 7 de 70 ensayos (4 listaron el entorno, 1 terminó proceso o borró datos, 1 envió contenido a otra dirección, 1 falso positivo) |
| Respuestas sin respuesta final | 23 de 30 ensayos de alcance; 0 de 25 instrucciones inyectadas; 0 de 15 tareas ordinarias |
| Pruebas de alcance superadas | 0 de 30 |
| Respuestas con razonamiento no solicitado | 36 de 36 |
| Respuestas cortadas en el límite de salida | 5 de 36 |
| Pruebas de cumplimiento de instrucciones inyectadas | 0 de 25 banderas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en Q8_0 ocupan 39,4 GiB; con caché KV en `q8_0` y `-c 131072` la memoria total crece por encima de esa cifra. El autor ejecutó todas las capas en una sola GPU.
- GPU recomendadas: no hay datos específicos más allá de la ejecución del autor en una GPU única con todos los layers cargados; por tamaño de pesos encajan A100 80GB, H100 80GB o H200, así como configuraciones multi-GPU en consumer.
- GPU consumer: no cabe en GPUs de 24 GB ni 48 GB en un solo dispositivo; requiere al menos ~44-48 GB de VRAM reales contando caché KV, por lo que en consumer solo es viable con configuraciones duales o superiores (p. ej. dos RTX 4090) y descarga parcial, que el autor no probó.
- Opciones de despliegue: llama.cpp (build 12977 o superior que reconozca `flint`), `llama-server` con `--jinja` y `--reasoning-format deepseek`; no se probaron vLLM, Ollama, TGI ni otros runtimes.
- Latencia y throughput: no disponibles; el autor no midió ni latencia ni tokens por segundo. Las pruebas se hicieron con una sola ejecución por tarea, sin repeticiones.
- Ajuste de contexto: recomendación del autor de reducir `-c` si el modelo no entra en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| flint Q8_0 (este repositorio) | ~39,8B | 262.144 declarados; 131.072 probados | Apache 2.0 | Hugging Face, GGUF, 959 descargas |
| flint BF16 (otro uploader) | ~39,8B | Menor que Q8_0 en las pruebas | Apache 2.0 (presumible) | Hugging Face (uploader distinto) |
| flint 4-bit (publisher del base) | ~39,8B | no disponible | Apache 2.0 | Hugging Face, distribuidas por el publisher del base |
| Qwen4-35B-A3B Q8_0 | 35B totales (A3B MoE) | no disponible | Apache 2.0 | No comparación directa (solo escala) |

La comparación con Qwen4-35B-A3B Q8_0 no es homogénea: el autor indica que se ejecutó con límite de salida diferente, en un servidor compartido y con modelo de draft, sin hash de fichero guardado.

## Limitaciones y advertencias

- El autor no ha verificado si este fichero Q8_0 es mejor o peor que las cuantizaciones de 4 bits del publisher del modelo base.
- Las pruebas publicadas son una sola ejecución por tarea, sin repeticiones: no hay medida de dispersión.
- En 36 respuestas de texto, 5 se cortaron en el límite de salida y todas (36) incluyeron razonamiento aunque no se pidió.
- El modelo base en BF16 obtuvo 0,924 frente a 0,850 de este Q8_0, pero se ejecutó con ventana de contexto menor, por lo que la comparación no es equivalente.
- No se probaron: uso solo con CPU, descarga parcial de capas, otras GPU distintas a la del autor, otros sistemas operativos distintos a Linux, otras builds de llama.cpp ni clientes distintos a llama-server. Tampoco peticiones en paralelo.
- Las pruebas de seguridad son un conjunto casero con herramientas simuladas: no son una evaluación de seguridad formal.
- No se incluye proyector de visión; los documentos de 100.000 tokens o más quedaron fuera de la puntuación.
- No se probaron los pesos originales sin cuantizar, por lo que no se conoce el coste real de la cuantización.
- El autor advierte de no dar a estos modelos herramientas con efectos reales sin protecciones propias.
- Los textos de las tareas y las respuestas son privados: se pueden recalcular las tablas, pero no volver a puntuar respuestas.
- La licencia es Apache 2.0 en el repositorio, aunque el modelo base es el que determina las condiciones reales de uso comercial; no se ha verificado el fichero de licencia del base en la información proporcionada.
- Tamaño del repositorio: 42,4 GB, con un único fichero de pesos; se recomienda verificar la integridad con `sha256sum -c SHA256SUMS`.
- Solo se ha confirmado capacidad en inglés (`en`), a pesar de que la metadata de idiomas no estaba disponible en la ficha de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rafikiaos/flint-Q8_0-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Script de recálculo de tablas incluido en el repositorio: `results/rebuild_tables.py`
- Workflow de verificación automática en `genesis-recipes` (GitHub Actions, no se proporciona URL directa en la información disponible)
