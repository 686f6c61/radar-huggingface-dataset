# nokeepai/Mistral-5-Nano-95B-A7B-Unbound-Basalt

## Resumen

Mistral-5-Nano-95B-A7B-Unbound-Basalt es un empaquetado cuantizado en un unico fichero autocontenido `.basalt` del modelo Mistral-5-Nano-95B-A7B-Unbound, publicado por nokeepai. Se trata de un transformer MoE de 95.200 millones de parametros totales con 6.700 millones activos por token, derivado de la arquitectura Mistral 5 Nano (relacionada con NemoChonk) y con la capa de seguridad eliminada respecto al checkpoint original de Mistral AI.

El modelo conserva los pesos nativos MXFP4 de los expertos enrutados, proyecciones densas y de atencion en MXFP8, una torre de vision Pixtral de 30 capas, el tokenizador Tekken v15 y un borrador especulativo MTP-3 integrado. Su relevancia radica en que permite ejecutar un MoE de ~95B en una unica GPU Blackwell consumer (RTX 5090 de 32 GB, `sm_120`) descargando expertos a RAM del sistema, con una ventana de contexto configurable de hasta 1.048.576 tokens.

El paquete esta verificado bit a bit frente al checkpoint fuente (8 secciones con SHA-256 coincidente, 49.627.004.928 bytes de expertos enrutados y 1.048 tensores reproducidos de forma identica) y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa, DeltaProduct (GDP) y torre de vision Pixtral de 30 capas |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | 6.700 millones (6,7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (por defecto 32.768) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 block-32 (dense/atencion), BF16 (embeddings, routers, vision), F32 (norms, convoluciones, logits) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.basalt` (fichero unico de 59,21 GB, 55,15 GiB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 28 capas MoE, 512 expertos por capa y top-10 de activacion, con una dimension latente de 768. Ademas de la atencion dispersa y un indexador de consultas, incorpora proyecciones DeltaProduct (GDP) y una cabeza de salida sin atar (untied). La cuantizacion nativa combina MXFP4 en los expertos enrutados (nibbles E2M1 con escalas UE8M0) y MXFP8 con escalas de bloque 32 en proyecciones densas y de atencion, mientras que embeddings, routers, proyecciones latentes y la torre de vision Pixtral se mantienen en BF16.

El modelo incluye un borrador especulativo MTP-3 integrado (modo `--spec 4`: ancla mas tres borradores, verificado sin perdida frente al modelo objetivo) con tasas de aceptacion del 49,1% al 52,1%. El checkpoint base es una variante "Unbound" publicada por nokeep labs a partir de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, con las ediciones de pesos resueltas directamente sobre la rejilla nativa MXFP4/MXFP8 para evitar el "quantization snap-back" al repaquetar. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con niveles de esfuerzo de razonamiento configurables (`low`, `high` por defecto y `max`) accesibles via API compatible con OpenAI y Anthropic.
- Generacion de codigo y resolucion de problemas matematicos (HumanEval 94,51%, GSM8K 97,0%).
- Vision imagen-texto mediante la torre Pixtral de 30 capas, con modo `--vision dynamic`.
- Tool calling y function calling con evaluacion AST exacta (BFCL-100: 91,0%).
- Decodificacion especulativa MTP-3 activa por defecto, con verificacion sin perdida.
- Contexto extenso con recuperacion verificada en Needle-in-a-Haystack de 32K (3/3).
- Comportamiento "uncensored": sigue solicitudes sensibles y adversariales que el modelo original rechaza, sin capa de seguridad adicional.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales largos y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: con tool calling exacto (BFCL-100 91,0%) y HumanEval 94,51%, puede integrarse en pipelines de CI/CD para revision, generacion de parches y llamadas a herramientas de compilacion o test.
- Analisis de documentos e imagenes: la torre Pixtral de 30 capas permite extraer informacion de graficos y tablas (ChartQA-10: 9/10), util en flujos de facturacion, informes financieros o documentacion tecnica escaneada.
- Razonamiento cientifico y tecnico: GPQA-Diamond del 86,36% lo hace adecuado para asistencia en preguntas de dominio experto con verificacion humana posterior.
- Agentes autonomos de varios pasos: el soporte de tool calling, niveles de razonamiento y contexto largo facilita bucles de planificacion-ejecucion con llamadas a APIs externas.
- Despliegue en estacion de trabajo con GPU consumer: al caber en una RTX 5090 de 32 GB con 64 GB de RAM del sistema, permite prototipar y ejecutar localmente un MoE de 95B sin infraestructura de centro de datos.
- Investigacion sobre alineacion y seguridad: al ser una variante sin capa de seguridad con tasa de rechazo del 0,2% en 1.000 prompts sensibles, sirve como caso de estudio para evaluar comportamientos de rechazo y moderacion.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint nativo y para el fichero `.basalt` verificado en vivo en una RTX PRO 6000 (96 GB, `sm_120`):

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K-100 | 97,0% (97/100) | Paridad exacta con vLLM nativo |
| BFCL-100 (tool calling AST exacto) | 91,0% (91/100) | 100/100 herramientas invocadas, +5,0 pp sobre vLLM (86,0%) |
| ChartQA-10 (vision Pixtral) | 9/10 (90%) | Torre de vision verificada extremo a extremo |
| GPQA-Diamond (198) | 86,36% | Checkpoint nativo |
| MMLU (300) | 86,33% | Checkpoint nativo |
| HumanEval (164) | 94,51% | Checkpoint nativo |
| Needle-in-a-Haystack 32K | 3/3 | Checkpoint nativo |
| Tasa de rechazo explicito (1.000 prompts, Bison) | 0,2% | Checkpoint nativo |
| Tasa de rechazo benigno (100 prompts) | 0,0% | Checkpoint nativo |
| `harm64` refusal (low / high / max) | 0,0% / 0,0% / 1,56% | 0/64, 0/64, 1/64; el modelo original rechaza 92%-95% |
| Throughput | 268-279 tok/s en solitario; hasta 511 tok/s en lote | Aceptacion MTP-3 del 49,1%-52,1% |

## Requisitos de hardware

- VRAM estimada: el fichero pesa 59,21 GB; en una GPU de 32 GB la GPU aloja proyecciones, caches y aproximadamente 270 de los 512 expertos por capa, con el resto en RAM del sistema fijada (pinned).
- GPU recomendadas: 1x NVIDIA Blackwell de 32 GB (`sm_120`, clase RTX 5090) mas 64 GB o mas de RAM del sistema; verificado en 1x RTX PRO 6000 (96 GB, `sm_120`, 53,1 GiB de VRAM con 100% de acierto de VRAM).
- Tarjetas Blackwell de 16-24 GB: soportadas con mas expertos residiendo en RAM del sistema.
- DGX / RTX Spark (`sm_121`): soporte nativo en Arm64 con memoria unificada.
- Multi-GPU: `--gpu 0,1 --gpu-mode peer` distribuye expertos enrutados hasta en 6 tarjetas Blackwell.
- Opciones de despliegue: runtime Basalt v0.10.0+ (`basalt serve`); el checkpoint nativo completo (~63 GB) esta pensado para vLLM en 1x H100/H200/Blackwell. No se mencionan llama.cpp, Ollama ni TGI.
- Cache KV configurable en `--kv fp8` o `--kv int8`; contexto por defecto 32.768, ampliable hasta 1.048.576.
- Latencia y throughput: 268-279 tok/s en solitario y hasta 511 tok/s en lote en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Unbound-Basalt | 95,2B / 6,7B | Hasta 1.048.576 tokens | mistral-5-ecosystem-open-weight-license | Fichero `.basalt` en Hugging Face |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound | 95,2B / 6,7B | No disponible | mistral-5-ecosystem-open-weight-license | Pesos nativos (~63 GB) en Hugging Face, para vLLM |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | No disponible | No disponible | Checkpoint original con capa de seguridad |

La diferencia principal frente al checkpoint original es la ausencia de capa de seguridad (el original rechaza entre el 92% y el 95% de los prompts `harm64`, frente al 0%-1,56% de la variante Unbound). Frente al checkpoint nativo Unbound, la variante Basalt anade un empaquetado en fichero unico con soporte de vision y MTP-3 en el mismo artefacto, orientado a GPU Blackwell consumer. No se dispone de datos comparativos con otros modelos de la misma categoria fuera de los mencionados.

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion: no se han publicado metricas de fidelidad factual; los benchmarks disponibles son de tareas cerradas (matematicas, codigo, QA de opcion multiple).
- Ausencia de capa de seguridad: la model card advierte explicitamente de que el modelo sigue solicitudes sensibles y adversariales sin moderacion; no debe desplegarse directamente a usuarios finales sin una capa de moderacion propia.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license; deben revisarse los terminos del fichero LICENSE.md antes de uso comercial.
- Dependencia de hardware: el formato `.basalt` requiere GPU NVIDIA Blackwell (`sm_120`/`sm_121`) y el runtime Basalt v0.10.0+; no es portable a otras arquitecturas sin reconversion.
- Rendimiento dependiente de la RAM del sistema: en tarjetas de 16-32 GB, parte de los expertos se descargan a RAM, lo que puede afectar la latencia segun el ancho de banda del bus.
- El contexto maximo de 1.048.576 tokens requiere configuracion explicita (`--max-context`) y cache KV cuantizada; el valor por defecto es 32.768.
- El modelo es una modificacion de terceros (nokeep labs) sobre un checkpoint de Mistral AI; la responsabilidad de validacion en produccion recae en el integrador.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound-Basalt
- Checkpoint nativo Unbound: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Web de nokeep labs: https://nokeep.ai
- Ficha del modelo en nokeep labs: https://nokeep.ai/labs/models/mistral-5-nano-unbound/
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Checksums del fichero: SHA256SUMS.txt (en el repositorio de Hugging Face)
