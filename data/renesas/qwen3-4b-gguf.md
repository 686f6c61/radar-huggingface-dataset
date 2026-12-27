# Renesas/Qwen3-4B-GGUF

## Resumen

Renesas/Qwen3-4B-GGUF es una distribucion en formato GGUF del modelo Qwen3-4B de Qwen, preparada por Renesas para su ejecucion sobre la NPU NPX6 del sistema en chip R-Car X5H mediante el SDK NPX_Toolkit. El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4.000 millones), derivado de la familia Qwen3 y liberado bajo licencia Apache 2.0. Renesas no reentrena el modelo: empaqueta y cuantiza los pesos para su backend de llama.cpp con aceleracion NPU, ademas de publicar mediciones reproducibles de rendimiento y fidelidad numerica en la placa.

El repositorio incluye un archivo W8A8 (Q8_0 con escala por fila, manteniendo la capa `ffn_down` en FP16) construido a partir del GGUF FP16 publicado por ggml-org, junto con las sumas SHA-256 de ambos archivos. La relevancia practica reside en que permite ejecutar un LLM de 4.000 millones de parametros en hardware automovilistico embebido con decodificacion de 6,91 tok/s en FP16 y 10,0 tok/s en W8A8, con divergencia KL de 0,00011 y 0,039 respectivamente frente a la ejecucion en CPU en F32.

