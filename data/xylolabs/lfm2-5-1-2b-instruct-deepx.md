# Xylolabs/LFM2.5-1.2B-Instruct-DEEPX

## Resumen

LFM2.5-1.2B-Instruct-DEEPX es un empaquetado en formato DXNN v9 con cuantización INT8 del modelo LiquidAI/LFM2.5-1.2B-Instruct (revisión `b9d816ab510f`), realizado por Xylolabs para su ejecución sobre la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. No se trata de un modelo entrenado desde cero, sino de una conversión y optimización del modelo base de LiquidAI para hardware específico de borde, con un repositorio de 3,0 GB que incluye el pack de pesos, los grafos compilados y el tokenizador.

El interés de esta ficha radica en que demuestra el patrón de despliegue de un modelo de 1.200 millones de parámetros en una NPU de bajo consumo: el pack ocupa 1,10 GiB de memoria en la NPU, alcanza 27,68 tokens por segundo en decodificación y 318,1 ms hasta el primer token con una ventana de contexto de 512 tokens y 128 tokens de prompt. El modelo base emplea las etiquetas think para modo de razonamiento, por lo que la ficha lo menciona en esas capacidades aunque el fabricante del pack no documenta su comportamiento específico tras la cuantización.

La relevancia actual está en la disponibilidad de un stack completamente abierto y reproducible (instrucciones de instalación y runtime en GitHub) para evaluar el modelo en silicio de borde sin necesidad de GPU. La información publicada es escasa en cuanto a idiomas soportados, tipos de cuantización alternativos y evaluación cualitativa, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2.5-1.2B-Instruct); formato de ejecución: DXNN v9 con cuantización INT8 |
| Parametros totales | 1.200 millones (según el nombre del modelo base); el repositorio de 3,0 GB incluye pack y grafos |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 512 tokens documentados en el benchmark; la longitud máxima del modelo base no está documentada en la model card del pack |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (licencia "other" con `license_name: lfm1.0`); los pesos permanecen bajo la licencia upstream y los cambios de empaquetado se recogen en NOTICE |
| Formato de pesos | Pack DXNN v9 (binarios propietarios de DEEPX) más grafos compilados; tokenizador en JSON |
| Libreria | dxrt |
| Hardware objetivo | NPU DEEPX DX-M1, con `dx-open-runtime` v0.7.2 en Ubuntu 26.04 x86-64 con AVX2/FMA |
| Fecha de creación | 2026-12-14 |
| Última actualización | 2026-12-27 (reinicio de grafos de prompt a 32 filas) |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-1.2B-Instruct, desarrollado por LiquidAI, un transformer de 1.200 millones de parámetros. Esta ficha describe el pack DEEPX: una conversión a grafos DXNN v9 con cuantización INT8 generada con el runtime `dx-open-runtime` para la NPU DX-M1. El repositorio contiene el pack de pesos, los grafos de prefill y decodificación, el tokenizador y ficheros de procedencia (MANIFEST.json, BENCHMARKS.md, LICENSE y NOTICE).

No se documentan en la información disponible los datos de entrenamiento de LFM2.5 (número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento) ni innovaciones técnicas específicas del empaquetado más allá de la cuantización INT8 y la compilación a grafos para DX-M1. El benchmark de fidelidad de cuantización sí aporta evidencia cuantitativa: KL de 0,01501 y top-1 del 93,22 % en WikiText-2, y KL de 0,05048 y top-1 del 95,44 % en el conjunto de chat.

## Capacidades

- Generación de texto y chat instructivo: la model card indica que, para conversación, debe aplicarse la plantilla de chat del modelo antes de codificar los tokens.
- Razonamiento en modo think: el modelo base emplea etiquetas think para activar el modo de razonamiento (no se documenta cómo afecta el pack INT8 a esta capacidad).
- Respuestas correctas en evaluación: 23 de 33 en el conjunto de prueba reportado por el empaquetador.
- Paralelismo de prompt: grafos de prompt de 32 filas (actualización del 27 de diciembre de 2026), además de los de 16 filas.
- Ejecución en NPU con opciones de runtime que incluyen `--prefill`, `--fast`, `--fast-math`, `--spin-us` y `--threads`.
- No se documenta en la información disponible el soporte de tool calling, agentes, visión, audio ni capacidades multilingües específicas.

## Casos de uso

