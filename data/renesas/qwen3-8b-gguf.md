# Renesas/Qwen3-8B-GGUF

## Resumen

Renesas/Qwen3-8B-GGUF es la distribucion en formato GGUF de Qwen3-8B preparada por Renesas para ejecutarse en la NPU NPX6 del SoC Renesas R-Car X5H mediante el SDK NPX_Toolkit, un fork de llama.cpp con backend de NPU que expone las herramientas habituales (llama-cli, llama-server con API compatible con OpenAI, llama-bench). El repositorio no contiene pesos nuevos: incluye un GGUF en FP16 convertido directamente desde Qwen/Qwen3-8B y un archivo W8A8 cuantizado por Renesas a partir de ese FP16.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parametros con licencia Apache 2.0. Su relevancia aqui es de despliegue: permite ejecutar un LLM de 8B en un SoC de automocion y sistemas embebidos con una NPU dedicada, con precision FP16 o W8A8. La model card publica cifras de rendimiento en hardware real: 4,25 tok/s de decodificacion en FP16 y 6,29 tok/s en W8A8 con una instancia NPX6 (12 nucleos, 1066 MHz, batch 1), y prefill de 255 y 260 tok/s respectivamente con un prompt de 512 tokens.

El repositorio ocupa 26,8 GB y se publico el 23 de noviembre de 2026, con ultima actualizacion el 26 de diciembre de 2026. Acumula 737 descargas y ningun me gusta en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), no disponible el detalle del numero de capas y cabezas en la informacion proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecucion usan `-c 4096` |
| Tipos de cuantizacion | FP16 y W8A8 (enteros de 8 bits con una escala por fila, `q8_0` row-scale, con `ffn_down` en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-8B-F16.gguf` y `Qwen3-8B-Q8_0-rowscale.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer denso de 8.190.735.360 parametros. Renesas no introduce cambios arquitectonicos: el GGUF FP16 se obtuvo con `convert_hf_to_gguf.py` de llama.cpp a partir de los pesos originales de Qwen/Qwen3-8B y no se modifico por lo demas. El archivo W8A8 lo genero Renesas con el `llama-quantize` del SDK (`--q8-0-row-scale --tensor-type ffn_down=f16`), de modo que los pesos quedan en enteros de 8 bits con una escala por fila y la capa `ffn_down` se mantiene en FP16.

No hay entrenamiento adicional ni ajuste fino por parte de Renesas: la contribucion es de cuantizacion, integracion con backend de NPU y validacion. La model card documenta la fidelidad numerica frente a una ejecucion en CPU en F32 medida con `llama-perplexity --kl-divergence` sobre 6 secuencias de 256 tokens: divergencia KL de 8,0e-05 en FP16 (99,6 % del mismo token top) y de 0,022 en W8A8 (94,8 % del mismo token top). Tambien indica que el archivo W8A8 verificado en placa tiene una perplejidad dentro del 2 % o inferior respecto a la ejecucion W8A8 generada al cargar el FP16 con `NPX_W8A8=1`.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational` y `text-generation`).
- Razonamiento y generacion de codigo y matematicas como capacidades heredadas del modelo base Qwen3-8B; la model card de Renesas no las detalla ni aporta evaluaciones.
- Ejecucion en NPU: el SDK NPX_Toolkit aporta `llama-cli`, `llama-server` y `llama-bench`, con soporte de redimensionado de contexto para NPU.
- Servidor con API compatible con OpenAI mediante `llama-server`, lo que permite integrar el modelo en clientes existentes.
- Soporte de flash attention (`-fa on`) y memoria configurable para NPU (`NPX_MEMORY_MB=18432`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes o modo thinking: no se documenta en la model card del repositorio de Renesas; depende de lo que soporte el modelo base y del runtime.

## Casos de uso

- Asistente conversacional en cabina o HMI automotriz: el modelo se ejecuta en la NPU del R-Car X5H sin salir del SoC, con 4,25 tok/s en FP16 y 6,29 tok/s en W8A8, suficiente para respuestas cortas y experiencias conversacionales no interactivas o semiasincronas.
- Procesamiento de comandos y transcripcion estructurada en vehiculo: el prefill de 255-260 tok/s con prompts de 512 tokens permite procesar instrucciones largas (contexto de sesion, registros de sensores) y clasificarlas localmente.
- Servicio interno con API OpenAI-compatible: desplegando `llama-server` en la placa, se puede conectar un cliente HTTP existente y reutilizar codigo de aplicaciones que ya usan la API de OpenAI.
- Generacion asistida de texto en documentacion tecnica embebida en un modulo o centralita: el modelo puede resumir, reformular y completar texto sin conexion a la nube, util cuando no hay conectividad garantizada.
- Prototipado y evaluacion de modelos de 8B en un entorno x5h: el repositorio junto a `llama-bench` permite comparar FP16 y W8A8 en el propio hardware y medir la deriva de precision (KL 8e-05 frente a 0,022) antes de fijar una precision en produccion.
- Benchmarking reproducible de cuantizaciones: los comandos de la model card y los hashes SHA-256 permiten reproducir la bateria `llama-bench` (pp512, tg64, con cache de 2048 tokens) y validar la reproducibilidad de un archivo W8A8 generado localmente.
- Seleccion de precision para presupuesto de memoria: con `NPX_MEMORY_MB=18432` documentado, el equipo puede decidir entre FP16 y W8A8 segun la memoria disponible en el SoC y el requisito de fidelidad.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.): no se han publicado resultados de benchmarks en la informacion disponible. Si publica cifras de rendimiento e integridad numerica en la NPU del R-Car X5H, con una instancia NPX6 (12 nucleos, 1066 MHz), batch 1, NPX_Toolkit 1.0-rc5:

| Precision | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | KL frente a CPU F32 | Mismo token top |
|---|---:|---:|---:|---:|
| FP16 | 4,25 | 255 | 8,0e-05 | 99,6 % |
| W8A8 | 6,29 | 260 | 0,022 | 94,8 % |

Con 2048 tokens ya en cache:

| Precision | Decode (tok/s) | Prefill (tok/s) |
|---|---:|---:|
| FP16 | 3,27 | 192 |
| W8A8 | 4,37 | 207 |

El archivo W8A8 verificado en placa presenta una perplejidad dentro del 2 % o inferior y respuestas de chat correctas frente a la ejecucion W8A8 generada en carga desde FP16.

## Requisitos de hardware

- NPU NPX6 del Renesas R-Car X5H: una instancia de 12 nucleos a 1066 MHz, con `NPX_MEMORY_MB=18432` en los ejemplos de la model card.
- GPU: no disponible; este repositorio esta orientado a la NPU de Renesas y no publica cifras para GPU.
- Consumo de memoria: el repo pesa 26,8 GB en total por incluir ambos archivos; el FP16 de un modelo de 8.190.735.360 parametros ocupa aproximadamente 16,4 GB en pesos, y los ejemplos configuran 18.432 MB de memoria para la NPU.
- Despliegue: SDK propietario NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`), disponible en el portal seguro de Renesas con login myRenesas; comado por xOS v4.32.
- Herramientas incluidas: `start-llama-cli.sh`, `start-llama-bench.sh` y `llama-server`, todos envueltos sobre llama.cpp; parametros de ejecucion `-at f16 -fa on -t 4`.
- Latencia y rendimiento estimados: 4,25 tok/s de decodificacion (FP16) y 6,29 tok/s (W8A8) en batch 1; con contexto de 2048 tokens, 3,27 y 4,37 tok/s respectivamente.
- Opciones alternativas de despliegue: llama.cpp, Ollama o vLLM podrian cargar el GGUF, pero Renesas no documenta ni valida esas rutas para este repositorio; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen3-8B-GGUF | 8.190.735.360 | no disponible (ejemplos con `-c 4096`) | 4,25 tok/s FP16 y 6,29 tok/s W8A8 en NPX6 del R-Car X5H | Apache 2.0 | publico en Hugging Face, requiere SDK propietario para NPU |
| Qwen/Qwen3-8B | 8.190.735.360 | no disponible en la informacion proporcionada | no disponible | Apache 2.0 | publico en Hugging Face |
| Otros repositorios GGUF de Qwen3-8B | 8.190.735.360 | no disponible | no disponible | Apache 2.0 (heredada) | no analizados en la informacion proporcionada |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; la unica referencia documentada es el propio modelo base Qwen/Qwen3-8B, y Renesas enlaza a su Renesas AI Dashboard para comparar con otros modelos en la misma plataforma.

