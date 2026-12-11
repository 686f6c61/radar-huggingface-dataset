# saimcodes/Inkling-2-Mini-LA-REAP-64E-GGUF

## Resumen

Inkling-2-Mini-LA-REAP-64E-GGUF es una distribución cuantizada en formato GGUF del modelo multimodal Inkling-2-Mini, publicado por el desarrollador independiente Muhammad Saim (saimcodes) bajo licencia Apache 2.0. El trabajo aplica una técnica propia de compresión denominada LA-REAP (Loop-Aware REAP), que combina poda de expertos estratificada por pasada y destilación de escalas de bloque GGUF anclada en L2, con el objetivo de reducir un MoE de 128 expertos a 64 expertos preservando la mayor parte de la capacidad del modelo original. El resultado es un modelo de aproximadamente 13.800 millones de parámetros totales que puede ejecutarse íntegramente en una GPU de consumo de 12 GB (RTX 3060), manteniendo la torre de visión y habilitando decodificación especulativa DSpark.

La relevancia de esta ficha radica en que documenta un caso poco habitual: una compresión académica con preprint en Zenodo, código reproducible en GitHub y telemetría verificada de VRAM, RAM y throughput en hardware de gama media. Frente a las cuantizaciones convencionales, el autor publica ablaciones comparativas de fidelidad distribucional (KLD, acuerdo top-1, perplejidad en WikiText-2) entre variantes de poda, lo que permite evaluar el coste real de la compresión.

El modelo se distribuye en varias cuantizaciones (IQ4_XS, LA-Q4_Mix, Q4_K_M, Q8_0) junto con archivos auxiliares: proyector de visión en F16, drafter especulativo DSpark en Q8_0 y una matriz de importancia de 392 entradas. La información sobre idiomas soportados y longitud de contexto nativa del modelo base no está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), poda LA-REAP de 128 a 64 expertos |
| Parametros totales | 13.836.254.208 (~13,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el quickstart usa `-c 16384`) |
| Tipos de cuantizacion | IQ4_XS (7,74 GB), LA-Q4_Mix (8,86 GB), Q4_K_M (9,31 GB), Q8_0 (14,81 GB); proyector de visión F16; drafter DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors nativos en el repo base `saimcodes/Inkling-2-Mini-LA-REAP-64E` |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts multimodal con torre de visión, del que esta distribución conserva 64 de los 128 expertos originales mediante LA-REAP. La técnica combina tres componentes según el preprint del autor: poda de expertos estratificada por pasada (pass-stratified expert pruning), selección de expertos basada en masa y en media (variantes `mass`, `mean`, `hybrid`, `max_only`) y destilación diferenciable de escalas de bloque GGUF anclada en L2. El repositorio incluye una matriz de importancia de 392 entradas generada con imatrix, empleada para guiar la cuantización mixta de precisión (4/5 bits) de la variante LA-Q4_Mix.

