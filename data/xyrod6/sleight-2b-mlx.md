# xyrod6/Sleight-2B-MLX

## Resumen

Sleight-2B-MLX es la version cuantizada para Apple silicon (formato MLX) de Sleight-2B, un modelo multimodal de 2.000 millones de parametros desarrollado por xyrod6 y especializado en "computer use": lee una captura de pantalla junto con el arbol de accesibilidad de la aplicacion y decide el siguiente paso (que control pulsar, donde escribir, que atajo usar). Esta pensado para agentes GUI en macOS y Windows.

El modelo se publica en tres cuantizaciones (8, 6 y 4 bits) con tamanos de 2,7 GB, 2,2 GB y 1,7 GB respectivamente. Segun la model card, en una prueba propia de pasos individuales sobre pantallas reales con unos 50 controles, la version de 6 bits acierta 664 de 700 pasos con una mediana de 67 ms por paso en un Apple M5 Max.

Su relevancia actual radica en que ofrece control de interfaz grafica de baja latencia en hardware de consumo Apple, con licencia Apache 2.0 y una API sencilla (`hand.py`) que combina razonamiento visual con la estructura de accesibilidad del sistema, evitando depender de modelos mucho mayores para tareas de automatizacion de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3_5`; multimodal image-text-to-text) |
| Parametros totales | 2B (segun nombre del modelo; recuento no verificado segun la propia ficha) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, 6 bits (recomendada) y 8 bits, en formato MLX |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existe variante GGUF en `xyrod6/Sleight-2B-GGUF` |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible. La ficha etiqueta el modelo con `qwen3_5` y `image-text-to-text`, lo que sugiere una base de la familia Qwen 3.5 adaptada a entrada imagen-texto, pero no se especifican capas, atencion, ventana de contexto ni si emplea atencion lineal o decodificacion especulativa. Se trata de una cuantizacion del modelo base `xyrod6/Sleight-2B` (`base_model_relation: quantized`), por lo que el entrenamiento corresponde al modelo original.

Tampoco hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la version actual es la 0.3 y que debe usarse junto con el archivo `hand.py` actualizado para obtener los mejores resultados.

## Capacidades

- Razonamiento visual sobre capturas de pantalla: interpreta la interfaz y decide acciones (clic, escritura, atajos de teclado).
- Integracion con arboles de accesibilidad: la API `Hand.next()` recibe la instruccion del usuario, una lista de controles (`role`, `name`) y el nombre de la aplicacion, y devuelve el siguiente paso.
- Agente GUI multi-paso para macOS y Windows.
- Soporte de entrada image-text-to-text (pipeline multimodal).
- Uso conversacional basico.
- Salida estructurada de acciones mediante el objeto `step` devuelto por `hand.py`.
- No se documentan capacidades de tool calling generico, codigo, matematicas ni audio.

## Casos de uso

- Automatizacion de tareas de escritorio en macOS y Windows: el agente recibe una instruccion en lenguaje natural ("abre mi nota de la compra") y, con el arbol de accesibilidad mas una captura, emite la accion siguiente; su latencia de decenas de milisegundos por paso lo hace viable en bucles interactivos.
- Asistentes de accesibilidad: personas con movilidad reducida pueden dictar acciones y el modelo traduce la peticion en clics y atajos concretos sobre los controles identificados por rol y nombre.
- Pruebas de interfaz automatizadas (UI QA): generar secuencias de interaccion sobre aplicaciones reales a partir de descripciones de flujo, usando la lista de controles como anclaje para localizar elementos.
- RPA ligera en equipos Apple silicon: sustituir scripts fragiles basados en coordenadas por un agente que razona sobre la semantica de los controles (`AXButton`, `AXRow`), con modelos de 1,7 a 2,7 GB ejecutables en local.
- Automatizacion de aplicaciones de notas y listas: como muestra la model card, localizar una fila concreta ("Groceries, Milk and bread") y actuar sobre ella sin reglas especificas por aplicacion.
- Prototipado de agentes de escritorio en investigación: al ser Apache 2.0 y ejecutarse en MLX, permite experimentar con politicas de computer use sin coste de API y con pesos abiertos.
- Despliegue en entornos sin conectividad: al caber en memoria unificada de un Mac, puede operar completamente en local para tareas sensibles donde no se quiera enviar capturas a la nube.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son la tasa de acierto de pasos individuales y la latencia de la model card:

| Version | Tamano | Pasos correctos (de 700) | Tiempo por paso |
|---|---|---|---|
| 8 bits | 2,7 GB | 665 | 64 ms |
| 6 bits (recomendada) | 2,2 GB | 664 | 67 ms |
| 4 bits | 1,7 GB | 662 | 64 ms |

Notas de la medicion: prueba propia del autor sobre pasos individuales, mediana en un Apple M5 Max con pantallas reales de unas 50 controles y comandos; las pantallas pequenas tardan unos 23 ms. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: entre 1,7 GB (4 bits) y 2,7 GB (8 bits) solo para pesos; hay que sumar la memoria del runtime MLX y de la captura/arbol de accesibilidad.
- GPU recomendadas: Apple silicon (la medicion oficial se hizo en un Apple M5 Max). No se documenta soporte en GPU NVIDIA con este formato MLX.
- GPU de consumo: cabe en cualquier Mac con Apple silicon y memoria unificada suficiente; para equipos no Apple existe la variante GGUF de 4/6/8 bits pensada para llama.cpp.
- Opciones de despliegue: MLX (`mlx-vlm` y `mlx-lm`) con el script `hand.py`; llama.cpp mediante la version GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de 64-67 ms por paso en un Apple M5 Max con pantallas de ~50 controles y ~23 ms en pantallas pequenas; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables de la misma categoria (agentes GUI de ~2B). Se indica "no disponible".

## Limitaciones y advertencias

- Solo soporta ingles; el resto de idiomas no esta cubierto segun la ficha.
- Es un modelo de 2B especializado en computer use: no hay evidencia de rendimiento en tareas generales de texto, codigo o matematicas.
- El recuento de parametros no esta verificado segun la propia ficha; no debe inferirse VRAM a partir de los pesos del repositorio (13,2 GB en total por incluir varias cuantizaciones).
- La model card recomienda usar la version 0.3 junto con el `hand.py` actualizado; versiones antiguas del script funcionan pero con peores resultados.
- Todos los datos de calidad son una prueba propia del autor (700 pasos), no un benchmark independiente; el riesgo de alucinacion de controles o de acciones incorrectas no se ha cuantificado.
- Compatibilidad limitada a macOS y Windows; el formato MLX implica dependencia de Apple silicon, y fuera de ese entorno hay que recurrir a GGUF.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del modelo base `xyrod6/Sleight-2B` conviene revisar las condiciones de ese modelo original.
- No se documentan politicas de seguridad para acciones destructivas en el escritorio; en produccion haria falta validacion de acciones y permisos del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xyrod6/Sleight-2B-MLX
- Revisiones de cuantizacion: https://huggingface.co/xyrod6/Sleight-2B-MLX/tree/8-bit ; https://huggingface.co/xyrod6/Sleight-2B-MLX/tree/main ; https://huggingface.co/xyrod6/Sleight-2B-MLX/tree/4-bit
- Modelo base: https://huggingface.co/xyrod6/Sleight-2B
- Version GGUF para llama.cpp: https://huggingface.co/xyrod6/Sleight-2B-GGUF
