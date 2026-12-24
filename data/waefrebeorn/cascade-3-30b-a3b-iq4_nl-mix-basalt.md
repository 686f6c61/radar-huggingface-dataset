# WaefreBeorn/Cascade-3-30B-A3B-IQ4_NL-mix-Basalt

## Resumen

Cascade 3 30B A3B IQ4_NL mix para Basalt es una cuantización comunitaria del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por el usuario WaefreBeorn. Se distribuye como un único archivo autónomo (`Cascade-3-30B-A3B-IQ4_NL-mix.basalt`) para el motor de inferencia Basalt, derivado de la línea de repacks GGUF de la comunidad. Mantiene una mezcla IQ4_NL en los expertos enrutados y reincorpora byte a byte la torre de visión (módulo `mmproj`, sha256 `649fd5abd...`, 1.589.506.304 bytes) para habilitar el procesamiento de imágenes con la opción `--vision dynamic`.

El modelo base emplea una arquitectura de mezcla de expertos (MoE) de la familia Nemotron H (`nemotron_h_moe`), con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token según la nomenclatura "30B A3B". El interés inmediato de esta publicación es que ofrece un paquete listo para ejecutar en Basalt que combina cuantización IQ4_NL, visión funcional y un tamaño de repositorio de 20,6 GB, lo que permite desplegar el modelo en GPUs de consumo relativamente modestas.

