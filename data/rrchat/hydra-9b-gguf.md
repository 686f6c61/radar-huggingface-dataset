# rrchat/Hydra-9B-GGUF

## Resumen

Hydra-9B-GGUF es la distribucion cuantizada en formato GGUF de Hydra-9B, un modelo multimodal de 9.197 millones de parametros desarrollado por la organizacion rrchat dentro de su linea RR-Gen2. Deriva del modelo base Qwen/Qwen3.5-9B y ha sido afinado para dar respuestas directas y concisas en ingles y ruso, con soporte explicito de tool calling y vision. El repositorio incluye pesos en Q4_K_M, Q5_K_M y Q8_0, ademas de dos proyectores de vision (mmproj) en BF16 y F16.

Su propuesta principal no es superar al modelo base en precision bruta, sino reducir la latencia de extremo a extremo. Segun la model card, en la misma GPU (RTX 3060 12 GB, Q5_K_M, thinking desactivado) Hydra-9B termina las evaluaciones entre 1,5 y 3,5 veces mas rapido que Qwen3.5-9B, con casos concretos como 15,1 veces mas rapido en GPQA Diamond y 8,6 veces mas rapido en MMLU-Redux, manteniendo el mismo resultado en tool calling BFCL-V4 (86,67 %). Esto lo orienta a routers de peticiones, agentes locales con MCP y asistentes interactivos donde la latencia importa mas que la cadena de razonamiento larga.

El modelo se publica bajo licencia Apache 2.0, con pesos completos disponibles en rrchat/Hydra-9B y esta variante GGUF pensada para llama.cpp y llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B; detalles de capas y atencion no disponibles) |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de benchmark (`-c 16384`); 8.192 en modo multimodal segun el ejemplo de uso |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); proyectores de vision en BF16 y F16 |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamano de los ficheros publicados:

| Fichero | Tamano |
|---|---|
| Hydra-9B-Q4_K_M.gguf | 5,38 GiB (5,78 GB) |
| Hydra-9B-Q5_K_M.gguf | 6,19 GiB (6,64 GB) |
| Hydra-9B-Q8_0.gguf | 9,11 GiB (9,79 GB) |
| mmproj-Hydra-9B-BF16.gguf | 879,0 MiB (921,7 MB) |
| mmproj-Hydra-9B-F16.gguf | 879,0 MiB (921,7 MB) |

El tamano total del repositorio es de 24,1 GB.

## Arquitectura y entrenamiento

Hydra-9B es un modelo multimodal de tipo vision-language (pipeline `image-text-to-text`) construido sobre Qwen3.5-9B. La model card no detalla el numero de capas, la configuracion de atencion ni el esquema exacto de fusion de las entradas visuales; unicamente indica que el soporte de vision se implementa mediante proyectores `mmproj` separados que se cargan junto al modelo en llama.cpp. La cuantizacion GGUF afecta al modelo de lenguaje, mientras que los proyectores se distribuyen en BF16 y F16 sin cuantizar.

El ajuste fino se realizo dentro de la linea RR-Gen2 con el objetivo declarado de producir respuestas directas y concisas sin cadenas de razonamiento largas. La model card no especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el comportamiento diferencial: incluso con el modo thinking desactivado, el modelo base Qwen3.5-9B sigue emitiendo derivaciones paso a paso y agota los limites de longitud de salida, mientras que Hydra-9B responde de inmediato. La organizacion anuncia ademas una variante RR-Gen2-Thinking orientada a maxima precision en matematicas y codigo a costa de latencia.

## Capacidades

- Generacion de texto en ingles y ruso, con enfoque en respuestas directas y concisas.
- Razonamiento y matematicas: cubre tareas de tipo MMLU-Redux y GPQA Diamond, aunque con el compromiso de no emitir cadenas de razonamiento extensas.
- Generacion de codigo: evaluado en LiveCodeBench v6.
- Vision: soporte de entrada imagen-texto mediante los proyectores `mmproj` en BF16 y F16.
- Tool calling y function calling: resultado de 86,67 % en BFCL-V4, equivalente al del modelo base.
- Soporte de agentes y razonamiento multi-paso, con enfasis en integracion con MCP (Model Context Protocol).
- Uso como router de peticiones de baja latencia.
- Modo thinking desactivable (`enable_thinking=False` en la configuracion de evaluacion).
- Capacidad multilingue limitada a dos idiomas: ingles y ruso.

## Casos de uso

- Router de peticiones de baja latencia: Hydra-9B puede clasificar y enrutar consultas entrantes en un sistema multi-modelo. Su ventaja de 3,5 veces en tiempo total de evaluacion frente a Qwen3.5-9B lo hace adecuado para puntos de entrada donde cada milisegundo cuenta y no se requiere razonamiento profundo.
- Agentes locales con MCP y tool calling: el 86,67 % en BFCL-V4 indica que el modelo mantiene la fiabilidad del base en invocacion de herramientas, por lo que puede ejecutar flujos de agente en local con llama-server y proyectores de vision cuando haga falta inspeccionar imagenes.
- Asistentes interactivos en tiempo real: al responder sin derivaciones paso a paso, el tiempo hasta el primer token y el tiempo total de respuesta son inferiores, lo que mejora la experiencia en chat conversacional con turnos cortos.
- Atencion al cliente bilingue en ingles y ruso: el modelo cubre ambos idiomas de forma nativa y puede gestionar conversaciones multi-turno con hasta 16.384 tokens de contexto en modo texto.
- Analisis de imagenes en local: con `mmproj-Hydra-9B-BF16.gguf` y una ventana de 8.192 tokens, puede describir o extraer informacion de imagenes en despliegues sin conexion a la nube, por ejemplo en clasificacion documental o verificacion visual en pipelines internos.
- Evaluacion de codigo en CI/CD: su rendimiento en LiveCodeBench v6 y la latencia reducida permiten integrarlo como paso de revision o generacion de parches en pipelines donde el coste por peticion es critico.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (5,78 GB) y Q5_K_M (6,64 GB) caben en GPUs de 12 GB como la RTX 3060, lo que facilita prototipado y uso personal o en equipos de desarrollo.

