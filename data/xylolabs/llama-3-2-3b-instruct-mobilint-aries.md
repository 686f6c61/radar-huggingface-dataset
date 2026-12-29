# Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES

## Resumen

Llama-3.2-3B-Instruct-Mobilint-ARIES es un paquete de pesos cuantizados del modelo meta-llama/Llama-3.2-3B-Instruct, preparado por Xylolabs Inc. en formato `.mxqpack` para su ejecución en la NPU Mobilint ARIES (MLA100). No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: el modelo base de Meta (3.000 millones de parámetros, arquitectura transformer densa con GQA y 128.000 tokens de contexto) reempaquetado en precisión W8A16 para un acelerador de hardware específico.

La relevancia de esta ficha radica en que representa un caso concreto de cuantización orientada a hardware no-GPU: dos bundles (`global8` para 8 núcleos y `4core` para 4 núcleos) que ocupan aproximadamente 4 GB en disco y 3.099 MiB de DRAM de la NPU, con una degradación de calidad muy reducida (KL de 0,0009 frente al BF16 y acuerdo top-1 del 98,24 %–98,44 %). El paquete incluye métricas de latencia, consumo energético (24,79 W, 1,411 J/token) y throughput (17,55 tokens/s con `tg128`) medidas sobre la NPU MLA100.

El modelo conserva las capacidades del Llama-3.2-3B-Instruct original: generación de texto, razonamiento, código, seguimiento de instrucciones y conversación multi-turno, con soporte de tool calling. La distribución se enmarca en la licencia Llama 3.2 Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (arquitectura del Llama-3.2-3B-Instruct base); empaquetado para NPU Mobilint ARIES (MLA100) en formato `.mxqpack` |
| Parametros totales | 3.000 millones (3B, segun el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base); el empaquetado limita la ventana efectiva al lanzar `--max-tokens` |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones FP16); dos variantes: `global8` y `4core` |
| Idiomas soportados | Ingles, coreano y multilingue (segun etiquetas del autor; el modelo base soporta oficialmente ocho idiomas) |
| Licencia | Llama 3.2 Community License Agreement (con Acceptable Use Policy) |
| Formato de pesos | `.mxqpack` (bundle propietario de Mobilint ARIES; no soporta safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Llama-3.2-3B-Instruct, un transformer denso de 3.000 millones de parámetros con Grouped-Query Attention, entrenado por Meta con datos multilingües y ajustado con instrucciones (SFT) y optimización por preferencias (RLHF). Xylolabs no ha reentrenado el modelo: ha aplicado un proceso de cuantización a INT8 de pesos con calibración (los tags mencionan una metodología tipo GPTQ con aritmética de bloque flotante, `tensix-bfp-gptq`) y ha empaquetado los tensores en un formato binario optimizado para el compilador `mblt-open-compiler` y la NPU MLA100.

La innovación técnica está en el empaquetado: el archivo `global8` utiliza prefilling por lotes de 64 filas sobre los 8 núcleos de la NPU, mientras que el archivo `4core` hace prefilling token a token y está pensado para configuraciones de menor paralelismo. Las métricas de fidelidad indican que la cuantización introduce una divergencia mínima respecto a la versión BF16: KL media de 0,0009 (0,0009 en `global8`, 0,0010 en `4core`) y una coincidencia top-1 del 98,24 % y 98,44 % respectivamente, evaluadas con 2.048 tokens de WikiText-2 y decodificación greedy.

## Capacidades

- Generación de texto en ingles, coreano y otros idiomas multilingues.
- Seguimiento de instrucciones y conversación multi-turno con plantilla de chat (`--chat`).
- Razonamiento y resolución de problemas de dificultad media-alta propia del modelo base 3B.
- Generación de código y explicaciones técnicas.
- Tool calling y function calling heredados del modelo base Instruct (con las limitaciones inherentes a un modelo de 3B).
- Ejecución de agentes de un solo paso mediante la plantilla de chat; el razonamiento multi-paso encadenado no está validado específicamente en el empaquetado.
- Multilingüismo limitado: el runtime anterior a `v0.1.5` tokeniza de forma incorrecta tailandés, hindi y escrituras similares, según advierte la model card.
- No incluye visión, audio ni modo de razonamiento explícito (etiquetas think): es un modelo de texto puro.

## Casos de uso

- Asistente de chat embebido en dispositivos edge con NPU ARIES: el paquete ocupa 4,05 GB y 3.099 MiB de DRAM de la NPU, lo que permite ejecutar un modelo Instruct de 3B localmente sin GPU, con latencias de 349 ms para un prefill de 128 tokens (pp128) y 17,55 tokens/s de decodificación en `global8`.
- Clasificación y extracción de información en entornos aislados: el modelo puede procesar pueds con prompts cortos de forma determinista (decodificación greedy), útil para pipelines de extracción de campos en documentos con presupuesto energético de 24,79 W de consumo y 1,411 J/token.
- Autocompletado y resumen offline en electrodomésticos, vehículos o equipos industriales con NPU ARIES y 4 GB de RAM dedicada, donde un modelo en la nube no es viable por latencia o privacidad.
- Prototipado de agentes de tool calling en hardware dedicado: usando el modo `--chat` y el prompt de integración para agentes de la model card, se puede probar un flujo de un paso (p.ej. consultar una API de cálculo de tipo de cambio) antes de portarlo a producción.
- Generación de código asistida en el propio dispositivo para autocompletar funciones cortas (hasta unas pocas docenas de líneas), dado que el modelo base 3B maneja sintaxis sencilla y patrones comunes, aunque con precisión inferior a modelos de 7B o más.
- Evaluación comparativa de cuantización en hardware: sirve como referencia de fidelidad W8A16 frente a BF16 (KL 0,0009, top-1 98,24 %) para ingenieros que miden el impacto de cuantizar modelos pequeños.
- Chat de soporte multilingüe en inglés y coreano: el modelo base cubre ambos idiomas y el empaquetado conserva la calidad (MMLU 62,2 % en el benchmark reportado).

## Benchmarks y rendimiento

Datos publicados en la model card para el bundle `global8` (W8A16, MLA100, firmware 1.2.8, decodificación greedy, 128 tokens de generación):

| Metrica | global8 | 4core |
|---|---|---|
| Tamano en disco | 4,05 GB | 4,03 GB |
| DRAM NPU | 3.099 MiB | 3.094 MiB |
| Fidelidad vs BF16 (KL media, WikiText-2) | 0,0009 | 0,0009 |
| Coincidencia top-1 | 98,24 % | 98,44 % |
| MMLU | 62,2 % | no disponible |
| Prefill pp128 | 349 ms | 4.292 ms (pp74) |
| Throughput tg128 | 17,55 tok/s | 14,55 tok/s |
| Uso de NPU | 93,6 % | 90,8 % |
| Consumo | 24,79 W | no disponible |
| Eficiencia | 1,411 J/tok | no disponible |

No se han publicado en la información disponible benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K) más allá del MMLU del modelo base reportado por el autor del paquete.

