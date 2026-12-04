# Xylolabs/flint-v1.1-Tenstorrent-Tensix

## Resumen

Flint-v1.1-Tenstorrent-Tensix es una distribucion cuantizada del modelo Recursive Flint 1.1, publicada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por RecursiveSI, orientado especificamente a agentes de codigo: exploracion de repositorios, correccion de errores, implementacion de funcionalidades y escritura de tests. Cuenta con 39.800 millones de parametros totales y aproximadamente 2.500 millones activos por token.

La contribucion de esta publicacion no es el modelo en si, sino el formato de pesos: los tensores de atencion, MLP y expertos (enrutados y compartidos) se almacenan en bfloat4_b mediante GPTQ con block floating point, mientras el resto de tensores permanece en bf16. El empaquetado ocupa 23,299 GB frente a los 79,57 GB del checkpoint BF16 de referencia, y la divergencia media medida en KL es de 0,809 sobre 16.320 posiciones de texto en ingles y coreano.

Es relevante ahora porque demuestra que un MoE de casi 40.000 millones de parametros puede comprimirse a 4 bits manteniendo una fidelidad cercana a la de una cuantizacion Q4_K_M de llama.cpp (KL de 0,701) y, ademas, desplegarse sobre hardware Tenstorrent mediante TT-NN y tt-forge, una alternativa a las GPU de NVIDIA en inferencia de agentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); pesos cuantizados en block floating point bfloat4_b |
| Parametros totales | 39.800 millones (modelo base) |
| Parametros activos | Aproximadamente 2.500 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b (GPTQ) en atencion, MLP y expertos enrutados/compartidos; bf16 en el resto de tensores; referencia Q4_K_M de llama.cpp |
| Idiomas soportados | No disponible de forma explicita; la evaluacion de KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con scripts de empaquetado para Tensix |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 39.800 millones de parametros totales y unos 2.500 millones activos por token, disenado por RecursiveSI para agentes de codigo. La model card upstream menciona un checkpoint BF16, configuracion, tokenizer, plantilla de chat y un kit de servicio SGLang; no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion de Xylolabs (`tensix-bfp-gptq`): los tensores de atencion, MLP y expertos se cuantizan a bfloat4_b con GPTQ y se empaquetan en el formato de bloque que espera el hardware Tensix, con verificacion de rejilla mediante PyTorch y safetensors y empaquetado con TT-NN 0.81.1. La model card reporta la fidelidad de la cuantizacion como divergencia KL media frente al BF16 de referencia, con un limite fijado en 1,5 veces la KL de Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de razonamiento segun la model card upstream.
- Codigo: exploracion de repositorios, correccion de errores, implementacion de funcionalidades y escritura de tests.
- Uso de herramientas multi-turno (tool calling) con tolerancia a errores reducida frente a Flint 1.0.
- Generalizacion entre distintos arneses de agentes de codigo (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex), incluidos argumentos de herramienta renombrados.
- Capacidades multilingues: la evaluacion de cuantizacion cubre ingles y coreano; el conjunto completo de idiomas no esta disponible.
- Entrada y salida exclusivamente de texto (sin vision ni audio declarados).
- No se declaran capacidades de agentes multi-paso mas alla del bucle de tool calling descrito.

## Casos de uso

- Agente de correccion de bugs en repositorios: el modelo puede recibir el arbol de un proyecto, localizar el fallo y proponer un parche; su rendimiento en SWE-bench Verified (76,6%) lo situa como candidato para pipelines de revision automatizada.
- Implementacion de funcionalidades guiada por tests: con Terminal-Bench 2.1 al 64,5%, encaja en flujos donde el agente ejecuta comandos, lee la salida y ajusta el codigo de forma iterativa.
- Integracion en arneses de agentes existentes: la generalizacion entre seis arneses con tasas de exito del 91,0% al 93,5% y errores de herramienta no ejecutables inferiores al 0,4% permite conectarlo a Claude Code, Cline o Codex sin reentrenamiento.
- Despliegue sobre aceleradores Tenstorrent: el empaquetado bfp4 permite servir el modelo en hardware Tensix mediante TT-NN, util en entornos donde no se dispone de GPU NVIDIA.
- Servicio de codigo en produccion con restricciones de memoria: los 23,3 GB empaquetados frente a 79,6 GB en BF16 reducen el coste de VRAM y hacen viable el alojamiento en nodos de menor capacidad.
- Busqueda y sintesis sobre documentacion tecnica: con 66,6% en WideSearch (Item F1), puede emplearse en agentes que consultan fuentes web o internas y consolidan respuestas.
- Cumplimiento de instrucciones en asistentes de desarrollo: el 96,2% en IFEval respalda su uso en tareas donde el formato de salida y las restricciones del prompt deben respetarse de forma estricta.

