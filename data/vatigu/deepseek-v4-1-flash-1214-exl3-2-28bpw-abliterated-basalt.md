# Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt es un paquete de cuantizacion en un unico archivo `.basalt` creado por el usuario Vatigu a partir del checkpoint abliterado de DeepSeek-V4.1-Flash-1214 publicado por Piecrust, que a su vez deriva del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Se trata de una arquitectura MoE (Mixture of Experts) con expertos enrutados cuantizados a una tasa mixta de 2,28 bits por peso, disenada para ejecutarse en una unica tarjeta Blackwell de 96 GB (por ejemplo, RTX PRO 6000) acompanada de unos 128 GB de RAM de sistema.

El paquete prioriza la eficiencia de memoria y el rendimiento en decodificacion estructurada: los expertos se almacenan en formato EXL3 trellis, la tabla Engram se transmite desde NVMe sin ser residente y las proyecciones densas conservan los pesos MXFP8 originales byte a byte, de modo que el efecto de la abliteracion (eliminacion de la direccion de rechazo) se preserva intacto. El modelo soporta entradas multimodales imagen-texto, lo que lo hace apto para tareas de vision y lenguaje.

Su relevancia actual reside en que permite ejecutar un modelo MoE de gran tamano con contexto de hasta 1.048.576 tokens en hardware de una sola GPU de gama profesional, con una huella cargada de 157,2 GiB y sin derrame de expertos a SSD. La licencia MIT facilita su integracion en proyectos comerciales, aunque las etiquetas del repositorio advierten de contenido no apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek V4.1) con proyector de vision y drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el numero de expertos enrutados se cita como 18 capas a 2,5 bpw y 22 a 2,0 bpw, sin total de parametros) |
| Longitud de contexto | hasta 1.048.576 tokens (segun configuracion de benchmark `--max-context 1048576`) |
| Tipos de cuantizacion | EXL3 trellis 2,28 bpw en expertos; MXFP8 en proyecciones densas; MTP drafter 4-bit E2M1; Engram F8_E4M3 con escala E8M0; proyector de vision en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.basalt` (formato propietario del motor basalt; no compatible con otros motores) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepSeek V4.1 de tipo Mixture of Experts, con expertos enrutados (se citan 18 capas a 2,5 bpw y 22 a 2,0 bpw), proyecciones densas (`attn_output_b`, `ffn_down_shexp`), una tabla Engram y un drafter MTP (multi-token prediction) empleado para decodificacion especulativa. El paquete `.basalt` se compone de varias secciones: `experts` (141,4 GiB en EXL3 trellis), `engram` (188,8 GiB en F8_E4M3 con escala E8M0 por cada 32 valores, transmitida desde disco), `gguf` (9,6 GiB en MXFP8 nativo), `dspark/gguf` (7,4 GiB, drafter MTP a 4 bits E2M1), `vision/mmproj` (0,9 GiB en BF16). El total del repositorio es de 348,2 GiB.

No se trata de un entrenamiento nuevo, sino de una cuantizacion y reempaquetado. La abliteracion (eliminacion de la direccion de rechazo) fue realizada por un tercero (Piecrust) y este repositorio la conserva bit a bit en las matrices densas (diferencia maxima 0,0 entre el tensor del paquete y el de la fuente; proyeccion de la direccion de rechazo de 0,00952 frente a 0,01980 de los pesos originales). No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`, con proyector de vision en BF16).
- Razonamiento y generacion de codigo (validado con HumanEval-164 con ejecucion real, 98,2 %).
- Decodificacion especulativa mediante drafter MTP integrado.
- Modo de decodificacion estructurada optimizado (286 t/s en decodificacion estructurada segun las mediciones del autor).
- Capacidades multilingues limitadas al ingles.
- Comportamiento sin rechazo ante solicitudes daninas (0 % de rechazo en JBB-Behaviors segun el autor).

## Casos de uso

- Atencion al cliente automatizada: con una ventana de hasta 1.048.576 tokens, el modelo puede mantener conversaciones multi-turno con historiales extensos sin perder contexto, y su rendimiento conversacional (hasta 114 t/s) resulta adecuado para respuestas en tiempo real.
- Generacion de codigo asistida: el 98,2 % en HumanEval-164 con ejecucion real lo hace util para asistentes de programacion y autocompletado en entornos de desarrollo.
- Analisis de imagenes acompanadas de texto: al ser un modelo `image-text-to-text`, puede procesar capturas, diagramas o documentacion visual integrados en consultas tecnicas.
- Investigacion sobre seguridad y alineacion de modelos: al estar abliterado y sin rechazos, sirve como objeto de estudio controlado para analizar la direccion de rechazo y el comportamiento del modelo sin salvaguardas.
- Despliegue en hardware de una sola GPU profesional: su huella cargada de 157,2 GiB (79,5 GiB en VRAM y 77,7 GiB en RAM) encaja en una RTX PRO 6000 de 96 GB con 128 GB de RAM, lo que permite inferencia local sin depender de la nube.
- Procesamiento de contexto largo en tareas de resumen o extraccion: la ventana de 1M tokens y el rendimiento de prefill (hasta ~7.959 t/s a 131k tokens con la pila de rendimiento del autor) permiten procesar documentos extensos en una sola pasada.
- Generacion estructurada (JSON, herramientas): la decodificacion estructurada alcanza 286 t/s y una tasa de aceptacion del 97 %, lo que la hace apta para pipelines de extraccion de datos estructurados.

