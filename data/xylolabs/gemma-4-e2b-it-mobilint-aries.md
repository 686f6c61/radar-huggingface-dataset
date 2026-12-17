# Xylolabs/gemma-4-E2B-it-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-E2B-it-Mobilint-ARIES` es un paquete de pesos cuantizados y compilados del modelo `google/gemma-4-E2B-it` de Google, distribuido por Xylolabs en formato `.mxqpack` para su ejecución sobre la NPU Mobilint ARIES (MLA100). No es un modelo entrenado desde cero: es una conversión del checkpoint base (commit `4adf15748d`) al stack propietario de Mobilint, compilada con `aries-open-compiler` y ejecutable mediante `aries-open-runtime`.

La conversión conserva únicamente el decodificador de texto: las torres de visión y audio del modelo original han sido omitidas, de modo que el paquete resultante es un modelo de generación de texto puro. Se ofrecen tres variantes de precisión (W8A16, W8A8 y W4A8 mixto) con tamaños entre 4,55 GB y 5,14 GB y requisitos de DRAM en NPU de 1,62 a 2,17 GiB.

Su relevancia es acotada pero concreta: permite desplegar un modelo Gemma 4 de 2B efectivos en hardware de borde con acelerador NPU, con métricas de calidad frente a BF16 (KL divergencia y top-1) y medidas de consumo energético en silicio real (en torno a 21 W y 1,05-1,27 J/token). El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base Gemma 4 E2B; decodificador de texto, torres de visión y audio omitidas) |
| Parametros totales | No disponible (la nomenclatura E2B del modelo base sugiere 2B efectivos, no confirmado en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16, W8A8 y W4A8 mixto (formatos `.mxqpack` compilados para NPU) |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (paquete compilado para Mobilint ARIES / MLA100); no se distribuyen safetensors ni GGUF |
| Tamano del repo | 20,4 GB |
| Tamano por variante | W8A16: 5,14 GB; W8A8: 5,14 GB; W4A8: 4,55 GB |
| DRAM en NPU | W8A16/W8A8: 2,17 GiB; W4A8: 1,62 GiB |
| Modelo base | google/gemma-4-E2B-it (commit 4adf15748d) |
| Libreria | mobilint |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El paquete es una cuantizacion post-entrenamiento del checkpoint `google/gemma-4-E2B-it`. El autor no documenta en la model card detalles de la arquitectura interna del modelo base (tipo de atencion, número de capas, dimensiones, mecanismo MoE o denso) ni del proceso de entrenamiento original (tokens, composición del dataset, RLHF/DPO). Tampoco se indica el método exacto de cuantizacion más allá de las precisiones de pesos y activaciones (W8A16, W8A8, W4A8 mixto); el repositorio de referencia del autor se llama `tensix-bfp-gptq`, lo que sugiere una pipeline basada en GPTQ, pero esto no se afirma explícitamente en la model card.

La innovación técnica relevante es la cadena de compilación para NPU: los pesos se compilan con `aries-open-compiler` (commit `09a322d` para W8A16 y `277c94f` para W8A8/W4A8) y se ejecutan con `aries-open-runtime` (versión mínima `ee28b29`) sobre el driver `aries-open-driver` (`a1bfa28`). Las métricas de calidad se midieron sobre 2.048 tokens de WikiText-2 (fragmentos de 512 tokens con prefijo `<bos>`), comparando frente a BF16, y las de rendimiento en una tarjeta MLA100 PCIe 4.0 x8 real con firmware 1.2.8, CPU AMD Ryzen 5 9600X, placa AMD B850, 64 GB DDR5-5200 y Ubuntu 26.04.1 LTS, con un grupo local de 4 núcleos y decodificación greedy (`tg128`).

## Capacidades

- Generacion de texto en ingles, coreano y otros idiomas (etiqueta `multilingual`).
- Razonamiento y respuesta a preguntas: la model card reporta `8/8` en una prueba de QA para las tres variantes.
- Conversacion con modo chat: el runtime expone el flag `--chat` y permite fijar `--max-tokens`.
- Generacion de codigo y matematicas: no documentado especificamente en la informacion disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Vision y audio: no disponibles; las torres correspondientes del modelo base fueron omitidas en la conversion.
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso

- Inferencia de texto en dispositivos de borde con NPU: el paquete esta compilado para la MLA100 y consume entre 1,62 y 2,17 GiB de DRAM en la NPU, lo que permite ejecutar un modelo de 2B efectivos en equipos con acelerador dedicado y presupuesto energetico limitado (medido en torno a 21 W).
- Asistentes conversacionales locales en ingles y coreano: el runtime soporta modo chat con control de tokens maximos, adecuado para aplicaciones de asistencia en escritorio o terminal con requisitos de privacidad.
- Clasificacion y respuesta a preguntas de dominio acotado: la variante W8A16 mantiene un top-1 del 95,36% frente a BF16 y una divergencia KL de 0,0154, lo que la hace la opcion preferida cuando la fidelidad al modelo original es prioritaria.
- Despliegue con restricciones de memoria: la variante W4A8 reduce el paquete a 4,55 GB y la DRAM en NPU a 1,62 GiB (un 25% menos), a cambio de un top-1 del 81,59% y KL de 0,2201; util en entornos donde la memoria es el cuello de botella y se tolera cierta perdida de calidad.
- Evaluacion y prototipado de hardware NPU: el repositorio incluye datos comparativos entre NPU (`npu-benchmarks`) y metricas de energia por token, utiles para caracterizar el acelerador antes de decidir un despliegue.
- Generacion de texto por lotes en local con bajo consumo: el rendimiento medido de 16,88-19,88 tok/s con 1,055-1,270 J/token permite estimar coste energetico en cargas continuas de generacion.

## Benchmarks y rendimiento

Metricas publicadas en la model card. Calidad medida frente a BF16 sobre 2.048 tokens de WikiText-2; rendimiento medido en una MLA100 real con decodificacion greedy `tg128`.

| Variante | Precision | Tamano | DRAM NPU | KL (vs BF16) | Top-1 | QA | Tok/s | Potencia | Energia |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `w8a16/gemma4_e2b_w8a16o16_4core.mxqpack` | W8A16 | 5,14 GB | 2,17 GiB | 0,0154 | 95,36% | 8/8 | 16,88 | 21,28 W | 1,261 J/tok |
| `gemma4_e2b_w8a8_4core.mxqpack` | W8A8 | 5,14 GB | 2,17 GiB | 0,0291 | 92,48% | 8/8 | 17,21 | 21,86 W | 1,270 J/tok |
| `w4a8/gemma4_e2b_w4a8_4core.mxqpack` | W4A8 mixto | 4,55 GB | 1,62 GiB | 0,2201 | 81,59% | 8/8 | 19,88 | 20,98 W | 1,055 J/tok |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. La model card remite a `BENCHMARKS.md` para metricas detalladas, KL en silicio real sobre 256 tokens y salidas literales.

## Requisitos de hardware

- Acelerador obligatorio: NPU Mobilint ARIES (MLA100). El paquete `.mxqpack` no es ejecutable en GPU ni CPU con los runtimes habituales.
- DRAM en NPU: 2,17 GiB para W8A16 y W8A8; 1,62 GiB para W4A8.
- Tamano en disco del repo: 20,4 GB (incluye las tres variantes).
- Entorno de referencia medido: tarjeta MLA100 PCIe 4.0 x8, firmware 1.2.8, AMD Ryzen 5 9600X (6C/12T), AMD B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, grupo local de 4 nucleos.
- Software: `aries-open-driver` (`a1bfa28`), `aries-open-runtime` (`>= ee28b29`), compilador `aries-open-compiler` (`09a322d` para W8A16, `277c94f` para W8A8/W4A8).
- No cabe en GPU de consumo: no hay soporte documentado para CUDA, llama.cpp, vLLM, Ollama ni TGI.
- Rendimiento medido: 16,88-19,88 tok/s en decodificacion greedy con 4 nucleos; consumo de 20,98-21,86 W y 1,055-1,270 J por token.
- Despliegue: descarga con `hf download` y ejecucion con `aries-rt pack-llm ... --chat --prompt ... --max-tokens ...` sobre `/dev/aries0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-Mobilint-ARIES (W8A16) | No disponible (base E2B) | No disponible | `.mxqpack` | Apache 2.0 | NPU Mobilint MLA100 | Repo con 0 descargas y 0 likes |
| google/gemma-4-E2B-it (base) | No disponible (base E2B) | No disponible | Pesos originales (safetensors, presumiblemente) | No indicada en la informacion | GPU/CPU con runtimes estandar | Modelo base de referencia |
| Variante W4A8 del mismo paquete | No disponible | No disponible | `.mxqpack` | Apache 2.0 | NPU Mobilint MLA100 | Mismo repo |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de otros fabricantes con cuantizacion para NPU en el mismo rango de tamano, por lo que la comparativa se limita al modelo base y a las variantes del propio paquete.

## Limitaciones y advertencias

- El paquete solo incluye el decodificador de texto: no hay vision ni audio, pese a que el modelo base Gemma 4 E2B pueda soportarlos.
- Dependencia total del hardware Mobilint ARIES (MLA100): no es portable a GPU, CPU ni a otros aceleradores con los runtimes habituales.
- La variante W4A8 degrada notablemente la fidelidad al modelo base (top-1 del 81,59% frente al 95,36% de W8A16; KL 0,2201 frente a 0,0154). No es recomendable cuando la precision importa.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La longitud de contexto no esta indicada; no debe asumirse la del modelo base sin verificarla.
- Los benchmarks de calidad se limitan a 2.048 tokens de WikiText-2 y a una prueba de QA de 8 preguntas; son muestra reducida y no cubren tareas de codigo, matematicas ni multilingue.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 16 de diciembre de 2026: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La licencia Apache 2.0 se declara sobre el paquete derivado; conviene revisar el `NOTICE` y los terminos del modelo base Gemma 4 antes de uso comercial.
- No se especifica el metodo exacto de cuantizacion ni los datos de calibracion, lo que dificulta reproducir el proceso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it (commit `4adf15748de9e1a0097b6274cee9c15836c41c37`)
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Benchmarks entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la pipeline de cuantizacion (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados del paquete: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Aviso legal y marcas: `NOTICE` dentro del repositorio de Hugging Face
