# Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES

## Resumen

Llama-3.2-1B-Instruct-Mobilint-ARIES es un paquete cuantizado del modelo meta-llama/Llama-3.2-1B-Instruct preparado por Xylolabs en formato `.mxqpack` para ejecutarse sobre la NPU Mobilint ARIES (MLA100). No es un modelo nuevo: es una distribucion de pesos optimizada para hardware de inferencia dedicado, con varios bundles que intercambian precision, tamano y velocidad (W8A16, W8A8 y una variante con cabeza de salida de 6 bits).

El repositorio agrupa cinco variantes, todas construidas con el compilador `aries-open-compiler` (Global8 W8A16 v0.1.2, Global8 W8A8 v0.1.1 y el resto v0.1.0), con tamanos de entre 1,72 GB y 1,79 GB y aproximadamente 1,1 a 1,2 GiB de DRAM en la NPU. La variante mas pequena y rapida mantiene una divergencia KL de 0,0011 frente al modelo en BF16 y un 97,66 % de coincidencia top-1, lo que la hace relevante para despliegue local de baja potencia.

Su interes ahora es la ejecucion en NPU con consumo medido (22,99-24,53 W y 0,533-0,655 J/token en las pruebas del autor sobre MLA100), una alternativa a GPU para inferencia de texto en entornos con restricciones termicas o energeticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del modelo base Llama 3.2 1B Instruct (detalles de capas no disponibles en la informacion) |
| Parametros totales | 1B en el modelo base; no se detalla el recuento tras la cuantizacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16 con cabeza de 6 bits y Global8; W8A16 Global8 con m64/h4; W8A16 con Hadamard s8; W8A8 Global8; W8A8 4-core |
| Idiomas soportados | Ingles, coreano y multilingue (segun etiquetas del repositorio) |
| Licencia | Llama 3.2 Community License Agreement (con Acceptable Use Policy) |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint ARIES para bundles NPU) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.2-1B-Instruct, un transformer decoder-only de 1.000 millones de parametros publicado por Meta e instruido mediante fine-tuning. Esta distribucion no aplica entrenamiento adicional: solo cuantiza y empaqueta los pesos de la revision `9213176726` del modelo base.

La cuantizacion se realiza con `aries-open-compiler`, con variantes que emplean esquemas Global8 (W8A16 y W8A8), un prefijo Hadamard con precision s8 y, en el bundle mas reciente (22 de diciembre de 2026), una cabeza de salida en 6 bits (`w6head`). Los pesos resultantes se empaquetan en archivos `.mxqpack` que consume el runtime `aries-rt` sobre el dispositivo `/dev/aries0` de la NPU ARIES MLA100.

## Capacidades

- Generacion de texto conversacional en modo instruct, con soporte de chat via `aries-rt pack-llm --chat`.
- Razonamiento basico y respuesta a preguntas (el autor reporta MMLU 48,6-48,8 % en los bundles W8A16).
- Capacidades multilingues declaradas: ingles, coreano y cobertura multilingue segun las etiquetas del repositorio.
- Inferencia en NPU de baja potencia con metricas de consumo y JPL/token publicadas por el autor.
- No se documentan en la informacion proporcionada capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Asistente conversacional local en dispositivos con NPU ARIES MLA100: el modelo puede servir respuestas de chat de contexto corto con un consumo medido de 22,99-24,53 W y sin GPU dedicada.
- Inferencia en el borde con restricciones energeticas: los bundles de aproximadamente 1,72-1,79 GB y 1,1-1,2 GiB de DRAM NPU encajan en sistemas embebidos que no pueden sostener una GPU de escritorio.
- Generacion de texto en tiempo real para pantallas o interfaces: con 42,72-46,03 tok/s en `tg128` sobre MLA100, es viable para respuestas interactivas de menos de 100 tokens.
- Clasificacion y etiquetado ligero de texto en produccion: el modelo a 1B con MMLU cercano al 48 % permite tareas de extraccion o resumen simple con latencia baja.
- Prototipado de pipelines de inferencia en NPU: el repositorio incluye cinco bundles con compensaciones distintas de precision, tamano y velocidad, utiles para calibrar calidad frente a rendimiento antes de desplegar.
- Experimentacion academica con cuantizacion W8A16/W8A8 y comparativa de divergencia KL frente a BF16, dado que el autor publica `accuracy-by-size.csv` y `BENCHMARKS.md` con medidas reproducibles.

## Benchmarks y rendimiento

Resultados medidos por el autor frente a BF16 sobre 2.048 tokens de WikiText-2, en MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5-5200, Ubuntu 26.04.1), decodificacion greedy `tg128`:

| Bundle | Precision | Tamano | DRAM NPU | KL | Top-1 | MMLU | Prefill / tg128 | Potencia | Eficiencia |
|---|---|---:|---:|---|---:|---:|---|---:|---:|
| `llama32_1b_w8a16o16_w6head_global8.mxqpack` | W8A16, W6 head, Global8 | 1,72 GB | 1.131 MiB | 0,0011 (0,0014 live) | 97,66 % | 48,8 % | pp128 94 ms / 46,03 tok/s | 24,53 W | 0,533 J/tok |
| `llama32_1b_w8a16o16_global8_m64_h4.mxqpack` | W8A16, Global8 | 1,79 GB | 1.194 MiB | 0,0005 (0,0008 live) | 98,34 % | 48,6 % | pp128 94 ms / 43,58 tok/s | 24,42 W | 0,560 J/tok |
| `llama32_1b_w8a16o16_hadamard_s8.mxqpack` | W8A16, Hadamard s8 | 1,79 GB | 1.213 MiB | 0,0014 (0,0019 live) | 97,85 % | 6/8 QA | pp74 1.637 ms / 35,09 tok/s | 22,99 W | 0,655 J/tok |
| `w8a8/llama32_1b_w8a8_global8.mxqpack` | W8A8, Global8 | 1,79 GB | 1.192 MiB | 0,0105 (0,0134 live) | 92,29 % | no disponible | pp128 74 ms / 42,72 tok/s | 24,27 W | 0,568 J/tok |
| `w8a8/llama32_1b_w8a8_4core.mxqpack` | W8A8, 4-core | 1,78 GB | 1.196 MiB | 0,0132 | 92,58 % | 7/8 QA | pp74 1.570 ms / 36,88 tok/s | no disponible | no disponible |

Ocupacion de NPU reportada: 91,5 % en el bundle `global8_m64_h4`, 91,3 % en `hadamard_s8` y `w8a8_global8`, y 90,9 % en `w8a8_4core`.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES MLA100, con `/dev/aries0` y el runtime `aries-rt` v0.1.5 o superior. El bundle de 4 nucleos requiere v0.1.4 como minimo.
- DRAM en NPU: entre 1.131 MiB y 1.213 MiB segun el bundle.
- Tamano en disco de los pesos: 1,72-1,79 GB por bundle; el repositorio completo ocupa 8,9 GB.
- Plataforma de referencia del autor: PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X (6C/12T), placa B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS.
- No se especifican requisitos de GPU ni compatibilidad con CUDA, llama.cpp, Ollama, vLLM o TGI: el formato `.mxqpack` y la libreria `mobilint` apuntan exclusivamente a la NPU ARIES.
- Rendimiento observado: hasta 46,03 tok/s en `tg128` con 24,53 W y 0,533 J/token en el bundle mas pequeno; el prefill de 128 tokens ronda los 94 ms en los bundles `global8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-Mobilint-ARIES | 1B | no disponible | Llama 3.2 Community License | Hugging Face (Xylolabs), requiere NPU ARIES | Cuantizado W8A16/W8A8, MMLU ~48,8 %, 43-46 tok/s en MLA100 |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128.000 tokens (modelo base) | Llama 3.2 Community License | Hugging Face (Meta) | Version oficial en BF16/FP16, sin cuantizar; se ejecuta en GPU o CPU |
| Otros bundles `.mxqpack` de Xylolabs | 1B (base Llama 3.2) | no disponible | Llama 3.2 Community License | Hugging Face | Diferentes configuraciones de cuantizacion para MLA100; el presente repositorio agrupa cinco variantes |

## Limitaciones y advertencias

- El modelo solo es ejecutable sobre NPU Mobilint ARIES MLA100 con `aries-open-driver` y `aries-rt`; no hay soporte documentado para GPU, CPU estandar ni runtimes genericos como llama.cpp, vLLM u Ollama.
- El formato `.mxqpack` y la libreria `mobilint` implican dependencia de un ecosistema propietario y de una version concreta del runtime.
- `aries-rt` anterior a v0.1.5 tokeniza incorrectamente tailandes, hindi y otros alfabetos; el bundle de 4 nucleos falla en runtimes anteriores a v0.1.4 por un error de DDR de 56 MiB por banco.
- Licencia Llama 3.2 Community License con Acceptable Use Policy: el uso comercial esta restringido por los terminos de Meta y debe revisarse antes de desplegar.
- La cuantizacion W8A8 degrada notablemente la calidad frente a W8A16: divergencia KL 0,0105 frente a 0,0011-0,0014 y top-1 92,29 % frente a 97,66-98,34 %.
- Es un proyecto comunitario independiente de Xylolabs, no afiliado ni respaldado por Mobilint; el autor es Jiyong Youn (hletrd).
- El modelo base es de 1B con MMLU cercano al 48 %, adecuado para tareas ligeras pero limitado para razonamiento complejo, matematicas o generacion de codigo extenso.
- Riesgo de alucinacion propio de un modelo de 1B cuantizado; no se publican evaluaciones de sesgo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Runtime aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio npu-benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
- Documentacion asociada en el repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE.txt`, `USE_POLICY.md`, `NOTICE` (disponibles en la raiz del repositorio de Hugging Face)
