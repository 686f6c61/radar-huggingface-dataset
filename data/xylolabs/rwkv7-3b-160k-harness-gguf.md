# Xylolabs/RWKV7-3B-160k-harness-GGUF

## Resumen

RWKV7-3B-160k-harness-GGUF es una cuantizacion en formato GGUF, publicada por Xylolabs, del modelo base rwkv-org/RWKV7-3B-160k-harness, un modelo de chat, razonamiento, codigo y uso de herramientas de 2,9B parametros construido sobre rwkv7-g1m-2.9b. La distribucion esta pensada para su uso en llama.cpp y emplea recetas de cuantizacion propias con imatrix, orientadas a reducir la divergencia KL frente a los pesos BF16 originales.

El modelo pertenece a la familia RWKV-7, una arquitectura de RNN lineal (RWKV7ForCausalLM) con 32 capas, hidden_size de 2560, 40 cabezas de atencion y vocabulario de 65.536 tokens. Su rasgo diferencial es un estado de memoria de tamano fijo, sin cache KV, lo que permite mantener un contexto nominal de 160k tokens con un coste de memoria constante, algo especialmente relevante para despliegues en GPU de gama consumer.

Es relevante ahora porque combina tres elementos poco frecuentes en modelos de menos de 3B: razonamiento controlable en cuatro niveles (off, low, medium y high), soporte nativo de tool calling multi-turno para harnesses de agentes, y un paquete GGUF optimizado que cabe en una GPU de 8 GB incluso con contexto largo. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (RNN lineal, RWKV7ForCausalLM), 32 capas |
| Parametros totales | 2.948.229.120 (2,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160k (nominal, segun nombre del modelo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (con imatrix) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es RWKV-7, una RNN lineal con formulacion RWKV7ForCausalLM. Tiene 32 capas, hidden_size=2560, 40 cabezas y un vocabulario de 65.536 tokens; en BF16 ocupa aproximadamente 5,5 GiB. Su propiedad clave es mantener un estado de memoria de tamano fijo y sin cache KV, lo que proporciona un perfil de memoria O(1) independiente de la longitud del contexto. Segun la model card, se apoya en rwkv7-g1m-2.9b y se presenta como un modelo agentico de chat, razonamiento, programacion y uso de herramientas con soporte nativo de tool calling multi-turno.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; estos datos son no disponibles en la informacion proporcionada. Las innovaciones destacadas son la cuantizacion con imatrix (que reduce la divergencia KL frente a la receta estandar de llama.cpp) y el control de razonamiento en cuatro niveles mediate la plantilla de chat incluida (chat_template.jinja), con etiquetas think para el modo de razonamiento y compatibilidad con harnesses tipo dsh, pi y compatibles con OpenAI, incluyendo fusion automatica de mensajes de usuario consecutivos y preservacion del razonamiento multi-turno.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento con control de esfuerzo: off, low, medium (por defecto) y high.
- Programacion y resolucion de problemas matematicos.
- Tool calling y function calling, con soporte de agente multi-paso en harnesses pi y dsh.
- Soporte de thinking mode mediante etiquetas think.
- Compatibilidad con plantillas tipo OpenAI y con server de llama.cpp (--jinja, chat completions).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Agente de codigo en local: el modelo puede ejecutar tareas de lectura de bugs, escritura de tests y edicion de codigo en harnesses como pi o dsh, con una tasa de exito media de 84,77% en avg@32, lo que lo hace apto para automatizacion de tareas repetitivas en un equipo de desarrollo.
- Asistente de atencion al cliente en contexto largo: gracias a su ventana nominal de 160k tokens con memoria constante, puede gestionar conversaciones multi-turno extensas sin degradar el consumo de VRAM, aunque convine limitar el alcance a dominios en ingles o chino.
- Copiloto de programacion en entornos con GPU limitada: con Q4_K_M (2,10 GB) o Q8_0 (3,28 GB) cabe en GPUs de 8 GB, permitiendo asistencia de codigo en estaciones de trabajo sin GPU dedicada de gran tamano.
- Integracion en pipelines de CI/CD para generacion de tests o revision de cambios: el soporte de tool calling permite invocar herramientas del entorno y verificar resultados antes de cerrar la tarea.
- Tutor de matematicas en ingles o chino: con configuracion reasoning_effort=high logra 78,06% en GSM8K y 63,20% en MATH-500, suficiente para ejercicios de nivel escolar y universitario basico.
- Asistente personal offline en llama.cpp u Ollama: al no requerir cache KV, puede mantenerse residente en memoria con latencia estable durante sesiones largas.
- Evaluacion de agentes y harnesses: por su soporte de reasoning_effort y tool calling, sirve como banco de pruebas economico para prototipar flujos agenticos antes de migrar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor (temperatura 0,8 y top_p 0,95; suites estaticas con avg@3, harness agentico con avg@32):

| Benchmark | reasoning_effort=low | reasoning_effort=medium |
|---|---|---|
| GSM8K | 76,27% ± 0,72% | 78,06% ± 1,07% |
| MATH-500 | 62,20% ± 1,31% | 63,20% ± 1,11% |
| HumanEval (pass@1) | 55,89% ± 2,54% | 64,02% ± 0,61% |
| BFCL-13 (estatico) | 70,92% ± 0,50% | 69,72% ± 0,80% |
| BFCL Agentic (memoria) | 20,43% | no disponible |
| BFCL Multi-turno | 6,75% | no disponible |
| pi + dsh conjunto (avg@32) | 84,77% (217/256) | 84,38% (216/256) |
| pi (4 tareas) | 91,41% | 91,41% |
| dsh (4 tareas) | 78,12% | 77,34% |

Desglose del harness agentico (avg@32):

| Harness | Tarea | low | medium |
|---|---|---|---|
| pi | t1_read_bug | 100,0% (32/32) | 100,0% (32/32) |
| pi | t2_write_test | 84,4% (27/32) | 90,6% (29/32) |
| pi | t3_edit_fix | 81,2% (26/32) | 75,0% (24/32) |
| pi | t4_no_tool | 100,0% (32/32) | 100,0% (32/32) |
| dsh | t1_read_bug | 96,9% (31/32) | 96,9% (31/32) |
| dsh | t2_write_test | 56,2% (18/32) | 53,1% (17/32) |
| dsh | t3_edit_fix | 59,4% (19/32) | 62,5% (20/32) |
| dsh | t4_no_tool | 100,0% (32/32) | 96,9% (31/32) |

Cuantizacion (divergencia KL frente a BF16 en llama.cpp sobre H200; codigo fuente de los datos: BENCHMARKS.md):

| Cuantizacion | Tamano | KL (respuestas propias) | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 3,28 GB | 0,0007 | 0,0012 | 0,0012 | 98,2% |
| Xylolabs Q6_K | 2,78 GB | 0,0011 | 0,0019 | 0,0018 | 97,9% |
| Xylolabs Q5_K_M | 2,45 GB | 0,0027 | 0,0043 | 0,0041 | 97,0% |
| Xylolabs Q4_K_M | 2,10 GB | 0,0098 | 0,0153 | 0,0142 | 94,6% |
| Xylolabs IQ4_XS | 2,01 GB | 0,0107 | 0,0170 | 0,0161 | 94,3% |

Nota del autor: la KL media de Q4_K_M es 0,0131 segun el resumen de la carta, frente a 1,2982 de la receta estandar Q4_K_M de llama.cpp, y se mantiene estable hasta 64k tokens.

## Requisitos de hardware

- VRAM estimada: Q8_0 (3,28 GB) cabe en una GPU de 8 GB a cualquier longitud de contexto, segun el autor, gracias al estado de memoria fijo de RWKV-7. Q6_K (2,78 GB) y Q5_K_M (2,45 GB) tambien caben; Q4_K_M (2,10 GB) e IQ4_XS (2,01 GB) son las opciones mas ligeras.
- GPU recomendadas: el autor midio KL en una H200; para inferencia real es apto cualquier GPU con 4 GB o mas, incluidas RTX 3060, 4060, 4090 y GPUs de datacenter como A100 o H100.
- Consumer GPU: si, cabe en GPUs de 8 GB y en tarjetas de 4-6 GB con cuantizacion Q4_K_M o IQ4_XS.
- Despliegue: llama.cpp b13681 o posterior, incluyendo llama-server con --jinja, -c 65536, --temp 0,8 y --top-p 0,95; el ecosistema habitual de Ollama y formatos GGUF es compatible, aunque no se documentan pasos especificos para Ollama o vLLM. Por su arquitectura RNN, no es un caso compatible con TGI estandar sin adaptacion.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Los posibles comparables (modelos de 3B con tool calling en GGUF) no aparecen evaluados en la documentacion facilitada, por lo que no se puede construir una tabla con numeros verificables.

| Aspecto | RWKV7-3B-160k-harness-GGUF | Alternativas 3B GGUF |
|---|---|---|
| Parametros | 2,9B | no disponible |
| Contexto | 160k nominal, memoria O(1) | no disponible |
| Tool calling | Si, multi-turno y agentico | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Formato | GGUF | no disponible |

## Limitaciones y advertencias

- Sesgos: no se documenta ninguna evaluacion de sesgo; se recomienda validacion propia antes de uso en produccion.
- Alucinacion: en BFCL Agentic la tasa es de 20,43% y en BFCL Multi-turno de 6,75%, lo que indica fragilidad en tareas agenticas estado-dependientes.
- Idiomas: solo ingles y chino; no hay soporte acreditado de castellano, por lo que su uso en espanol puede degradar la calidad.
- Contexto: el contexto nominal es de 160k, pero solo se valida la estabilidad de la cuantizacion hasta 64k tokens.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE por si hay condiciones adicionales de terceros; el autor afirma que coincide con el etiquetado de rwkv-org.
- Fecha de corte: el modelo se actualizo el 28 de diciembre de 2026, con changelog del 25 de diciembre de 2026 que reemplazo Q5_K_M y Q6_K; conviene descargar archivos recientes.
- Ecosistema: requiere llama.cpp b13681 o superior y la plantilla Jinja incluida; versiones antiguas pueden no soportar RWKV-7.
- En tareas de edicion de codigo en harness dsh, el exito cae al 59-62%, por lo que no es recomendable para edicion autonoma sin supervision.
- No se aportan datos de licencia de los datos de entrenamiento ni garantias de atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-GGUF
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/rwkv7-3b-160k-harness-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release recomendado de llama.cpp (b13681): https://github.com/ggml-org/llama.cpp/releases/tag/b13681
- Benchmarks detallados del autor: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-GGUF/blob/main/BENCHMARKS.md
- Repositorio Tensix BFP-GPTQ (imagenes de marca): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-GGUF/blob/main/LICENSE
