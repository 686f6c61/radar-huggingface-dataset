# teragron/Qwen4-35B-A3B-Heretic-LowVRAM-Laptop-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-LowVRAM-Laptop-GGUF es una cuantizacion GGUF de la version "Heretic" (abliterada, sin censura) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario teragron. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.037.607.040 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). La particularidad de esta ficha es que no se trata de un modelo nuevo, sino de una receta de cuantizacion orientada a ejecutar los 35B completos en un portatil con solo 6 GB de VRAM (GTX 1660 Ti Max-Q) y 16 GB de RAM, sin poda ni destilacion.

La receta consiste en recuantizar unicamente los pesos de los expertos de las capas intermedias (4 a 35) un escalon por debajo (Q3_K a Q2_K, Q4_K a Q3_K), manteniendo intacto el resto de la red. Esto ahorra 3,3 GB, que es exactamente la diferencia entre que el modelo quepa en RAM o tenga que leer desde el SSD. Segun el autor, el resultado queda a 1-2 puntos del modelo en precision completa en los benchmarks publicados.

Es relevante ahora porque demuestra que un MoE de 35B con contexto de 64k puede funcionar como agente de codigo en hardware consumer de 2019, a unos 20 tok/s, con un 91,5 en HumanEval. La licencia es Apache 2.0, heredada del modelo base, y los pesos estan en formato GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B |
| Parametros totales | 35.037.607.040 (35B) |
| Parametros activos | ~3B por token (sufijo A3B del modelo base) |
| Longitud de contexto | 64k configurado en la receta (`-c 65536`); el modelo base anuncia 1M nativo segun fuentes de la comunidad |
| Tipos de cuantizacion | Q3_K_M "slim" (expertos de capas 4-35 degradados a Q2_K) + tabla de embeddings per-layer Q4_0; tambien disponible en un solo fichero Q3_K_M slim |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, build b12977) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token, lo que permite un throughput alto en CPU/GPU modestas. Segun la busqueda web de la comunidad, incorpora "Engram" y un contexto nativo de 1 millon de tokens, aunque la receta de esta ficha lo ejecuta con 64k por limitaciones de VRAM. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

La variante Heretic es una version abliterada: se han eliminado las direcciones de rechazo del modelo original, de modo que responde a instrucciones que el modelo base rechazaria. Sobre esa version, teragron aplica una recuantizacion selectiva: parte del Q3_K_M de synthetic0x y su importance matrix, y degrada un escalon los pesos de los expertos de las capas 4 a 35, dejando el resto intacto. Los scripts de la receta estan en el directorio `recipe/` del repositorio y el autor indica que la reconstruccion es byte a byte identica (mismo SHA256). No se menciona RLHF ni DPO adicionales en esta receta.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" configurable (`--reasoning on --reasoning-budget 12000`).
- Generacion de codigo de alta calidad: 91,5 en HumanEval y 87,0 en MBPP segun el autor.
- Razonamiento matematico: 78,3% en AIME 2024+2025.
- Soporte de tool calling y function calling (integracion con OpenCode, Continue, Aider mediante API compatible con OpenAI).
- Capacidad de agente multi-paso: 19 de 20 tareas practicas resueltas con OpenCode en el portatil de prueba.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin censura (abliterado): responde a instrucciones que el modelo original rechaza.
- Contexto largo de hasta 64k tokens en esta configuracion.

## Casos de uso

- Agente de codigo en portatil: con `--n-cpu-moe 31` y 6 GB de VRAM, el modelo resuelve tareas de edicion de codigo en local a unos 20 tok/s, suficiente para flujos de trabajo interactivos con OpenCode o Aider.
- Asistente de programacion en IDE: se apunta cualquier cliente compatible con OpenAI (Continue, Aider) a `http://127.0.0.1:8080/v1` y se obtiene autocompletado y refactorizacion con contexto de 64k, sin enviar codigo a la nube.
- Automatizacion de tareas de refactorizacion larga: el contexto de 64k y la herramienta `writef` del harness permiten escribir ficheros largos por partes sin perder coherencia.
- Prototipado de agentes con tool calling: el harness incluye un agente OpenCode ligero con 4 herramientas (run, read, write, replace) y guardas de bucle, adecuado para experimentar con agentes en hardware modesto.
- Generacion de codigo en pipelines de CI/CD: al ser Apache 2.0 y ejecutable en CPU/GPU consumer, puede integrarse en runners autoalojados para revision de parches o generacion de tests.
- Investigacion sobre alineacion y seguridad: al ser una version abliterada, sirve para estudiar el comportamiento de modelos sin rechazo y comparar con el modelo base.
- Uso educativo y experimentation con MoE: permite estudiar el comportamiento de un MoE de 35B con solo 6 GB de VRAM, util para docencia e investigacion con recursos limitados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (cuantizacion frente a precision completa del modelo base):

