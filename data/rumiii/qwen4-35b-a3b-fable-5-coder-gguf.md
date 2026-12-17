# Rumiii/Qwen4-35B-A3B-Fable-5-Coder-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Coder-GGUF es la version cuantizada en formato GGUF del modelo Rumiii/Qwen4-35B-A3B-Fable-5-Coder, un modelo de agente de programacion en abierto derivado del modelo base Qwen/Qwen4-35B-A3B. El autor, Rumiii, ha generado las cuantizaciones a partir de los pesos BF16 originales mediante la herramienta upstream llama.cpp, con el objetivo de que el modelo pueda ejecutarse en llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35B parametros totales de los que solo activa aproximadamente 3B por token, lo que le permite mantener una velocidad de inferencia propia de un modelo mucho mas pequeno. Esta especializado en tareas de programacion y depuracion: lee errores, escribe y corrige codigo, invoca herramientas con argumentos exactos y sigue instrucciones detalladas. Ademas, incorpora un modo de razonamiento configurable (etiquetas think) que puede activarse o desactivarse segun la tarea.

La relevancia de esta publicacion radica en que ofrece cuantizaciones desde Q2_K (23,27 GiB) hasta Q8_0 (55,87 GiB), lo que permite desplegar el modelo en equipos con distintos presupuestos de memoria, incluyendo configuraciones hibridas CPU/GPU gracias a la naturaleza MoE del modelo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 35B (56.376.690.560 parametros segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_0, Q4_K_M, Q4_K_S, IQ4_NL, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix; los archivos Q6_K y Q8_0 estan divididos en 2 partes) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts dentro de la familia Qwen4, con 35B parametros totales y aproximadamente 3B activos por token. Esta configuracion permite que el coste computacional por token sea equivalente al de un modelo denso de ~3B, mientras que la capacidad representacional se aproxima a la de un modelo de 35B. La model card no detalla el numero de capas, cabezas de atencion ni la dimension del estado oculto.

El modelo deriva de Qwen/Qwen4-35B-A3B y ha sido ajustado por Rumiii sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, orientado a trazas de programacion y depuracion. La model card no especifica el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Como innovacion destacable, el modelo soporta un modo de razonamiento configurable mediante el parametro `reasoning_effort` con valores `xhigh`, `high`, `low` y `off`, que controla la profundidad del razonamiento interno (etiquetas think) antes de emitir la respuesta. Las cuantizaciones GGUF se generaron con llama.cpp upstream empleando imatrix.

## Capacidades

- Generacion de texto y codigo en Python, TypeScript/JavaScript, Go, Rust, Java, C/C++, C#, Ruby, Bash y PowerShell.
- Depuracion: localiza la causa de tests fallidos, stack traces y errores de compilacion, y escribe la correccion.
- Tool calling / function calling: elige la herramienta adecuada, rellena argumentos exactos, envia llamadas independientes en paralelo y se recupera cuando una herramienta falla.
- Seguimiento de instrucciones: respeta formato, longitud y reglas definidas, e indica cuando algo no puede hacerse con las herramientas disponibles.
- Modo de razonamiento configurable (etiquetas think) con niveles `xhigh`, `high`, `low` y `off`.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- Integracion con agentes y razonamiento multi-paso, orientado a bucles de agente.

## Casos de uso