## Benchmarks y rendimiento

La model card no publica una tabla numerica completa de precision, sino comparativas de tiempo de evaluacion y un unico dato de precision. Los datos disponibles, medidos en RTX 3060 12 GB con Q5_K_M, KV-cache Q8_0, `-c 16384`, `enable_thinking=False` y `temp=0.2`, son los siguientes:

| Metrica | Hydra-9B | Qwen3.5-9B (base) | Mejora |
|---|---|---|---|
| Tiempo total de evaluacion | 64,0 min | 224,5 min | 3,5x mas rapido |
| MMLU-Redux (tiempo) | 2,5 min | 21,3 min | 8,6x mas rapido |
| GPQA Diamond (tiempo) | 4,0 min | 60,6 min | 15,1x mas rapido |
| LiveCodeBench v6 (tiempo) | 11,5 min | 38,0 min | 3,3x mas rapido |
| BFCL-V4 tool calling (precision) | 86,67 % | 86,67 % | equivalente |

La model card advierte que, en puntuaciones brutas de benchmark, los modelos RR-Gen2 quedan por detras de sus bases, con la excepcion de Argus-12B en GPQA Diamond (68,33 % frente a 65,0 %). No se han publicado en la informacion disponible las puntuaciones de precision de Hydra-9B en MMLU-Redux, GPQA Diamond ni LiveCodeBench v6.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje): aproximadamente 5,8 GB con Q4_K_M, 6,6 GB con Q5_K_M y 9,8 GB con Q8_0. A esto se suma la KV-cache, que con `-ctk q8_0 -ctv q8_0` y 16.384 tokens de contexto ocupa espacio adicional no cuantificado en la model card.
- Modo multimodal: anadir unos 922 MB por el proyector `mmproj` en BF16 o F16.
- GPU recomendadas: la model card cita la RTX 3060 12 GB como hardware de referencia para los benchmarks. No se especifican recomendaciones para A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con Q4_K_M o Q5_K_M. Con Q8_0 y contexto largo el margen se reduce en tarjetas de 12 GB.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con soporte de `--jinja` y `-fa on`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras de tokens por segundo. Los unicos datos de rendimiento son los tiempos totales de evaluacion de la tabla anterior, que reflejan una reduccion de 1,5 a 3,5 veces frente al modelo base en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-9B (RR-Gen2) | 9,2 B | 16.384 tokens (texto) | BFCL-V4 86,67 %; 3,5x mas rapido que Qwen3.5-9B en evaluacion total | Apache 2.0 | GGUF en rrchat/Hydra-9B-GGUF y pesos completos en rrchat/Hydra-9B |
| Qwen3.5-9B | 9 B | No disponible | Modelo base de Hydra-9B; misma precision en BFCL-V4 pero 3,5x mas lento en evaluacion total | No disponible en la informacion proporcionada | Qwen/Qwen3.5-9B |
| Styx-2B (RR-Gen2) | 2 B | No disponible | 3,2x mas rapido que MiniCPM5-2B en evaluacion total; 9,9x en LiveCodeBench v6 | No disponible en la informacion proporcionada | Linea RR-Gen2 de rrchat |
| Argus-12B (RR-Gen2) | 12 B | No disponible | GPQA Diamond 68,33 % frente a 65,0 % de Gemma 4 12B-it; 1,7x mas rapido en evaluacion total | No disponible en la informacion proporcionada | Linea RR-Gen2 de rrchat |

La comparativa mas directa es con Qwen3.5-9B, su modelo base: Hydra-9B sacrifica precision bruta en algunos benchmarks a cambio de una reduccion de latencia de 1,5 a 3,5 veces y de respuestas mas concisas. Frente a Styx-2B y Argus-12B, el modelo se situa en el punto intermedio de la gama RR-Gen2 en cuanto a tamano.

## Limitaciones y advertencias

- Precision inferior al modelo base en puntuaciones brutas de benchmark, segun reconoce la propia model card, salvo en el caso de Argus-12B en GPQA Diamond. No es un modelo para tareas que exijan maxima precision en razonamiento complejo.
- Cobertura linguistica limitada a ingles y ruso. No hay soporte declarado de castellano ni de otros idiomas.
- El modo thinking esta desactivado por diseno en la configuracion de evaluacion; el modelo no emite cadenas de razonamiento largas, lo que puede penalizar tareas de matematicas o codigo que requieran derivacion paso a paso. La organizacion anuncia una variante RR-Gen2-Thinking para esos casos, aun no disponible.
- Riesgo de alucinacion: no se documentan tasas de alucinacion en la informacion disponible. Como en cualquier modelo de 9 B, conviene validar salidas en dominios sensibles.
- Sesgos conocidos: no disponibles en la model card.
- Contexto reducido en modo multimodal: el ejemplo de uso con vision baja la ventana a 8.192 tokens frente a los 16.384 del modo texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. No se documentan clausulas adicionales.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recien publicado y sin validacion independiente de la comunidad.
- Los benchmarks proceden del propio autor y se han medido en un unico hardware (RTX 3060 12 GB); no se han publicado resultados de terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rrchat/Hydra-9B-GGUF
- Pesos completos: https://huggingface.co/rrchat/Hydra-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Organizacion rrchat: https://huggingface.co/rrchat
