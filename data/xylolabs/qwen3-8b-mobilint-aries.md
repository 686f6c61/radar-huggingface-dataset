# Xylolabs/Qwen3-8B-Mobilint-ARIES

## Resumen

Qwen3-8B-Mobilint-ARIES es un paquete de pesos cuantizados del modelo Qwen/Qwen3-8B (revisión `b968826d9c`), empaquetados en el formato propietario `.mxqpack` para ejecutarse sobre la NPU Mobilint ARIES (MLA100). Lo publica Xylolabs (cuantización y empaquetado a cargo de Jiyong Youn, «hletrd»), un proyecto comunitario independiente sin relación con Mobilint, Inc., titular de las marcas Mobilint y ARIES.

El modelo resuelve un caso muy concreto: llevar un transformer de 8.000 millones de parámetros a aceleración NPU con cuantización de 8 bits, manteniendo una fidelidad muy alta respecto a BF16 (KL de 0,0019 y 98,39 % de coincidencia top-1 en la variante Global8). Se distribuye en tres bundles: W8A16 con ejecución en 8 núcleos, W8A16 en 4 núcleos y W8A8 en 4 núcleos, cada uno de unos 8,86-8,89 GB en disco y 7.265-7.269 MiB de DRAM en la NPU.

Es relevante ahora porque demuestra un flujo completo de compilación y ejecución en NPU con `aries-open-compiler`, `aries-open-runtime` y `aries-open-driver`, publicado en diciembre de 2026 junto con métricas reproducibles de rendimiento y energía en un MLA100 real (7,69 tok/s en `tg128`, 95,3 % de ocupación de NPU, 3,250 J/tok).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-8B; cuantizacion e inferencia compiladas para NPU MLA100 (formato `.mxqpack`) |
| Parametros totales | 8B (herencia del modelo base Qwen/Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen/Qwen3-8B, no se especifica en el repo) |
| Tipos de cuantizacion | W8A16 (bundles `qwen3_8b_w8a16o16_global8_m64_h4.mxqpack` y `qwen3_8b_w8a16_4core.mxqpack`), W8A8 (`w8a8/qwen3_8b_w8a8_4core.mxqpack`) |
| Idiomas soportados | Ingles, coreano y multilingue (etiquetas; soporte del modelo base Qwen3-8B) |
| Licencia | Apache 2.0 (licencia propia del modelo; las marcas Mobilint y ARIES pertenecen a Mobilint, Inc.) |
| Formato de pesos | `.mxqpack` (Mobilint ARIES), repo de 26,6 GB; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

No hay entrenamiento propio: es una cuantizacion y empaquetado del checkpoint Qwen/Qwen3-8B (`b968826d9c`) mediante `aries-open-compiler`, con bundles generados para el runtime `aries-open-runtime` y el driver `aries-open-driver`. La variante Global8 W8A16 se compilo con el codigo fuente del 20 de diciembre de 2026 (publicado en `v0.1.1`); los otros dos bundles corresponden a `v0.1.0`.

El detalle técnico distintivo es la estrategia de ejecución por núcleos: el bundle Global8 se reparte en los 8 núcleos de la NPU con un prefill por lotes de 64 filas, mientras que los bundles de 4 núcleos usan un grupo local de 4 núcleos y hacen el prefill token a token, lo que explica la diferencia de latencia de prefill (801 ms en `pp128` frente a 6.647 ms en `pp51`). No se documentan datos de entrenamiento, composición del corpus ni etapas de RLHF/DPO, ya que el proceso corresponde al modelo base, no a esta ficha.

## Capacidades

- Generacion de texto autoregresiva, en modo greedy (las mediciones se hacen con `tg128` y decodificacion greedy).
- Razonamiento y matematicas heredados de Qwen3-8B (no se detalla en el repo; se recomienda verificar con el modelo base).
- Generacion de codigo heredada del modelo base.
- Modo conversacional mediante distribucion ChatML integrada en el runtime (`--chat` y `--prompt` en `aries-rt`).
- Soporte multilingue, con mejoras explicitas en el tokenizador de `aries-rt` v0.1.5 para tailandes, hindi y escrituras similares (v0.1.5 como minimo).
- Ejecución sobre NPU con `aries-rt`, incluyendo prefill por lotes de 64 filas en la variante Global8.
- No se documenta tool calling, function calling, agentes, multitudes de muestreo, vision, audio ni modo «thinking» especifico en la informacion proporcionada.