El autor documenta una medición de rendimiento en una RTX 5050 de 8 GB: 13,8 tokens por segundo en una tarea de generación de texto, con una carga inicial de 2,2 GiB en tarjeta. La ficha se centra en el paquete cuantizado y en sus condiciones de uso; los datos de entrenamiento y benchmarks del modelo original no están incluidos en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia `nemotron_h_moe`, transformer con expertos enrutados) |
| Parametros totales | 30.000 millones (según nomenclatura "30B"), no detallado en la ficha |
| Parametros activos | 3.000 millones (según nomenclatura "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL en expertos enrutados (mezcla "IQ4_NL mix"); torre de visión sin cuantizar (reincorporada byte a byte) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (NVIDIA) |
| Formato de pesos | Basalt (`.basalt`), derivado de la línea comunitaria de GGUF |

## Arquitectura y entrenamiento

El modelo base, NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, pertenece a la familia `nemotron_h_moe`: una arquitectura de transformer con mezcla de expertos en la que cada token activa una fracción reducida del total de parámetros. La etiqueta "30B A3B" indica 30.000 millones de parámetros almacenados y unos 3.000 millones activos por token, un compromiso habitual para reducir el coste computacional de inferencia manteniendo la capacidad de representación de un modelo de mayor tamaño. Esta publicación no incluye detalles sobre el número de expertos, la política de enrutamiento ni la composición del conjunto de datos de entrenamiento.

El paquete cuantizado aplica una mezcla IQ4_NL a los expertos enrutados, reduciendo el peso en disco hasta aproximadamente 20,6 GB, y reincorpora la torre de visión del modelo original sin modificar (sha256 `649fd5abd406c34b90942ca8616f4930953d8061083ff9e48172839e1f75313c`, 1.589.506.304 bytes). Según el autor, esta torre es idéntica a la del "paquete Omni" y se procesa con la opción `--vision dynamic`. No se mencionan técnicas de entrenamiento como RLHF, DPO o decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto autoregresiva con modo de razonamiento interno (el autor menciona explícitamente un "presupuesto de pensamiento" de tokens y advierte de que un límite de 64 tokens lo trunca; no se detalla el formato de las etiquetas).
- Procesamiento de imágenes mediante torre de visión reincorporada (`mmproj`), habilitada con `--vision dynamic`.
- Soporte de razonamiento multi-paso y tareas complejas, inferido del modo de pensamiento documentado.
- Funcionamiento en un motor específico (Basalt) con ejecución mapeada en memoria y gestión de niveles de expertos en host o tarjeta.
- No hay información disponible sobre tool calling, function calling, capacidades de agentes, idiomas concretos ni soporte de audio.

## Casos de uso

- Asistente de escritorio con entrada de imágenes: un usuario con una GPU de 8 GB puede cargar el paquete en Basalt y pasar capturas de pantalla o fotografías para obtener descripciones, resúmenes o respuestas basadas en la imagen, ya que la torre de visión está incluida en el mismo archivo.
- Razonamiento local con presupuesto controlado: el modo de pensamiento permite resolver problemas de lógica o matemáticas en local; conviene fijar `max_tokens` alto (el autor usa 512 y advierte de que 64 truncan el razonamiento).
- Experimentación con modelos MoE cuantizados en investigación: el paquete sirve para medir el impacto de IQ4_NL en los expertos enrutados frente al modelo en precisión completa, comparando calidad y velocidad.
- Despliegue en entornos aislados sin conexión: al ser un archivo autónomo de 20,6 GB, puede distribuirse en estaciones de trabajo con GPUs consumer sin acceso a repositorios externos.
- Prototipado rápido de aplicaciones multimodal: desarrolladores que evalúan vision-language antes de decidir un despliegue mayor pueden usar este paquete como banco de pruebas en Basalt.
- Documentación técnica asistida: el modelo puede resumir diagramas o figuras incluidas en documentación de ingeniería al procesar la imagen junto con la consulta de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es una prueba cualitativa en RTX 5050 de 8 GB: generación correcta de la frase `MEN WALK ON MOON` (definida por el autor como "headline gate") a 13,8 tokens por segundo, con temperatura 0, semilla 42 y `max_tokens` 512. También se cita una carga inicial en tarjeta de 2,2 GiB tras la corrección de un fallo de ejecución con expertos mapeados en memoria (HOTFIX del motor, 2026-12-24).

## Requisitos de hardware

- VRAM estimada: el paquete completo pesa unos 20,6 GB; la carga inicial medida en tarjeta fue de 2,2 GiB, pero la memoria total necesaria depende de cuántos expertos se mantengan en GPU frente a los almacenados en host o disco.
- GPU probada por el autor: RTX 5050 de 8 GB, funcionando con el motor Basalt en modo mapeado en memoria.
- GPUs potencialmente adecuadas: al ser un archivo de 20,6 GB y activar ~3B parámetros, podría caber en GPUs consumer de 8–24 GB con descarga parcial de expertos; no hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, al menos en la RTX 5050 de 8 GB según la medición del autor.
- Opciones de despliegue: motor Basalt (requerido para el formato `.basalt`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI. La línea de repacks GGUF usada (Jpluethe/Nemotron-Labs-Cascade-3-30B-A3B-GGUF) sugiere que existen formatos alternativos compatibles con llama.cpp, aunque no se confirma en esta ficha.
- Latencia y throughput: 13,8 tokens por segundo en RTX 5050 de 8 GB, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cascade 3 30B A3B IQ4_NL mix (esta ficha) | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | Basalt | Incluye torre de visión, 20,6 GB |
| Nemotron-Labs-Cascade-3-30B-A3B (base NVIDIA) | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | safetensors (probable) | Modelo original, precisión completa |
| Jpluethe/Nemotron-Labs-Cascade-3-30B-A3B-GGUF | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | GGUF | Repack comunitario GGUF previo |

No se dispone de comparaciones de rendimiento cuantitativas entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia OpenMDW-1.1 es de NVIDIA y establece condiciones propias; hay que revisar el texto completo en https://openmdw.ai/license/1-1/ antes de uso comercial.
- La model card no documenta sesgos, dominios de idioma ni riesgos de alucinación; al ser una cuantización IQ4_NL de un MoE, cabe esperar cierta pérdida de precisión frente al modelo original, aunque no se cuantifica.
- El modo de razonamiento requiere un presupuesto de tokens suficiente: con `max_tokens` de 64 el razonamiento queda truncado, según el autor.
- El paquete está atado al motor Basalt y a su formato `.basalt`, con la opción `--vision dynamic` para imagen; no consta compatibilidad con otros motores.
- Versión del motor recomendada: HOTFIX posterior a la corrección de un fallo en la gestión de expertos mapeados en memoria; usar una versión anterior puede provocar errores.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta (2026-12-24) y su tamaño de 20,6 GB lo hace poco adecuado para pipelines ligeros.
- No se han verificado de forma independiente las mediciones de velocidad del autor.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/WaefreBeorn/Cascade-3-30B-A3B-IQ4_NL-mix-Basalt
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repack GGUF de la comunidad: https://huggingface.co/Jpluethe/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
