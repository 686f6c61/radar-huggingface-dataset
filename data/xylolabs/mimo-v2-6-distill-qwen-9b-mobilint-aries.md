# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES

## Resumen

MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, compilado por Xylolabs para ejecutarse sobre la NPU Mobilint ARIES (MLA100) mediante el runtime `mblt-open-runtime` y el driver `aries-open-driver`. No es un modelo nuevo: es una distribucion optimizada para hardware acelerador especifico del modelo de 9B parametros desarrollado por Xiaomi MiMo, obtenido por ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo.

El modelo base cubre generacion de texto orientada a tareas agenticas: codigo, tareas generales de agente, codigo visual y ciberseguridad. La version de Xylolabs anade dos variantes de cuantizacion (W8A16 Global8 y W6A16 GPTQ Global8) con metricas de fidelidad KL frente a la referencia FP32 y mediciones reales de velocidad, latencia y consumo energetico sobre MLA100.

Es relevante ahora porque demuestra un flujo completo de despliegue de un modelo de 9B en una NPU dedicada con requisitos de memoria reducidos (5.60-7.43 GiB de DRAM de NPU) y eficiencia energetica medida (2.61-3.424 J/token), un patron cada vez mas habitual para inferencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (tags: mimo, qwen3_5, gdn); arquitectura exacta no disponible en detalle |
| Parametros totales | 9B (segun nomenclatura del modelo base); recuento exacto no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (Global8) y W6A16 GPTQ (Global8), en formato `.mxqpack` |
| Idiomas soportados | Ingles, chino, coreano, multilingue |
| Licencia | Xylolabs Proprietary License 1.0 para los archivos compilados; modelo original MIT; base Qwen3.5-9B Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle compilado para NPU MLA100); no safetensors ni GGUF |
| Tamano del repo | 18.2 GB |
| Tamano por archivo | 10.08 GB (W8A16) / 8.11 GB (W6A16 GPTQ) |
| DRAM de NPU requerida | 7.43 GiB (W8A16) / 5.60 GiB (W6A16) |
| Libreria / runtime | `mobilint`; `mblt-open-runtime` v0.5.0 o superior, `aries-open-driver` |
| Hardware objetivo | NPU Mobilint ARIES (MLA100) |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (commit `4ebd504350`) |

## Arquitectura y entrenamiento

El modelo original es un transformer de 9B parametros derivado de Qwen3.5-9B mediante ajuste supervisado sobre datos generados por MiMo. La mezcla de datos SFT ponderada contiene 77.4B tokens totales, de los cuales 27.2B son tokens con perdida (loss-bearing). La composicion por dominio es: codigo 23.2B tokens (29.9%, 7.3B con perdida), ciberseguridad 11.0B (14.2%, 4.8B con perdida), general 22.0B (28.5%, 5.7B con perdida) y visual 21.2B (27.4%, 9.4B con perdida). No se documenta en la informacion disponible si hubo RLHF o DPO; se indica explicitamente que este checkpoint SFT se publica como punto de partida para investigacion abierta en RL agentico.

La variante de Xylolabs no modifica el entrenamiento: recompila los pesos del checkpoint base con `mblt-open-compiler` para la NPU MLA100. El esquema de cuantizacion es Global8 en ambos casos (W8A16 y W6A16 GPTQ), con activaciones y salidas en 16 bits. Se reportan metricas de fidelidad frente a la referencia FP32 de Hugging Face: en WikiText-2 (256 tokens) el archivo de 8 bits obtiene KL 0.0012 (98.05% top-1) y el de 6 bits KL 0.0075 (97.66% top-1); en chat (256 tokens) 0.0024 (96.88% top-1) y 0.0088 (96.48% top-1) respectivamente.

## Capacidades

- Generacion de texto en ingles, chino, coreano y entornos multilingues.
- Razonamiento y tareas generales de agente: AutomationBench, Terminal Bench, Toolathlon-Verified, OfficeQA y JobBench en la evaluacion del modelo base.
- Generacion y resolucion de codigo en repositorios: SWE Verified y SWE Pro.
- Codigo visual (visual coding): evaluado en el conjunto interno MiMo Visual Coding.
- Ciberseguridad: evaluado en el conjunto interno MiMo Cyber.
- Uso de herramientas y flujos multi-paso orientados a agentes (por los benchmarks de agentic tasks reportados).
- Modo de razonamiento con parser dedicado (`--reasoning-parser mimo`) en SGLang.
- Plantilla de chat propia (MiMo v2.6 chat template) incluida en el checkpoint.
- Inferencia sobre NPU MLA100 via `aries-rt`, incluyendo modo chat interactivo y generacion con limite de tokens.
- No se documenta soporte de vision, audio ni tool calling explicito en la informacion disponible para esta version cuantizada.