## Casos de uso

- Servicio de chat de baja latencia en CPU+NPU: el bundle Global8 ofrece 7,69 tok/s en `tg128` con 25,00 W de consumo y 3,250 J/tok medidos en la NPU, Util para despliegues embebidos con presupuesto energetico acotado.
- Asistente local de redaccion y resumen en ingles coreano y otros idiomas: usa el rol conversacional del runtime con `--chat` y el contexto heredado de Qwen3-8B.
- Inferencia en estaciones trabajo pequenas: combina un procesador de escritorio (se midio con Ryzen 5 9600X, 64 GB de DDR5-5200) con una NPU MLA100 conectada por PCIe 4.0 x8, sin GPU dedicada.
- Evaluacion de calidad por cuantizacion en entornos de investigacion: los tres bundles permiten comparar compensaciones (Global8 W8A16 frente a 4-core W8A16 frente a W8A8) con metricas KL y top-1.
- Generacion de codigo asistida en IDE local: el modelo base Qwen3-8B aporta capacidades de programacion y la NPU mantiene baja ocupacion de CPU.
- Procesamiento por lotes de textos cortos en el borde: los bundles W8A16 de 4 nucleos consumen 7,265 MiB de DRAM y empiezan a operar con 90 % o mas de ocupacion de NPU.
- Integracion en pipelines que requieran repetibilidad exacta: el uso de decodificacion greedy con `--max-tokens` acotado da salidas deterministas para validacion.

## Benchmarks y rendimiento

| Bundle | Precision | Tamano | DRAM NPU | Calidad | MLA100 (prefill / tg128) |
|---|---|---:|---:|---|---|
| `qwen3_8b_w8a16o16_global8_m64_h4.mxqpack` | W8A16, Global8 | 8,89 GB | 7.269 MiB | KL 0,0019 (0,0021 en vivo), top-1 98,39 %, MMLU 71,2 % | pp128 801 ms / 7,69 tok/s, 95,3 % NPU, 25,00 W, 3,250 J/tok |
| `qwen3_8b_w8a16_4core.mxqpack` | W8A16, 4 nucleos | 8,86 GB | 7.265 MiB | KL 0,0013 (0,0017 en vivo), top-1 98,73 %, 8/8 QA | pp51 6.647 ms / 6,88 tok/s, 93,8 % NPU |
| `w8a8/qwen3_8b_w8a8_4core.mxqpack` | W8A8, 4 nucleos | 8,86 GB | 7.265 MiB | KL 0,0275, top-1 89,89 %, 8/8 QA | pp51 6.509 ms / 7,02 tok/s, 93,6 % NPU |

Las mediciones se tomaron frente a BF16 sobre 2.048 tokens de WikiText-2, con MLA100 (PCIe 4.0 x8 y firmware 1.2.8) en una maquina con Ryzen 5 9600X 6C/12T, placa B850, 64 GB DDR5-5200 y Ubuntu 26.04.1 LTS. En el repositorio se incluyen `BENCHMARKS.md`, `accuracy-by-size.csv` y graficas de KL media y acuerdo top-1 por tamano de archivo. El resto de benchmarks (HumanEval, GSM8K y similares) no se han publicado con los datos disponibles.

## Requisitos de hardware

