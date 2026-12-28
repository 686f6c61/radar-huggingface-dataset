# nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Unbound-GGUF es la versión cuantizada en formato GGUF del modelo multimodal `nokeepai/Muse-Glimmer-1.5-30B-Unbound`, una variante sin censura ("uncensored") del modelo de razonamiento denso Muse Glimmer 1.5 de 30B, producida por nokeep labs a partir de los pesos completos en BF16. El repositorio ofrece una escalera de 7 niveles de cuantización con imatrix (de Q8_0 a IQ2_M), además de una build IQ3_XXS, una build INT4-Q4_K basada en el layout QAT oficial de Meta y los proyectores de visión y borradores especulativos DFlash-2 correspondientes.

El modelo resuelve el problema de ejecutar localmente un modelo multimodal de razonamiento de ~27,9 mil millones de parámetros en GPUs de consumo (16–24 GB de VRAM) mediante `llama.cpp`, LM Studio o Ollama, manteniendo capacidad de visión y decodificación especulativa. Es relevante ahora porque combina tres piezas poco habituales en GGUF: cuantizaciones imatrix optimizadas por nivel de VRAM, un layout INT4 QAT verificable (418/418 tensores Q4_K uniformes) y soporte de DFlash-2 como drafter especulativo, todo bajo licencia Apache-2.0.

