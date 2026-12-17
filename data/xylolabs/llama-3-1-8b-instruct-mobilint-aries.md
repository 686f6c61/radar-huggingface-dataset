# Xylolabs/Llama-3.1-8B-Instruct-Mobilint-ARIES

## Resumen

Llama-3.1-8B-Instruct-Mobilint-ARIES es una versión cuantizada y empaquetada del modelo meta-llama/Llama-3.1-8B-Instruct, preparada por Xylolabs Inc. para ejecutarse sobre aceleradores NPU de Mobilint (familia ARIES / MLA100). El repositorio distribuye bundles en formato propietario `.mxqpack`, compilados con `aries-open-compiler` y ejecutables mediante `aries-open-runtime` sobre el driver `aries-open-driver`.

El interés de esta ficha no reside en un modelo nuevo, sino en el proceso de cuantización y despliegue en hardware NPU: se ofrecen dos variantes (W8A16 en la raíz y W8A8 en el subdirectorio `w8a8/`), ambas de 8,60 GB y con un footprint de 7.199 MiB de DRAM en la NPU. La variante W8A16 reduce la divergencia KL 36 veces respecto a W8A8 con el mismo consumo de memoria, mientras que W8A8 mejora ligeramente la decodificación (+2,7 %).

El modelo hereda las capacidades del Llama 3.1 8B Instruct original (generación de texto, razonamiento, código, tool calling y contexto de 128.000 tokens), pero queda restringido al ecosistema de runtime y hardware de Xylolabs/Mobilint. Es relevante para equipos que evalúan inferencia en NPU de bajo consumo (24 W medidos en carga) frente a GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado para NPU Mobilint ARIES (MLA100) |
| Parametros totales | 8B (modelo base Llama-3.1-8B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no se detalla en la model card del bundle) |
| Tipos de cuantizacion | W8A16 (bundle raíz) y W8A8 (subdirectorio `w8a8/`), en formato `.mxqpack` |
| Idiomas soportados | Inglés (en), coreano (ko), multilingüe |
| Licencia | Llama 3.1 Community License Agreement + Acceptable Use Policy |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint/Xylolabs); no se distribuyen safetensors ni GGUF |
| Tamano del repo | 17,2 GB |
| Tamano por bundle | 8,60 GB (ambas variantes) |
| DRAM en NPU | 7.199 MiB por bundle |
| Libreria / runtime | `mobilint`; requiere `aries-open-runtime >= ee28b29`, `aries-open-driver a1bfa28`, compilador `aries-open-compiler 09a322d` |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B Instruct de Meta: un transformer decoder-only de 8.000 millones de parámetros con atención por grupos (GQA), RoPE y ventana de contexto de 128.000 tokens. No se ha reentrenado ni ajustado con datos nuevos: el repositorio es una cuantización post-entrenamiento del checkpoint `0e9e39f249` de `meta-llama/Llama-3.1-8B-Instruct`.

La innovación técnica del bundle es el pipeline de cuantización y compilación para NPU: los pesos se convierten a W8A16 o W8A8 y se empaquetan en `.mxqpack` mediante `aries-open-compiler`, con un grafo compilado para el acelerador MLA100 (4 cores locales). Según la model card, la variante W8A16 mantiene una divergencia KL de 0,0008 (0,0010 en ejecución real) y un top-1 del 98,73 % frente a BF16 sobre 2.048 tokens de WikiText-2, mientras que W8A8 presenta KL 0,0289 y top-1 91,94 %. No se documenta en la información disponible si hubo calibración específica, dataset de calibración ni técnicas adicionales (GPTQ, AWQ, etc.), aunque el nombre del repositorio de assets (`tensix-bfp-gptq`) sugiere el uso de GPTQ.

## Capacidades

