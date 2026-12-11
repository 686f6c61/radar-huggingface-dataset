# wolfiesch/Qwen4-35B-A3B-omp-v3-lora

## Resumen

Qwen4-35B-A3B-omp-v3-lora es un adaptador LoRA de rango 16 desarrollado por el usuario wolfiesch sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos. El adaptador esta especializado en coding agentico y disenado para funcionar con el harness oh-my-pi (version 19.4.5) en su configuracion estandar. Su proposito es reducir de forma drastica el coste de inferencia en tareas de resolucion de issues de software sin sacrificar la tasa de exito del modelo base.

La relevancia del modelo reside en su eficiencia: sobre las 500 tareas de SWE-bench Verified, el adaptador mantiene una tasa de resolucion del 75,0 % (375/500) frente al 74,0 % del base, pero con un 71 % menos de tokens de salida por tarea (14.058 frente a 48.559) y sin parches vacios. Bajo un limite de 600 segundos por tarea, la mejora es mucho mayor: 74,4 % de resolucion frente al 59,8 % del base, con un 56,7 % menos de tiempo de reloj. El adaptador se distribuye bajo licencia Apache 2.0 y se entrenó mediante destilacion a partir de DeepSeek-V4.1-Flash, enmascarando los bloques de razonamiento del profesor en la perdida de SFT.

El adaptador pesa solo 25 millones de parametros y se publica en formato PEFT (safetensors) y GGUF, lo que permite aplicarlo sobre el modelo base cuantizado en llama.cpp o fusionarlo en pesos bf16 para vLLM. Incluye ademas una cabeza MTP (multi-token prediction) emparejada que acelera la decodificacion un 24,4 % adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 25.067.520 (adaptador); modelo base: 35B totales |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | 98.304 tokens (configuracion de referencia en llama.cpp) |
| Tipos de cuantizacion | GGUF F16 para el adaptador; Q4_K_M para el modelo base y la cabeza MTP |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y 3B activos por token, lo que permite un coste de computo por token propio de un modelo mucho menor. El LoRA es de rango 16 y se entrena exclusivamente para el dominio de coding agentico, con el objetivo de que el modelo opere de forma eficiente dentro del harness oh-my-pi sin modificar su comportamiento base.

El entrenamiento se basa en destilacion desde DeepSeek-V4.1-Flash sobre repositorios publicos con licencias MIT, Apache y BSD, dando lugar al dataset omp-v3-sft-deepseek-flash (1.743 ventanas de contexto). La innovacion clave es el enmascaramiento de los bloques de razonamiento del profesor (etiquetas think) en la perdida de SFT, de modo que el estudiante aprende a resolver sin imitar cadenas de pensamiento largas. Segun el ablation publicado, entrenar sobre el razonamiento del profesor en lugar de enmascararlo empeora el resultado en las 100 tareas de SWE-bench Verified evaluadas. El adaptador se distribuye junto a una cabeza MTP emparejada que mejora la aceptacion de borradores especulativos en decodificacion.

## Capacidades

- Generacion de codigo y resolucion de issues de software dentro de un bucle agentico con herramientas de shell.
- Razonamiento multi-paso orientado a tareas de reparacion de repositorios (agentic coding).
- Integracion con el harness oh-my-pi mediante API compatible con OpenAI.
- Soporte de tool calling y ejecucion de comandos a traves del harness.
- Modo de razonamiento activable (reasoning: true en la configuracion de referencia).
- Decodificacion especulativa mediante cabeza MTP emparejada (+24,4 % de tokens por segundo en decodificacion).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Resolucion automatica de issues en repositorios: el adaptador esta entrenado para operar sobre SWE-bench Verified con el harness oh-my-pi, por lo que encaja en pipelines de reparacion de bugs sobre bases de codigo reales con contexto de hasta 98.304 tokens.
- Reduccion de coste en agentes de codigo en produccion: al generar un 71 % menos de tokens de salida por tarea que el base, disminuye directamente el coste por issue resuelto en entornos con facturacion por token o con limites de throughput.
- Agentes con restricciones de latencia: bajo un limite de 600 segundos por tarea resuelve el 74,4 % frente al 59,8 % del base, lo que lo hace adecuado para sistemas con SLA estrictos.
- Despliegue en hardware de consumo: la combinacion de modelo base Q4_K_M, adaptador F16 y cabeza MTP Q4_K_M cabe en equipos con suficiente memoria unificada, como demuestra la evaluacion en Apple Silicon (99,0 % de exito en las pruebas core y hard).
- Servicio local de asistencia a desarrolladores: mediante llama-server con la configuracion de referencia se expone un endpoint compatible con OpenAI que puede conectarse a clientes de agentes existentes.
- Investigacion en destilacion y eficiencia: el adaptador y su dataset permiten reproducir el ablation de enmascaramiento de razonamiento y estudiar tecnicas de reduccion de tokens en modelos MoE.
- Aceleracion de inferencia con decodificacion especulativa: la cabeza MTP emparejada ofrece un 24,4 % mas de tokens por segundo con texto identico en 60 de 60 turnos evaluados.

