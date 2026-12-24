# sprappcom/kat-coder-v25-dev-pqm

## Resumen

`sprappcom/kat-coder-v25-dev-pqm` es el contenedor `.oqm` en variante k4h del modelo Oaica 35B A3B, un modelo MoE de código y tool calling derivado de `Kwaipilot/KAT-Coder-V2.5-Dev` (familia Qwen3.5-MoE, 35B de parámetros totales con 3B activos). El repositorio pertenece al carril k4h de `oaica/oaica-35b-a3b` (el carril bf16 vive en ese otro repo) y el sufijo `-dev` es un identificador histórico congelado. No es un fine-tune ni un merge: el autor declara linaje sin modificar respecto al modelo upstream.

Su relevancia práctica es que empaqueta los pesos en un contenedor propietario `.oqm` con packing `--cpu-moe-passthrough`: los expertos enrutados se almacenan también en una región mapeable por CPU, de modo que el bloque MoE puede permanecer en el host y el modelo arranca sin GGUF y con cualquier cantidad de VRAM, incluso 0 GB, a cambio de tráfico host↔dispositivo. El repo ocupa 39,9 GB e incluye el tokenizador `kat_v25.tok` (`apexneu_unified_48k_v5`).

La licencia es mixta y restrictiva: los pesos base son Apache-2.0 (Kwaipilot / Kuaishou), pero el formato `.oqm` y el motor `oaica` (Rust/CUDA) son propietarios de BizTransit Sdn Bhd bajo `biztransit-proprietary`. El modelo solo declara inglés y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer de la familia Qwen3.5-MoE (tag `gated-deltanet` en los metadatos del repo) |
| Parametros totales | 35B (denominación del modelo: 35B-A3B) |
| Parametros activos | 3B (denominación A3B) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de servicio usa `--max-seq 8192` |
| Tipos de cuantizacion | No disponible (empaquetado k4h en contenedor `.oqm`; no se detalla el esquema numérico) |
| Idiomas soportados | Inglés y código (`en`, `code`) |
| Licencia | Mixta: pesos base Apache-2.0; contenedor `.oqm` y motor `oaica` bajo `biztransit-proprietary` (`license: other`) |
| Formato de pesos | Contenedor propietario `.oqm` (variante k4h) + tokenizador `.tok`; sin GGUF |

## Arquitectura y entrenamiento

El modelo base es `Kwaipilot/KAT-Coder-V2.5-Dev`, un MoE de la familia Qwen3.5-MoE con 35B de parámetros totales y 3B activos, orientado a generación de código y tool calling. Los tags del repositorio incluyen `gated-deltanet`, lo que apunta a componentes de atención lineal de tipo Gated DeltaNet en la arquitectura, y `oqm`/`k4h` referidos al formato de empaquetado. El autor indica explícitamente que no hay fine-tune ni merge: el linaje es el upstream sin modificar.

La model card no aporta datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO ni procesos de post-entrenamiento). La innovación declarada está en el empaquetado: el archivo `oaica-35b-a3b-260827-k4h.oqm` (39.870.623.744 bytes) usa `--cpu-moe-passthrough`, que duplica los expertos enrutados en crudo en una región mapeable por CPU para poder mantener el bloque MoE en el host. Existe además `kat_v25.pqm`, nombre legado byte a byte idéntico (mismo sha256), conservado porque el identificador ya se distribuyó.

## Capacidades

- Generación de texto y código en inglés, con foco en tareas de programación.
- Tool calling / function calling (tag explícito `tool-calling`).
- Razonamiento multi-paso y uso en agentes de código, heredado del modelo base KAT-Coder.
- Despliegue con descarga parcial de expertos a CPU (`--n-cpu-moe`, `--moe-cache-experts`), lo que permite ejecución híbrida host/GPU.
- Arranque autónomo sin GGUF mediante `OAICA_OQM_STANDALONE=1`.
- Compatibilidad con los nombres de variable antiguos `PRISMX_PQM*` / `PRISM_PQM*` / `PRISMX_TOKENIZER`, reescritos al arranque con aviso de deprecación.
- No se declaran capacidades de visión, audio ni modo thinking en este repositorio (la variante con torre de visión es un repo hermano).

## Casos de uso