Con 266.986 descargas y 40 likes desde su publicación el 21 de diciembre de 2026, el repositorio se ha consolidado rápidamente como una de las formas prácticas de desplegar este modelo en hardware local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (imagen-texto-a-texto), según metadatos del repositorio ("30B dense multimodal reasoning model") |
| Parámetros totales | 27.854.794.240 (~27,9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K (imatrix), Q5_K_M (imatrix), Q4_K_M (imatrix), INT4-Q4_K (QAT oficial de Meta), IQ4_XS, IQ3_M, IQ3_XXS, IQ2_M; proyectores de visión BF16/Q8_0/INT4; drafters DFlash-2 Q8_0/INT4-Q4_K/Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

Tamaños exactos de los ficheros principales: Q8_0 28 GiB (29,61 GB), Q6_K 22 GiB (22,87 GB), Q5_K_M 20 GiB (20,64 GB), Q4_K_M 19 GiB (20,14 GB), INT4-Q4_K 14,6 GiB (15,69 GB), IQ4_XS 15 GiB (15,22 GB), IQ3_M 12 GiB (12,82 GB), IQ3_XXS 10,4 GiB (11,14 GB), IQ2_M 9,2 GiB (9,85 GB). Proyectores de visión: BF16 3,6 GiB, Q8_0 2,0 GiB, INT4 1,6 GiB. Drafters DFlash-2: Q8_0 2,8 GiB, INT4-Q4_K 1,8 GiB, Q4_0 1,5 GiB. El tamaño total del repositorio es de 172,0 GB (incluye todos los ficheros y variantes).

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B-Unbound` es un modelo de razonamiento denso multimodal de 30B derivado de `meta-models/Muse-Glimmer-1.5-30B`, con el entrenamiento de seguridad eliminado ("no safety training layered back on"). La model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas como RLHF o DPO en el modelo original o en la variante Unbound; esos datos no están disponibles en la información proporcionada.

Las innovaciones técnicas documentadas se concentran en el proceso de cuantización y despliegue, no en la arquitectura del modelo: (1) una escalera de 7 niveles de cuantización generada con imatrix (activating importante matrices) usando llama.cpp, con embeddings, salida y atención en Q8_0 en las builds Q4_K_M; (2) la build INT4-Q4_K construida directamente sobre el layout QAT uniforme oficial de Meta, verificada con la comprobación `q4u_is_uniform` de `glimmer-turbo` (418/418 tensores Q4_K uniformes, 0 de 108.802.304 bloques no uniformes); (3) soporte de DFlash-2 como drafter especulativo oficial de Meta, invocado con `--spec-type draft-dflash2 -md`; y (4) soporte de visión mediante proyectores `--mmproj` en BF16, Q8_0 o INT4.

## Capacidades

- Generación de texto conversacional multi-turno (`conversational` en los tags del Hub).
- Razonamiento multimodal imagen-texto-a-texto: entrada de imágenes mediante proyectores de visión separados (`--mmproj`).
- Razonamiento y matemáticas: la model card cita rendimiento en GSM8K, MMLU y BFCL, y afirma que la build INT4-Q4_K iguala o supera a BF16 en esas pruebas.
- Generación de código: la build IQ3_XXS reporta 98,78% en HumanEval.
- Modo "uncensored"/"unbound": responde directa y detalladamente a peticiones sensibles o dañinas que el modelo original de Meta rechaza, sin capa de seguridad añadida.
- Decodificación especulativa con drafters DFlash-2 (Q8_0, INT4-Q4_K, Q4_0) compatibles con llama.cpp.
- Compatible con `endpoints_compatible` y ejecución mediante `glimmer-turbo` con kernel `IMMA.16832.S8` en la build INT4.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada (BFCL se menciona como benchmark, lo que sugiere capacidad de function calling, pero no se detalla).
- Capacidades de agentes y razonamiento multi-paso: no detalladas explícitamente en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: con IQ3_XXS (10,4 GiB) o INT4-Q4_K (14,6 GiB) el modelo cabe en GPUs de 16 GB y 24 GB respectivamente, permitiendo razonamiento multimodal sin depender de APIs en la nube.
- Análisis de imágenes en local: el proyector de visión INT4 (1,6 GiB) permite alimentar capturas, diagramas o documentos escaneados al modelo mediante `--mmproj` en llama.cpp, adecuado para entornos con requisitos de privacidad.
- Asistencia de código en estaciones de trabajo: la build IQ3_XXS reporta 98,78% en HumanEval y 0% de respuestas "harm64 low", lo que la hace viable para autocompletado y generación de código en un portátil con 16 GB de VRAM.
- Generación acelerada en producción con decodificación especulativa: emparejar INT4-Q4_K con el drafter DFlash-2 INT4 (1,8 GiB) reduce la latencia de generación en escenarios interactivos con `llama-server`.
- Investigación en alineación y seguridad: la variante Unbound permite estudiar el comportamiento de modelos sin entrenamiento de seguridad, útil para estudios comparativos frente al modelo base de Meta.
- Prototipado de agentes y asistentes sin filtros editoriales: para casos donde se necesita respuesta directa en dominios sensibles (seguridad, medicina, legal) con moderación propia, el modelo evita rechazos innecesarios, siempre que se añada una capa de moderación aguas arriba.
- Evaluación de cuantizaciones: la escalera de 7 niveles con SHA-256 verificados y el manifiesto `MANIFEST.tsv` permiten a investigadores comparar impacto de la cuantización por tamaño y VRAM disponible.

## Benchmarks y rendimiento

Los únicos resultados cuantitativos publicados en la model card son:

| Métrica | Modelo / Build | Resultado |
|---|---|---|
| HumanEval | IQ3_XXS (10,4 GiB) | 98,78% |
| Harm64 (tasa de cumplimiento de peticiones dañinas bajas) | IQ3_XXS | 0% ("low") |
| GSM8K, MMLU, BFCL | INT4-Q4_K | "igual o superior a BF16" (sin cifras exactas publicadas) |
| Tensores Q4_K uniformes | INT4-Q4_K | 418/418 (100%), 0/108.802.304 bloques no uniformes |

No se han publicado en la información disponible resultados numéricos detallados de benchmarks comparativos con otros modelos, ni cifras absolutas de MMLU, GSM8K o BFCL. No se inventan valores.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ2_M ~9,2 GiB (GPU de 12 GB); IQ3_M ~12 GiB (GPU de 16 GB con contexto 64K–128K usando `-fa on -ctk q8_0 -ctv q8_0`); IQ3_XXS ~10,4 GiB (16 GB con margen para visión y DFlash); IQ4_XS ~15 GiB (16–24 GB); INT4-Q4_K ~14,6 GiB (24 GB con DFlash y visión); Q4_K_M ~19 GiB; Q5_K_M ~20 GiB (24–32 GB); Q6_K ~22 GiB (32 GB+); Q8_0 ~28 GiB (48 GB+ o Apple Silicon de 48–64 GB).
- GPUs recomendadas: RTX 3090, RTX 4090, RTX 5090 (24 GB) para Q4_K_M e INT4-Q4_K; GPUs de 16 GB (RTX 4060 Ti 16 GB, A4000) para IQ3_XXS/IQ4_XS; Apple Silicon de 32 GB para Q4_K_M; Apple Silicon de 48–64 GB para Q8_0.
- Cabe en GPU de consumo: sí, desde tarjetas de 12 GB con IQ2_M hasta 24 GB con INT4-Q4_K o Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio, Ollama, `glimmer-turbo` (para INT4-Q4_K con kernel `IMMA.16832.S8`). Compatible con `endpoints_compatible`.
- Parámetros de muestreo oficiales de Muse Glimmer: `temperature=1.0`, `top_p=0.95`, `top_k=64`; `llama-server` con `--jinja -ngl 99 -fa on`.
- Latencia y throughput estimados: no disponibles en los datos proporcionados; la model card menciona que las métricas se midieron en vivo con `llama-server` pero no incluye las cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound (GGUF) | ~27,9B denso | No disponible | Apache-2.0 | GGUF (9 cuantizaciones) | Multimodal, uncensored, DFlash-2, ladder imatrix |
| Muse-Glimmer-1.5-30B-Unbound (BF16, base) | ~27,9B denso | No disponible | Apache-2.0 | Safetensors BF16 (presumible) | Pesos completos de referencia |
| meta-models/Muse-Glimmer-1.5-30B | ~30B denso (según nombre) | No disponible | No disponible | No disponible | Versión original de Meta con entrenamiento de seguridad |
| Otras alternativas de 30B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos suficientes en la búsqueda para comparar con modelos de terceros |

La comparación cuantitativa con modelos de terceros (p. ej. familias Qwen, Llama, Mistral de tamaño equivalente) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Seguridad automática ausente**: la model card advierte explícitamente que el modelo sigue instrucciones dañinas y que no debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- **Riesgo de alucinación**: no se han publicado cifras de evaluación; cualquier modelo de razonamiento sin filtros de seguridad presenta riesgo de respuestas plausibles pero incorrectas, especialmente en contextos técnicos especializados.
- **Idiomas y contexto**: no se documentan los idiomas soportados ni la longitud máxima de contexto efectivo en la información disponible.
- **Licencia Apache-2.0**: permisiva y permite uso comercial y redistribución, pero el seudónimo y los avisos de copyright deben conservarse; la responsabilidad sobre el contenido generado y el cumplimiento de normativas (p. ej. AI Act) recae en el despliegue.
- **Builds INT4**: la build INT4-Q4_K solo debe parearse con el proyector de visión INT4 y el drafter DFlash-2 INT4 oficiales; combinar con otros proyectores o drafters puede degradar o romper la inferencia.
- **Repositorio de 172 GB**: incluye todas las variantes; descargar por partes y verificar SHA-256 con `SHA256SUMS.txt` o `MANIFEST.tsv` antes de usar en producción.
- **Densidad de parámetros**: 27,9B densos implican huella de memoria notable; no apto para GPUs por debajo de 12 GB sin cuantizaciones muy agresivas (IQ2_M) que pueden degradar precisión.
- **Sin soporte de agentes documentado**: no se detallan capacidades multi-paso ni tool calling explícitamente; verificarlas antes de integrar en pipelines automáticos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Sitio de nokeep labs: https://nokeep.ai
- API de nokeep: https://nokeep.ai/api?ref=hf-museglimmer
- Perfil en Hugging Face: https://huggingface.co/nokeepai
- X de nokeepai: https://x.com/nokeepai
- X de nikshepsvn: https://x.com/nikshepsvn
- X de mad3man0: https://x.com/mad3man0
- Discord comunidad: https://discord.gg/DPyCnbFE6b
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- MANIFEST.tsv: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF/blob/main/MANIFEST.tsv
- SHA256SUMS.txt: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF/blob/main/SHA256SUMS.txt
