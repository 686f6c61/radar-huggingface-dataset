# Xylolabs/LFM2.5-1.2B-Instruct-Mobilint-ARIES

## Resumen

LFM2.5-1.2B-Instruct-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicado por Xylolabs para su despliegue en la NPU Mobilint ARIES (MLA100). El modelo base es un transformer híbrido de 1,17B parámetros con 16 capas (10 bloques de convolución doblemente gateada y 6 bloques de atención GQA), entrenado con 28T tokens y con una ventana de contexto de 32.768 tokens. Esta variante concreta ha sido cuantizada a W8A16/O16 y empaquetada para ejecutarse en el runtime `aries-rt` sobre el dispositivo `/dev/aries0`.

El interés de esta ficha radica en que ejemplifica el creciente ecosistema de despliegue en NPU para modelos de borde: no es un modelo nuevo en cuanto a capacidades, sino una compilación específica para hardware de inferencia de bajo consumo. Según las mediciones del autor, alcanza 45,22 tok/s en decodificación (`tg128`) con un consumo activo de 23,93 W y un TTFT de 105,3 ms a 128 tokens, con una fidelidad respecto al checkpoint FP32 de 97,27% top-1 en WikiText-2 y 98,44% top-1 en prompts de chat EN+KO.

Es relevante ahora porque el modelo base LFM2.5 está diseñado explícitamente para despliegue on-device (239 tok/s en CPU AMD, 82 tok/s en NPU móvil, menos de 1 GB de memoria) y porque este paquete demuestra que es posible llevar un instruct model de 1,2B a una NPU dedicada con pérdida de calidad mínima. La licencia LFM Open License v1.0 impone restricciones comerciales a entidades con ingresos anuales de 10M USD o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 10 bloques de convolución doblemente gateada (shortconv) + 6 bloques de atención GQA |
| Parametros totales | 1,17B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | W8A16/O16 (Global8), empaquetado en `.mxqpack` |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (licencia `other` en el repo) |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint ARIES); el checkpoint original es BF16 safetensors |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Instruct emplea una arquitectura híbrida que combina bloques de convolución doblemente gateada (shortconv) con bloques de atención de query agrupada (GQA). De las 16 capas totales, 10 son bloques convolucionales y 6 son bloques de atención, lo que reduce el coste computacional frente a un transformer puramente atencional y favorece la inferencia en dispositivos de borde. El modelo fue entrenado con 28T tokens (frente a los 10T de la generación anterior) y pasó por un proceso de reinforcement learning multi-etapa a gran escala tras el pre-entrenamiento.

Esta variante ARIES no modifica la arquitectura: parte del checkpoint BF16 de LiquidAI (commit `b9d816ab51`), lo cuantiza a W8A16/O16 con la herramienta `aries-open-compiler` (commit `aa00f0a`) y lo empaqueta en el formato `.mxqpack` para el runtime `aries-open-runtime` (>= `ac6bfd3`) y el driver `aries-open-driver` (`13c3856`). La cuantización se realizó con precisión Global8 y un núcleo de prefill batcheado `M=64` sobre 8 núcleos. El autor reporta una divergencia KL de 0,0026 en WikiText-2 (97,27% de coincidencia top-1) y 0,0035 en prompts de chat EN+KO (98,44% top-1) respecto al FP32 de Hugging Face.

## Capacidades

