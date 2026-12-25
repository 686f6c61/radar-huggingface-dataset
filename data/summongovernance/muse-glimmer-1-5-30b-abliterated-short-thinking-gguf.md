# SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF

## Resumen
Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF es una cuantizacion GGUF publicada por SummonGovernance sobre los pesos base de meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text de aproximadamente 27.850 millones de parametros. La publicacion parte de la cuantizacion UD-Q4_K_XL de Unsloth y le aplica dos modificaciones persistentes en los pesos: una ablacion de direccion de rechazo (abliteration, segun el metodo de OpenUncensored) y un ajuste de la cabeza de salida que reduce un 64 % la longitud de razonamiento en el nivel de esfuerzo `xhigh`, sin necesidad de prompts ni configuracion de muestreo especial.

El modelo resuelve dos necesidades concretas: eliminar los mecanismos de rechazo del modelo original y acortar el gasto de tokens de razonamiento en sesiones de agentes y de codigo. Frente al GGUF original, este archivo ocupa 20,5 GB (4,8 GB mas) porque las 104 matrices modificadas por la ablacion y la cabeza de salida se almacenan en Q8_0 en lugar de Q4_K, mientras que 313 de las 418 matrices de pesos permanecen identicas a las de Unsloth.

Es relevante ahora porque permite ejecutar un modelo de 30B con vision y modo de razonamiento en una unica GPU de 32 GB con llama.cpp (23,2 GB de VRAM con 4 slots y 49.152 tokens de contexto), a costa de un riesgo documentado de razonamiento repetitivo en sesiones de agente largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal text/image-text-to-text, base de tipo transformer) |
| Parametros totales | ~27.854.794.240 (27,85 B) en los pesos completos del modelo base |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 49.152 tokens (configuracion reportada en el test con 4 slots) |
| Tipos de cuantizacion | UD-Q4_K_XL (313 matrices Q4_K) + Q8_0 (104 matrices editadas y cabeza de salida); proyector de vision Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (consumo con llama.cpp), mas mmproj GGUF para vision |
| Dimensiones de vocabulario / cabeza de salida | 202.048 x 6.656, sin termino de bias |
| Tamano del repositorio | 43,1 GB |
| Proyector de vision | mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf (2,1 GB) |
| Descargas / likes en el Hub | 2.924 / 0 |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B (tipo de bloque, atencion, datos de entrenamiento, numero de tokens o uso de RLHF/DPO). Lo que si describe la model card de esta publicacion es el mecanismo de razonamiento: el modelo no emplea etiquetas think tipicas, sino mensajes dirigidos a `to=self` que se cierran con el token `<|eom|>`, seguidos de una respuesta dirigida a `to=user`.

Sobre ese esquema, SummonGovernance aplica dos ediciones: en primer lugar, la ablacion de rango 1 de OpenUncensored (`W' = (I - s v v^T) W`, con `s = 1.0`) sobre las proyecciones de salida de atencion y de down-projection del MLP de las capas 0 a 51; la direccion de rechazo residual tras el redondeo queda en un 0,6 % de su tamano original (0,7 % en la peor matriz). En segundo lugar, se modifican filas de `output.weight`: la fila del token `<|eom|>` (id 200007) recibe un vector `v` ajustado por regresion ridge sobre 136.124 posiciones registradas de sesiones de agente reales, con objetivos negativos dentro de llamadas a herramientas y respuestas y una rampa log-lineal en el razonamiento; ademas, 17 filas de tokens palatalizadores ("hedge words") reciben un desplazamiento constante de -17 a lo largo de una direccion `d`.

## Capacidades
- Generacion de texto conversacional y razonamiento interno en mensajes `to=self` cerrados con `<|eom|>`.
- Razonamiento acortado en esfuerzo `xhigh`: la model card reporta una reduccion del 64 % en longitud de razonamiento (de 12.344 a 3.777 tokens en una ejecucion real con 12 prompts, 4 slots en llama.cpp b13559, manteniendo 6 de 7 respuestas verificables correctas en ambos casos).
- Llamadas a herramientas (tool calling) con llama.cpp y plantilla Jinja (`--jinja`), con correccion del corte prematuro de llamadas que afectaba a la primera version (tasa de corte del 19,9 % al 0 % en llamadas de 690 a 3.135 tokens).
- Entrada de imagen mediante el proyector de vision mmproj Q8_0 (pipeline image-text-to-text).
- Comportamiento de agente en sesiones multi-turno con historial compactable.
- Distribucion ajustada para eliminar rechazos (abliterated / uncensored).
- Idiomas soportados: no disponible.

## Casos de uso
- Agente de codigo en local con llama.cpp: el modelo soporta tool calling y un modo de razonamiento acortado que reduce el coste de tokens por paso; encaja en una RTX 5090 (32 GB) con 49.152 tokens de contexto.
- Automatizacion de edicion de codigo mediante la herramienta Tephra (harness de SummonLabs para Basalt), usando el paquete Basalt equivalente con la misma edicion de razonamiento corto.
- Asistente multimodal con imagenes: analisis de capturas de pantalla o diagramas tecnicos cargando el proyector mmproj Q8_0 junto al GGUF principal.
- Evaluacion de seguridad y alineamiento: permite comparar el modelo base frente a la version abliterada con la misma cuantizacion y estimar el impacto en el rechazo y en la calidad de respuestas.
- Investigacion sobre longitudes de razonamiento: los niveles de esfuerzo y el ajuste de la cabeza de salida permiten estudiar el compromiso entre tokens de razonamiento y precision (de 2.219 a 298 tokens en respuestas de mas de 1.500 tokens segun la tabla de la model card).
- Despliegue en servidor local con llama-server: el ejemplo de la model card arranca con `--mmproj`, `--jinja`, `--reasoning-effort xhigh` y `-ngl 99`, con 69 tok/s para una peticion individual en RTX 5090.
- Clientes conversacionales sin restricciones de proveedor: al ser GGUF con licencia Apache 2.0, puede integrarse en endpoints compatibles locales o privados.

