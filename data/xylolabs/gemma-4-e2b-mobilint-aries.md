# Xylolabs/gemma-4-E2B-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-E2B-Mobilint-ARIES` es un bundle cuantizado en formato `.mxqpack` del modelo de texto `google/gemma-4-E2B` (base preentrenada, solo decodificador de texto), empaquetado por Xylolabs Inc. para ejecutarse sobre el acelerador neuronal Mobilint ARIES (MLA100). El artefacto está pensado para despliegue en hardware NPU mediante el stack `aries-open-runtime` (v0.1.5 o superior) y `aries-open-driver` (v0.1.0), con el compilador `aries-open-compiler` (v0.1.1).

El paquete ocupa 5,15 GB en disco, emplea cuantización W8A16 con esquema Global8 y consume 2,17 GiB de DRAM del NPU. La model card reporta una fidelidad muy alta frente a FP32 en WikiText-2 (KL 0.0033, 97,3 % top-1) y en prompts de chat EN+KO (KL 0.0033, 96,9 % top-1), además de un MMLU del 54,9 % en una submuestra fija de 1.000 preguntas zero-shot frente al 54,4 % del modelo en BF16.

Su relevancia radica en que demuestra la cuantización y el empaquetado de un modelo tipo Gemma 4 para inferencia en NPU de borde y PCIe, con métricas medidas en tarjeta real (21,19 tok/s y TTFT de 862 ms con contexto de 512 en configuración greedy). Es un proyecto comunitario independiente, no afiliado ni respaldado por Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E2B; artefacto solo de decodificador de texto) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (benchmark medido con TTFT@512; ventana maxima no especificada) |
| Tipos de cuantizacion | W8A16 con esquema Global8 (formato propietario `.mxqpack`) |
| Idiomas soportados | en, ko, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle para Mobilint ARIES / MLA100 vía `aries-open-runtime`) |

## Arquitectura y entrenamiento

El artefacto es una exportación cuantizada del modelo base `google/gemma-4-E2B` (revisión `433813a669`), específicamente su decodificador de texto en su variante preentrenada (no instruct). No se detalla en la información disponible la arquitectura interna del modelo base (tipo de atención, si es MoE o denso, número de capas o cabezas), ni la composición del dataset de entrenamiento, ni si se aplicó RLHF o DPO.

En el proceso de conversión se aplicó cuantización W8A16 con agrupación Global8 mediante `aries-open-compiler` (versión 0.1.1) y se validó frente al modelo original en FP32 y BF16 sobre WikiText-2 de 256 tokens y prompts en inglés y coreano, con resultados de paridad muy cercanos (KL 0.0033 y aproximadamente 97 % de coincidencia top-1). El empaquetado lo firma Jiyong Youn (hletrd), de Xylolabs Inc.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Modelo base preentrenado: está orientado a continuación de texto y evaluación, no específicamente a instrucciones en formato chat.
- Multilingüe con soporte declarado de inglés y coreano; la etiqueta `multilingual` sugiere cobertura adicional no cuantificada en la card.
- No se indica soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento en la información proporcionada.
- Inferencia en hardware NPU Mobilint ARIES/MLA100 con runtime propietario (`aries-open-runtime`).

## Casos de uso

- Prototipado de modelos de lenguaje sobre aceleradores NPU: desarrolladores que desean evaluar el rendimiento de Gemma 4 en hardware ARIES MLA100 sin partir del modelo FP32, utilizando directamente el bundle `.mxqpack` y el comando `aries-rt pack-llm`.
- Evaluación de calidad post-cuantización: el paquete incluye métricas de paridad (KL, top-1) y MMLU que permiten validar si la cuantización W8A16 es aceptable para el caso de uso antes de desplegarlo en producción.
- Servicios de continuación de texto o generación generativa en inglés y coreano sobre hardware de borde o estaciones PCIe con poco consumo DRAM (2,17 GiB en el NPU).
- Investigación en técnicas de cuantización y compilación para NPU: el proyecto expone kernel, compilador y driver abiertos (`aries-open-compiler`, `aries-open-runtime`, `aries-open-driver`), lo que permite reproducir y comparar frente a otros esquemas.
- Integración en pipelines de validación de modelos: al ser un bundle reproducible con checksums y manifiesto, se puede emplear como artefacto de referencia en pruebas de CI de cadenas de despliegue sobre NPU.
- Aplicaciones embebidas con requisitos de latencia moderados: con 21,19 tok/s y TTFT de 862 ms a contexto 512, encaja en asistentes de texto de borde que no demanden velocidades de tiempo real estricto.
- Demo y validación de compatibilidad con el runtime: útil para comprobar que una versión de `aries-open-runtime` (>=0.1.5) y `aries-open-driver` (>=0.1.0) ejecutan correctamente un modelo Gemma 4 cuantizado.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WikiText-2 (256 tokens) KL vs FP32 | 0.0033 | 97,3 % top-1 |
| Chat EN+KO KL vs FP32 | 0.0033 | 96,9 % top-1 |
| MMLU zero-shot (1000 preguntas, submuestra fija) | 54,9 % (bundle W8A16) | 54,4 % BF16 en tarjeta |
| Velocidad en vivo MLA100 (greedy decode) | 21,19 tok/s | PCIe 4.0 x8, fw 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS |
| TTFT a contexto 512 | 862 ms | Global8 con prefill batch M=64 |
| Tamano del bundle | 5,15 GB | — |
| DRAM consumida en NPU | 2,17 GiB | — |