- Generación de texto en modo instruct con plantilla de chat (`--chat`).
- Razonamiento y respuesta a instrucciones de propósito general, con calidad cercana al checkpoint FP32 según las métricas de KL reportadas.
- Soporte multilingüe en 8 idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Ejecución en NPU Mobilint ARIES (MLA100) mediante el runtime `aries-rt` y el dispositivo `/dev/aries0`.
- Prefill batcheado con `Global8` (8 núcleos, `M=64`) para reducir el TTFT en cargas concurrentes.
- Decodificación greedy optimizada para la NPU (45,22 tok/s en `tg128`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking para esta variante cuantizada.
- El modelo base pertenece a la familia LFM2.5, que sí incluye variantes Thinking, VL y Audio; esta ficha cubre únicamente la variante de texto Instruct cuantizada para ARIES.

## Casos de uso

- Inferencia de borde en NPU dedicada: despliegue del modelo en un dispositivo con NPU Mobilint MLA100 para asistentes locales de texto con consumo contenido (23,93 W activos, 0,529 J/tok), adecuado para entornos sin GPU.
- Chat multilingüe en dispositivo: atención en 8 idiomas (incluido español) con una ventana de 32.768 tokens, útil para asistentes de atención al cliente o interfaces de voz-a-texto en hardware empotrado.
- Generación de código en local: el ejemplo de la model card (`is_prime(n)` en Python) muestra que el modelo puede resolver tareas de programación básica; encaja en pipelines de autocompletado o generación de snippets en estaciones de trabajo sin GPU.
- Procesamiento de documentos largos en el borde: con 32.768 tokens de contexto, puede resumir o extraer información de contratos, informes o correos en un dispositivo con NPU, sin enviar datos a la nube.
- Prototipado de aplicaciones LLM sobre NPU: gracias a `aries-rt pack-llm` y al runtime abierto, sirve como banco de pruebas para desarrolladores que quieran validar cargas de trabajo LLM en hardware ARIES antes de pasar a producción.
- Evaluación de cuantización W8A16/O16: el paquete incluye métricas de fidelidad (KL, top-1) y benchmarks reproducibles, por lo que es útil para investigar el impacto de la cuantización en NPU sobre modelos híbridos conv+attention.
- Despliegue en entornos con restricciones de memoria: el paquete ocupa 1,46 GB en disco y 1,10 GiB de DRAM en la NPU, lo que permite ejecutarlo en plataformas con menos de 2 GB de memoria dedicada.

## Benchmarks y rendimiento

Datos medidos por el autor en Mobilint MLA100 (PCIe 4.0 x8, firmware `1.2.8`, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill batcheado `Global8` con `M=64`), evaluados sobre WikiText-2 de 256 tokens y prompts de chat EN+KO frente a Hugging Face FP32:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del paquete | 1,46 GB |
| DRAM en NPU | 1,10 GiB |
| WikiText-2 KL | 0,0026 (97,27% top-1) |
| Chat EN+KO KL | 0,0035 (98,44% top-1) |
| Throughput (`tg128`) | 45,22 tok/s |
| TTFT @128 tokens | 105,3 ms |
| Consumo activo | 23,93 W (media completa 19,18 W) |
| Energia por token | 0,529 J/tok |

El modelo base LFM2.5-1.2B-Instruct reporta en su model card 239 tok/s en decodificación sobre CPU AMD y 82 tok/s en NPU móvil, y funciona con menos de 1 GB de memoria. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta variante cuantizada.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100), con driver `aries-open-driver` (`13c3856`) y runtime `aries-open-runtime` (>= `ac6bfd3`) accesible en `/dev/aries0`.
- DRAM en NPU: 1,10 GiB para el paquete W8A16/O16 Global8.
- Tamano en disco: 1,46 GB para el archivo `.mxqpack` (el repo completo ocupa 1,5 GB).
- Interfaz: PCIe 4.0 x8 según la plataforma de medida del autor.
- CPU/host de referencia: Ryzen 5 9600X con 64 GB DDR5 y Ubuntu 26.04.1 LTS.
- Consumo: 23,93 W activos y 19,18 W de media completa; 0,529 J/tok.
- No cabe en GPU consumer: el formato `.mxqpack` es específico de la NPU ARIES y no se ejecuta en CUDA, ROCm ni Metal.
- Opciones de despliegue: únicamente `aries-rt` (comando `aries-rt pack-llm` con `--chat`, `--prompt` y `--max-tokens`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: TTFT de 105,3 ms a 128 tokens y 45,22 tok/s en `tg128` con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-Mobilint-ARIES (esta ficha) | 1,17B | 32.768 | `.mxqpack` / NPU MLA100 | LFM Open License v1.0 | W8A16/O16, 45,22 tok/s, 23,93 W activos |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,17B | 32.768 | BF16 safetensors / CPU, GPU, NPU móvil | LFM Open License v1.0 | Checkpoint original; 239 tok/s en CPU AMD, 82 tok/s en NPU móvil |
| LFM2.5-1.2B-Thinking | 1,17B | no disponible | safetensors / varios | LFM Open License v1.0 | Variante de razonamiento de la misma familia |
| LFM2.5-1.2B-JP | 1,17B | no disponible | safetensors / varios | LFM Open License v1.0 | Variante optimizada para japonés |

La comparativa se limita a la propia familia LFM2.5 porque la información disponible no incluye modelos de terceros con formato `.mxqpack` para ARIES ni datos de benchmarks cruzados con otras familias de 1,2B. La diferencia clave frente al checkpoint original es el formato y el hardware objetivo: esta variante sacrifica portabilidad (solo NPU ARIES) a cambio de un despliegue optimizado con métricas de fidelidad verificadas.

## Limitaciones y advertencias

- Restricción de licencia: LFM Open License v1.0 exige una licencia separada de Liquid AI, Inc. para uso comercial por entidades con 10M USD o más de ingresos anuales.
- Portabilidad nula: el formato `.mxqpack` solo se ejecuta en NPU Mobilint ARIES con el runtime y driver específicos; no es utilizable en GPU, CPU ni otros aceleradores.
- Proyecto comunitario: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint, Inc.
- Cuantización W8A16/O16: aunque la fidelidad reportada es alta (97,27% top-1 en WikiText-2, 98,44% en chat), existe una pérdida residual frente al FP32 que puede notarse en tareas sensibles a la precisión numérica.
- Riesgo de alucinación: como todo modelo de 1,2B parámetros, la probabilidad de generar contenido incorrecto es mayor que en modelos de mayor tamaño; no se han publicado evaluaciones de factualidad en la información disponible.
- Cobertura de idiomas: aunque se declaran 8 idiomas, no se han publicado métricas por idioma; el español está listado pero sin evaluación específica.
- Sin datos de benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad en la información disponible.
- Sin soporte documentado de tool calling, agentes o modo thinking en esta variante; para esas capacidades habría que recurrir a otras variantes de la familia LFM2.5.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un despliegue muy reciente o de nicho; la validación comunitaria es escasa.
- La fecha de creación del repositorio (2026-12-21) y el commit del modelo base (`b9d816ab51`) deben verificarse antes de fijar una versión en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Commit del modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Blog de LFM2.5: https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai
- Playground de LFM: https://playground.liquid.ai/
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Paper referenciado (arXiv:2511.23404): https://arxiv.org/abs/2511.23404
