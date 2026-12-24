# Xylolabs/LFM3-1.7B-Mobilint-ARIES

## Resumen

LFM3-1.7B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo LiquidAI/LFM3-1.7B, preparado por Xylolabs para ejecutarse en la NPU Mobilint ARIES (MLA100). El modelo base es un transformer de 1.700 millones de parametros de la familia LFM3 de Liquid AI, con arquitectura que combina atencion y capas ShortConv, y ha sido cuantizado a W8A16/O16 y empaquetado para el runtime propietario de ARIES.

El paquete resuelve un problema muy concreto: permite desplegar un modelo de lenguaje de 1,7B en hardware NPU de Mobilint con un rendimiento medido de 30,41 tok/s, un TTFT de 140,8 ms y un consumo de 24,06 W (0,791 J/tok) en una MLA100 conectada por PCIe 4.0 x8. Es relevante ahora porque demuestra que la cuantizacion W8A16 con compilador abierto (aries-open-compiler) mantiene una calidad muy cercana al modelo FP32 original, con una divergencia KL de 0,0023 en WikiText-2 y del 96,48% de coincidencia top-1 en prompts de chat EN+KO.

Al tratarse de una cuantizacion específica para NPU, no es un modelo de proposito general para GPU: solo funciona con el driver y runtime de ARIES, y la licencia LFM Open License v1.0 impone restricciones comerciales a entidades con ingresos anuales iguales o superiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas ShortConv (familia LFM3) |
| Parametros totales | 1,7 mil millones (base LFM3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16/O16 (pesos INT8, activaciones y salida 16 bits), empaquetado en `.mxqpack` |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th |
| Licencia | LFM Open License v1.0 (licencia "other") |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint ARIES) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B es un transformer de la tercera generacion de Liquid AI que incorpora capas ShortConv, un mecanismo de convolucion de corto alcance que reduce el coste computacional de la atencion estandar. La ficha no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La innovacion principal de esta version es el proceso de cuantizacion y empaquetado: Xylolabs (Jiyong Youn, hletrd) convirtio el checkpoint BF16 original a W8A16/O16 y lo compilo con aries-open-compiler (`aa00f0a`) para el runtime aries-open-runtime (`>= ac6bfd3`) y el driver aries-open-driver (`13c3856`). El paquete resultante ocupa 2,30 GB y requiere 1,63 GiB de DRAM en la NPU. Se utiliza un esquema Global8 con prefill por lotes de 8 nucleos y M=64.

## Capacidades

- Generacion de texto en 12 idiomas (ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita y tailandes).
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base LFM3-1.7B).
- Soporte de plantilla de chat: el runtime `aries-rt` v0.2.1 o superior aplica automaticamente la plantilla de chat con la opcion `--chat`.
- Decodificacion greedy optimizada para NPU con lotes de prefill de 8 nucleos (Global8).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Inferencia de bajo consumo en borde: el modelo consume 24,06 W y 0,791 J/tok en la MLA100, lo que lo hace adecuado para dispositivos con restricciones termicas y de bateria que necesitan generacion de texto local.
- Asistentes multilingues en dispositivos: con soporte para 12 idiomas, puede gestionar conversaciones en espanol, ingles, arabe, chino, japones o coreano sin depender de la nube, usando la plantilla de chat integrada en `aries-rt`.
- Generacion de texto en tiempo real: con un TTFT de 140,8 ms para 128 tokens y 30,41 tok/s en greedy, es viable para interfaces conversacionales con latencia interactiva.
- Procesamiento de documentos en entornos aislados: al ejecutarse sobre una NPU local sin conexion a servicios externos, encaja en escenarios con requisitos de privacidad o cumplimiento normativo.
- Investigacion en cuantizacion de LLM: el paquete incluye metricas reproducibles (KL 0,0023 en WikiText-2, 96,48% top-1 en chat) y hashes SHA-256, util para validar pipelines de compilacion NPU.
- Prototipado de aplicaciones sobre hardware ARIES: el comando `aries-rt pack-llm` permite lanzar prompts de prueba directamente, lo que facilita la evaluacion antes de integrar el modelo en produccion.

## Benchmarks y rendimiento

Medido en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, Global8 con prefill M=64), evaluado sobre WikiText-2 de 256 tokens y prompts de chat EN+KO frente a Hugging Face FP32:

| Metrica | Valor |
|---|---|
| Precisión | W8A16 (Global8) |
| Tamano del archivo | 2,30 GB |
| DRAM de la NPU | 1,63 GiB |
| Calidad WikiText-2 | KL 0,0023 (97,27% top-1) |
| Calidad chat EN+KO | KL 0,0031 (96,48% top-1) |
| Velocidad | 30,41 tok/s (`tg128`) |
| TTFT a 128 tokens | 140,8 ms |
| Consumo | 24,06 W |
| Eficiencia | 0,791 J/tok |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU obligatoria: Mobilint ARIES (MLA100) con 1,63 GiB de DRAM disponible.
- Interfaz: PCIe 4.0 x8.
- Firmware: 1.2.8.
- Software: `aries-open-driver` y `aries-rt` v0.2.1 o superior en `/dev/aries0`; compilado con aries-open-compiler (`aa00f0a`).
- No es compatible con GPU consumer (RTX 4090, etc.) ni con runtime estandar como vLLM, llama.cpp, Ollama o TGI, ya que el formato `.mxqpack` es propietario de la NPU.
- Rendimiento medido en un sistema con Ryzen 5 9600X y 64 GB DDR5: 30,41 tok/s y 140,8 ms de TTFT a 128 tokens.
- Descarga: 2,3 GB de tamano de repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Mobilint-ARIES | 1,7B (W8A16) | No disponible | LFM Open License v1.0 | NPU Mobilint MLA100 | Hugging Face (Xylolabs) |
| LiquidAI/LFM3-1.7B | 1,7B (BF16) | No disponible | LFM Open License v1.0 | GPU/CPU estandar | Hugging Face (LiquidAI) |
| Alternativas de 1,7B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware propietario: solo funciona en la NPU Mobilint ARIES (MLA100) con el driver y runtime especificos; no se puede ejecutar en GPU ni CPU convencionales.
- Licencia restrictiva: LFM Open License v1.0 exige una licencia comercial separada de Liquid AI, Inc. para entidades con ingresos anuales iguales o superiores a 10 millones de dolares.
- La cuantizacion W8A16 introduce una divergencia respecto al modelo FP32 original (KL 0,0023 en WikiText-2 y 96,48% de coincidencia top-1 en chat), lo que puede afectar a tareas sensibles a la precision.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Longitud de contexto no documentada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- La version de `aries-rt` debe ser v0.2.1 o superior; con versiones anteriores, `--chat` no aplica la plantilla de chat.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint, Inc.
- No se documentan capacidades de tool calling, agentes ni vision en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Aviso legal y modificacion: archivo NOTICE del repositorio
- Licencia: archivo LICENSE del repositorio (LFM Open License v1.0)
- Benchmarks: archivo BENCHMARKS.md del repositorio
- Manifiesto: archivo MANIFEST del repositorio
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm3
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Consola de Liquid AI: https://console.liquid.ai/dashboard
