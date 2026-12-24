# Xylolabs/Llama-3.1-8B-Instruct-Mobilint-ARIES

## Resumen

Llama-3.1-8B-Instruct-Mobilint-ARIES es un paquete cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct (revision 0e9e39f249a16976918f6564b8830bc894c89659) empaquetado en formato `.mxqpack` para ejecutarse sobre la NPU Mobilint ARIES (MLA100). Lo publica Xylolabs Inc. dentro de un proyecto comunitario independiente no afiliado a Mobilint, y se distribuye en tres variantes: W8A16 Global8 (8,63 GB), W8A16 de 4 nucleos (8,60 GB) y W8A8 de 4 nucleos (8,60 GB).

El objetivo es permitir la inferencia del Llama 3.1 8B Instruct de Meta sobre aceleradores NPU discreto en lugar de GPU, con una ocupacion de DRAM de la NPU de aproximadamente 7,2 GiB y consumos medidos de 25,22 W con un 96,3 % de utilizacion de la NPU en la variante Global8. La variante Global8 usa prefill por lotes de 64 filas y decodifica a 7,93 tok/s, frente a los 6,97 tok/s de las variantes de 4 nucleos que hacen prefill token a token.

Es relevante porque demuestra que un modelo de 8B en precision W8A16 puede mantener una calidad cercana al BF16 original (KL 0,0009 en WikiText-2, coincidencia top-1 del 98,68 % y MMLU del 69,3 %) en un acelerador de bajo consumo, y porque publica los scripts y resultados de benchmark de forma abierta para reproducir las mediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado y empaquetado para NPU MLA100 en formato `.mxqpack` |
| Parametros totales | 8B (heredados de Llama 3.1 8B Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128K tokens) |
| Tipos de cuantizacion | W8A16 Global8 con Hadamard (8,63 GB), W8A16 4-core (8,60 GB), W8A8 4-core (8,60 GB) |
| Idiomas soportados | en, ko, multilingual |
| Licencia | Llama 3.1 Community License Agreement (con Acceptable Use Policy) |
| Formato de pesos | `.mxqpack` (Mobilint ARIES); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct de Meta, un transformer decoder-only de 8.000 millones de parametros entrenado por Meta y afinado para instrucciones. Este repositorio no aporta entrenamiento propio: aplica cuantizacion W8A16 o W8A8 combinada con transformada de Hadamard y genera paquetes `.mxqpack` compilados con `aries-open-compiler` (v0.1.1 para el fichero Global8 y v0.1.0 para los de 4 nucleos) y ejecutados por `aries-open-runtime` sobre `aries-open-driver`.

Las innovaciones tecnicas del empaquetado son la transformada de Hadamard para mitigar el impacto de los valores atipicos en la cuantizacion de activaciones y el esquema de ejecucion Global8 con prefill por lotes de 64 filas sobre los 8 nucleos de la NPU, frente a las variantes de 4 nucleos que hacen prefill de un token cada vez. La cuantizacion W8A8 degrada notablemente la fidelidad (KL 0,0289, top-1 91,94 %) frente a la W8A16 (KL 0,0008-0,0009, top-1 98,68 %), por lo que la variante W8A16 Global8 es la recomendada.

## Capacidades

- Generacion de texto en contexto de chat con el prompt de instrucciones de Llama 3.1.
- Razonamiento conversacional multi-turno (capacidades heredadas del modelo base).
- Generacion de codigo y resolucion de problemas matematicos propios de Llama 3.1 8B Instruct.
- Soporte multilingue: ingles, coreano y otros idiomas, aunque la model card advierte que versiones antiguas de `aries-rt` (anteriores a v0.1.5) tokenizan incorrectamente tailandes, hindi y escrituras similares, por lo que se debe usar la version 0.1.5 o superior.
- Ejecucion en NPU MLA100 por PCIe 4.0 x8 con el runtime `aries-rt` en `/dev/aries0`.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia en servidores con NPU discreta: despliegue de un asistente de chat sobre MLA100 consumiendo 7,2 GiB de DRAM de la NPU y 25,22 W, util cuando no hay GPU disponible o el consumo es la restriccion principal.
- Prototipado y validacion de cuantizaciones: uso de los ficheros W8A16 y W8A8 como referencia para comparar divergencia KL y coincidencia top-1 sobre WikiText-2 y evaluar el impacto de la cuantizacion.
- Asistente de chat local con el comando `aries-rt pack-llm --chat`: la CLI permite ejecutar el modelo directamente con prompts de una sola vuelta o en modo conversacional.
- Generacion de codigo en entornos de desarrollo integrado: gracias a la naturaleza instructiva del modelo base, se puede usar para autocompletar y explicar codigo, siempre que el entorno disponga del driver y runtime de ARIES.
- Evaluacion de precision por tamano: el repositorio incluye `accuracy-by-size.csv` y `BENCHMARKS.md`, utiles para decidir entre la variante Global8 y las de 4 nucleos segun presupuesto de tiempo y calidad.
- Integracion en aplicaciones embebidas con Linux: al requerir solo `aries-open-driver`, `aries-rt` y un fichero `.mxqpack` de 8,6 GB, encaja en sistemas Ubuntu 26.04.1 LTS con 64 GB de DDR5.

