# Xylolabs/LFM2.5-1.2B-Instruct-Mobilint-ARIES

## Resumen
LFM2.5-1.2B-Instruct-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo de instruscciones LiquidAI/LFM2.5-1.2B-Instruct (1,17B de parametros, arquitectura hibrida con bloques de convolucion con doble puerta y atencion GQA). Lo publica Xylolabs, que toma el checkpoint BF16 original (commit `b9d816ab51`), lo cuantiza a W8A16/O16 en modo Global8 y lo empaqueta con su cadena de herramientas `aries-open-compiler` para ejecutarse sobre la NPU Mobilint ARIES (MLA100) mediante `aries-open-runtime` y `aries-open-driver`.

El modelo base de Liquid AI esta disenado para despliegue en dispositivos y fue entrenado con 28T de tokens y RL de multiples fases; la variante de Xylolabs conserva las capacidades de generacion de texto, razonamiento y chat multilingue (8 idiomas) del modelo original, pero el binario resultante solo es ejecutable en el hardware ARIES. El paquete mide 1,46 GB en disco y ocupa 1,10 GiB de DRAM de la NPU, con 45,22 tok/s y TTFT de 105,3 ms medidos en MLA100 (PCIe 4.0 x8, `tg128`).

Es relevante ahora porque demuestra que un modelo instruct de 1,2B con 28T de tokens de entrenamiento puede correr a velocidad de chat sobre una NPU dedicada con una deriva de calidad pequena frente al FP32 (KL de 0,0026-0,0035 sobre WikiText-2 y prompts de chat EN+KO), abriendo la puerta a inferencia local en cajas sin GPU.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 16 capas (10 bloques de convolucion con doble puerta + 6 bloques GQA); familia LFM2 (ShortConv) |
| Parametros totales | 1,17B aproximadamente (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16/O16 (Global8), empaquetado `.mxqpack` para NPU ARIES |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | `.mxqpack` (bundle NPU); base original en safetensors BF16 |

## Arquitectura y entrenamiento
El modelo subyacente, LFM2.5-1.2B-Instruct, emplea una arquitectura hibrida con 16 capas distribuidas en 10 bloques de convolucion con doble puerta (ShortConv) y 6 bloques de atencion GQA. Esta combinacion reduce el coste frente a un transformer puro de tamano comparable y es la razon por la que el modelo cabe en menos de 1 GB de memoria en el dispositivo.

Segun la model card upstream, el entrenamiento cubre un presupuesto de 28T de tokens (ampliando los 10T de la generacion anterior) seguido de una fase de aprendizaje por refuerzo a gran escala y en multiples etapas para producir la variante instruct. Xylolabs no reentrena: solo cuantiza el checkpoint BF16 original a W8A16/O16 y lo compila con `aries-open-compiler` (`aa00f0a`) para el runtime ARIES (`>= ac6bfd3`), con prefill en lote de 8 nucleos (`Global8`, `M=64`).

## Capacidades
- Generacion de texto y chat instructivo multi-turno (pipeline `text-generation`).
- Razonamiento de sentido comun y tareas de generacion guiada en el tamano compacto de 1,2B.
- Capacidad multilingue declarada en 8 idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol).
- Soporte de plantilla de chat integrado en `aries-rt` v0.2.1 o superior (con versiones anteriores `--chat` no aplica la plantilla correctamente).
- Capacidad de ejecucion a 45,22 tok/s y TTFT de 105,3 ms en MLA100, suficiente para chat interactivo en local.
- Modo think: no disponible en esta variante (existe un modelo separado `LFM2.5-1.2B-Thinking`).
- Tool calling o function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso
- Asistentes de voz o chat en local sobre dispositivos sin GPU: el bundle cabe en 1,10 GiB de DRAM de la NPU MLA100 y produce 45 tok/s, lo que permite alojar una experiencia conversacional en cajas de bajo consumo o PCs de escritorio modestos.
- Traduccion y generacion multilingue en el dispositivo: con 8 idiomas declarados (en, ar, zh, fr, de, ja, ko, es) el modelo puede atender peticiones en un PC local sin llamadas a la nube, reduciendo latencia y evitando salida de datos.
- Generacion de codigo en local para autocompletado: los prompts de codigo cortos como `is_prime(n)` son el ejemplo de la model card; a 45 tok/s el modelo es adecuado para completar fragmentos pequenos sin enviar el codigo fuera del equipo.
- Asistencia offline para entornos aislados: sin dependencia de conectividad, el modelo puede usarse en clinicas, fabricas o intranets corporativas que prohiben enviar informacion a modelos remotos.
- Clasificacion y resumen de texto en flujos de procesamiento interno: 1,17B de parametros con 16 capas y calidad verificada (KL 0,0035 en chat) permiten clasificar y resumir correos o tickets en local.
- Evaluacion y benchmarking de hardware de IA: el paquete omite empaquetar pesos en otros formatos, por lo que sirve como muestra reproducible para validar el stack `aries-open-runtime`/`aries-open-driver` frente a otros backends (llama.cpp, MLX, vLLM) reportados por Liquid AI.
- Prototipado de agentes pequenos en NPU: aunque no se documenta tool calling explicito, la ventana de salida de 128 tokens en el ejemplo de la model card es suficiente para pasos individuales de un agente ligero.