Los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación documentada se centra en la compresión: las ablaciones publicadas comparan variantes de poda sobre fidelidad distribucional, con la mejor variante (`LA-REAP-64E-tier1_1epoch_step40_disk`) alcanzando KLD medio de 0,5193, acuerdo top-1 del 73,46% y perplejidad de 12,88 en WikiText-2. El paquete incluye además un drafter especulativo DSpark (Q8_0, 0,504 GB) que habilita decodificación especulativa en llama.cpp mediante `--spec-type draft-dspark`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas: GSM8K del 88,3% en la variante LA-Q4_Mix con `reasoning_effort=low`.
- Generación de código: HumanEval del 44,0% con pruebas unitarias de Python ejecutadas.
- Comprensión de imágenes (image-text-to-text) mediante el proyector `mmproj-F16.gguf`.
- Grounding de interfaz de usuario: 5/5 en Set-of-Marks con Playwright sobre RTX 3060.
- Decodificación especulativa DSpark integrada en llama.cpp (hasta 50,94 tok/s en IQ4_XS, 58,0 tok/s en edición de código, 55,3% de tasa de aceptación).
- Compatibilidad con endpoints (`endpoints_compatible` según tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking / etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con la cuantización IQ4_XS (7,74 GB) el modelo cabe en una RTX 3060 de 12 GB con visión y DSpark activos, usando 1,29 GiB de RAM de sistema, lo que permite desplegar un chatbot multimodal en un equipo de escritorio sin servidor dedicado.
- Automatización de interfaz de usuario: el modelo alcanza 5/5 en grounding Set-of-Marks con Playwright a 3,01 s/paso, adecuado para agentes que localizan elementos de UI a partir de capturas de pantalla; se recomienda SoM frente a coordenadas crudas (0/5 en crudo).
- Edición de código asistida en local: con 58,0 tok/s en tareas de edición de código y HumanEval del 44,0%, sirve para autocompletado y refactorización en entornos con requisitos de privacidad donde no se puede enviar código a la nube.
- Razonamiento matemático de nivel escolar: GSM8K del 88,3% en modo de razonamiento bajo lo hace utilizable para tutores automáticos o verificación de problemas aritméticos en pipelines educativos.
- Procesamiento de documentos con imagen: la torre de visión F16 permite extraer información de capturas, formularios o diagramas en flujos de digitalización por lotes ejecutados en hardware modesto.
- Prototipado e investigación en compresión de MoE: el paquete incluye imatrix, drafter, ablaciones y toolkit de reproducción (`inkling-prune`), lo que permite reproducir experimentos de poda y cuantización sobre el mismo checkpoint.
- Despliegue en endpoints compatibles: la etiqueta `endpoints_compatible` facilita servir el modelo a través de infraestructuras que aceptan la API de llama.cpp, con contexto configurable hasta 16.384 tokens en el ejemplo del autor.

## Benchmarks y rendimiento

Resultados publicados por el autor (tamaños de muestra entre paréntesis):

| Benchmark | Resultado | Referencia (128E sin podar) |
|---|---|---|
| ARC-Challenge (250) | 84,8% | 95,2% |
| HellaSwag (200) | 56,5% | 64,0% |
| MMLU-Pro (200) | 19,0% | 36,5% |
| GSM8K (60) | 88,3% | no disponible |
| HumanEval (50) | 44,0% | no disponible |
| Playwright UI Grounding (Set-of-Marks) | 5/5 (100%) | no disponible |
| Playwright UI Grounding (coordenadas crudas) | 0/5 (0%) | no disponible |

Fidelidad distribucional de las variantes de poda (ablaciones del autor):

| Variante | KLD medio ↓ | Acuerdo top-1 ↑ | PPL WikiText-2 ↓ |
|---|---|---|---|
| freq_only_64e | 1,0628 | 70,27% | 13,15 |
| pooled_reap_mean_64e | 0,7337 | 66,62% | 14,82 |
| pooled_reap_mass_64e | 0,5793 | 72,47% | 12,94 |
| la_reap_mean_64e | 0,7108 | 67,75% | 14,69 |
| la_reap_mass_64e | 0,5484 | 72,79% | 12,93 |
| la_reap_hybrid_64e | 0,5260 | 73,41% | 12,93 |
| la_reap_max_only_64e | 0,5768 | 72,36% | 13,07 |
| la_reap_hybrid_64e_tier0_disk | 0,5255 | 73,36% | 12,94 |
| LA-REAP-64E-tier1_1epoch_step40_disk | 0,5193 | 73,46% | 12,88 |

Telemetría en RTX 3060 12 GB + 16 GB RAM (según el autor):

| Configuración | VRAM pico | RAM pico | Decode | DSpark |
|---|---|---|---|---|
| IQ4_XS + mmproj-F16 + DSpark | ~11.780 MiB (asignación servidor ≤11.234 MiB) | 1,29 GiB | no disponible | 50,94 tok/s (58,0 en edición de código) |
| LA-Q4_Mix + mmproj-F16 + DSpark | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 7,74 GB (IQ4_XS), 8,86 GB (LA-Q4_Mix), 9,31 GB (Q4_K_M), 14,81 GB (Q8_0), más 0,639 GB del proyector de visión y 0,504 GB del drafter DSpark.
- GPU recomendadas: RTX 3060 12 GB para IQ4_XS y LA-Q4_Mix (configuración verificada por el autor); 12-16 GB para Q4_K_M; 24 GB para Q8_0 como referencia de calidad.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con visión y DSpark activos según la telemetría publicada; en Windows 11 se recomienda IQ4_XS por el overhead de ~550 MiB del sistema operativo.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-fa on`, caché K/V en `q8_0`, `--jinja` y decodificación especulativa DSpark; compatible con endpoints según tags. Otras opciones como vLLM, Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput: 50,94 tok/s en decodificación con DSpark (IQ4_XS), 58,0 tok/s en edición de código con 55,3% de aceptación; 3,01 s/paso en grounding SoM; RAM de sistema de 1,29 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LA-REAP-64E (esta ficha) | ~13,8 B (MoE 64E podado) | no disponible | Apache 2.0 | GGUF + safetensors en HF | Multimodal, DSpark, cabe en 12 GB |
| Inkling-2-Mini (base, 128E) | no disponible | no disponible | Apache 2.0 | HF (`thinkingmachines/Inkling-2-Mini`) | Referencia sin podar: ARC 95,2%, HellaSwag 64,0%, MMLU-Pro 36,5% |
| Inkling-2-Mini-LA-REAP-64E-Coder | ~13,8 B | no disponible | Apache 2.0 | HF (`saimcodes/...-Coder-GGUF`) | Variante especializada en código, 54,0 tok/s medio y 61,9 tok/s en edición |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- La poda de 128 a 64 expertos degrada claramente el rendimiento: MMLU-Pro cae del 36,5% al 19,0% y HellaSwag del 64,0% al 56,5% respecto al modelo sin podar.
- El grounding por coordenadas crudas falla por completo (0/5); es imprescindible usar Set-of-Marks.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks con muestras pequeñas (50-250 ejemplos) tienen alta varianza.
- Idiomas soportados y longitud de contexto nativa no documentados; el ejemplo de despliegue limita el contexto a 16.384 tokens.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción; el modelo base pertenece a Thinking Machines y conviene revisar sus términos.
- La telemetría de VRAM y throughput está medida en una única configuración (RTX 3060 12 GB, Windows 11) y puede no trasladarse a otros entornos.
- Soporte de tool calling y modo thinking no confirmados en la documentación disponible.
- El ecosistema de inferencia está centrado en llama.cpp; otras herramientas (vLLM, TGI) no están validadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-GGUF
- Pesos safetensors nativos: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E
- Variante Coder: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.25058774
- PDF del paper en GitHub: https://github.com/saim-x/inkling-prune/blob/main/paper/saim2026_loop_aware_moe_compression.pdf
- Código y benchmarks: https://github.com/saim-x/inkling-prune
- ORCID del autor: https://orcid.org/0009-0002-0077-6012
- Perfil del autor en X: https://x.com/saimcodes
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
