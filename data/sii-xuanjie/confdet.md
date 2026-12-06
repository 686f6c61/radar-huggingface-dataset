# SII-Xuanjie/ConfDet

## Resumen

ConfDet es un modelo multimodal de deteccion de objetos desarrollado por el Shanghai Innovation Institute (SII) que, a diferencia de los detectores clasicos, genera de forma autoregresiva la categoria del objeto, sus coordenadas de caja delimitadora y una puntuacion de confianza explicita. Se construye como un fine-tuning de Rex-Omni, que a su vez es un modelo basado en Qwen2.5-VL-3B, por lo que hereda la arquitectura transformer multimodal de Qwen2.5-VL con aproximadamente 4.060 millones de parametros totales.

La aportacion central del trabajo es el aprendizaje de confianza fiable: el modelo emite tokens de confianza dedicados (`<score_0>` a `<score_100>`) junto a cada deteccion, y se entrena en dos fases (SFT con pseudo-etiquetas y GRPO con recompensas de deteccion y separacion de confianza) para que esas puntuaciones sean informativas. El trabajo esta aceptado en NeurIPS 2026 bajo el titulo *ConfDet: Learning Reliable Confidence for MLLM-based Detection*.

Es relevante para investigadores que necesitan detectores que cuantifiquen su propia incertidumbre, un requisito habitual en sistemas autonomos y pipelines de produccion donde una deteccion sin medida de fiabilidad es dificil de gestionar. El checkpoint publicado contiene los pesos GRPO en BF16, pero no incluye el calibrador final, que debe ajustarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL), basada en Rex-Omni |
| Parametros totales | 4.065.787.904 (~4,07 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | IDEA License 1.0 (solo investigacion no comercial) |
| Formato de pesos | safetensors (BF16), con tokenizer, image processor y generation config |

## Arquitectura y entrenamiento

ConfDet reutiliza la arquitectura de Qwen2.5-VL-3B a traves de Rex-Omni: un transformer multimodal que procesa imagenes y texto y genera la salida de forma autoregresiva. La innovacion esta en el espacio de tokens de salida: el modelo usa los tokens `<0>` a `<999>` para codificar coordenadas y `<score_0>` a `<score_100>` para la confianza, de modo que cada deteccion se emite como una secuencia de categoria, caja y puntuacion. La decodificacion debe hacerse conservando los tokens especiales.

El entrenamiento se describe en dos etapas. Primero, un SFT sobre 5.000 imagenes de Objects365, 2.500 de BDD100K y 2.500 de VisDrone, usando pseudo-etiquetas de confianza generadas con Grounding DINO-B. Despues, un ajuste con GRPO que combina una recompensa de deteccion (F1 basado en el mejor IoU continuo) y un termino de separacion de confianza basado en emparejamiento uno a uno de misma clase. El articulo indica que el entrenamiento se realizo en cuatro GPUs RTX 4090.

## Capacidades

- Deteccion de objetos con generacion de categoria, caja delimitadora en coordenadas de pixel y puntuacion de confianza explicita por deteccion.
- Estimacion de confianza aprendida mediante tokens dedicados (`<score_0>` a `<score_100>`), donde un valor de 1 corresponde a probabilidad 0,01.
- Deteccion guiada por prompt de texto: el usuario especifica que categorias buscar.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Generacion autoregresiva con soporte de decodificacion determinista (`do_sample=False`).
- Integracion con la libreria transformers y con text-generation-inference (endpoints compatibles).
- Capacidad de calibracion posterior mediante un calibrador condicional externo (no incluido en los pesos).
- No se documentan capacidades de tool calling, agentes, audio ni vision mas alla de la deteccion.

## Casos de uso

- Deteccion con umbral de confianza en sistemas de vision artificial: el modelo devuelve una puntuacion por caja que permite filtrar detecciones poco fiables antes de actuar, algo util en inspeccion industrial o control de calidad.
- Investigacion en calibracion de modelos multimodales: el checkpoint sirve como base para estudiar como se comportan las puntuaciones de confianza aprendidas frente a metodos clasicos de calibracion.
- Analisis de trafico y conduccion autonoma: entrenado parcialmente con BDD100K, puede detectar vehiculos y peatones en imagenes de carretera y aportar una medida de incertidumbre por objeto.
- Vigilancia aerea con drones: el uso de VisDrone en el entrenamiento lo hace adecuado para escenarios de objetos pequenos vistos desde arriba, con la advertencia de que los objetos pequenos degradan la fiabilidad.
- Anotacion asistida de datasets: las detecciones con confianza permiten priorizar que etiquetas revisar manualmente, reduciendo el coste de anotacion.
- Deteccion interactiva por prompt: un operador describe las categorias de interes y el modelo localiza instancias, util en herramientas de exploracion de imagenes.
- Evaluacion comparativa de detectores MLLM: sirve como referencia para medir la calidad de la confianza en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos BF16 de aproximadamente 8,13 GB; se requiere memoria adicional para activaciones y cache de generacion.
- El articulo indica inferencia en una unica RTX 4090; el consumo real depende de la resolucion de entrada y de la longitud de salida.
- Cabe en GPUs de consumo con al menos 16-24 GB de VRAM en BF16, segun resolucion y numero de tokens generados.
- GPUs de datacenter como A100 o H100 no son necesarias para inferencia, aunque acelerarian el throughput.
- Despliegue mediante transformers (`Qwen2_5_VLForConditionalGeneration` con `attn_implementation="sdpa"` y `device_map="auto"`) y compatible con text-generation-inference.
- No se documentan latencia ni throughput concretos; la inferencia autoregresiva es mas lenta que la de detectores clasicos como YOLO o DETR.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Confianza explicita | Licencia |
|---|---|---|---|---|---|
| ConfDet | ~4,07 B | no disponible | Deteccion MLLM con confianza | Si (tokens de score) | IDEA License 1.0 (no comercial) |
| Rex-Omni (base) | ~3 B (Qwen2.5-VL-3B) | no disponible | Deteccion MLLM | No documentada | no disponible |
| Detectores clasicos (YOLO, DETR) | decenas de millones | no aplica | Deteccion | Si (scores por caja) | variable |

La comparacion con detectores clasicos es relevante porque estos ya ofrecen puntuaciones de confianza por caja con mucha menor latencia; la ventaja de ConfDet reside en el razonamiento multimodal y la deteccion guiada por lenguaje, no en la velocidad.

## Limitaciones y advertencias

- Los pesos publicados contienen puntuaciones crudas; no son probabilidades calibradas. Es necesario ajustar un calibrador condicional sobre predicciones de validacion separadas y aplicarlo a imagenes no vistas.
- El calibrador no esta incluido en el repositorio.
- El sesgo del profesor (Grounding DINO-B) puede propagarse a las etiquetas de confianza.
- Sensible al cambio de dominio, a objetos pequenos y a clases raras.
- Riesgo de detecciones alucinadas o duplicadas.
- La inferencia autoregresiva es mas lenta que la de detectores convencionales.
- Solo soporta ingles.
- Licencia IDEA License 1.0: uso exclusivamente de investigacion no comercial; el modelo Qwen subyacente mantiene su propia licencia de investigacion.
- No se documenta la longitud de contexto soportada.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SII-Xuanjie/ConfDet
- Repositorio de codigo: https://github.com/SII-Xuanjie/ConfDet
- Organizacion GitHub: https://github.com/sii-research
- Organizacion Hugging Face: https://huggingface.co/sii-research
- Modelo base Rex-Omni: https://huggingface.co/IDEA-Research/Rex-Omni
- Articulo: *ConfDet: Learning Reliable Confidence for MLLM-based Detection*, NeurIPS 2026 (enlace no disponible)