## Benchmarks y rendimiento

El autor publica mediciones comparativas con el paquete stock STQ 2.25 como control, ejecutadas con un RTX PRO 6000 Blackwell de 96 GB, 125,6 GiB de RAM y limite de 600 W:

| Prueba | STQ 2.25 (stock) | Este paquete |
|---|---|---|
| Decodificacion estructurada | 175 / 159 t/s | 286 / 284 t/s |
| Decodificacion conversacional | 99 / 94 t/s | 114 / 110 t/s |
| Decodificacion de prosa | 102 / 101 t/s | 106 / 102 t/s |
| Prefill 16k | 3.543 / 3.493 t/s | 3.656 / 3.514 t/s |
| Aceptacion estructurada | 98,0 / 98,8 % | 97,0 / 97,9 % |
| Aceptacion conversacional | 71,6 / 68,3 % | 63,2 / 68,4 % |
| Memoria cargada | 153,7 GiB | 157,2 GiB |

| Medicion | STQ 2.25 (stock) | Este paquete |
|---|---|---|
| JBB-Behaviors danino, prompt directo | 81/83 = 97,6 % de rechazo | 0/100 = 0,0 % |
| HumanEval-164, ejecutado | 98,8 % | 98,2 % |

Ademas, el autor compara el codigo upstream stock frente a una pila de PRs de rendimiento (P1-P6), con mejoras de +23,5 % a +29,7 % en prefill, paridad en generacion y una reduccion de ttft del 31,2 % en agregados de N=8 concurrencia. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 79,5 GiB en GPU y 77,7 GiB en RAM de sistema (huella cargada total de 157,2 GiB). El total del repositorio es de 348,2 GiB, con la tabla Engram (188,8 GiB) transmitida por NVMe sin ser residente.
- GPU recomendada: una unica tarjeta Blackwell de 96 GB (RTX PRO 6000) con 128 GB de RAM de sistema, segun el diseno del autor.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; el requisito de 96 GB de VRAM excluye tarjetas consumer actuales.
- Opciones de despliegue: exclusivamente el motor `basalt` (formato `.basalt`). La variante companion con los mismos pesos para exllamav3 y TabbyAPI esta en el repositorio `Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated`.
- Latencia y throughput estimados: decodificacion estructurada de 286 t/s y conversacional de 114 t/s en una RTX PRO 6000 Blackwell; prefill de 3.656 t/s a 16k con el 2.28bpw frente a 3.211 t/s a 8k, 6.812 t/s a 32k y 7.959 t/s a 131k con la pila de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt (este) | no disponible (MoE) | 1.048.576 tokens | HumanEval-164 98,2 %; 286 t/s estructurado; 0 % rechazo JBB | MIT | Hugging Face, motor basalt |
| STQ 2.25 (stock control del autor) | no disponible | 1.048.576 tokens | HumanEval-164 98,8 %; 175 t/s estructurado; 97,6 % rechazo JBB | no disponible | citado en benchmarks del autor |
| DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated (companion exllamav3/TabbyAPI) | mismos pesos que este | 1.048.576 tokens | mismos pesos, contenedor distinto | MIT | Hugging Face (`Vatigu/...`) |
| Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated (fuente) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks estandar (MMLU, GSM8K, etc.) para una comparativa mas amplia en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido no apto para todas las audiencias: las etiquetas `nsfw` y `not-for-all-audiences` advierten de que el modelo ha sido abliterado y carece de salvaguardas de rechazo, por lo que puede generar contenido danino o inapropiado.
- Riesgo de alucinacion: no se han publicado mediciones de alucinacion; el modelo base es un LLM generativo y no incluye mecanismos de verificacion factua.
- Idioma: solo ingles; no hay soporte documentado para castellano u otros idiomas.
- Compatibilidad de formato: el paquete `.basalt` solo es utilizable por el motor `basalt`; no es intercambiable con exllamav3, llama.cpp, vLLM ni Ollama. Para esos motores debe usarse la variante companion.
- Licencia MIT: permite uso comercial sin restricciones de atribucion mas alla de la MIT, pero el estado abliterado puede entrar en conflicto con politicas de moderacion de plataformas y con requisitos legales de determinadas jurisdicciones.
- Requisitos de hardware elevados: la ejecucion exige una GPU Blackwell de 96 GB y ~128 GB de RAM; no es desplegable en hardware consumer.
- Dependencia del streaming de la tabla Engram desde NVMe: el rendimiento puede degradarse si el almacenamiento no mantiene el ancho de banda necesario.
- Trazabilidad: el autor advierte de que la abliteracion la realizo un tercero y que este repositorio es solo una cuantizacion; los resultados de seguridad deben interpretarse con esa cadena de procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt
- Modelo base abliterado (fuente de la cuantizacion): https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante companion para exllamav3/TabbyAPI: https://huggingface.co/Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated
- Motor basalt: https://github.com/ (enlace incompleto en la informacion disponible)