- Despliegue on-device en dispositivos de borde con NPU DEEPX DX-M1: el pack consume 1,10 GiB de memoria en la NPU y ofrece 27,68 tokens/s en decodificación, adecuado para asistentes locales con presupuesto de memoria reducido.
- Prototipado de agentes de bajo consumo: las instrucciones de arranque documentadas permiten que un agente de código lance `dx_open_llm` y obtenga resultados en minutos, sin configurar entornos CUDA.
- Clasificación y respuestas rápidas en flujos de borde: el prefill de 128 tokens en 318,1 ms hasta primer token (425,1 ms con grafos de 16 filas) sirve para tareas con prompts cortos y respuestas de hasta 128 tokens.
- Evaluación comparativa de fidelidad de cuantización: los ficheros BENCHMARKS.md y MANIFEST.json permiten reproducir KL y top-1 frente al modelo base en WikiText-2 y chat, útil para validar pipelines de cuantización INT8.
- Integración en CI para tokenización y pruebas de inferencia: la secuencia de comandos con `tokenizers` y `dx_open_llm` se puede automatizar para detectar regresiones en pack o runtime.
- Despliegue en entornos x86-64 con AVX2/FMA sin GPU: el runtime funciona en Ubuntu 26.04 x86-64 con 6 hilos configurados, lo que encaja en servidores de borde o puertas de enlace industriales.
- Investigación sobre ejecución en NPU: el pack sirve como caso de estudio de transformación de un transformer de 1,2B a grafos DXNN v9 con métricas de latencia y rendimiento publicadas.

## Benchmarks y rendimiento

Mediciones en DX-M1 con contexto de 512 tokens, 128 tokens de prompt y 128 tokens de salida greedy, medianas de cuatro ejecuciones por ancho de grafo, en fecha 27 de diciembre de 2026:

| Metrica | Valor |
|---|---:|
| Primer token | 318,1 ms (425,1 ms con 16 filas) |
| Decodificacion | 27,68 tok/s (36,12 ms por token) |
| Memoria en NPU | 1,10 GiB |
| WikiText-2 KL / top-1 | 0,01501 / 93,22 % |
| Chat KL / top-1 | 0,05048 / 95,44 % |
| Respuestas correctas | 23/33 |
| Primer token en PC de DEEPX (v0.4.3 alpha) | 188 ms (reportado por DEEPX) |

No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1, con 1,10 GiB de memoria de NPU ocupados por el pack.
- CPU anfitriona: Ubuntu 26.04 x86-64 con AVX2/FMA; la configuración de ejemplo usa 6 hilos (`--threads 6`).
- GPU: no se contempla; el pack está compilado para NPU DX-M1 y no hay versiones GGUF ni safetensors en el repositorio.
- Despliegue: `dx-open-runtime` v0.7.2 con `dx_open_llm`; instalación mediante script `install.sh` y descarga del modelo con `hf download` a directorio local.
- Latencia estimada: 318,1 ms hasta primer token y 36,12 ms por token en la configuración de benchmark; las opciones `--fast`, `--fast-math` y `--spin-us 250` influyen en latencia y consumo.
- Memoria del repo: 3,0 GB en disco; no confundir con la memoria de NPU (1,10 GiB).
- No disponible: cobertura de otros modelos de NPU, requisitos de memoria de host (RAM del sistema) y consumo energético.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Instruct-DEEPX | 1,2B (INT8) | 512 tokens (benchmark) | 27,68 tok/s; 318,1 ms TTFT en DX-M1 | lfm1.0 | Repo HF + runtime GitHub |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | No disponible en esta ficha | Modelo base; el pack reporta top-1 93,22 % en WikiText-2 y 95,44 % en chat | lfm1.0 | Hugging Face (upstream) |
| Otros packs DEEPX para DX-M1 | No disponible | No disponible | 188 ms TTFT reportado por DEEPX v0.4.3 alpha en su PC | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la comparación relevante es con el modelo base upstream, del que este pack es una cuantización INT8.

## Limitaciones y advertencias

- Las métricas de fidelidad de cuantización son las únicas disponibles sobre degradación; no hay evaluación multilingüe ni de razonamiento persistente tras el cuantizado.
- El contexto verificado es de 512 tokens en benchmark; no se documenta la longitud máxima real del modelo base en esta ficha y usar ventanas mayores no está respaldado por datos.
- No hay evaluación de sesgos, toxicidad ni tasas de alucinación en la información disponible; al ser INT8, las alucinaciones pueden diferir del modelo base.
- Licencia lfm1.0 bajo upstream LICENSE; el uso comercial está sujeto a los términos de LFM1.0, no confirmados en los datos proporcionados. Los cambios de empaquetado se recogen en NOTICE.
- Trazabilidad limitada: el runtime está en alpha (DEEPX v0.4.3 alpha reporta 188 ms TTFT) y el repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, sin validación externa.
- Dependencias muy específicas de plataforma: Ubuntu 26.04 x86-64, AVX2/FMA, NPU DX-M1 y script de instalación de terceros; no es portable a CUDA ni a macOS.
- El repositorio tiene 3,0 GB, mayor que lo esperable para los únicos pesos cuantizados, por la inclusión de múltiples grafos; planificar el almacenamiento.
- La model card aconseja aplicar la plantilla de chat antes de codificar; omitirla empeora la calidad de las respuestas.
- Marcas: proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Suite abierta: https://github.com/XylolabsInc/dx-open-suite
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-instruct-deepx/
- Repo de referencia del empaquetador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Instalación del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Benchmarks: BENCHMARKS.md (en el repositorio)
- Manifiesto de ficheros: MANIFEST.json (en el repositorio)