## Limitaciones y advertencias

- Dependencia del SDK propietario: el despliegue en NPU exige descargar NPX_Toolkit desde el portal seguro de Renesas (con login), cargar el driver de la NPU y usar xOS v4.32; no es abierto de extremo a extremo.
- Fidelidad numerica de W8A8: la divergencia KL frente a F32 es de 0,022 y solo el 94,8 % de los tokens top coinciden, frente al 99,6 % en FP16; en tareas sensibles conviene comparar antes de fijar la precision.
- Rendimiento por debajo de una GPU dedicada: 4,25 a 6,29 tok/s de decodificacion limita el uso a interacciones cortas o aplicaciones no criticas en latencia.
- Repositorio con dos cuantizaciones muy pesadas en disco (26,8 GB); hay que descargar el archivo concreto con la revision indicada en la model card para verificar el SHA-256.
- Idiomas soportados no especificados: no hay garantia documentada de cobertura multilingue para los pesos distribuidos por Renesas.
- Sesgos y riesgo de alucinacion: no se han publicado analisis de sesgo ni tasas de alucinacion en la informacion proporcionada; aplican los del modelo base Qwen3-8B.
- La licencia Apache 2.0 permite uso comercial, pero los terminos del SDK y del portal de Renesas no se detallan en la model card.
- No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) publicados en este repositorio; las cifras disponibles son solo de rendimiento e integridad numerica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Documentacion de inicio rapido: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