## Benchmarks y rendimiento

| Benchmark | Base | Adaptador v3t-mask | Delta |
|---|---|---|---|
| SWE-bench Verified resueltas (500 tareas, bf16 fusionado, 250 peticiones, sin limite) | 370/500 (74,0 %) | 375/500 (75,0 %) | +1,0 pts (IC 95 % [-2,0, +4,0]) |
| SWE-bench Verified coste por tarea (tokens de salida / peticiones / parches vacios) | 48.559 / 46,2 / 15 | 14.058 / 39,2 / 0 | -71,0 % tokens, -15,0 % peticiones |
| SWE-bench Verified con limite de 600 s (wall / tokens / timeouts) | 436,7 s / 34.666 / 211 | 189,0 s / 13.765 / 33 | -56,7 % wall, -60,3 % tokens |
| SWE-bench Verified resueltas con limite de 600 s | 299/500 (59,8 %) | 372/500 (74,4 %) | +14,6 pts (IC 95 % [+10,8, +18,4]) |
| Apple Silicon Q4_K_M (96 ejecuciones core + hard) | 94/96 (97,9 %) | 95/96 (99,0 %) | -36,4 % tokens, -33,1 % wall |
| Cabeza MTP emparejada (60 turnos held-out) | 0,511 (41,4 tok/s) | 0,753 (51,5 tok/s) | +24,15 pts aceptacion, +24,4 % decodificacion |

Los resultados de SWE-bench Verified estan declarados por el autor y no estan verificados de forma independiente. Bajo el limite de 600 s, el base agoto el tiempo en 211 tareas, por lo que buena parte de la diferencia de 14,6 puntos se atribuye a la velocidad; al repetir sin limite las tareas que terminaron a menos de 3 s del corte, el base subio de 299 a 370 y el adaptador de 372 a 375. Ambas variantes resuelven 343 tareas comunes; 32 solo las resuelve el adaptador y 27 solo el base.

## Requisitos de hardware

- VRAM estimada: el modelo base en Q4_K_M ocupa aproximadamente 20-22 GB, mas el adaptador F16 (unos 50 MB) y la cabeza MTP Q4_K_M; en bf16 fusionado el modelo completo requiere del orden de 70 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16 fusionado con vLLM; RTX 4090 (24 GB) puede alojar el base en Q4_K_M junto con el adaptador y la cabeza MTP.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M en GPUs de 24 GB o en equipos Apple Silicon con memoria unificada suficiente; la model card reporta resultados en Apple Silicon con Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server >= b12973, con soporte qwen4_moe y draft-mtp), vLLM (requiere fusionar el LoRA en bf16 para conservar kernels fusionados), transformers + peft para carga directa.
- Latencia y throughput: con la cabeza MTP emparejada se reportan 51,5 tok/s frente a 41,4 tok/s del base en decodificacion (60 turnos); en SWE-bench bajo limite de 600 s el tiempo medio por tarea baja de 436,7 s a 189,0 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-omp-v3-lora | 35B totales / 3B activos + LoRA 25M | 98.304 | 75,0 % (declarado) | Apache 2.0 | Hugging Face (PEFT y GGUF) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en la informacion | 74,0 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| DeepSeek-V4.1-Flash (profesor de destilacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros adaptadores LoRA de coding agentico sobre el mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de SWE-bench Verified estan declarados por el autor y no han sido verificados de forma independiente.
- El adaptador esta entrenado exclusivamente para el harness oh-my-pi 19.4.5; su comportamiento fuera de ese harness no esta documentado.
- Idiomas soportados limitados al ingles segun la model card.
- El entrenamiento se realizo solo sobre repositorios publicos con licencias permisivas, lo que puede limitar la generalizacion a dominios privados o lenguajes no representados.
- Riesgo de alucinacion inherente al modelo base, no evaluado de forma especifica en la model card.
- No se reportan evaluaciones de sesgo.
- Para vLLM es necesario fusionar el LoRA en bf16, lo que elimina el ahorro de memoria del adaptador y exige hardware de mayor capacidad.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los datos de destilacion.
- La evaluacion con limite de 600 s mezcla efectos de velocidad y de calidad; la mejora de resolucion sin limite es de solo 1,0 punto con un intervalo de confianza que incluye el cero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cabeza MTP emparejada: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF
- Dataset de SFT: https://huggingface.co/datasets/wolfiesch/omp-v3-sft-deepseek-flash
- Codigo y writeup completo: https://github.com/wolfiesch/omp-lora
- Harness oh-my-pi: https://github.com/can1357/oh-my-pi
- GGUF del modelo base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
