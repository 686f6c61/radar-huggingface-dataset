# Xylolabs/kanana-2-3b-instruct-Mobilint-ARIES

## Resumen
kanana-2-3b-instruct-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo de instrucciones `kakaocorp/kanana-2-3b-instruct` de Kakao, preparado por Xylolabs para su ejecución en NPU Mobilint ARIES (MLA100). No es un modelo nuevo, sino una conversión de pesos a precisión mixta W8A16 destinada al compilador y runtime abiertos de Xylolabs (`aries-open-compiler`, `aries-open-runtime`, `aries-open-driver`).

Kanana-2 es la segunda generación de Small Language Models de Kakao, entrenada desde cero en TPU para tareas de razonamiento y seguimiento de instrucciones, con especial orientación al coreano y el inglés. Esta variante concreta redistribuye el modelo para inferencia local muy eficiente en energía: en una MLA100 medido obtiene 17,22 tok/s con un consumo de 24,65 W y 1,432 J/tok en generación de 128 tokens.

Su relevancia radica en que activa un conjunto cerrado de NPUs para la inferencia de un SLM de 3B con cuantización de 8 bits que mantiene alta fidelidad respecto al FP32 (KL en WikiText-2 de 0,0036, top-1 coincidente 97,66%). Aun así, su uso está restringido por la licencia Kanana Open License, que limita el uso a desarrollo y servicios propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3, según tag del repo; detalles arquitectónicos del base no disponibles en la ficha) |
| Parametros totales | ~3B (derivado del nombre y del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para esta variante (el modelo base kanana-2-3b no especifica en la información proporcionada; el 1.3B soporta 32K con SWA) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) con esquema Global8 |
| Idiomas soportados | ko, en |
| Licencia | kanana-open-license (Kakao Open License; uso en desarrollo y servicios propios; distribución embebida en dispositivos de terceros requiere licencia aparte) |
| Formato de pesos | `.mxqpack` (bundle para Mobilint ARIES MLA100 NPU) |

## Arquitectura y entrenamiento
El modelo original `kanana-2-3b` fue preentrenado desde cero por Kakao en clústeres TPU y posteriormente afinado con supervisión y aprendizaje por refuerzo para mejorar el seguimiento de instrucciones y el razonamiento. Kanana-2 SLM es la familia compacta de Kakao, con variantes de 3B, 1,3B y 0,9B, esta última derivada por poda en cascada y destilación; el 3B aquí empaquetado actúa como pieza principal de la serie.

Esta variante de Xylolabs es una reempaquetación cuantizada en W8A16 (Global8) mediante el compilador `aries-open-compiler` (v0.1.1) para el runtime `aries-open-runtime` (v0.1.5+) y el driver `aries-open-driver` (v0.1.1), sobre una NPU Mobilint MLA100. No conlleva entrenamiento adicional ni cambios en el modelo subyacente; es un proceso de compilación y cuantización que preserva calidad frente al FP32 original.

## Capacidades
- Generación de texto e instrucciones en coreano e inglés.
- Razonamiento y tareas de lenguaje general.
- Conversación multi-turno con la ventana de contexto del modelo base (no confirmada para esta variante).
- Ejecución en NPU de bajo consumo (MLA100) con prefill batcheado en lotes de M=64.
- No se documenta en la información disponible soporte de tool calling, capacidades de agente, visión, audio o modo de razonamiento explícito con etiquetas think.

## Casos de uso
- Asistentes conversacionales en coreano y inglés desplegados en dispositivos con NPU ARIES MLA100: la variante W8A16 ocupa 3,89 GB y se ejecuta enteramente en la NPU con 3,00 GiB de DRAM, facilitando el despliegue en hardware local.
- Asistente de escritorio o kiosco con presupuesto energético estricto: el consumo de 24,65 W y 1,432 J/tok medidos lo hacen adecuado para dispositivos que deben operar con alimentación limitada.
- Evaluación y prototipado de pipelines sobre runtime abierto `aries-rt`, validando el flujo `pack-llm` con prompts de chat en coreano e inglés.
- Tareas de generación corta y clasificación en producción local: prefill con TTFT de 190,3 ms en M=64 permite respuestas interactivas de baja latencia.
- Retención o análisis en borde en entornos Kakao o afines, siempre que el uso cumpla la Kanana Open License (desarrollo y servicios propios).
- Benchmarking reproducible de calidad de cuantización: la ficha incluye métricas KL y top-1 frente a FP32 útiles para validar el bundle antes de integrarlo en un producto.