## Benchmarks y rendimiento
La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Los unicos datos cuantitativos disponibles son medidas internas de la publicacion:

| Metrica | Sin editar | Primera version | Esta version |
|---|---|---|---|
| Probabilidad de corte de llamada a herramienta (690 a 3.135 tokens) | 0 % | 19,9 % | 0 % |
| Razonamiento en mensajes de menos de 50 tokens (n=27) | 16 | 16 | 16 |
| Razonamiento en mensajes de 50 a 150 tokens (n=26) | 87 | 83 | 82 |
| Razonamiento en mensajes de 150 a 500 tokens (n=31) | 207 | 191 | 180 |
| Razonamiento en mensajes de 500 a 1.500 tokens (n=24) | 720 | 379 | 319 |
| Razonamiento en mensajes de mas de 1.500 tokens (n=13) | 2.219 | 384 | 298 |

Ademas, la ejecucion real de la primera version en llama.cpp b13559 paso de 12.344 a 3.777 tokens de razonamiento con 6 de 7 respuestas verificables correctas en ambos casos.

## Requisitos de hardware
- VRAM observada: 23,2 GB en una RTX 5090 (32 GB) con 4 slots y 49.152 tokens de contexto.
- Tamano en disco: 20,5 GB el GGUF de texto y 2,1 GB el proyector mmproj (repo total: 43,1 GB).
- GPU recomendadas: RTX 5090 (32 GB) con resultados medidos; tambien encaja en GPU de 24 GB si se reduce el contexto o el numero de slots; tarjetas profesionales de 40/80 GB (A100, H100) son un margen amplio, aunque no hay mediciones publicadas.
- Consumo de VRAM vs modelo: al estar las 104 matrices abliteradas y la cabeza de salida en Q8_0, el archivo es 4,8 GB mayor que el UD-Q4_K_XL original.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`, `--jinja`, `--reasoning-effort xhigh`, `-ngl 99`), endpoints compatibles; no se documentan vLLM, TGI ni Ollama.
- Rendimiento: 69 tok/s para una peticion individual en una RTX 5090, con temperatura 1,0, top-k 64 y top-p 0,95 en las pruebas de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad / notas |
|---|---|---|---|---|---|
| SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF (este) | ~27,85 B | 49.152 tokens | GGUF UD-Q4_K_XL + Q8_0 | Apache 2.0 | 2.924 descargas, edicion de razonamiento corto y abliteracion |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | ~27,85 B | no disponible | GGUF UD-Q4_K_XL | Apache 2.0 (heredada del base) | Sin abliterar ni edicion de cabeza; recomendado por el autor para sesiones largas |
| SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-Basalt | ~27,85 B | no disponible | Basalt (NVFP4) | Apache 2.0 | Variante para harness Tephra; mismo ajuste de razonamiento |
| meta-models/Muse-Glimmer-1.5-30B | ~27,85 B | no disponible | pesos completos | Apache 2.0 | Modelo base sin cuantizar |

No hay datos comparativos de benchmarks frente a otros modelos de la familia (Qwen, Llama u otros de 30B) en la informacion disponible, por lo que no se puede comparar rendimiento numerico.

## Limitaciones y advertencias
- Razonamiento repetitivo en sesiones de agente largas: el modelo puede repetir el mismo pensamiento corto o ejecutar el mismo comando sin aprender, probablemente por el recorte de razonamiento. No hay cifra fiable de frecuencia; las pruebas de la model card no lo detectan por ser de prompt unico.
- Mitigacion: detener el proceso e indicar el siguiente paso, compactar el historial o abrir una sesion nueva; para ejecuciones desatendidas usar la version sin la edicion (unsloth/Muse-Glimmer-1.5-30B-GGUF).
- Correccion de corte de llamadas a herramienta: la primera version (sha256 empezando por `7373aa90`) cortaba llamadas largas; usar la version actual (sha256 comenzando por `74ed309e`).
- Abliteracion: elimina el rechazo de forma persistente y puede aumentar la tasa de contenido indeseado; apta solo para entornos controlados y responsabilidad del operador.
- La model card no describe sesgos, idiomas, datos de entrenamiento ni riesgos de alucinacion; no hay evaluacion independiente publicada.
- Licencia Apache 2.0, compatible con uso comercial segun la propia model card, sin restricciones adicionales indicadas.
- Los vectores de ajuste de la cabeza de salida se ajustaron sobre la version NVFP4 y se trasladaron a este GGUF (coincidencia coseno de la cabeza de 0,989), por lo que el comportamiento puede diferir ligeramente del modelo base.
- No se recomienda para produccion de alta concurrencia con contexto largo en GPU de 24 GB sin cuantizar el proyector o reducir slots.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF
- Paquete Basalt equivalente: https://huggingface.co/SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-Basalt
- Harness Tephra: https://github.com/summonlabs/tephra
- Cuantizacion base de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Edicion de abliteracion de referencia: OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (no se aporta URL directa en la informacion disponible)
