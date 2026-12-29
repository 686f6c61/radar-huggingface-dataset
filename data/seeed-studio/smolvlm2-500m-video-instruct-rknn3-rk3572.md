# Seeed-Studio/SmolVLM2-500M-Video-Instruct-RKNN3-RK3572

## Resumen

SmolVLM2-500M-Video-Instruct-RKNN3-RK3572 es una portabilidad del modelo vision-language SmolVLM2-500M-Video-Instruct de Hugging Face TB al formato RKNN3, orientada a la NPU de los SoC Rockchip RK3572 (familia RK3576 con la denominacion usada en la model card). Lo publica Seeed-Studio y se distribuye como un paquete de artefactos de despliegue en borde: grafo RKNN3 y blob de pesos separados para el codificador de vision y para el modelo de lenguaje, tabla de embeddings, tokenizador GGUF y configuración en pickle. La tarea es image-text-to-text: recibe imagenes y texto y devuelve texto, y su base es el modelo de 500 millones de parametros de SmolVLM2 especializado en instrucciones con soporte de video.

La relevancia de esta publicacion es operativa, no de rendimiento: permite ejecutar un VLM conversacional de 500M en hardware de borde Rockchip sin GPU, con una cuantizacion W4A16 por grupos de 32 sobre el modelo de lenguaje. El paquete esta validado en placa con RKNN3 runtime 1.1.0 y driver RKNPU 1.0.3, y ocupa 0,4 GB en el repositorio. No obstante, todavia no esta registrado en el catalogo de modelos de `rknn-docker`, por lo que no existe un comando de despliegue Docker especifico y el usuario debe integrar los artefactos manualmente.

El punto a tener en cuenta es que se trata de una conversion de un modelo base, con licencia Apache-2.0 heredada, y que el codificador de vision es obligatorio: no funciona solo el LLM. La model card advierte ademas de que el preprocesado de imagen usa actualmente un fallback en CPU porque falla la comprobacion de version del bloque RGA de la placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (SmolVLM2), codificador de vision + modelo de lenguaje, exportado a grafos RKNN3 |
| Parametros totales | 500 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16, group size 32 (modelo de lenguaje) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | RKNN3 (`.rknn`), blob de pesos `.weight`, embeddings `.embed.bin`, tokenizador GGUF, config `.pkl` |
| Objetivo de hardware | Rockchip RK3572, `core_num=1` |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Runtime en placa | RKNN3 runtime 1.1.0, RKNPU driver 1.0.3 |
| Entradas / salidas | Imagen y texto → texto |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es una exportacion para inferencia de SmolVLM2-500M-Video-Instruct, un VLM de la familia SmolVLM2 de Hugging Face TB que combina un codificador de vision con un modelo de lenguaje de aproximadamente 500 millones de parametros. En este repositorio los dos componentes se despliegan por separado: `llm/` contiene el grafo RKNN3 del modelo de lenguaje (11,9 MiB), el blob de pesos cuantizados (211,7 MiB), la tabla de embeddings (90,2 MiB), el tokenizador en formato GGUF (1,7 MiB) y la configuracion (7,6 KiB); `vision/` contiene el grafo RKNN3 del codificador de vision (664,4 KiB) y su blob de pesos (56,8 MiB). Ambos deben desplegarse juntos, ya que el codificador de vision es obligatorio.

La innovacion tecnica de esta publicacion no esta en el entrenamiento, sino en la conversion: el modelo de lenguaje se cuantiza a W4A16 con tamano de grupo 32 mediante RKNN3 Toolkit 1.1.0 y se compila para un solo core de la NPU RK3572. La model card no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base recibio RLHF o DPO; esa informacion corresponde al repositorio upstream de SmolVLM2. Tampoco se registro la revision exacta del checkpoint de origen usada en la conversion.

## Capacidades

- Generacion de texto a partir de imagenes y texto (image-text-to-text), en un unico turno y en formato conversacional.
- Soporte de entrada de video en la tarea de instrucciones del modelo base, segun la denominacion "Video-Instruct" del checkpoint original.
- Capacidad conversacional: los tags del repositorio incluyen `conversational` y `endpoints_compatible`.
- Ejecucion en la NPU de Rockchip RK3572 con un unico core (`core_num=1`).
- Integracion con el ecosistema RKNN3 de Rockchip (`rknn-toolkit2`).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No hay evidencia de modo thinking, audio ni capacidad multiidioma: el modelo esta etiquetado solo para ingles.

## Casos de uso

- Clasificacion y descripcion de imagenes en dispositivos de borde: el modelo puede integrarse en firmware Rockchip para describir la escena o responder preguntas cortas sobre la imagen recibida, con un coste de memoria compatible con un SoC sin GPU.
- Inspeccion visual en linea de produccion: con un RK3572 equipado con camara, se pueden generar alertas textuales sobre defectos o condiciones anómalas capturadas por el sensor, siempre que la latencia y la precision resultantes sean aceptables para la aplicacion.
- Asistentes locales para personas con discapacidad visual: el VLM puede describir objetos o texto de la escena bajo demanda en un dispositivo portatil, ya que el paquete completo cabe en un repositorio de 0,4 GB y no requiere conexion a la nube.
- Analisis de fotogramas de video en camaras inteligentes: la version Video-Instruct permite resumir o responder preguntas sobre secuencias cortas, util en sistemas de vigilancia o monitorizacion con conectividad limitada.
- Prototipado de interfaz conversacional multimodal: desarrolladores que evaluan la NPU RK3572 pueden usar este paquete como referencia funcional para construir una demo de chat imagen-texto antes de invertir en un modelo mayor.
- Documentacion y soporte tecnico en campo: el asistente puede recibir la foto de una etiqueta, panel o placa y devolver una respuesta textual en ingles sobre su contenido, ejecutandose enteramente en el dispositivo.
- Pruebas de regresion de pipeline RKNN: el tamano reducido y los hashes SHA-256 publicados permiten usarlo como caso de prueba reproducible del runtime RKNN3 y del driver RKNPU en nuevas versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el estado de validacion: la inferencia del VLM se completo con exito en una placa RK3572 con RKNN3 runtime 1.1.0 y driver 1.0.3, mientras que el preprocesado de imagen recurre a un fallback en CPU porque falla la comprobacion de version del bloque RGA. No se indican latencias, throughput ni metricas de calidad (MMLU, VQAv2, etc.).