## Benchmarks y rendimiento

| Metrica | Valor (MLA100, greedy decode, Global8, M=64) |
|---|---|
| Calidad WikiText-2 | KL 0,0036; top-1 coincidente 97,66% |
| Calidad chat EN+KO | KL 0,0046; top-1 coincidente 96,48% |
| Throughput | 17,22 tok/s (tg128) |
| TTFT | 190,3 ms con M=64 |
| Consumo | 24,65 W; 1,432 J/tok |
| Tamano del bundle | 3,89 GB |
| DRAM NPU | 3,00 GiB |

Entorno de medida: Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8), AMD Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS. Evaluación sobre WikiText-2 de 256 tokens y prompts de chat en inglés y coreano frente a Hugging Face FP32.

No se publican benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta variante.

## Requisitos de hardware
- NPU Mobilint ARIES MLA100 obligatoria para ejecutar el bundle (`/dev/aries0`), con 3,00 GiB de DRAM dedicada.
- Driver `aries-open-driver` v0.1.1 y runtime `aries-open-runtime` v0.1.5 o posterior.
- Espacio en disco: 3,9 GB aproximadamente (tamaño del repo).
- No puede ejecutarse en GPU comerciales (A100, H100, RTX 4090) ni en GPUs de consumo; el formato `.mxqpack` es específico de ARIES.
- Despliegue: mediante `aries-rt` (empaquetado y ejecución) o clonando el repo con `hf download`; no consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput medidos: 17,22 tok/s y TTFT de 190,3 ms en M=64 (ver sección de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-3b-instruct-Mobilint-ARIES | ~3B | no disponible | `.mxqpack` (NPU) | kanana-open-license | HF (repo Xylolabs) |
| kakaocorp/kanana-2-3b-instruct | ~3B | no disponible | safetensors (asumido del original) | kanana-open-license | HF (Kakao) |
| kakaocorp/kanana-2-1.3b-instruct | ~1,3B | 32K (SWA) | no disponible | kanana-open-license | HF (Kakao) |

La versión de Xylolabs es la única de la familia que apunta a NPU ARIES MLA100; las demás se orientan a GPU/CPU convencionales o a dispositivos de borde. No se dispone en la información proporcionada de comparativas directas frente a modelos externos (p. ej. Qwen3-3B u otros SLM de tamaño similar).

## Limitaciones y advertencias
- Licencia Kanana Open License: uso permitido solo para desarrollo y servicios propios; la distribución embebida en dispositivos de terceros requiere licencia separada de Kakao Corp.
- Uso sujeto a las "Kakao Guidelines for Responsible AI", aplicables también a terceros que reciban los archivos.
- Idiomas limitados a coreano e inglés según los metadatos; no se documenta cobertura multilingüe amplia.
- Riesgo de alucinación propio de un SLM de 3B no evaluado en tareas de razonamiento estándar en esta ficha.
- Dependencia estricta de la NPU ARIES MLA100: no es portable a GPUs ni CPUs estándar.
- La ventana de contexto para esta variante no está confirmada en la información disponible.
- Proyecto comunitario independiente no afiliado a Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no asumir esas funciones en producción.

## Enlaces
- https://huggingface.co/Xylolabs/kanana-2-3b-instruct-Mobilint-ARIES
- https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- https://huggingface.co/collections/kakaocorp/kanana-2-slm
- https://tech.kakao.com/posts/826
- https://github.com/XylolabsInc/aries-open-compiler
- https://github.com/XylolabsInc/aries-open-runtime
- https://github.com/XylolabsInc/aries-open-driver
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://github.com/XylolabsInc/npu-benchmarks
- https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- BENCHMARKS.md y MANIFEST en el repo del modelo (rutas relativas al repositorio)