## Requisitos de hardware

- NPU Mobilint ARIES (MLA100) con `aries-open-driver` v0.1.5+ y `aries-rt` v0.1.5+ para el archivo `global8`; `aries-rt` v0.5.0+ (o xyloNPU v0.2.3+) para el archivo `4core`.
- El archivo `global8` requiere los 8 núcleos de la NPU (prefill por lotes de 64 filas).
- El archivo `4core` funciona en configuraciones de 4 núcleos (prefill token a token).
- DRAM de NPU: 3.099 MiB (global8) o 3.094 MiB (4core).
- No cabe en GPU de consumo ni CUDA: el formato `.mxqpack` no es compatible con vLLM, llama.cpp, Ollama ni TGI, y no existen versiones GGUF o safetensors en este repositorio.
- Despliegue: `hf download` del bundle y ejecución con `aries-rt pack-llm` (comando de ejemplo en la model card). El entorno de integración es `XylolabsInc/mblt-open-suite`.
- Latencia y throughput medidos en MLA100 con firmware 1.2.8: 349 ms de prefill para 128 tokens y 17,55 tok/s de decodificación en el archivo `global8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Mobilint-ARIES | 3B | 128k (base) | `.mxqpack` (W8A16) | Llama 3.2 Community | NPU ARIES MLA100 |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k | safetensors (BF16) | Llama 3.2 Community | GPU / CPU |
| Version GGUF de Llama-3.2-3B-Instruct (p.ej. Q4_K_M) | 3B | 128k | GGUF | Llama 3.2 Community | CPU con llama.cpp / Ollama |
| Un modelo 3B en formato safetensors para GPU (p.ej. Qwen2.5-3B-Instruct) | 3B | 128k | safetensors | Apache 2.0 | GPU CUDA |

El paquete de Xylolabs no aporta mejor calidad que el modelo base: la cuantización introduce una degradación mínima (KL 0,0009, top-1 98,24 %). Su ventaja es el despliegue en NPU ARIES con告诫 energético y latencia medidos; su desventaja, la ausencia total de portabilidad a GPU o CPU.

## Limitaciones y advertencias

- Es un artefacto exclusivo para NPU Mobilint ARIES (MLA100) en formato `.mxqpack`; no se puede cargar en `transformers`, vLLM, llama.cpp ni Ollama.
- Licencia Llama 3.2 Community: restricciones de uso comercial (aceptación obligatoria de la licencia y de la Acceptable Use Policy de Meta; no se puede usar para fines prohibidos ni para entrenar modelos competidores de forma derivada sin cumplir condiciones).
- Modelo base de 3B: capacidad de razonamiento limitada, riesgo de alucinación en preguntas factuales y precisión de código/media inferior a modelos de 7B o 14B.
- Ventana de contexto nominal de 128.000 tokens, pero el rendimiento y la gestión de memoria en NPU no están validados para contextos largos en la información proporcionada.
- Idiomas: ingreso y coreano avalados; el runtime anterior a v0.1.5 tokeniza tailandés, hindi y escrituras similares de forma incorrecta.
- El paquete `4core` prefills token a token, con un coste de latencia muy superior (4.292 ms para pp74 frente a 349 ms para pp128 en `global8`).
- Proyecto comunitario no afiliado ni patrocinado por Mobilint, Inc.; el soporte y las actualizaciones dependen de Xylolabs.
- Reconstruido el 2026-12-28: las descargas anteriores siguen funcionando, pero el archivo `4core` nuevo requiere runtime actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mobilint-aries/
- Repositorio del runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio de benchmarking: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del compilador/empaquetador: https://github.com/XylolabsInc/mblt-open-suite
- Repositorio de cuantizacion: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg (imagen de marca; repositorio `tensix-bfp-gptq`)
- Licencia: LICENSE.txt y USE_POLICY.md en el repositorio del modelo
- NOTICE: archivo NOTICE en el repositorio del modelo