## Requisitos de hardware

- Hardware objetivo: NPU de Rockchip RK3572, configurado con `core_num=1`. No hay artefactos para GPU, CPU de proposito general ni para RK3588 en esta publicacion (aunque la model card menciona la plataforma RK3588 dentro del enlace general a reComputer AI Lab).
- Memoria en placa: la model card advierte explicitamente de que el tamano de los archivos no equivale a la RAM total en tiempo de ejecucion. El peso de los blobs sumados (LLM 211,7 MiB + embeddings 90,2 MiB + vision 56,8 MiB) supera los 350 MiB, por lo que se debe presupuestar RAM adicional para activaciones y buffers del runtime; el valor exacto no esta disponible.
- Software obligatorio en placa: RKNN3 runtime 1.1.0 y RKNPU driver 1.0.3. Cualquier discrepancia de version puede romper la carga de grafos.
- Despliegue: manual, copiando la estructura `llm/` y `vision/` sin renombrar archivos `*.rknn`, `*.weight`, `*.embed.bin`, `*.tokenizer.gguf` ni `*.config.pkl`. No hay imagen Docker ni comando de despliegue en `rknn-docker` para este modelo.
- Descarga: `hf download Seeed-Studio/SmolVLM2-500M-Video-Instruct-RKNN3-RK3572 --local-dir ./smolvlm2-500m-rk3572`.
- Latencia y throughput: no disponibles. La unica referencia cualitativa es que el preprocesado de imagen corré en CPU por el fallback, lo que penaliza el tiempo total por imagen frente a un pipeline con RGA operativo.
- vLLM, llama.cpp, Ollama y TGI no son aplicables: los pesos estan en formato RKNN3, especifico de Rockchip. El unico archivo compatible con herramientas GGUF es el tokenizador (`SmolVLM2-500M-llm.tokenizer.gguf`), no los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Estado en la informacion disponible |
|---|---|---|---|---|---|
| SmolVLM2-500M-Video-Instruct-RKNN3-RK3572 (este) | 500 M | No disponible | NPU Rockchip RK3572 | Apache-2.0 | Publicado como paquete RKNN3, validado en placa |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | 500 M | No disponible | GPU/CPU, safetensors | Apache-2.0 (segun la ficha indica licencia Apache-2.0 del derivado) | Modelo base upstream; no se detallan sus specs en esta informacion |
| Modelos VLM en RKNN para RK3588 | No disponible | No disponible | NPU Rockchip RK3588 | No disponible | Mencionados de forma generica en el enlace a reComputer AI Lab; sin datos de parametros ni metricas |

No hay datos de benchmarks ni de otros VLM comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Solo cubre ingles (`en`); cualquier interaccion en castellano u otros idiomas debe considerarse fuera de su entrenamiento declarado.
- Riesgo de alucinacion: es un VLM de 500 M de parametros; la fidelidad sobre texto pequeno en imagenes o escenas complejas es previsiblemente baja, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- No apta para uso comercial: la licencia Apache-2.0 permite uso comercial, pero la validacion documentada se limita a un test en placa RK3572 y se desaconseja un despliegue productivo sin pruebas propias de precision y latencia.
- El preprocesado de imagen usa como fallback la CPU porque la comprobacion de version del bloque RGA falla; esto incrementa la latencia y debe revisarse antes de desplegar un pipeline en tiempo real.
- No hay imagen Docker ni entrada en el catalogo de `rknn-docker`; la integracion es manual. Renombrar cualquier archivo de `llm/` o `vision/` rompe el cargador.
- El codificador de vision es obligatorio; no se puede usar el modelo solo como LLM de texto.
- La revision exacta del checkpoint upstream usada en la conversion no se registro, lo que dificulta la reproducibilidad bit a bit respecto al modelo base.
- Dependencia estricta de versiones: RKNN3 Toolkit 1.1.0, RKNN3 runtime 1.1.0 y RKNPU driver 1.0.3.
- No hay datos de longitud de contexto ni de soporte de tool calling y agentes; no deben asumirse esas capacidades sin verificar el comportamiento del modelo base.
- No hay fila "parametros activos" aplicable: no es un modelo MoE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Seeed-Studio/SmolVLM2-500M-Video-Instruct-RKNN3-RK3572
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Herramientas RKNN de Rockchip: https://github.com/airockchip/rknn-toolkit2
- reComputer AI Lab (modelos y guias de despliegue): https://sensecraft.seeed.cc/ai-lab/en/models
- Organizacion Hugging Face TB: https://huggingface.co/HuggingFaceTB
