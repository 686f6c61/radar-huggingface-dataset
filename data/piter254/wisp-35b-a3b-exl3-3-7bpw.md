# Piter254/Wisp-35B-A3B-EXL3-3.7bpw

## Resumen

Wisp-35B-A3B-EXL3-3.7bpw es una cuantizacion en formato EXL3, pensada para el motor de inferencia exllamav3, del modelo base LatitudeGames/Wisp-35B-A3B. El modelo lo publica el usuario Piter254 en Hugging Face con licencia Apache 2.0 y tiene como unico objetivo reducir el peso en memoria del modelo original para poder ejecutarlo en GPU con menos VRAM.

La nomenclatura del modelo base (35B-A3B) sugiere una arquitectura MoE con unos 35.000 millones de parametros totales y unos 3000 millones activos por token, aunque el autor de la cuantizacion no aporta ficha tecnica propia y la model card se limita a una linea descriptiva. El repo pesa 60,6 GB y esta etiquetado con el identificador de arquitectura qwen4_moe, lo que indica que el modelo base deriva de la familia Qwen y se distribuye en tensores safetensors con cuantizacion EXL3.

Su relevancia actual es limitada y muy especifica: se trata de un artefacto de cuantizacion de baja precision (3,7 bits por peso) publicado el 27 de diciembre de 2026, con cero descargas y cero likes en el momento de redactar esta ficha, orientado a usuarios de exllamav3 que quieran servir el modelo base con menos VRAM. No hay informacion disponible sobre el entrenamiento, los datos de entrenamiento ni evaluaciones de rendimiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (identificador de arquitectura qwen4_moe segun los tags del repo) |
| Parametros totales | 35B segun la nomenclatura del modelo base (no verificado) |
| Parametros activos | A3B segun la nomenclatura del modelo base (no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,7 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados en EXL3, compatibles con exllamav3) |
| Tamano del repositorio | 60,6 GB |
| Modelo base | LatitudeGames/Wisp-35B-A3B |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-27 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original mas alla de lo que indican los metadatos: el tag qwen4_moe apunta a un transformer con mezcla de expertos (MoE) derivado de la familia Qwen, y la nomenclatura 35B-A3B indica tipicamente 35.000 millones de parametros totales con 3000 millones activos por token. El modelo base completo, LatitudeGames/Wisp-35B-A3B, no incluye en la informacion proporcionada detalles sobre numero de capas, dimensiones ocultas, numero de expertos, funcion de activacion ni uso de atencion lineal o hibrida.

Tampoco hay datos disponibles sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, tecnicas de postentrenamiento (RLHF, DPO, SFT) o innovaciones tecnicas como decodificacion especulativa. La contribucion de este repositorio es exclusivamente la cuantizacion: aplicar un esquema EXL3 a 3,7 bits por peso sobre los pesos del modelo base para su uso con exllamav3, lo que reduce el tamano en memoria a costa de una perdida de precision que no ha sido cuantificada publicamente.

## Capacidades

- Generacion de texto en el modelo base subyacente (no detallado en la informacion disponible).
- Razonamiento y codigo: no disponible, no se documenta en la model card.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas del repo aparece vacio.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.
- La unica capacidad verificable del artefacto es la ejecucion en el motor exllamav3 con pesos cuantizados EXL3 a 3,7 bpw.

## Casos de uso

- Despliegue con exllamav3 en GPU de gama alta: el modelo esta pensado para ejecutarse con el motor exllamav3, que carga directamente los tensores EXL3. Se usaria en entornos donde ya se utiliza este motor y se quiere servir el modelo base con menos VRAM.
- Servicio local con GPU consumer de gran VRAM: al estar cuantizado a 3,7 bpw, el modelo reduce su huella frente al modelo base en precision completa, lo que facilita su ejecucion en tarjetas como RTX 4090 o RTX 5090 si el repo de 60,6 GB encaja en la memoria disponible.
- Experimentacion con cuantizacion de baja precision: util para investigadores que quieran evaluar la degradacion de calidad al pasar un MoE de 35B a 3,7 bits por peso en tareas de generacion de texto.
- Prototipado de asistentes conversacionales en local: el modelo puede alimentar un chat multi-turno en infraestructura propia, aunque la longitud de contexto no esta documentada y debe verificarse empolicamente.
- Evaluacion comparativa de cuantizaciones: permitiria comparar frente a otras cuantizaciones del mismo modelo base (por ejemplo GGUF o variantes de mayor bpw) la calidad percibida en tareas de codigo o resumen.
- Uso como base para pipelines de inferencia batch: exllamav3 soporta carga rapida de pesos y decodificacion en GPU, adecuado para procesar lotes de prompts offline donde el coste por token importa mas que la latencia interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 60,6 GB. No se puede estimar con precision la VRAM de inferencia a partir de este dato, ya que el alcance del recuento de parametros no esta verificado y no se ofrece el desglose de pesos ni de buffers. Como referencia, un modelo de 35B a 3,7 bpw ocupa del orden de 16 GB en pesos puros, pero la arquitectura MoE y los metadatos inflan el tamano del repo; se recomienda validar el requisito real cargando el modelo con exllamav3.
- GPU recomendadas: no disponible de forma especifica; por familia MoE de ~35B con pesos de baja precision, tarjetas con 24 GB de VRAM (RTX 4090, RTX 5090) o superiores (A100 40/80 GB, H100) son las candidatas razonables, pero no hay confirmacion del autor.
- GPU consumer: posiblemente viable en tarjetas de 24 GB o mas, supeditado a la carga efectiva con exllamav3 y a la longitud de contexto configurada.
- Opciones de despliegue: exllamav3 es el motor nativo para este formato; no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato EXL3 no es portable a esos motores sin conversion previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piter254/Wisp-35B-A3B-EXL3-3.7bpw | 35B totales / 3B activos (segun nombre, sin verificar) | no disponible | EXL3 3,7 bpw, safetensors | Apache 2.0 | Hugging Face |
| LatitudeGames/Wisp-35B-A3B (base) | 35B totales / 3B activos (segun nombre, sin verificar) | no disponible | pesos sin cuantizar | no disponible en esta ficha | Hugging Face |

No se han aportado datos de contexto, rendimiento ni otras cuantizaciones comparables en la informacion disponible, por lo que una comparativa contra modelos de terceros no es posible sin inventar cifras.

## Limitaciones y advertencias

- La cuantizacion 3,7 bpw introduce perdida de calidad frente al modelo base; no se ha publicado ninguna evaluacion que cuantifique esa perdida.
- El autor de la cuantizacion no documenta casos de uso, idiomas, contexto ni limpieza de datos del modelo base.
- El repositorio tiene cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre los datos de entrenamiento del modelo base recae en LatitudeGames/Wisp-35B-A3B y no se detalla en la informacion proporcionada.
- El modelo esta atado al motor exllamav3; no se garantiza su portabilidad a otros motores sin conversion.
- El alcance del recuento de parametros no esta verificado; no debe calcularse la VRAM necesaria a partir del tamano del repo sin probar la carga.
- Riesgo de alucinacion, sesgos y comportamiento en idiomas distintos del ingles: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Piter254/Wisp-35B-A3B-EXL3-3.7bpw
- Modelo base: https://huggingface.co/LatitudeGames/Wisp-35B-A3B
