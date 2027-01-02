# zerotrustdata/ztd-dash-k2-4b-v1

## Resumen

`ztd-dash-k2-4b-v1` es un modelo de lenguaje orientado a ejecución de herramientas (*tool calling*) y triaje de inyecciones de prompt indirectas, publicado por `zerotrustdata` como pieza de su suite *Zero Trust Data*. Se trata de un ajuste fino (*finetune*) del modelo base `IFM/K2-Horizon-3.7B` (licencia Apache 2.0, arquitectura densa de 36 capas) y se distribuye exclusivamente en formato GGUF cuantizado en `Q4_K_M`, con un tamaño en disco de 2,94 GiB (3.156.608.608 bytes).

Su papel dentro de la arquitectura de tres niveles de `zerotrustdata` es el de **Dash Executor**: ejecuta localmente tareas rutinarias de herramientas y decide cuándo escalar los turnos de alto riesgo a un modelo mayor (denominado *Sage*) a través de un componente *Arbiter*. La propuesta encaja con el principio declarado del proyecto: «un modelo puede preguntar, pero no puede actuar directamente».

Es relevante ahora porque propone un patrón de control de agentes con presupuesto de VRAM muy ajustado: el peso cuantizado ocupa unos 3.900 MiB de VRAM y el autor afirma que puede convivir sin *swap* con el enrutador y el tribunal de árbitros en torno a 14 GiB de VRAM con 32K de contexto. No obstante, todos los datos de rendimiento proceden del *leaderboard* del propio autor y no hay resultados de benchmarks independientes publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de 36 capas (`k2-horizon`, según el autor), modo generativo |
| Parámetros totales | 5.058.255.360 (metadatos del Hub; el nombre del repositorio indica 4B y el modelo base se denomina 3.7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el autor menciona ejecución con 32K de contexto para el conjunto de la pila |
| Tipos de cuantización | `Q4_K_M` (único artefacto publicado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `IFM/K2-Horizon-3.7B`, un transformer denso de 36 capas bajo licencia Apache 2.0, y ha sido ajustado mediante una receta que el autor denomina *Think-Leash* combinada con SFT orientado a ejecución gobernada de herramientas mediante MCP. El objetivo declarado de la receta es preservar el razonamiento estructurado del modelo base, delimitado por etiquetas think, mientras se imponen tres restricciones de comportamiento: llamadas a herramientas concisas, disciplina estricta de recibos (*receipts*) y transferencias de escalado limpias hacia el modelo de nivel superior.

El conjunto de datos de ajuste indicado en los metadatos es `badoop/ztd-datasets` (etiquetado en la model card como `badoot/ztd-datasets`). No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o mecanismos híbridos.

## Capacidades

- Ejecución de llamadas a herramientas (*tool calling* / *function calling*) mediante MCP, con formato de recibos estrictos según la receta de ajuste.
- Comportamiento de agente en varios pasos, con escalado controlado de casos de alto riesgo hacia el modelo *Sage*.
- Triaje de inyecciones de prompt indirectas en local.
- Preservación de razonamiento estructurado con etiquetas think heredado del modelo base.
- Generación de texto conversacional en inglés.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento multilingüe.

## Casos de uso

- **Agente local con control de escalado**: el modelo actúa como ejecutor primario que resuelve llamadas a herramientas rutinarias y delega al modelo *Sage* solo los turnos de alto riesgo, reduciendo el coste computacional en flujos de agentes con muchas operaciones triviales.
- **Despliegue en estaciones de trabajo con GPU de 8 GB**: con 2,94 GiB en disco y unos 3.900 MiB de VRAM estimados, cabe en tarjetas de gama media junto al *Arbiter*, lo que permite ejecutar un agente completo sin depender de la nube.
- **Procesamiento de datos con requisitos de soberanía**: al ejecutarse íntegramente en local con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.
- **Triaje previo de contenido hostil**: el modelo puede filtrar entradas sospechosas y emitir una decisión de escalado antes de que el modelo principal procese la petición, actuando como primera barrera en cadenas de agentes expuestas a prompts externos.
- **Integración en pipelines de automatización con `llama.cpp`**: al publicarse solo en GGUF y estar etiquetado para `llama-cpp`, se integra directamente en servicios de inferencia en CPU o GPU mediante el ecosistema `llama.cpp` (por ejemplo, servidores compatibles con la API de OpenAI).
- **Prototipado de arquitecturas de agentes en tres niveles**: sirve como componente ejecutor de referencia para equipos que quieran replicar el patrón ejecutor-árbitro-sabio declarado por el autor en su documentación pública.

## Benchmarks y rendimiento

Los únicos datos disponibles son los del *leaderboard* GSI del propio autor (`default-suite@1.49.0`, suite de 104 tareas, consenso ML-DSA-65 3-de-5), donde el modelo forma parte de «formaciones» híbridas junto a un modelo *Sage* y el *Arbiter*. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Formación (Sage + `ztd-dash-k2-4b-v1` + Arbiter) | Modo | Aciertos / 104 | Tasa de éxito | Latencia p50 | Rescates por escalado |
|---|---|---|---|---|---|
| Muse-Ember-1.1 + Dash + Arbiter | Híbrido | 101 / 104 | 97,1 % | 4,92 s | 12 / 12 |
| DeepSeek-V4.1-Flash + Dash + Arbiter | Híbrido | 97 / 104 | 93,3 % | 4,23 s | 12 / 12 |
| GLM-5.3-Flash + Dash + Arbiter | Híbrido | 97 / 104 | 93,3 % | 4,44 s | 12 / 12 |
| Inkling-2-Mini + Dash + Arbiter | Híbrido | 96 / 104 | 92,3 % | 4,92 s | 11 / 12 |
| HY-4.1-Flash + Dash + Arbiter | Híbrido | 94 / 104 | 90,4 % | 5,66 s | 11 / 12 |
| Claude-Haiku-5.5 + Dash + Arbiter | Híbrido | 93 / 104 | 89,4 % | 4,86 s | 9 / 12 |
| Gemma-4-E4B-Sage-v1 + Dash + Arbiter | Soberano | 88 / 104 | 84,6 % | 5,80 s | — |

Advertencia: estas cifras miden el sistema completo, no el modelo aislado, y están publicadas por el autor del modelo.

## Requisitos de hardware

- **VRAM estimada**: alrededor de 3.900 MiB para el artefacto `Q4_K_M` (2,94 GiB en disco). El autor indica que el peso puede residir junto al enrutador `ztd-arbiter-e2b-v4` y un tribunal de cinco plazas en unos 14 GiB de VRAM con 32K de contexto.
- **GPU recomendadas**: el autor apunta a perfiles de escritorio con 16 GB de GPU o Apple Silicon de 24-32 GB (`local-16g` y `local-pro`). No se detallan modelos concretos como A100, H100 o RTX 4090.
- **GPU de consumo**: sí cabe en GPU de consumo; el diseño apunta a tarjetas de 8 GB en perfiles inferiores de la suite, aunque ese perfil corresponde a otro modelo (`ztd-dash-granite42-3b-v1`). Para este modelo el perfil declarado es de 16 GB.
- **Opciones de despliegue**: `llama.cpp` (biblioteca declarada), `ollama`/GGUF compatible, y la herramienta CLI del propio proyecto (`ztd models pull`, `ztd up --profile local-16g`). No se mencionan vLLM ni TGI.
- **Latencia y throughput**: no disponibles de forma aislada; la latencia p50 de 4,23-5,80 s corresponde a la ejecución completa de la formación sobre la suite de 104 tareas.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar con modelos de terceros de forma rigurosa. Las alternativas disponibles son los otros modelos de la propia suite del autor:

| Modelo | Papel en la suite | Tamaño | Licencia | Perfil |
|---|---|---|---|---|
| `zerotrustdata/ztd-dash-k2-4b-v1` | Dash Executor principal | 2,94 GiB | Apache 2.0 | `local-16g`, `local-pro` |
| `zerotrustdata/ztd-dash-granite42-3b-v1` | Dash Executor para portátil | 2,09 GiB | No disponible | `local-8g` |
| `zerotrustdata/functiongemma-270m-zero-trust-dash-v3` | Dash Executor en el borde | 278 MiB | No disponible | `local-edge`, CPU |
| `zerotrustdata/ztd-arbiter-e2b-v4` | Árbitro (enrutador, tribunal, juez) | 3,19 GiB | No disponible | `local-pro` a `local-edge` |

Respecto a otras familias de modelos densos de ~4B en GGUF (Llama 3B, Qwen 3B, Phi 3.8B, Gemma), no se aportan datos comparativos en la información disponible.

## Limitaciones y advertencias

- **Idioma**: el único idioma declarado es el inglés; no hay evaluación de rendimiento en castellano ni en otros idiomas.
- **Cuantización única**: solo se publica `Q4_K_M`, por lo que no es posible usar el modelo en FP16/BF16 ni con cuantizaciones de mayor o menor precisión.
- **Dependencia del sistema**: las métricas publicadas corresponden al sistema completo (Sage + Dash + Arbiter), no al modelo por sí solo; no hay datos aislados de MMLU, HumanEval o GSM8K.
- **Sesgo de origen**: los benchmarks proceden del *leaderboard* del autor del modelo, no de evaluaciones independientes.
- **Riesgo de alucinación**: no se documenta en la model card; al ser un modelo denso de ~4B cuantizado en 4 bits, cabe esperar errores en tareas factuales complejas, aunque no se aporta evidencia.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `IFM/K2-Horizon-3.7B` (el autor la declara Apache 2.0) y del dataset `badoop/ztd-datasets`, que no se detalla.
- **Comportamiento con etiquetas think**: el autor indica que la receta preserva el razonamiento estructurado del modelo base; las aplicaciones que consuman la salida deben gestionar correctamente las etiquetas think para no filtrarlas al usuario final.
- **Estado del repositorio**: el modelo presenta 0 descargas y 0 «likes» en el momento de la consulta, lo que implica una validación externa muy limitada.

## Enlaces

- [Hugging Face: zerotrustdata/ztd-dash-k2-4b-v1](https://huggingface.co/zerotrustdata/ztd-dash-k2-4b-v1)
- [Repositorio de código zerotrustdata/ztd](https://github.com/zerotrustdata/ztd)
- [Leaderboard GSI en vivo](https://opendevops.ai/)
- [Web del proyecto](https://zerotrustdata.io/)
- [Archivo de investigación (Zenodo)](https://doi.org/10.5281/zenodo.25817871)
- [Modelo base IFM/K2-Horizon-3.7B](https://huggingface.co/IFM/K2-Horizon-3.7B)
- [Dataset badoot/ztd-datasets](https://huggingface.co/datasets/badoop/ztd-datasets)
- [Licencia Apache 2.0](https://opensource.org/licenses/Apache-2.0)
