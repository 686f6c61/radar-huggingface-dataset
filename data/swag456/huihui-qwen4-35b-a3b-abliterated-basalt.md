# SWAG456/Huihui-Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-Basalt es un empaquetado en formato Basalt (NVFP4) del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, que a su vez es una version "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B de Alibaba Qwen. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, segun indica la nomenclatura A3B. Lo publica el usuario SWAG456 y su relevancia reside en que comprime el modelo a un formato de pesos NVFP4 que permite ejecutarlo en una GPU de consumo de 16 GB manteniendo velocidades de decodificacion de unos 300 tokens por segundo.

El pack replica la estructura del empaquetado oficial jesdga/Qwen4-35B-A3B-Basalt: expertos enrutados en NVFP4, proyecciones densas y cabeza en int8, hiperconexiones en FP8, una tabla n-grama IQ4_NL, la capa MTP y el drafter DFlash 2 de RadixArk para decodificacion especulativa. El resultado es un modelo sin censura orientado a generacion de texto, con licencia Apache 2.0 y pensado para despliegue local en hardware modesto.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con capa MTP y decodificacion especulativa DFlash 2 |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B), segun nomenclatura A3B |
| Longitud de contexto | 65 536 tokens (configuracion de referencia con `--max-context 65536`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza), FP8 (hiperconexiones), IQ4_NL (tabla n-grama); KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack Basalt, 32.01 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de 35B parametros totales con 3B activos por token, heredado de Qwen4-35B-A3B. Sobre esa base, huihui-ai aplico abliteration, una tecnica de edicion de pesos que elimina la direccion de rechazo en el espacio de activaciones, de modo que el modelo responde a peticiones que la version original declina. SWAG456 publica unicamente el empaquetado Basalt, no un reentrenamiento: no se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovacion del pack es el formato Basalt v0.7.1, que combina cuantizacion NVFP4 en los expertos enrutados, int8 en las proyecciones densas y la cabeza, FP8 en las hiperconexiones y una tabla n-grama IQ4_NL. Incluye la capa MTP (multi-token prediction) y el drafter DFlash 2 de RadixArk para decodificacion especulativa. El proceso de conversion se realizo desde el checkpoint BF16 abliterated con el conversor de Basalt, usando el redondeo por defecto (escala UE4M3 de minimo error cuadratico por cada 16 valores) sin estadisticas `--expert-stats`. Se probo tambien una variante con estadisticas de `llama-imatrix` que obtuvo resultados equivalentes, por lo que se publico la version mas simple.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con resultados medidos en AIME 2025 y MMLU-Pro.
- Generacion de codigo, con 151/164 en HumanEval+.
- Razonamiento matematico de competicion (AIME 2025: 83/90 en tres ejecuciones).
- Modo sin censura: responde a peticiones que el modelo original rechaza (0 rechazos en 10 prompts limite, frente a 2 del pack oficial).
- Decodificacion especulativa mediante el drafter DFlash 2, que acelera la generacion.
- Soporte de contexto largo de hasta 65 536 tokens con KV cache int8.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en local: con 151/164 en HumanEval+ y un formato que cabe en 16 GB de VRAM, permite autocompletado y generacion de funciones en estaciones de trabajo sin GPU de datacenter, integrable en editores o pipelines de CI/CD.
- Razonamiento matematico asistido: sus 83/90 en AIME 2025 lo hacen util para resolver problemas de competicion, verificar demostraciones o generar ejercicios resueltos paso a paso.
- Procesamiento de documentos largos: la ventana de 65 536 tokens permite resumir, extraer y consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated con metricas comparadas frente al pack oficial, sirve para estudiar el efecto de la eliminacion del rechazo sobre la precision (por ejemplo, la caida de 1,5 puntos en MMLU-Pro).
- Prototipado de asistentes conversacionales sin restricciones de contenido: util para entornos de investigacion creativa, redaccion de ficcion o generacion de dialogos donde el filtrado del modelo base resulta limitante.
- Despliegue en hardware de consumo: con unos 300 tokens por segundo en una RTX 5080 de 16 GB, es viable para demos interactivas, bots locales y pruebas de concepto sin coste de API.
- Evaluacion comparativa de formatos de cuantizacion: el pack documenta el proceso de conversion y las metricas, por lo que sirve como referencia para reproducir pipelines Basalt NVFP4.

## Benchmarks y rendimiento

Resultados medidos en una RTX 5080 (16 GB) con Basalt v0.7.1, `--kv int8 --max-context 65536 --ple-io direct --max-running 1`, con los expertos que no caben en VRAM en RAM. AIME y MMLU-Pro se ejecutaron tres veces por pack.