| Benchmark | Esta cuantizacion | Precision completa |
|---|---|---|
| HumanEval / HumanEval+ | 91,5 / 87,8 | 86,3 / 90,2 |
| MBPP / MBPP+ | 87,0 / 73,5 | no disponible |
| AIME 2024 + 2025 | 78,3% | 80,0% |
| MMLU-Pro (560 preguntas) | 83,0% | 83,9% |
| IFEval (strict / loose) | 81,3 / 86,5 | 81,0% |
| LiveCodeBench v6 (175) | 44,0% (facil 93%, medio 52%, dificil 13%) | no comparable |

Notas del autor: los benchmarks de razonamiento se ejecutaron con esfuerzo `high`, presupuesto de 16k tokens de thinking, temp 1.0 y top-p 0.95; los de codigo con thinking desactivado y decodificacion greedy. La ejecucion de referencia se hizo en una RTX 5090 alquilada (200 tok/s) con el mismo fichero; en el portatil, HumanEval dio 90,2 / 87,8. El ruido entre ejecuciones es notable: AIME dio 47 frente a 48 y LiveCodeBench medio 27 frente a 32 en dos pasadas. La plantilla "omni" de DavidAU empeora el codigo con thinking desactivado (HumanEval 91,5 a 73,8) y no se recomienda para agentes.

## Requisitos de hardware

- VRAM: 6 GB suficientes con la configuracion recomendada (`--n-cpu-moe 31`); el resto del modelo reside en RAM del sistema.
- RAM: 16 GB recomendados; el autor advierte que la cache de prompt por defecto puede consumir hasta 8 GB y recomienda `--cache-ram 1024`.
- GPU probada: GTX 1660 Ti Max-Q de 6 GB en un portatil de 2019 (i7-9750H, 16 GB DDR4, NVMe, Windows 11).
- Cabe en GPU consumer: si, en tarjetas de 6 GB o mas; con mas VRAM se puede reducir `--n-cpu-moe` para acelerar.
- Despliegue: llama.cpp (build b12977) con `llama-server`; API compatible con OpenAI en el puerto 8080. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Throughput: ~20 tok/s en el portatil de referencia; ~6 tok/s en la primera respuesta mientras carga el modelo; 1-7 tok/s con bateria (la GPU baja a 300 MHz); 200 tok/s en una RTX 5090.
- Ficheros: `Qwen4-35B-A3B-Heretic-Q3_K_M-slim-main.gguf` (13,6 GB) + `Qwen4-35B-A3B-Heretic-ple-Q4_0.gguf_file` (10,7 GB), o un unico `...-slim.gguf` (24,4 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta cuantizacion (Heretic LowVRAM) | 35B (3B activos) | 64k en esta receta | 91,5 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (base, precision completa) | 35B (3B activos) | 1M nativo segun comunidad | 86,3 | Apache 2.0 | HF |
| Qwen4-35B-A3B-Heretic-GGUF (synthetic0x) | 35B (3B activos) | no disponible | no disponible | Apache 2.0 | GGUF en HF |

No se dispone de datos de benchmarks de otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura (abliterado): sigue instrucciones que el modelo original rechaza; la responsabilidad de uso recae en el usuario.
- Recuantizado desde Q3_K_M, no desde BF16; una build basada en BF16 de la misma receta seria probablemente algo mejor.
- Los numeros de velocidad provienen de un unico portatil (GTX 1660 Ti Max-Q, i7-9750H, 16 GB DDR4, NVMe, Windows 11) y no son extrapolables.
- Ruido alto en benchmarks de razonamiento: diferencias de 1-5 puntos entre ejecuciones no son significativas.
- LiveCodeBench v6 en dificultad alta es bajo (13%), lo que indica un limite real del modelo en problemas complejos.
- La plantilla "omni" de DavidAU degrada el rendimiento en codigo con thinking desactivado; no recomendada para agentes.
- Requiere enchufar el cargador: con bateria la GPU baja a 300 MHz y la velocidad cae a 1-7 tok/s.
- Idiomas soportados no documentados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el caracter abliterado puede implicar riesgos de cumplimiento en entornos corporativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teragron/Qwen4-35B-A3B-Heretic-LowVRAM-Laptop-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic GGUF de synthetic0x: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Hilo de r/LocalLLaMA sobre Qwen4-35B-A3B: http://go/v1/AV7kLWJ_cRdvax-xAAFw-Bx5aPn663a-L7DZVi9OgkzCELfWBzx3S7sK-7JRERZsTyna-eFyxP9PmmcMCRhCRKJhzzQtOqnzZr6Ewlc0NEJdapHXjxYkavtpi5EN7LFvxgGb2STYKlVo8Ulf6zZRqF1sL3glyV2XhjNXKIe1rWHgp-pCL28WqZ-nd5IdYylX97FGKGftaqkXmQYvqjjQVNWC8DO63A2RFrFbhyHJ1ryjctO_25CX0GZcF5GYpilchn3-v1RPsMoRS0KWKkOubwiZHgI