## Benchmarks y rendimiento
Metricas de calidad publicadas por Xylolabs (comparacion con Hugging Face FP32, 256 tokens de WikiText-2 y prompts de chat EN+KO, greedy decode):

| Metrica | Valor |
|---|---:|
| WikiText-2 KL | 0,0026 (97,27% top-1) |
| Chat (EN+KO) KL | 0,0035 (98,44% top-1) |
| Velocidad de decodificacion (`tg128`) | 45,22 tok/s |
| TTFT a 128 tokens (`Global8`) | 105,3 ms |
| Tamano en disco | 1,46 GB |
| DRAM de NPU | 1,10 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. La model card upstream de LiquidAI reporta para el modelo base 239 tok/s en CPU AMD y 82 tok/s en NPU movil, pero no ofrece cifras por tarea.

## Requisitos de hardware
- Plataforma: NPU Mobilint ARIES (MLA100) exclusivamente. El formato `.mxqpack` no es ejecutable en GPU ni CPU.
- DRAM de la NPU: 1,10 GiB segun medicion del autor.
- Tamano en disco: 1,46 GB para un unico bundle W8A16 Global8.
- Host minima (referencia de la medicion): PCIe 4.0 x8, firmware `1.2.8`, CPU Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- Software obligatorio: `aries-open-driver` (`13c3856`), `aries-open-runtime` (`>= ac6bfd3`, version `v0.2.1` o superior para chat), `aries-open-compiler` (`aa00f0a`), dispositivo en `/dev/aries0`.
- Comando de despliegue: `aries-rt pack-llm .../lfm25_1p2b_inst_w8a16o16_global8.mxqpack --chat --prompt "..." --max-tokens 128`.
- Latencia y throughput observados: 45,22 tok/s (t `tg128`), TTFT 105,3 ms con prefill en lote de 8 nucleos (`Global8`, `M=64`).
- No cabe en GPU consumer ni en CPU como tal; para CPU/GPU habria que usar el checkpoint base de LiquidAI (`LiquidAI/LFM2.5-1.2B-Instruct`).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Instruct-Mobilint-ARIES | 1,17B | no disponible | `.mxqpack` (W8A16) | LFM1.0 | solo NPU ARIES (MLA100) |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,17B | no disponible | safetensors BF16 | LFM1.0 | llama.cpp, MLX, vLLM, CPU/GPU/NPU |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,17B | no disponible | safetensors BF16 | LFM1.0 | llama.cpp, MLX, vLLM (variante con razonamiento) |
| LiquidAI/LFM2.5-1.2B-JP | 1,17B | no disponible | safetensors BF16 | LFM1.0 | llama.cpp, MLX, vLLM (optimizado para japones) |

## Limitaciones y advertencias
- Dependencia total de hardware propietario: solo funciona en NPU Mobilint ARIES con la version concreta de firmware y drivers documentados; no hay fallback en GPU ni CPU.
- Licencia con umbral de ingresos: entidades con 10 M USD o mas de facturacion anual necesitan licencia comercial adicional de Liquid AI, Inc.
- El proyecto es comunitario y no esta afiliado ni respaldado por Mobilint, Inc.; los nombres ARIES y Mobilint son marcas de Mobilint.
- Aviso del propio autor: con `aries-rt` anterior a v0.2.1, `--chat` no aplica correctamente la plantilla de chat, por lo que el modelo puede responder sin formato instructivo.
- Al ser una cuantizacion W8A16 del modelo BF16, se introduce una deriva de calidad medible (KL 0,0026-0,0035), aunque pequena; en tareas sensibles conviene validar contra FP32.
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos, riesgo de alucinacion ni soporte explicito de tool calling en el paquete publicado; deben heredarse del modelo base y verificarse antes de produccion.
- El ejemplo de despliegue limita la generacion a 128 tokens (`--max-tokens 128`), lo que restringe respuestas largas si no se ajusta.
- La model card no describe un modo de razonamiento (think) para esta variante; para eso existe el modelo separado `LFM2.5-1.2B-Thinking`.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct (commit `b9d816ab510f9a28dca37cb182e9da8b0226e13c`)
- Repositorio de herramientas: https://github.com/XylolabsInc/aries-open-compiler (commit `aa00f0a`)
- Runtime: https://github.com/XylolabsInc/aries-open-runtime (commit `>= ac6bfd3`, version `v0.2.1`)
- Driver: https://github.com/XylolabsInc/aries-open-driver (commit `13c3856`)
- Benchmarks del paquete: https://github.com/XylolabsInc/npu-benchmarks
- Benchmark de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de LFM2.5: https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Comunidad: https://discord.com/invite/liquid-ai y https://leap.liquid.ai/
- Paper de referencia: https://arxiv.org/abs/2511.23404
