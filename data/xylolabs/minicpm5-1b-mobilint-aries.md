# Xylolabs/MiniCPM5-1B-Mobilint-ARIES

## Resumen
MiniCPM5-1B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo openbmb/MiniCPM5-1B, preparado por Xylolabs para ejecutarse sobre aceleradores NPU Mobilint ARIES (MLA100). El modelo original es un transformer denso de 1.080.632.832 parametros, orientado a despliegue local y en dispositivo, publicado por OpenBMB como primer miembro de la serie MiniCPM5.

El paquete se construye con `aries-open-compiler` y requiere el runtime `aries-rt` (version 0.1.5 o superior) y `aries-open-driver` sobre `/dev/aries0`. Ofrece una unica variante W8A16 en cuantizacion Global8 de 1,31 GB, con calidad medida frente al modelo FP32 de Hugging Face en WikiText-2 y en prompts conversacionales, y un rendimiento medido en hardware MLA100 de 51,94 tokens/s con un TTFT@128 de 79 ms.

Es relevante ahora porque permite desplegar un modelo de clase 1B en NPU dedicada manteniendo alta fidelidad (KL de 0,0029 en WikiText-2) y sin depender de GPU, lo que encaja en escenarios de inferencia en borde y en integraciones de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (LlamaForCausalLM), base MiniCPM5-1B |
| Parametros totales | 1.080.632.832 (modelo base) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (Global8), empaquetado en `.mxqpack` |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (formato propio para NPU Mobilint ARIES); el modelo base se distribuye tambien en BF16, GGUF y MLX |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer causal denso con arquitectura `LlamaForCausalLM` y 1.080.632.832 parametros no de embedding, disenado para despliegue local y en dispositivo. Segun la model card del modelo base, el checkpoint final en BF16 se ha entrenado con post-entrenamiento RL + OPD; existen tambien checkpoints intermedios SFT (antes de RL/OPD) y este (solo pre-entrenamiento). La informacion detallada sobre numero de tokens y composicion del dataset no esta disponible en los datos proporcionados.

El paquete Mobilint-ARIES no modifica la arquitectura: aplica una cuantizacion W8A16 con esquema Global8 (8 nucleos de prefill batcheado con M=64) y lo empaqueta con `aries-open-compiler` para el runtime `aries-open-runtime`. La model card indica que versiones de `aries-rt` anteriores a 0.1.5 tokenizan incorrectamente idiomas como tailandes, hindi y similares, por lo que se exige esa version o superior.

## Capacidades
- Generacion de texto y razonamiento en modo conversacional e instrucciones.
- Modo de razonamiento hibrido: la model card menciona plantilla de chat con etiquetas think y el flag `enable_thinking` para alternar entre modo asistente rapido y razonador cuidadoso.
- Uso de herramientas agente: la documentacion destaca ventaja en uso de herramientas agente, generacion de codigo y razonamiento complejo.
- Capacidades multilingues segun la metadata del modelo (en, zh, multilingual); la tokenizacion se ha corregido en `aries-rt` >= 0.1.5.
- Compatibilidad con frameworks de despliegue y fine-tuning documentados por el repositorio MiniCPM (cookbooks y Agent Skills).

## Casos de uso
- Inferencia en dispositivo sobre NPU: despliegue de un modelo Llama 1B en aceleradores Mobilint MLA100 para aplicaciones de asistente local sin GPU, usando el paquete `.mxqpack` y `aries-rt`.
- Atencion al cliente en el borde: conversaciones multi-turno con un modelo 1B cuantizado W8A16 de baja huella (857 MiB de DRAM en NPU), util para entornos con recursos muy limitados.
- Generacion asistida de codigo en entornos de desarrollo locales: el modelo base declara ventaja en generacion de codigo; el paquete permite integrar inferencia local en editores y herramientas de linea de comandos sobre hardware ARIES.
- Razonamiento con modo thinking: uso del flag `enable_thinking` para tareas que requieren deliberacion antes de responder (analisis de preguntas, explicaciones tecnicas) reutilizando el mismo checkpoint.
- Procesamiento de texto multilingue en aplicaciones de borde: gracias al soporte en/zh/multilingual y a la correccion de tokenizacion en runtime >= 0.1.5, para clasificacion, resumen o extraccion en multiples idiomas.
- Integracion en pipelines de agentes: con soporte de tool calling del modelo base, utiles en flujos de automatizacion que ejecutan herramientas y requieren un modelo pequeno y de baja latencia medido en 79 ms de TTFT a 128 tokens.