La ficha se centra en los datos verificables de la model card, que son esencialmente de despliegue y rendimiento; la informacion sobre el entrenamiento del modelo base y sus capacidades no se detalla en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la documentacion (el ejemplo de ejecucion usa `-c 4096` y las pruebas miden con 2048 tokens en cache) |
| Tipos de cuantizacion | GGUF FP16 y GGUF Q8_0 con escala por fila (W8A8, `ffn_down` en FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-4B-f16.gguf`, `w8a8/Qwen3-4B-Q8_0-rowscale.gguf`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion y empaquetado del checkpoint Qwen/Qwen3-4B, un modelo de lenguaje denso de 4.022.468.096 parametros. La arquitectura interna del transformer (capas, cabezas de atencion, dimensiones de ocultos) y los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) no se documentan en la informacion proporcionada. Tampoco se describe el uso de tecnicas como decodificacion especulativa o atencion lineal.

La aportacion tecnica de este repositorio es la de cuantizacion y despliegue: el archivo W8A8 se genera con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, es decir, pesos en enteros de 8 bits con una escala por fila y la proyeccion de salida de la FFN conservada en FP16. El SDK tambien permite cuantizar al vuelo en carga mediante la variable `NPX_W8A8=1` a partir del archivo FP16. La ejecucion se realiza con llama.cpp adaptado a la NPU NPX6 (12 nucleos a 1066 MHz, batch 1), con soporte de `llama-cli`, `llama-server` con API compatible con OpenAI y `llama-bench`.

## Capacidades

- Generacion de texto conversacional, etiquetada como `conversational` y `text-generation` en el Hub.
- Ejecucion local en NPU embebida mediante llama.cpp con backend NPUX.
- Exposicion de un servidor con API compatible con OpenAI (`llama-server`) para integraciones de tipo chat completions.
- Razonamiento de multiples pasos, codigo, matematicas u otras capacidades especificas de Qwen3-4B: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la documentacion proporcionada.

## Casos de uso

- Asistente de voz y cabina en vehiculo: un modelo de 4.000 millones de parametros ejecutado sobre la NPU del R-Car X5H con 6,91-10,0 tok/s permite respuestas de texto a bordo sin conexion a la nube, dentro del presupuesto de potencia y memoria del SoC.
- Copiloto embebido en controladoras de instrumentacion: el SDK expone `llama-server` con API compatible con OpenAI, de modo que aplicaciones del vehiculo pueden enviar peticiones conversacionales sin adaptar su codigo cliente.
- Clasificacion y resumen de incidencias en el borde: el prefill de 430-449 tok/s para un prompt de 512 tokens permite procesar mensajes o informes relativamente largos y obtener una salida breve con baja latencia de entrada.
- Prototipado de aplicaciones de IA en automocion: el par de archivos FP16 y W8A8 con sumas SHA-256 y comandos reproducibles de `llama-bench` facilita validar integraciones antes de fijar una configuracion de despliegue.
- Evaluacion comparativa de NPUs y modelos: las metricas de divergencia KL te 0,00011 (FP16) y 0,039 (W8A8) frente a CPU F32 permiten valorar el impacto de cuantizar en placa y elegir el equilibrio precision/rendimiento.
- Despliegue en entornos sin GPU dedicada: el backend llama.cpp con cuantizacion Q8_0 cabe en memoria del sistema (el ejemplo reserva `NPX_MEMORY_MB=18432`, es decir, 18 GB) y evita depender de aceleradores de escritorio.
- Generacion de respuestas en aplicaciones industriales con conectividad intermitente: el modelo corre integramente en la placa, manteniendo funcionando la funcionalidad de chat aunque se pierda el enlace externo.

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPU NPX6 (12 nucleos, 1066 MHz), batch 1. `llama-bench` con pp512 (prefill) y tg64 (decode):

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 6,91 | 449 | 0,00011 | 99,3 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 10,0 | 430 | 0,039 | 94,6 % |

Con 2048 tokens en cache:

| SDK | Precision | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 288 | 4,64 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 285 | 5,89 |

La precision se mide con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens. El archivo W8A8 se comprobo contra la ejecucion en placa con cuantizacion al vuelo: su perplejidad queda dentro de un 2 % o por debajo y sus respuestas de chat son correctas. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el repositorio pesa 5,1 GB; el ejemplo oficial reserva `NPX_MEMORY_MB=18432` (18 GB) para la ejecucion en placa con contexto de 4096.
- Hardware objetivo: SoC Renesas R-Car X5H con NPU NPX6 (12 nucleos, 1066 MHz), sistema xOS v4.32 y controlador NPU cargado.
- GPU dedicadas (A100, H100, RTX 4090): no documentadas en la informacion disponible; el empaquetado esta orientado a la NPU NPX6.
- Compatibilidad con GPU de consumo: no disponible en la documentacion, aunque el formato GGUF es consumible por llama.cpp.
- Opciones de despliegue: NPX_Toolkit (`llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench`, `llama-quantize`), distribuido como `npx-llm-b001-1.0-rc5.tgz` desde el portal seguro de Renesas con SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`.
- Latencia y throughput: descritos en la tabla de benchmarks; el throughput degrada al crecer la cache (decode 4,64 tok/s en FP16 y 5,89 tok/s en W8A8 con 2048 tokens en cache).
- Memoria de placa: la ejecucion requiere `--no-mmap` en el ejemplo de `llama-cli` y la aceleracion de atencion activada (`-fa on`); `--list-devices` debe listar NPX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---:|---:|---|
| Renesas/Qwen3-4B-GGUF | 4.022.468.096 | No disponible | Apache 2.0 | GGUF FP16 y W8A8 | Cuantizaciones para NPU NPX6 del R-Car X5H, con mediciones de rendimiento y KL |
| Qwen/Qwen3-4B | 4.022.468.096 (modelo base) | No disponible | Apache 2.0 | safetensors (upstream) | Modelo original; no incluye artefactos GGUF ni configuración de NPU |
| ggml-org/Qwen3-4B-GGUF | 4.022.468.096 (mismo archivo FP16) | No disponible | Apache 2.0 | GGUF FP16 | Publica el `Qwen3-4B-f16.gguf` usado como entrada; sin el archivo W8A8 para Renesas |
| Otros modelos GGUF de 4B | No disponible | No disponible | No disponible | No disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Los datos de rendimiento corresponden a una instancia NPU NPX6 con batch 1; no son extrapolables a otros SoC, versiones de SDK o configuraciones de paralelismo.
- La cuantizacion W8A8 reduce la fidelidad: divergencia KL de 0,039 y 94,6 % de mismo token top-1 frente a 0,00011 y 99,3 % en FP16. Para aplicaciones sensibles a consistencia conviene usar FP16.
- El rendimiento de decodificacion cae de forma marcada con el contexto ocupado (4,64 tok/s en FP16 con 2048 tokens en cache frente a 6,91 tok/s en pruebas cortas).
- El SDK NPX_Toolkit se distribuye en version 1.0-rc5, es decir, release candidate, a traves del portal seguro de Renesas y requiere inicio de sesion myRenesas; no es una descarga abierta.
- Requiere el controlador NPU cargado y un entorno xOS v4.32 concreto; el ejemplo de ejecucion necesita 18 GB de memoria reservada.
- El modelo base es Qwen3-4B: las capacidades, limitaciones multilingues, sesgos y riesgos de alucinacion del modelo original no se documentan en la informacion proporcionada y deben consultarse en su model card.
- No se han publicado evaluaciones de calidad (benchmarks de razonamiento, codigo, matematicas) en la informacion disponible; solo metricas de fidelidad numerica y velocidad.
- Licencia Apache 2.0 heredada del modelo base y aplicable a los archivos del repositorio; incluye el archivo `LICENSE`.
- La model card recuerda que el archivo FP16 procede de ggml-org y debe descargarse en el commit `2f3b082b1356a6123f7ed71e65aea340da25d53c` para reproducir las mediciones; usar otra revision puede invalidar la comparacion.
- El repositorio no indica idiomas soportados; no se puede asumir cobertura multilingue completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Archivo FP16 GGUF (ggml-org): https://huggingface.co/ggml-org/Qwen3-4B-GGUF/blob/2f3b082b1356a6123f7ed71e65aea340da25d53c/Qwen3-4B-f16.gguf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Renesas AI Dashboard (comparativas): https://huggingface.co/spaces/Renesas/AI-Dashboard
- Documentacion de inicio del SDK: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Portal de descarga del SDK (requiere login myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