- Generación de texto en inglés, coreano y otros idiomas multilingües (heredadas del modelo base).
- Razonamiento, matemáticas y generación de código (capacidades del Llama 3.1 8B Instruct original).
- Soporte de tool calling / function calling según la plantilla de chat de Llama 3.1.
- Capacidad de agentes y razonamiento multi-paso (heredada del modelo base).
- Modo chat con plantilla de Llama 3.1 (fecha por defecto `26 Jul 2024` según la model card).
- Ejecución en NPU Mobilint MLA100 con decodificación greedy en las pruebas publicadas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Inferencia en edge con NPU de bajo consumo: despliegue de un asistente de texto en un servidor con tarjeta MLA100 PCIe 4.0 x8, donde el consumo medido es de 24 W y 3,4 J/token, adecuado para entornos con restricciones térmicas o eléctricas.
- Evaluación de cuantización W8A16 frente a W8A8: comparar la calidad (KL 0,0008 vs 0,0289) y el throughput (6,97 vs 7,15 tok/s) para decidir el compromiso calidad/latencia en producción.
- Chatbot multilingüe inglés-coreano: el modelo declara soporte de `en` y `ko`, útil para atención al cliente en mercados coreanos con contexto largo heredado de Llama 3.1.
- Generación de código asistida en entornos aislados: al ejecutarse sobre runtime local sin dependencia de GPU, puede integrarse en pipelines de CI/CD con hardware NPU dedicado.
- Procesamiento de documentos largos: la ventana de 128.000 tokens del modelo base permite resumir o extraer información de contratos y manuales, siempre que el runtime soporte dicha longitud (no verificada en la model card del bundle).
- Benchmarking de compiladores NPU: usar los bundles como referencia para validar versiones de `aries-open-compiler` y `aries-open-runtime` comparando telemetría (duty cycle 93 %, potencia, J/token).
- Prototipado de agentes con tool calling en hardware dedicado: aprovechar la plantilla de chat de Llama 3.1 para orquestar llamadas a funciones en un entorno NPU.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos sobre 2.048 tokens de WikiText-2 y en tarjeta MLA100 PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5-5200, Ubuntu 26.04.1, 4 cores, greedy `tg128`):

| Bundle | Precisión | Calidad (KL / top-1 / QA) | `pp74` | `tg128` | Duty NPU | Potencia | Energía |
|---|---|---|---|---|---|---|---|
| `llama31_8b_w8a16_4core.mxqpack` | W8A16 | KL 0,0008 (0,0010 live), top-1 98,73 %, 8/8 QA | 9.593 ms | 6,97 tok/s | 93,3 % | 23,88 W | 3,428 J/tok |
| `w8a8/llama31_8b_w8a8_4core.mxqpack` | W8A8 | KL 0,0289, top-1 91,94 %, 8/8 QA | 9.402 ms | 7,15 tok/s | 93,5 % | 24,24 W | 3,388 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas se limitan a divergencia KL, top-1 y QA sobre WikiText-2 frente a BF16.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint MLA100 en tarjeta PCIe 4.0 x8, con firmware 1.2.8 y dispositivo `/dev/aries0`.
- DRAM en NPU: 7.199 MiB por bundle (8,60 GB en disco).
- No cabe en GPU consumer convencional: el formato `.mxqpack` está compilado para la NPU MLA100 y no es ejecutable en CUDA, ROCm ni CPU.
- Software requerido: `aries-open-driver` (commit `a1bfa28`), `aries-open-runtime >= ee28b29` y `aries-open-compiler` (`09a322d`).
- Host de referencia: AMD Ryzen 5 9600X (6C/12T), placa B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS.
- Throughput medido: 6,97 tok/s (W8A16) y 7,15 tok/s (W8A8) en decodificación greedy con 4 cores; `pp74` en torno a 9,4-9,6 s.
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI); el único runtime soportado es `aries-rt`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Mobilint-ARIES (W8A16) | 8B | 128.000 (heredado) | `.mxqpack` | NPU MLA100 | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B | 128.000 | safetensors | GPU/CPU | Llama 3.1 Community |
| Llama-3.1-8B-Instruct cuantizado en GGUF (p. ej. Q8_0) | 8B | 128.000 | GGUF | CPU/GPU consumer | Llama 3.1 Community |

La diferencia principal frente a las alternativas es el hardware y el formato: el bundle de Xylolabs solo se ejecuta en NPU MLA100, mientras que el modelo original y sus cuantizaciones GGUF son portables a GPU y CPU. No se dispone de datos comparativos de rendimiento frente a otras cuantizaciones en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware Mobilint MLA100 y del stack `aries-open-*`; no es portable a GPU ni CPU.
- Formato propietario `.mxqpack`: no compatible con herramientas estándar (vLLM, llama.cpp, Ollama, TGI).
- La cuantización W8A8 degrada notablemente la calidad frente a BF16 (KL 0,0289, top-1 91,94 %); W8A16 es la opción recomendada por calidad.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para este bundle; la evaluación se limita a WikiText-2.
- El modelo base puede alucinar y presenta sesgos conocidos de Llama 3.1; la cuantización puede amplificarlos.
- Licencia Llama 3.1 Community: restricciones de uso comercial (límite de 700 millones de usuarios mensuales), obligación de atribución "Built with Llama" y cumplimiento de la Acceptable Use Policy.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint.
- El repositorio no registra descargas ni "likes" en el momento de la consulta, lo que indica poca validación comunitaria.
- La longitud de contexto de 128.000 tokens es la del modelo base; no se confirma en la model card del bundle que el runtime NPU soporte esa ventana completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Benchmarks cruzados NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del bundle: BENCHMARKS.md (referenciado en la model card del repositorio)
