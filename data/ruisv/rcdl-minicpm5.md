# ruisv/rcdl-minicpm5

## Resumen

`ruisv/rcdl-minicpm5` es una conversión cuantizada a int8 (W8) del modelo OpenBMB MiniCPM5-2B, empaquetada para ejecutarse en la NPU del SoC Rockchip RK3588/RK3588S mediante la librería RCDL (versión 0.14.0 o superior). El modelo tiene un tamaño de repositorio de 2,5 GB y está pensado para inferencia local en placas aarch64 Linux con controlador RKNPU 0.9.x, cubriendo tanto el procesamiento del prompt como la generación de tokens sin salir del dispositivo.

Su relevancia radica en que lleva un LLM de 2B parámetros con soporte de chat multi-turno, modo de razonamiento y llamadas a herramientas estructuradas a un entorno de borde con NPU de baja potencia. Según las mediciones del autor, la cuantización a int8 mantiene la perplejidad de WikiText-2 en 13,632 frente a 13,573 del FP32 original, y la generación sostenida oscila entre 7,67 y 11,68 tokens/s según la longitud del contexto en un RK3588S con NPU a 1 GHz.

El modelo está publicado bajo licencia Apache-2.0, soporta inglés y chino, y se distribuye con el tokenizador y la plantilla originales, junto con `model.json` que documenta arquitectura y digests de ficheros. La conversión no fue producida ni revisada por OpenBMB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de MiniCPM5-2B (no se detalla en la ficha la configuración interna; el autor indica que el modelo tiene 42 capas a efectos de particionado NPU) |
| Parametros totales | 2B (modelo base OpenBMB MiniCPM5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens (límite máximo usado en el servidor y en las pruebas) |
| Tipos de cuantizacion | W8 (int8 con escalas por canal de salida y rotaciones de Hadamard) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de RCDL (`minicpm5-2b-w8/model.json` y ficheros asociados); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La ficha describe exclusivamente el proceso de conversión, no el entrenamiento original. RCDL tomó el checkpoint de OpenBMB MiniCPM5-2B en la revisión `d51d4c66` y lo convirtió a pesos int8 aplicando escalas por canal de salida y rotaciones de Hadamard. El resultado son ficheros destinados al runtime RCDL, con `model.json` registrando la arquitectura y los digests de los archivos, y con el tokenizador, la plantilla de chat y la información de licencia originales incluidas en la carpeta `minicpm5-2b-w8/`.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF o DPO del modelo base. Tampoco se documentan innovaciones técnicas de entrenamiento. El único detalle arquitectónico indicado explícitamente es que el modelo consta de 42 capas, dato que el autor utiliza para explicar el particionado de la NPU con `--space-split 21`, que coloca la segunda mitad de las capas en un segundo espacio de direcciones.

## Capacidades

- Generación de texto en inglés y chino con chat multi-turno.
- Modo de razonamiento ("thinking") activable mediante `enable_thinking=True` en Python o la opción equivalente; desactivado por defecto, que usa decodificación greedy.
- Llamadas a herramientas estructuradas (tool calling): el servidor OpenAI-compatible parsea las llamadas y las devuelve en `message.tool_calls`; en Python se pasan esquemas con el parámetro `tools` y se leen de `tool_calls`. El host decide qué ejecutar.
- Razonamiento multi-paso implícito a través del modo de razonamiento y de la secuencia de llamadas a herramientas.
- Compatibilidad con clientes OpenAI a través de un servidor local en `http://127.0.0.1:8000/v1` con model ID `minicpm5-2b-w8`.
- Procesamiento íntegro en la NPU del RK3588/RK3588S, incluido el prompt.
- Capacidad de ejecutar con contexto largo (hasta 8.192 tokens) si se activa el particionado de espacios de direcciones de la NPU.

## Casos de uso

- Asistentes conversacionales en placas de borde: el modelo permite mantener conversaciones multi-turno con hasta 8.192 tokens de contexto completamente en local en un RK3588S de 16 GB, sin depender de la nube, lo que es adecuado para dispositivos que manejan datos sensibles o sin conectividad.
- Automatización de hogar o robótica con tool calling: el soporte de llamadas a funciones estructuradas permite que el modelo emita acciones como mover un actuador o consultar un sensor y que el host las ejecute, todo dentro de la placa; en las pruebas del autor, 17 de 20 peticiones sintéticas generaron llamadas relevantes y 18 de 19 tareas BFCL pasaron la validación de argumentos.
- Procesamiento de documentos técnicos cortos en campo: con 8.192 tokens de contexto y un tiempo de prefill de 512 tokens de 1,89 s en RK3588S, el modelo puede resumir informes o extraer datos estructurados de manuales sin salir del dispositivo.
- Asistente de código o comandos en terminales industriales: el modelo genera fragmentos cortos o comandos en inglés o chino; la velocidad de 7,67 tokens/s con contexto de 8.192 tokens es suficiente para respuestas de 100-200 tokens con una espera razonable.
- Enrutado y clasificación de consultas bilingües inglés/chino: con etiquetas y esquemas de tool calling se pueden clasificar y encaminar peticiones antes de pasarlas a sistemas mayores, aprovechando el soporte nativo de ambos idiomas.
- Chat offline en dispositivos de consumo con SoC RK3588, como mini-PCs o consolas de bolsillo: el modelo cabe en 5 GiB de memoria libre con docenas de capas repartidas entre dos espacios de la NPU, lo que permite integrar un chat sin GPU dedicada.

## Benchmarks y rendimiento

Resultados de evaluación publicados por el autor comparando FP32 original y RCDL W8 sobre RK3588S:

| Test | FP32 original | RCDL W8 en RK3588S |
|---|---:|---:|
| Perplejidad WikiText-2 (32 ventanas de 512 tokens) | 13,573 | 13,632 |
| Siguiente token idéntico a FP32 (8.160 posiciones) | — | 96,83 % |
| MMLU (500 preguntas) | 56,4 % | 55,4 % |
| C-Eval (500 preguntas) | 59,4 % | 59,8 % |

Velocidad de generación en RK3588S (RCDL 0.14.0, NPU a 1 GHz, memoria de sistema a 2.112 MHz, gobernador de CPU en performance, dos espacios de direcciones con split en la capa 21, media de tres ejecuciones solicitando 128 tokens nuevos):

| Longitud de entrada | Velocidad de generación |
|---:|---:|
| 64 tokens | 11,68 tokens/s |
| 2.048 tokens | 10,47 tokens/s |
| 8.192 tokens | 7,67 tokens/s |

Prefill medido: un prompt de 512 tokens toma 1,89 s de media (unos 271 tokens/s). El tiempo de carga del modelo no está incluido en estas cifras.

Pruebas de tool calling (muestras pequeñas, según el propio autor): en 20 peticiones sintéticas, 17 produjeron llamadas relevantes y 3 ninguna; nombres, argumentos y orden coincidieron con la referencia W8 en host en 19 de 20; en 19 tareas BFCL con llamadas de referencia no vacías, 18 pasaron la comprobación de argumentos; una petición adicional en modo de razonamiento devolvió correctamente las dos llamadas solicitadas.

## Requisitos de hardware

- NPU: obligatoria familia Rockchip RK3588 o RK3588S con controlador RKNPU 0.9.x. No está soportado en GPU/CPU genéricas con este runtime.
- Placa aarch64 con Linux; el autor probó sobre RK3588S de 16 GB con RKNPU 0.9.8.
- Memoria: con contexto de 8.192 tokens y split en la capa 21, la memoria de sistema disponible llega a caer hasta 4,25 GB y el RSS máximo del proceso alcanza 5,78 GB incluyendo ficheros mapeados. Recomendación explícita: reservar al menos 5 GiB de memoria libre.
- Repositorio de pesos: 2,5 GB (carpeta `minicpm5-2b-w8/`).
- Configuración obligatoria para contexto largo: `--space-split 21` en CLI/servidor o `address_space_split=21` en Python. Con un solo espacio de direcciones, un input de 8.192 tokens falló al mapear un buffer de NPU en una placa de 16 GB.
- Servidor HTTP OpenAI-compatible incluido: `python -m rcdl.llm.serve minicpm5-2b-w8 --host 127.0.0.1 --port 8000 --max-context 8192 --space-split 21`.
- Decodificación por defecto greedy con el modo de razonamiento desactivado; activar el razonamiento consume más tokens de salida, por lo que hay que reservar espacio en el presupuesto de contexto.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI: el runtime es RCDL y los pesos no están en formatos compatibles con esas herramientas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución en NPU RK3588 | Notas |
|---|---|---|---|---|---|
| ruisv/rcdl-minicpm5 (este modelo) | 2B | hasta 8.192 tokens | Apache-2.0 | Sí, con RCDL 0.14.0+ | W8; 55,4 % MMLU, 59,8 % C-Eval según el autor |
| openbmb/MiniCPM5-2B | 2B | no disponible en esta ficha | Apache-2.0 | No de forma nativa; requiere conversión | Modelo base FP32; referencia de precisión superior (perplejidad 13,573 frente a 13,632) |
| Otros modelos de 2B con conversión W8 para NPU Rockchip | no disponible | no disponible | no disponible | parcialmente | No se dispone de datos verificados en la información suministrada |

No se dispone de comparaciones de benchmarks frente a alternativas en la misma NPU RK3588 en la información facilitada.

## Limitaciones y advertencias

- La conversión W8 no fue producida ni revisada por OpenBMB, autor del modelo base; la licencia y los avisos aplicables se documentan en `LICENSE` y `NOTICE.md` dentro de `minicpm5-2b-w8/`.
- Los pesos solo funcionan con RCDL 0.14.0 o superior y con controlador RKNPU 0.9.x en RK3588/RK3588S. No hay versión para GPU de escritorio ni formatos GGUF/safetensors publicados en este repositorio.
- Sin `--space-split 21`, el contexto de 8.192 tokens puede fallar al mapear buffers de NPU en placas de 16 GB. La memoria disponible puede caer hasta 4,25 GB y el proceso puede llegar a 5,78 GB de RSS.
- Solo se han publicado datos de calidad en MMLU y C-Eval con 500 preguntas cada uno y en WikiText-2 con 32 ventanas de 512 tokens; son muestras pequeñas y con una única arquitectura hardware.
- Las pruebas de tool calling se hicieron sobre 20 peticiones sintéticas y 19 tareas BFCL; el propio autor advierte de que la precisión con otros esquemas de herramientas puede diferir.
- El modo de razonamiento está desactivado por defecto y consume tokens adicionales; la decodificación por defecto es greedy, lo que puede reducir la diversidad de las respuestas frente a decodificación muestral.
- Idiomas soportados únicamente inglés y chino; no hay evidencia publicada de rendimiento en castellano.
- Velocidad de generación baja para aplicaciones interactivas exigentes (7,67-11,68 tokens/s en RK3588S a 1 GHz); las cifras dependen de la frecuencia de la NPU, la velocidad de memoria y el gobernador de CPU.
- No se documentan sesgos específicos ni tasa de alucinación medida; al ser un modelo de 2B parámetros conviene aplicar filtros y validaciones de salida en producción, especialmente en tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-minicpm5
- Modelo base OpenBMB MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B/tree/d51d4c66ed6602a87bb6db31e61f0517e04cac22
- Repositorio RCDL, release 0.14.0: https://github.com/ruisv/rcdl/releases/tag/v0.14.0
- Guía de instalación de RCDL: https://docs.rcdl.org/en/install/
- Guía de modelos de lenguaje en RCDL: https://docs.rcdl.org/en/llm/
- Guía en chino de RCDL LLM: https://docs.rcdl.org/llm/