## Benchmarks y rendimiento
Metricas del paquete en hardware Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, greedy decode, prefill batcheado de 8 nucleos `Global8`, M=64), medidas sobre WikiText-2 de 256 tokens y prompts de chat EN+KO frente a FP32 de Hugging Face:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del fichero | 1,31 GB |
| DRAM NPU | 857 MiB |
| Calidad WikiText-2 | KL 0,0029 (94,53 % top-1) |
| Calidad Chat | KL 0,0044 (96,09 % top-1) |
| Throughput MLA100 | 51,94 tok/s |
| TTFT@128 | 79 ms |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible; la model card del proyecto base menciona que MiniCPM5-1B es SOTA en su clase segun un radar de comparacion, pero sin cifras concretas en los datos proporcionados.

## Requisitos de hardware
- Requiere acelerador NPU Mobilint ARIES (MLA100) con interfaz PCIe 4.0 x8 y driver `aries-open-driver` sobre `/dev/aries0`.
- Uso de DRAM en NPU: 857 MiB para el paquete W8A16 Global8.
- Tamano de almacenamiento del paquete: 1,31 GB (repositorio de 1,3 GB).
- No se proporcionan requisitos para GPU; el paquete `.mxqpack` esta pensado para el runtime `aries-open-runtime`, no para vLLM, llama.cpp u Ollama. Para esos entornos, el modelo base ofrece releases GGUF y MLX.
- Rendimiento medido: 51,94 tok/s con TTFT de 79 ms a 128 tokens en MLA100.
- Entorno de referencia de la medicion: Ryzen 5 9600X, 64 GB DDR5 y Ubuntu 26.04.1 LTS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-Mobilint-ARIES | 1.080.632.832 (denso) | no disponible | `.mxqpack` (W8A16) | Apache-2.0 | Paquete para NPU MLA100 |
| openbmb/MiniCPM5-1B | 1.080.632.832 (denso) | no disponible | BF16 (Hugging Face) | Apache-2.0 | Checkpoint original post-entrenado con RL + OPD |
| openbmb/MiniCPM5-1B-GGUF | 1.080.632.832 (denso) | no disponible | GGUF | Apache-2.0 | Para llama.cpp, Ollama y LM Studio |
| openbmb/MiniCPM5-1B-MLX | 1.080.632.832 (denso) | no disponible | MLX 4bit | Apache-2.0 | Orientado a Apple Silicon |

## Limitaciones y advertencias
- El paquete solo es utilizable con el runtime de Mobilint ARIES (`aries-rt` >= 0.1.5 y `aries-open-driver`); no funciona con vLLM, llama.cpp, Ollama ni otros motores estandar.
- La cuantizacion W8A16 introduce una perdida de fidelidad medible frente al modelo FP32 (KL 0,0029 en WikiText-2 y 0,0044 en chat); la magnitud de la degradacion en tareas generativas complejas no esta cuantificada en la informacion disponible.
- Versiones anteriores a `aries-rt` 0.1.5 tokenizan incorrectamente tailandes, hindi y otros idiomas; es imprescindible actualizar el runtime.
- El modelo base es de 1B parametros: cabe esperar mayor tasa de alucinacion y menor profundidad de razonamiento que modelos de mayor tamano, aunque no se aportan metricas especificas en esta ficha.
- No se especifica la longitud de contexto soportada en el paquete; debe consultarse la documentacion del modelo base antes de usarlo en escenarios de contexto largo.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc. Mobilint y ARIES son marcas registradas de Mobilint.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones de distribucion del runtime y del driver deben revisarse por separado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-Mobilint-ARIES
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio del modelo base: https://github.com/OpenBMB/MiniCPM
- Informe tecnico MiniCPM: https://arxiv.org/pdf/2506.07900
- Documentacion MiniCPM: https://openbmb.cn/docs/
- Dataset UltraData: https://ultradata.openbmb.cn/
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- Demo en linea: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- Variante GGUF: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- Variante MLX: https://huggingface.co/openbmb/MiniCPM5-1B-MLX
- Variante SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Variante base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks: https://github.com/XylolabsInc/npu-benchmarks