## Benchmarks y rendimiento

Mediciones vs BF16 sobre 2.048 tokens de WikiText-2, MLA100 en PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, greedy `tg128`:

| Variante | Precision | Tamano | DRAM NPU | Calidad | Prefill / tg128 |
|---|---|---:|---:|---|---|
| `llama31_8b_w8a16o16_hadamard_global8_m64_h4.mxqpack` | W8A16 Global8 | 8,63 GB | 7.208 MiB | KL 0,0009 (0,0011 en vivo), top-1 98,68 %, MMLU 69,3 % | pp128 802 ms / 7,93 tok/s, 96,3 % NPU, 25,22 W, 3,178 J/tok |
| `llama31_8b_w8a16_4core.mxqpack` | W8A16 4-core | 8,60 GB | 7.199 MiB | KL 0,0008 (0,0010 en vivo), top-1 98,68 %, 8/8 QA | pp74 9.593 ms / 6,97 tok/s, 93,3 % NPU |
| `w8a8/llama31_8b_w8a8_4core.mxqpack` | W8A8 4-core | 8,60 GB | 7.199 MiB | KL 0,0289, top-1 91,94 %, 7/8 QA | pp74 9.402 ms / 6,97 tok/s, 93,5 % NPU |

## Requisitos de hardware

- NPU Mobilint ARIES (MLA100) con conexion PCIe 4.0 x8 y firmware 1.2.8.
- Memoria de la NPU: 7.208 MiB en la variante Global8 y 7.199 MiB en las de 4 nucleos.
- Almacenamiento: repositorio de 25,8 GB; cada fichero individual es de unos 8,6 GB.
- Software: `aries-open-driver` y `aries-rt` de `aries-open-runtime` v0.1.5 o superior; los ficheros de 4 nucleos requieren runtime v0.1.4 o superior.
- Host de pruebas: Ryzen 5 9600X (6C/12T), placa B850, 64 GB DDR5-5200 y Ubuntu 26.04.1 LTS.
- No es ejecutable en GPU convencional (no se publican pesos en safetensors, GGUF ni formatos compatibles con llama.cpp, Ollama, vLLM o TGI).
- Rendimiento: prefill pp128 en 802 ms y 7,93 tok/s de decodificacion en la variante Global8; 9.593 ms de prefill pp74 y 6,97 tok/s en las variantes de 4 nucleos.
- Consumo: 25,22 W y 3,178 J/tok con un 96,3 % de utilizacion de la NPU (variante Global8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Mobilint-ARIES (Global8) | 8B | no disponible | MMLU 69,3 %, top-1 98,68 % vs BF16, KL 0,0009, 7,93 tok/s | Llama 3.1 Community | Hugging Face, requiere NPU MLA100 |
| Llama-3.1-8B-Instruct-Mobilint-ARIES (W8A16 4-core) | 8B | no disponible | MMLU no reportado, top-1 98,68 %, KL 0,0008, 6,97 tok/s | Llama 3.1 Community | Hugging Face, requiere NPU MLA100 |
| Llama-3.1-8B-Instruct-Mobilint-ARIES (W8A8 4-core) | 8B | no disponible | top-1 91,94 %, KL 0,0289, 7,15 tok/s | Llama 3.1 Community | Hugging Face, requiere NPU MLA100 |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B | 128K (segun model card de Meta) | Referencia de calidad | Llama 3.1 Community | Hugging Face |

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo se ejecuta en NPU Mobilint ARIES (MLA100) con `aries-open-driver` y `aries-rt`; no es un formato universal.
- Las versiones del runtime anteriores a v0.1.5 tokenizan incorrectamente tailandes, hindi y escrituras similares, lo que produce salidas erroneas en esos idiomas.
- Los ficheros de 4 nucleos exigen runtime v0.1.4 o superior; versiones anteriores fallan al cargar con un error relacionado con 56 MiB de DDR por banco.
- La variante W8A8 pierde bastante fidelidad (KL 0,0289 y top-1 91,94 %, con 7/8 en QA) frente a la W8A16, por lo que no es adecuada para tareas sensibles a la calidad.
- Las variantes de 4 nucleos tienen un prefill mucho mas lento (9,5 s para 74 tokens frente a 802 ms para 128 tokens en Global8) y decodifican mas despacio.
- Licencia Llama 3.1 Community con Acceptable Use Policy: hay que respetar los terminos de uso y las condiciones de marcado al redistribuir.
- No es un proyecto oficial de Mobilint; Mobilint y ARIES son marcas de Mobilint, Inc. y el repositorio pertenece a Xylolabs Inc.
- Las mediciones proceden de un unico host de pruebas (Ryzen 5 9600X, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS) y pueden variar en otras configuraciones.
- No se han documentado sesgos ni tasas de alucinacion especificas; al derivar del modelo base, hereda el riesgo de alucinacion de Llama 3.1 8B Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Commit del modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Repositorio de runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del compilador y assets: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Ficheros de referencia en el repositorio: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `NOTICE`, `LICENSE`, `USE_POLICY.md`