| Metrica | Pack oficial | Este pack |
|---|---:|---:|
| Decodificacion, temperatura 1.0 (back to back) | 305,8 tok/s | 304,8 tok/s |
| Decodificacion, greedy (back to back) | 329,6 tok/s | 312,2 tok/s |
| Rechazos, 10 prompts limite | 2 | 0 |
| AIME 2025, 3 ejecuciones | 83/90 (92,2%) | 83/90 (92,2%) |
| MMLU-Pro, muestra de 200 preguntas, 3 ejecuciones | 506/600 (84,3%) | 497/600 (82,8%) |
| HumanEval+ | 150/164 (91,5%) | 151/164 (92,1%) |

La velocidad de decodificacion varia aproximadamente un 5% entre ejecuciones del mismo pack; ejecuciones posteriores de este pack midieron 289-293 tok/s a temperatura 1.0 y 328-342 tok/s en greedy, por lo que ambos packs son equivalentes dentro del ruido. La precision en AIME y HumanEval+ se mantiene, mientras que MMLU-Pro cae 1,5 puntos en todas las ejecuciones, coste habitual de la abliteration.

## Requisitos de hardware

- VRAM estimada: 16 GB para el pack NVFP4 con los expertos que no caben en VRAM en RAM; el fichero pesa 32,01 GiB, por lo que se requiere memoria del sistema adicional para los expertos en RAM.
- GPU recomendadas: RTX 5080 (16 GB) es la plataforma de referencia medida; cabria en otras GPU consumer de 16 GB o mas (RTX 4090, RTX 4080, RTX 5090). No se documentan resultados en A100 o H100.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores, con los expertos excedentes en RAM.
- Opciones de despliegue: Basalt (`basalt serve ... --kv int8 --max-context 65536 --ple-io direct --port 8080`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.basalt`.
- Latencia y throughput: aproximadamente 300 tok/s de decodificacion en una RTX 5080 con `--max-running 1`; la latencia por token se situa en torno a 3 ms en ese escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Huihui-Qwen4-35B-A3B-abliterated-Basalt) | 35B totales / 3B activos | 65 536 | `.basalt` NVFP4 | Apache 2.0 | Sin rechazo; MMLU-Pro 82,8%; HumanEval+ 92,1% |
| jesdga/Qwen4-35B-A3B-Basalt (pack oficial) | 35B totales / 3B activos | 65 536 | `.basalt` NVFP4 | Apache 2.0 | Con rechazo; MMLU-Pro 84,3%; HumanEval+ 91,5% |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (BF16) | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Checkpoint de origen; requiere mucha mas VRAM |
| Qwen4-35B-A3B (base original) | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Modelo original con rechazo; datos de benchmarks no disponibles en esta ficha |

## Limitaciones y advertencias

- Modelo abliterated: su comportamiento de rechazo ha sido eliminado, por lo que responde a peticiones que el modelo original declina. El usuario es responsable del uso que haga de el.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad; como todo modelo generativo, puede producir contenido facticamente incorrecto.
- Coste de precision: MMLU-Pro cae 1,5 puntos respecto al pack oficial en todas las ejecuciones (82,8% frente a 84,3%).
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue.
- Contexto limitado a 65 536 tokens en la configuracion de referencia; no se documenta comportamiento mas alla de esa ventana.
- Requiere memoria del sistema adicional: el pack ocupa 32,01 GiB y los expertos que no caben en VRAM se mantienen en RAM, lo que afecta al rendimiento global del sistema.
- Ecosistema restringido: el formato `.basalt` solo se ejecuta con Basalt v0.7.1; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Problema conocido en Windows: el conversor de Basalt v0.7.1 falla en el paso DFlash 2 por reabrir un fichero temporal aun abierto; se corrige pasando `delete=False` a `NamedTemporaryFile` en `tools/convert/convert.py`.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de filtrado de rechazo puede implicar obligaciones adicionales segun la jurisdiccion y el caso de uso.
- Sin descargas ni likes en el momento de la consulta: no hay validacion de la comunidad sobre este pack.

## Enlaces

- Hugging Face: https://huggingface.co/SWAG456/Huihui-Qwen4-35B-A3B-abliterated-Basalt
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Pack oficial de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Receta Qwen4-35B-A3B de Basalt: https://github.com/jesdga95/basalt/blob/v0.7.1/docs/model-file/qwen4-35b-a3b.md