- NPU dedicada Mobilint ARIES MLA100, acceso a traves de `/dev/aries0` con `aries-open-driver` y `aries-rt` (runtime v0.1.5 o posterior).
- Interfaz PCIe 4.0 x8; firmware de NPU 1.2.8 en las mediciones publicadas.
- DRAM de NPU: 7.269 MiB para el bundle Global8 y 7.265 MiB para los bundles de 4 nucleos.
- Alamacenamiento: 8,86-8,89 GB por bundle; el repositorio completo ocupa 26,6 GB.
- CPU y memoria de sistema de la maquina anfitriona; la referencia publicada es Ryzen 5 9600X (6 nucleos, 12 hilos), placa B850, 64 GB DDR5-5200 y Ubuntu 26.04.1 LTS.
- No soporta GPUs NVIDIA ni AMD: el formato `.mxqpack` y el runtime `aries-rt` son especificos de la NPU ARIES; no hay opcion llama.cpp, vLLM, Ollama ni TGI documentada.
- Rendimiento publicado: 7,69 tok/s en `tg128` con la variante Global8 (95,3 % de ocupacion de NPU, 25,00 W, 3,250 J/tok) y 6,88-7,02 tok/s en `tg128` con las variantes de 4 nucleos.
- Latencia de prefill: 801 ms para `pp128` con Global8 frente a unos 6,5-6,6 s para `pp51` con los bundles de 4 nucleos.
- Comandos de ejemplo: `hf download Xylolabs/Qwen3-8B-Mobilint-ARIES --local-dir qwen3-8b-aries` y `aries-rt pack-llm <archivo>.mxqpack --chat --prompt "..." --max-tokens 32`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware | Rendimiento |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Mobilint-ARIES (este) | 8B | No disponible | `.mxqpack` | Apache 2.0 | NPU ARIES MLA100 | 7,69 tok/s (tg128, Global8), KL 0,0019 |
| Qwen/Qwen3-8B (modelo base) | 8B | No disponible en esta ficha | safetensors | Apache 2.0 | GPU/CPU | Requiere cuantizacion para NPU; no hay metricas comparables aqui |
| Otras cuantizaciones de Qwen3-8B (GGUF, AWQ, GPTQ) | 8B | No disponible | GGUF, safetensors | Apache 2.0 | llama.cpp, vLLM, GPUs | No disponible; no compatibles con runtime ARIES |

No se ha publicado una comparativa directa con otras cuantizaciones de Qwen3-8B en el repositorio; las cifras de calidad (KL 0,0013-0,0275) estan referidas a BF16 del modelo base.

## Limitaciones y advertencias

- Es un artefacto de ejecución propietario: solo se usa con `aries-open-driver`, `aries-open-runtime` y `aries-rt`; no es portable a GPUs ni a otros runtimes.
- Requisito de version estricto: `aries-rt` v0.1.5 o posterior; las versiones anteriores tokenizan mal tailandes, hindi y escrituras similares. Los bundles de 4 nucleos exigen v0.1.4 o posterior y fallan al cargar en versiones antiguas con un error de 56 MiB de DDR por banco.
- El proyecto es comunitario independiente; no hay soporte oficial de Mobilint, Inc. y el uso de las marcas mobilint y ARIES esta sujeto a los derechos del titular.
- El repositorio registra 0 descargas y 0 likes en la fecha de consulta, por lo que no existe validacion externa.
- Los benchmarks se miden con decodificacion greedy sobre 2.048 tokens de WikiText-2 y un conjunto de 8 preguntas QA; no cubren tareas de razonamiento, codigo ni multilingue.
- Riesgo de alucinacion heredado del modelo base Qwen3-8B; el modo de razonamiento interno de Qwen3 no se documenta en este empaquetado.
- No se documentan longitud de contexto efectiva, sesgos conocidos ni evaluaciones de seguridad del bundle cuantizado.
- La licencia Apache 2.0 permite uso comercial, pero el uso de marcas y componentes propietarios de Mobilint puede conllevar condiciones adicionales no detalladas en el repo.
- Solo se documentan idiomas ingles, coreano y multilingue; la degradacion por cuantizacion en idiomas menos representados no ha sido evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Mobilint-ARIES
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del compilador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks dentro del repo: https://huggingface.co/Xylolabs/Qwen3-8B-Mobilint-ARIES/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-Mobilint-ARIES/blob/main/accuracy-by-size.csv
- Aviso legal del repo: https://huggingface.co/Xylolabs/Qwen3-8B-Mobilint-ARIES/blob/main/NOTICE