- Depuracion automatizada en CI/CD: el modelo puede analizar stack traces y errores de build generados por pipelines, identificar la causa raiz y proponer un parche. Su modo de razonamiento `high` o `xhigh` resulta adecuado para fallos complejos, mientras que `off` reduce la latencia en bucles rapidos.
- Agentes de programacion autonomos: gracias al soporte de tool calling con argumentos exactos y recuperacion ante fallos, puede integrarse en agentes que editan archivos, ejecutan tests y consultan documentacion de forma iterativa.
- Asistente de revision de codigo: el modelo puede revisar pull requests y senalar problemas de formato, logica o estilo siguiendo instrucciones detalladas, con la ventaja de ejecutarse localmente con cuantizaciones Q4_K_M en equipos de 40 GiB de memoria.
- Generacion de codigo en produccion: soporta varios lenguajes (Python, TypeScript, Go, Rust, Java, C/C++, C#, Ruby, Bash, PowerShell) y puede integrarse en pipelines de generacion de codigo o scaffolds.
- Chat de soporte tecnico para desarrolladores: con el modo de razonamiento desactivado (`off`) y sampling de no-thinking, ofrece respuestas rapidas para consultas de sintaxis, APIs y errores comunes.
- Despliegue en entornos con recursos limitados: al ser MoE, es posible mantener los expertos en CPU y el resto en GPU mediante `--n-cpu-moe`, lo que permite ejecutar el modelo en GPUs de gama consumer con RAM suficiente.
- Automatizacion de tareas de shell: su soporte de Bash y PowerShell, junto con tool calling, lo hace adecuado para agentes que ejecutan comandos y verifican resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (tamano de archivo): Q2_K 23,27 GiB; Q3_K_S 25,38 GiB; IQ3_S 25,48 GiB; IQ3_M 25,66 GiB; Q3_K_M 26,94 GiB; Q3_K_L 28,26 GiB; IQ4_XS 29,04 GiB; Q4_0 29,76 GiB; IQ4_NL 30,00 GiB; Q4_K_S 32,31 GiB; Q4_K_M 33,60 GiB; Q5_0 36,26 GiB; Q5_K_S 37,45 GiB; Q5_K_M 38,20 GiB; Q6_K 47,78 GiB; Q8_0 55,87 GiB.
- Recomendacion del autor segun memoria disponible: 24-32 GiB usar IQ4_XS o Q3_K_M; 40 GiB usar Q4_K_M (mejor equilibrio); 48 GiB usar Q5_K_M; 64 GiB usar Q6_K; 72 GiB o mas usar Q8_0. Dejar unos GiB libres para el contexto.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El autor indica que `-ngl 99` coloca todas las capas en GPU y que, al ser MoE, se pueden mantener los expertos en CPU con `--n-cpu-moe` para usar una GPU mas pequena.
- Cabe en GPU consumer: no se confirma explicitamente; con cuantizaciones Q3/Q4 y el modo `--n-cpu-moe` es viable en GPUs consumer con RAM del sistema suficiente, aunque no se dan cifras concretas de VRAM.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, LM Studio y otras herramientas compatibles con GGUF. Se recomienda actualizar a una version reciente porque Qwen4 es nuevo. Usar siempre `--jinja` en llama.cpp para tool calls y modos de razonamiento.
- Latencia y throughput: no disponibles. El modelo activa ~3B parametros por token, por lo que la velocidad es propia de un modelo de ese tamano, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coder-GGUF | 35B totales / ~3B activos (MoE) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B activos (MoE) | No disponible | No disponible | Hugging Face |
| Rumiii/Qwen4-35B-A3B-Fable-5-Coder (BF16) | 35B / ~3B activos (MoE) | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como modelo de codigo, puede generar APIs o argumentos inexistentes, por lo que conviene validar sus salidas en produccion.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; no se especifica la longitud maxima de contexto, aunque el ejemplo de llama.cpp usa 32768 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B.
- Caveats para produccion: Qwen4 es nuevo y requiere versiones recientes de llama.cpp, Ollama o LM Studio; las versiones antiguas pueden no reconocer el modelo. En llama.cpp debe mantenerse `--jinja` activado para que funcionen tool calls y modos de razonamiento. El modo thinking puede consumir muchos tokens, por lo que hay que reservar espacio suficiente para la respuesta. Evitar Q2_K salvo que no quepa otra opcion, ya que la calidad cae notablemente. Los archivos Q6_K y Q8_0 estan divididos en dos partes: hay que apuntar a la primera parte. El repo ocupa 564,0 GB en total y tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo GGUF: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Fable-5-Coder-GGUF
- Modelo completo (BF16): https://huggingface.co/Rumiii/Qwen4-35B-A3B-Fable-5-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