## Casos de uso

- Despliegue de un agente de codigo en el borde sobre NPU MLA100: el bundle de 8 bits ocupa 7.43 GiB de DRAM de NPU y ejecuta el chat con TTFT@12 de 441.2 ms, adecuado para asistentes de programacion locales sin GPU.
- Automatizacion de tareas de terminal y shell: el modelo base mejora Terminal Bench 2.1 de 27.0 a 37.1 frente a Qwen3.5-9B, por lo que sirve para agentes que ejecutan comandos y resuelven tareas de sistema.
- Resolucion de incidencias sobre repositorios (SWE): con 61.1 en SWE Verified y 44.6 en SWE Pro (avg@3), es utilisable en pipelines que reciben un issue y proponen un parche.
- Orquestacion de herramientas en flujos de negocio: Toolathlon-Verified 35.2 y AutomationBench v1.0.6 30.3 permiten usarlo como planificador de llamadas a herramientas en procesos internos.
- Analisis de documentos ofimaticos: OfficeQA 19.5 (avg@1) sobre Qwen3.5-9B indica capacidad para responder preguntas sobre documentos estructurados con contexto largo, aunque el limite de contexto no esta documentado.
- Evaluacion de ciberseguridad en entornos controlados: el dominio Cyber representa el 14.2% de los tokens de entrenamiento y el benchmark interno MiMo Cyber sube de 5.7 a 31.3, util en analisis de vulnerabilidades y revision de configuraciones.
- Comparativas de cuantizacion en investigacion: los dos bundles (W8A16 y W6A16) con KL y top-1 medidos permiten estudiar el compromiso precision-eficiencia en NPU con datos reproducibles.
- Inferencia con restriccion energetica: 25.00 W y 3.424 J/token en el archivo de 8 bits, y 22.9 W y 2.61 J/token en el de 6 bits, encajan en dispositivos alimentados por USB4 o ranuras PCIe de bajo presupuesto termico.

## Benchmarks y rendimiento

Resultados del modelo base (checkpoint SFT) segun el informe tecnico MiMo-V2.6:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---:|---:|---:|
| Codigo | SWE Verified | avg@3 | 60.0 | 61.1 |
| Codigo | SWE Pro | avg@3 | 32.0 | 44.6 |
| Codigo | MiMo Code (mini)† | avg@3 | 19.5 | 51.6 |
| Ciber | MiMo Cyber (mini)† | avg@3 | 5.7 | 31.3 |
| General | AutomationBench v1.0.6 | avg@1 | 5.0 | 30.3 |
| General | Terminal Bench 2.1 | avg@1 | 27.0 | 37.1 |
| General | Toolathlon-Verified | avg@1 | 25.9 | 35.2 |
| General | OfficeQA | avg@1 | 9.0 | 19.5 |
| General | JobBench | avg@1 | 2.6 | 18.3 |
| General | MiMo General (mini)† | avg@1 | 28.5 | 62.2 |
| Visual | MiMo Visual Coding (mini)† | avg@1 | 61.7 | 64.0 |

† Conjuntos de evaluacion internos.

Rendimiento de los bundles cuantizados en NPU MLA100:

| Archivo | Precision | Tamano | DRAM NPU | Fidelidad | Rendimiento |
|---|---|---:|---:|---|---|
| `mimo_v26_9b_w8a16o16_global8.mxqpack` | W8A16 (Global8) | 10.08 GB | 7.43 GiB | WikiText-2: KL 0.0012 (98.05% top-1); chat: KL 0.0024 (96.88% top-1) | 7.30 tok/s (`tg128`), TTFT@12 441.2 ms, 25.00 W, 3.424 J/tok, ranura PCIe 4.0 x8 (fw 1.2.8) |
| `mimo_v26_9b_w6a16o16_global8.mxqpack` | W6A16 GPTQ (Global8) | 8.11 GB | 5.60 GiB | WikiText-2: KL 0.0075 (97.66% top-1); chat: KL 0.0088 (96.48% top-1) | 8.78 tok/s (`tg512`), TTFT@128 1.509 ms, 22.9 W, 2.61 J/tok, dock USB4 (fw 1.2.9) |

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint ARIES (MLA100); estos archivos no estan pensados para GPU ni CPU.
- DRAM de NPU: 7.43 GiB con el bundle W8A16 y 5.60 GiB con el W6A16 GPTQ.
- Interfaz de host documentada: ranura PCIe 4.0 x8 (perfil W8A16, firmware 1.2.8) y dock USB4 (perfil W6A16, firmware 1.2.9).
- Software necesario: `mblt-open-runtime` v0.5.0 o superior (`aries-rt`) y `aries-open-driver`, con el dispositivo en `/dev/aries0`.
- Despliegue: descarga con `hf download` y ejecucion con `aries-rt pack-llm <archivo.mxqpack> --chat --prompt "..." --max-tokens 128`.
- Throughput medido: 7.30 tok/s (`tg128`) en W8A16 y 8.78 tok/s (`tg512`) en W6A16 GPTQ.
- Latencia al primer token: 441.2 ms con ventana de 12 tokens (W8A16) y 1.509 ms con ventana de 128 tokens (W6A16).
- Consumo y eficiencia: 25.00 W y 3.424 J/token (W8A16); 22.9 W y 2.61 J/token (W6A16).
- No se han publicado datos de rendimiento para vLLM, llama.cpp, Ollama ni TGI en esta version.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES (este) | 9B | `.mxqpack` para NPU MLA100 | No disponible | 7.30 tok/s en NPU a 25.00 W; KL 0.0012 en WikiText-2 | Xylolabs Proprietary 1.0 (compilados) | Hugging Face; 0 descargas, 0 likes en el momento de la consulta |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | Safetensors (Hugging Face) | No disponible | SWE Verified 61.1; Terminal Bench 2.1 37.1 | MIT | Hugging Face; checkpoint SFT publico |
| Qwen/Qwen3.5-9B | 9B | Safetensors | No disponible | SWE Verified 60.0; Terminal Bench 2.1 27.0; base del ajuste | Apache 2.0 | Hugging Face; modelo base de Qwen |
| No disponible | - | - | - | - | - | No se dispone de informacion sobre otras cuantizaciones comparables para NPU MLA100 |

## Limitaciones y advertencias

- El bundle esta atado al hardware: requiere NPU Mobilint ARIES (MLA100), driver y runtime especificos; no se ejecutara en GPU convencional.
- La licencia de los archivos compilados es Xylolabs Proprietary License 1.0; los derechos del modelo original son MIT y la base Qwen3.5-9B es Apache 2.0. Es necesario revisar `LICENSE`, `LICENSE-ORIGINAL`, `UPSTREAM_QWEN_LICENSE` y `NOTICE` antes de un uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- No se conoce la longitud de contexto soportada por el modelo ni por los bundles compilados.
- La cuantizacion introduce degradacion medible: el bundle de 6 bits pasa de KL 0.0012 a 0.0075 en WikiText-2 y de 96.88% a 96.48% de top-1 en chat respecto al de 8 bits.
- No hay informacion sobre sesgos del modelo ni sobre riesgo de alucinacion en esta version; dado que es un modelo SFT de 9B orientado a agentes, se recomienda validacion humana en tareas de codigo y ciberseguridad.
- Los resultados de benchmarks proceden del modelo base sin cuantizar, salvo las metricas de fidelidad KL de los bundles; las tareas agenticas deben reevaluarse tras la cuantizacion.
- El modelo es especialmente debil en tareas de tipo office/QA segun los valores reportados (OfficeQA 19.5, JobBench 18.3) y en ciberseguridad medida (MiMo Cyber 31.3); no es un modelo generalista de altas prestaciones absolutas.
- La informacion sobre arquitectura interna, tamanos exactos de capas y datos de preentrenamiento del modelo base no esta disponible en la documentacion proporcionada.
- El repositorio registra 0 descargas y 0 likes en la fecha de actualizacion, por lo que la validacion de la comunidad es minima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Revision concreta del modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B/tree/4ebd5043501b335f24e4968767f3995ab43e60a4
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mimo-v2.6-distill-qwen-9b-mobilint-aries/
- Repositorio mblt-open-suite: https://github.com/XylolabsInc/mblt-open-suite
- Compilador: https://github.com/XylolabsInc/mblt-open-compiler
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (logotipos y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de SGLang: https://docs.sglang.io/get_started/install.html
- Archivos auxiliares: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `LICENSE-ORIGINAL`, `UPSTREAM_QWEN_LICENSE` y `NOTICE` en el repositorio de Hugging Face.