## Benchmarks y rendimiento

Resultados del modelo base Flint 1.1 reportados en la model card upstream (temperatura 1,0, top-p 0,95, top-k 20):

| Benchmark | Resultado | Metrica |
|---|---:|---|
| Terminal-Bench 2.1 | 64,5% | pass@1, media de 5 intentos (Terminus 2) |
| SWE-bench Pro v2 | 91,5% | pass@1, media de 5 intentos |
| SWE-bench Verified | 76,6% | pass@1, media de 5 intentos (mini-swe-agent) |
| MCP-Atlas (filtrado) | 66,8% | pass@0,75 sobre subconjunto de 407/500 |
| WideSearch | 66,6% | Item F1 |
| IFEval | 96,2% | pass@1, media de 5 intentos |

Fidelidad de la cuantizacion (KL media frente a BF16, 16.320 posiciones de ingles y coreano):

| Formato | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4/` (bfloat4_b GPTQ) | 23,299 | 0,809 |
| Q4_K_M (llama.cpp) | 24,167 | 0,701 |
| BF16 de referencia | 79,57 | 0 |

No se han publicado resultados de benchmarks especificos para el checkpoint cuantizado mas alla de las metricas de divergencia KL.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23,3 GB para los pesos empaquetados en `bfp4/`; el checkpoint BF16 de referencia requiere 79,57 GB.
- GPU recomendadas: no se especifican en la model card. Por tamano, el formato bfp4 encaja en GPU profesionales (A100 40 GB, H100) y, con margen ajustado, en consumer de gama alta con 24 GB o mas.
- Cabe en GPU consumer: si, en tarjetas con al menos 24 GB de VRAM, siempre que el runtime soporte el formato bfloat4_b; el modelo base en BF16 no cabe.
- Aceleradores Tenstorrent Tensix: destino principal de esta publicacion, mediante TT-NN 0.81.1 y tt-forge.
- Opciones de despliegue: Transformers 5.22.2 o superior para la ruta rapida; TT-NN y ttsim para Tensix; SGLang para el modelo base segun la model card upstream; llama.cpp solo como referencia de cuantizacion Q4_K_M.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint 1.1 (esta publicacion, bfp4) | 39,8B / ~2,5B | No disponible | 76,6% SWE-bench Verified; 64,5% Terminal-Bench 2.1 | Apache 2.0 | Pesos bfp4 en Hugging Face |
| Flint 1.1 (BF16 upstream) | 39,8B / ~2,5B | No disponible | Mismos resultados, sin perdida por cuantizacion | Apache 2.0 | Pesos BF16 en Hugging Face |
| Q4_K_M de llama.cpp (referencia de cuantizacion) | 39,8B / ~2,5B | No disponible | KL 0,701 frente a BF16 | Apache 2.0 | Formato GGUF |
| Otros modelos de codigo de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card no incluye comparaciones directas con modelos de otros desarrolladores; la unica comparacion disponible es interna, frente al BF16 de referencia y a la cuantizacion Q4_K_M.

## Limitaciones y advertencias

- La cuantizacion bfp4 introduce una divergencia de KL de 0,809, superior a la de Q4_K_M (0,701); la model card acepta hasta 1,5 veces la KL de Q4_K_M como umbral, por lo que la perdida de calidad es medible aunque acotada.
- El modelo esta especializado en agentes de codigo; su comportamiento en tareas generales de lenguaje no esta documentado.
- No se detalla la composicion del dataset de entrenamiento ni los sesgos conocidos; la evaluacion de la cuantizacion solo cubre ingles y coreano, sin lista completa de idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- La longitud de contexto no se especifica, lo que impide planificar tareas que dependan de ventanas largas.
- El despliegue sobre Tensix requiere la version 0.81.1 de TT-NN y ejecutar scripts de verificacion y empaquetado; no es un proceso de un solo comando.
- La ruta rapida con Transformers exige la version 5.22.2 o superior, lo que puede limitar entornos con dependencias fijadas.
- Licencia Apache 2.0 permite uso comercial, pero cada carpeta incluye su propio LICENSE y NOTICE, que deben conservarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Instrucciones de instalacion de TT-NN y ttsim: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/4a1a302025bcbabb7f4446dfd2f6db9b2915203e#install
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentacion de Recursive: https://docs.recursive.com/getting-started