No se aportan resultados de HumanEval, GSM8K u otros benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Acelerador NPU Mobilint ARIES MLA100 (interfaz PCIe 4.0 x8, firmware 1.2.8 en la medición reportada).
- Consumo de DRAM del NPU: 2,17 GiB para el bundle W8A16 Global8.
- Tamaño de artefacto en disco: 5,15 GB.
- Entorno de referencia de las pruebas: CPU Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, 8 núcleos Global8 con prefill batch `M=64`.
- Stack de software: `aries-open-driver` v0.1.0 o superior, `aries-open-runtime` v0.1.5 o superior, compilado con `aries-open-compiler` v0.1.1.
- No se indican requisitos de GPU (el bundle es específico para NPU, no para GPUs NVIDIA/AMD).
- Opciones de despliegue: no aplican vLLM, llama.cpp, Ollama o TGI; la inferencia se realiza con `aries-rt pack-llm` sobre el runtime propietario.
- Throughput medido: 21,19 tok/s en decodificación greedy; latencia al primer token de 862 ms con prefijo de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Mobilint-ARIES (este) | no disponible | no disponible | MMLU 54,9 %, 21,19 tok/s en MLA100 | Apache 2.0 | Hugging Face (bundle para NPU) |
| google/gemma-4-E2B | no disponible | no disponible | MMLU 54,4 % (BF16 en tarjeta) | Apache 2.0 | Hugging Face (modelo original) |
| Otros cuantizados de Gemma 4 para GPU/CPU | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face (varían por autor) |

La comparación cuantitativa con alternativas de la misma categoría (mismo tamaño o misma tarea de inferencia en NPU) no está disponible en la información proporcionada; el único punto de referencia directo es el propio `google/gemma-4-E2B`, del que el bundle deriva.

## Limitaciones y advertencias

- Es un modelo base preentrenado (no ajustado a instrucciones): es probable que no responda de forma óptima a formatos de chat o instrucciones directas sin plantillas adecuadas.
- La model card no reporta sesgos, riesgos de alucinación ni evaluaciones de seguridad; se recomienda aplicar las consideraciones habituales de modelos base.
- La cobertura idiomática detallada más allá de inglés y coreano no está cuantificada.
- El bundle `.mxqpack` solo es ejecutable sobre hardware Mobilint ARIES MLA100 con el runtime/driver propietario; no es portable a GPU o CPU sin reconversión.
- El artefacto depende de una cadena de herramientas (`aries-open-compiler`, `aries-open-runtime`, `aries-open-driver`) con versiones mínimas específicas; incompatibilidades de versión pueden impedir la carga.
- Licencia Apache 2.0 heredada de `google/gemma-4-E2B`; revisar la licencia original del modelo base y el aviso `NOTICE` del empaquetador para obligaciones de atribución.
- El proyecto no está afiliado ni respaldado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint, Inc., y las pruebas reflejan un entorno comunitario concreto (Ryzen 5 9600X, Ubuntu 26.04.1 LTS), no un benchmark oficial.
- Descargas y likes son 0 en el momento de la consulta: se trata de una release muy reciente y de un proyecto con poca tracción pública.
- Contexto máximo soportado, número de parámetros reales y arquitectura interna del modelo base no están documentados en la información disponible; conviene confirmarlos en la model card de `google/gemma-4-E2B`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Revisión del modelo base referenciada: https://huggingface.co/google/gemma-4-E2B/tree/433813a669639fd7eaa83155828e9000ed357d53
- Repositorio de benchmarks del NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del compilador (`tensix-bfp-gptq`, assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks en el propio repo: BENCHMARKS.md (referenciado en la model card)
- Manifiesto y checksums: MANIFEST (referenciado en la model card)
- Licencia NOTICE: NOTICE (referenciado en la model card)
