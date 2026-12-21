# thgilciffart/anagram-detector-onnx

## Resumen

`thgilciffart/anagram-detector-onnx` es un repositorio de exportaciones ONNX y cuantizaciones listas para navegador del modelo `cal-data-audit/anagram-detector`, orientado a la deteccion de autoria (authorship detection). Lo publica el usuario `thgilciffart` como paquetes `.bxmodel` para el proyecto better X, una extension o cliente de X/Twitter que ejecuta modelos localmente en el navegador mediante ONNX Runtime Web con backend WASM y WebGPU. El repositorio no entrena ni modifica la arquitectura del modelo original: solo empaqueta pesos, tokenizador BPE y parametros de la cabeza CRF en un contenedor binario propio.

El modelo subyacente es un encoder con cabeza CRF para etiquetado de secuencias, disenado para distinguir patrones de escritura y detectar textos generados o manipulados (el nombre "anagram" y las etiquetas de authorship-detection apuntan a esa tarea). La relevancia practica de esta exportacion es que permite ejecutar la deteccion de forma completamente local en el cliente, sin enviar texto a un servidor, con variantes cuantizadas de ~250 MB (INT4) y ~398 MB (INT8) frente a ~1,58 GB en FP32.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia propia; remite a los terminos del modelo original. La informacion disponible sobre arquitectura interna, datos de entrenamiento y metricas es muy limitada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con cabeza CRF para etiquetado de secuencias (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (`MatMulNBits`), INT8 y FP32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible (el repo remite a los terminos del modelo original) |
| Formato de pesos | ONNX empaquetado en `.bxmodel` (cabecera uint32 + JSON con tokenizador BPE, pesos de cabeza lineal y parametros CRF + grafo ONNX del encoder) |
| Tamano del repositorio | 2,2 GB |
| Modelo base | `cal-data-audit/anagram-detector` (revision fijada `a29ce244492a6065471a55cbf74bfb9c097f25c1`) |
| Runtime objetivo | ONNX Runtime Web 1.31.1 / 1.22.0 (WASM y WebGPU) |

## Arquitectura y entrenamiento

El modelo original es un detector de autoria basado en un encoder transformer con una cabeza de campos aleatorios condicionales (CRF) para etiquetado a nivel de token. La exportacion ONNX conserva el grafo del encoder y, fuera del grafo, incluye en el JSON de cabecera el tokenizador BPE (`vocab` y `merges`), los IDs de tokens especiales, los pesos de la cabeza lineal y los parametros del CRF extraidos del checkpoint upstream fijado. No se dispone de informacion sobre numero de capas, dimensiones ocultas, numero de cabezas de atencion ni longitud maxima de secuencia.

No hay datos publicados en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otra fase de alineamiento. Los datasets asociados al proyecto original son `cal-data-audit/anagram-training`, `cal-data-audit/anagram-bench` y `cal-data-audit/anagram-corpus`, pero no se detallan sus caracteristicas. La innovacion tecnica de esta exportacion concreta es el reempaquetado para ejecucion en navegador: para INT4 e INT8 se reescribieron las busquedas en la tabla de embeddings cuantizada como operaciones estandar de desempaquetado ONNX, de modo que ONNX Runtime WebGPU produzca salidas consistentes con la referencia CPU/WASM. Los scripts reproducibles de exportacion y empaquetado estan en `scripts/detection/README.md` del repositorio better X.

## Capacidades

- Deteccion de autoria y clasificacion de texto a nivel de token mediante etiquetado de secuencias con CRF.
- Identificacion de patrones de escritura asociados a texto generado o manipulado (tarea "anagram").
- Ejecucion local en navegador con ONNX Runtime Web, tanto en WASM como en WebGPU.
- Procesamiento de texto en ingles exclusivamente.
- Inferencia offline en el cliente, sin dependencia de servidor.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento extendido.

## Casos de uso

- Moderacion de contenido en el cliente: integrar el detector en una extension de navegador para marcar publicaciones sospechosas de ser generadas por IA antes de que el usuario interactue con ellas, ejecutando el modelo en WebGPU sin enviar el texto a terceros.
- Verificacion de autoria en plataformas sociales: usar el paquete INT4 (~250 MB) dentro de un cliente tipo better X para puntuar cada tuit o respuesta en el momento de la carga, aprovechando que la inferencia ocurre localmente y no requiere red.
- Analisis forense de texto en entornos con requisitos de privacidad: procesar documentos o mensajes en una aplicacion web corporativa donde el contenido no puede salir del dispositivo, eligiendo la variante FP32 (~1,58 GB) cuando se prioriza fidelidad sobre tamano.
- Filtrado de datasets de entrenamiento: ejecutar el detector sobre corpus recopilados para marcar fragmentos con alta probabilidad de autoria sintetica y revisarlos manualmente antes de incorporarlos a un pipeline de entrenamiento.
- Investigacion reproducible en el navegador: cargar el `.bxmodel` en una libreta o demo web para comparar las salidas INT4, INT8 y FP32 frente a la referencia CPU/WASM, verificando la consistencia de la cuantizacion descrita por el autor.
- Prototipado rapido de clasificadores de autoria: reutilizar el formato `.bxmodel` (cabecera JSON con tokenizador BPE, cabeza lineal y CRF + grafo ONNX) como plantilla para empaquetar otros detectores de secuencia y desplegarlos en WebGPU.
- Auditoria de contenido en entornos educativos: desplegar el detector en una plataforma de correccion donde los trabajos se analizan localmente en el navegador del evaluador, sin almacenar los textos en servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 250 MB para INT4, 398 MB para INT8 y 1,58 GB para FP32, segun los tamanos de los ficheros `.bxmodel` publicados; el consumo real de memoria del runtime WebGPU/WASM no esta documentado.
- GPU recomendadas: no disponible. El modelo esta pensado para ejecutarse en el navegador mediante WebGPU, por lo que depende de la GPU del cliente y del soporte de WebGPU en el navegador.
- Compatibilidad con GPU de consumo: si, en principio cualquier GPU con soporte WebGPU; no se especifican modelos concretos (RTX 4090, A100, H100, etc.) ni requisitos minimos.
- Opciones de despliegue: ONNX Runtime Web 1.31.1 (WebGPU) y 1.22.0 (WASM), dentro del cliente better X; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Los unicos modelos relacionados citados son el propio modelo base `cal-data-audit/anagram-detector` y sus datasets asociados. La comparativa entre variantes del mismo modelo es la siguiente:

| Variante | Precision | Tamano | Runtime |
|---|---|---|---|
| `int4.bxmodel` | INT4 (`MatMulNBits`) | ~250 MB | WebGPU + WASM (ort 1.31.1 / 1.22.0) |
| `int8.bxmodel` | INT8 | ~398 MB | WebGPU + WASM (ort 1.31.1 / 1.22.0) |
| `fp.bxmodel` | FP32 | ~1,58 GB | ONNX export a precision completa |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento en otros idiomas.
- No se declara licencia en el repositorio; el autor remite a los terminos y avisos del modelo original `cal-data-audit/anagram-detector`, que deben revisarse antes de cualquier uso comercial o redistribucion.
- El repositorio no aporta datos de evaluacion, por lo que no se puede verificar la precision del detector ni el impacto de la cuantizacion INT4/INT8 en la calidad de las predicciones.
- Riesgo de alucinacion y de falsos positivos en la deteccion de autoria no cuantificado; cualquier uso en produccion para moderacion o verificacion deberia acompanarse de revision humana.
- La inferencia depende del soporte de WebGPU del navegador del usuario; en equipos sin WebGPU se degrada a WASM, con rendimiento no documentado.
- El formato `.bxmodel` es propio del proyecto better X y no es un formato ONNX estandar; requiere el cargador especifico del proyecto.
- El modelo base esta fijado a una revision concreta (`a29ce244492a6065471a55cbf74bfb9c097f25c1`); actualizaciones del modelo original no se reflejaran automaticamente en esta exportacion.
- No hay informacion sobre sesgos conocidos del modelo original ni sobre su comportamiento en dominios distintos al corpus de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thgilciffart/anagram-detector-onnx
- Modelo base: https://huggingface.co/cal-data-audit/anagram-detector
- Revision fijada del modelo base: https://huggingface.co/cal-data-audit/anagram-detector/tree/a29ce244492a6065471a55cbf74bfb9c097f25c1
- Informe de investigacion: https://anagram.cal-data-audit.org/
- Dataset de entrenamiento: https://huggingface.co/datasets/cal-data-audit/anagram-training
- Dataset de benchmark: https://huggingface.co/datasets/cal-data-audit/anagram-bench
- Corpus: https://huggingface.co/datasets/cal-data-audit/anagram-corpus
- Proyecto better X (scripts de exportacion y empaquetado): https://github.com/thgilciffart/better-x