- Asistente de código en IDE o CLI: el modelo puede autocompletar y refactorizar en inglés y lenguajes de programación, con tool calling para invocar linters, compiladores o tests desde el propio bucle del agente.
- Agentes de reparación de issues: con razonamiento multi-paso y llamadas a herramientas, encaja en pipelines que leen el repositorio, ejecutan tests y proponen parches.
- Despliegue en máquinas sin GPU: gracias al packing `--cpu-moe-passthrough` y `--n-cpu-moe`, el modelo arranca con 0 GB de VRAM usando CPU para los expertos, útil para entornos de desarrollo o CI sin acelerador.
- Servidor de inferencia con presupuesto de VRAM ajustado: se puede fijar `--max-batch 1 --max-seq 8192` y derivar parte de los expertos a host para encajar en GPUs de gama media.
- Evaluación de modelos de código en investigación: al ser un contenedor reproducible con tokenizador incluido, sirve para comparar el comportamiento del upstream KAT-Coder sin depender de stacks GGUF.
- Generación de código en pipelines internos: el formato `.oqm` y el motor `oaica` permiten un servicio HTTP propio (`oaica_server ... 0.0.0.0:<puerto>`) para integraciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica. El repo pesa 39,9 GB en disco; el autor afirma que el packing funciona con cualquier VRAM, incluida 0 GB, derivando expertos a CPU.
- GPU recomendadas: no disponible. No se citan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, según el autor, porque el bloque MoE puede quedarse en host; no se especifica qué tarjetas ni con qué latencia.
- Opciones de despliegue: motor propietario `oaica` (`oaica_server`) con variables `OAICA_OQM`, `OAICA_OQM_STANDALONE` y `OAICA_TOKENIZER`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y el formato `.oqm` no es GGUF.
- Parámetros de servicio de ejemplo: `--n-cpu-moe 28 --moe-cache-experts 2048 --max-batch 1 --max-seq 8192`.
- Latencia y throughput: no disponible; el autor advierte del coste de tráfico host↔dispositivo al derivar expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sprappcom/kat-coder-v25-dev-pqm` (este) | 35B totales / 3B activos | No disponible (ejemplo con 8192) | Sin benchmarks publicados | Pesos Apache-2.0; contenedor y motor propietarios | HF, formato `.oqm` con motor `oaica` |
| `Kwaipilot/KAT-Coder-V2.5-Dev` (upstream) | 35B totales / 3B activos | No disponible | No disponible en esta ficha | Apache-2.0 | HF, pesos estándar |
| `oaica/oaica-35b-a3b` (carril bf16) | 35B totales / 3B activos | No disponible | No disponible | Pesos Apache-2.0; capa propietaria | HF, mismo ecosistema `oaica` |
| `oaica/oaica-35b-a3b-vision` | 35B totales / 3B activos | No disponible | No disponible | Pesos Apache-2.0; capa propietaria | HF, añade torre de visión |

## Limitaciones y advertencias

- Licencia restrictiva en la práctica: aunque los pesos base son Apache-2.0, el contenedor `.oqm` y el motor `oaica` son propietarios de BizTransit Sdn Bhd; el uso en producción depende de aceptar esa capa.
- Solo inglés y código: no hay soporte multilingüe declarado, a diferencia de las variantes Malay del mismo ecosistema.
- Dependencia de un runtime propietario: sin el binario `oaica` no hay forma documentada de cargar el `.oqm`; no hay conversión a GGUF ni integración con stacks estándar.
- Rendimiento no verificado: cero descargas y cero likes en el momento de la consulta, y ausencia total de benchmarks; no hay evidencia pública de calidad frente al upstream.
- Riesgo de alucinación en código: no se documentan evaluaciones de corrección ni tasas de error; en tareas de programación conviene validar con tests.
- Advertencia de nomenclatura: el sufijo `-dev` es histórico y está congelado; el repo es el carril k4h, no el conjunto completo de artefactos.
- El empaquetado k4h prioriza compatibilidad de memoria sobre velocidad: derivar expertos a CPU implica tráfico host↔dispositivo y latencia adicional no cuantificada.
- Los parámetros de servicio del ejemplo (`--max-seq 8192`) no garantizan que el contexto máximo real del modelo sea ese valor.

## Enlaces

- Hugging Face: https://huggingface.co/sprappcom/kat-coder-v25-dev-pqm
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Carril bf16 y conjunto completo de artefactos: https://huggingface.co/oaica/oaica-35b-a3b
- Variante con torre de visión: https://huggingface.co/oaica/oaica-35b-a3b-vision
- Variantes Malay: https://huggingface.co/oaica/oaica-35b-a3b-malay · https://huggingface.co/oaica/oaica-35b-a3b-malay-coder · https://huggingface.co/oaica/oaica-35b-a3b-malay-agents · https://huggingface.co/oaica/oaica-35b-a3b-malay-vision
- Aviso de licencia y atribución: https://huggingface.co/oaica/oaica-35b-a3b-dev/blob/main/NOTICE
