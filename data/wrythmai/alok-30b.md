# WrythmAI/Alok-30B

## Resumen

Alok-30B es un modelo multimodal denso de 29.776.626.688 parámetros (29,78B) desarrollado por WrythmAI, con arquitectura de tipo transformer y encoder visual nativo ViT-G/14 para imagen y vídeo. Está construido sobre el modelo base meta-models/Muse-Glimmer-1.5-30B mediante una consolidación de razonamiento FP32→BF16 y conserva los 809 tensores de visión originales. Su rasgo diferencial es una ventana de contexto nativa de 1M de tokens combinada con un router de razonamiento de cuatro modos ("off", "low", "medium", "high").

El modelo resuelve la disyuntiva entre profundidad de razonamiento y coste de inferencia: el modo "low" alcanza 96,0% en MATH-100 con 334,4 tokens de media, menos de la mitad que el modo "high", y el modo "off" responde en 193,8 tokens. Además, ofrece salida estructurada JSON/YAML con 96,90% de adherencia en IFStruct v1.0 sin decodificación restringida, y una aceleración especulativa sin pérdida (DFlash-2) de 3,07× sobre Q8_0.

Es relevante ahora porque publica cuatro cuantizaciones GGUF con imatrix de 128 chunks que permiten ejecutar el modelo en 14,99 GiB (UD-IQ4_XS), dentro de una GPU de 16 GB, manteniendo un 96,0% de retención de precisión. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (LLM BF16 + encoder ViT-G/14 de imagen y video) |
| Parametros totales | 29.776.626.688 (29,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | BF16 nativo; GGUF: Q8_0, Q6_K, UD-Q4_K_XL, UD-IQ4_XS (imatrix de 128 chunks); proyector mmproj en BF16 y Q8_0; drafter DFlash-2 en INT4-Q4_K |
| Idiomas soportados | Inglés (en), hindi (hi) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 12 shards, 59,6 GB) y GGUF (14,99–27,58 GiB) |

## Arquitectura y entrenamiento

Alok-30B es un modelo denso de 29,78B parámetros construido sobre Muse-Glimmer-1.5-30B mediante un proceso que el autor denomina "consolidación quirúrgica de razonamiento" FP32→BF16 con notación interna `416 A1 + 352 ED-SVD + 320 Rec`, con preservación íntegra de 809/809 tensores de visión nativos. El modelo combina el LLM con un encoder ViT-G/14 que procesa imagen y vídeo a resoluciones de hasta 4096 px. El checkpoint publicado reporta contenido íntegro en BF16 (0 NaN/Inf) y dispone de plantilla de chat `chat_template_v3`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Las innovaciones técnicas destacadas son el router unificado de razonamiento de cuatro modos, la salida estructurada sin decodificación restringida y el acelerador especulativo DFlash-2 (modelo borrador companion en BF16 de 5,54 GB), que reporta 3,07× de speedup (71,7 → 220,0 tok/s en Q8_0) con una retención de precisión plana del 96,0%.

## Capacidades

- Generación de texto conversacional con plantilla de chat dedicada (`chat_template_v3`).
- Razonamiento de nivel competición: matemáticas de olimpiada y problemas STEM de nivel de doctorado.
- Comprensión multimodal de imagen y vídeo mediante ViT-G/14 nativo, con soporte de hasta 4096 px.
- Salida estructurada JSON (97,00%) y YAML (96,80%) sin decodificación restringida.
- Router de razonamiento configurable en cuatro modos ("off", "low", "medium", "high").
- Modo "off" para respuestas cortas y rápidas (193,8 tokens medios) equilibrando precisión y latencia.
- Capacidad multilingüe (inglés, hindi y multilingüe).
- Aceleración por decodificación especulativa con el drafter DFlash-2.
- Compatibilidad con inferencia vía GGUF con `mmproj` para la parte visual.

## Casos de uso

- Razonamiento matemático y científico de alta dificultad: el modelo alcanza 95,83% en AIME '25 y '26, 99,20% en MATH-500 y 91,41% en GPQA Diamond, lo que lo hace útil para tutorización avanzada de olimpiada y auditoría de derivaciones matemáticas.
- Generación de salida estructurada fiable: con 96,90% en IFStruct v1.0 y sin decodificación restringida, se puede usar para emitir JSON/YAML en pipelines automáticos sin capa de validación gramatical adicional.
- Análisis de documentos e imágenes extensos: la ventana de 1M de tokens y el encoder ViT-G/14 permiten procesar documentos largos acompañados de figuras o capturas en una sola pasada.
- Inspección de vídeo: la capacidad de vídeo nativo permite resumir o analizar secuencias, útil en revisión de material audiovisual o control de calidad visual.
- Asistentes con control de coste: el modo "low" del router mantiene 96,0% en MATH-100 con 334,4 tokens de media, lo que reduce coste y latencia en producción frente al modo "high".
- Despliegue en GPU de 16 GB mediante UD-IQ4_XS (14,99 GiB), habilitando ejecución local o en nodos modestos con 96,0% de retención de precisión.
- Aceleración en tiempo real: el drafter DFlash-2 (220 tok/s en Q8_0) permite escenarios interactivos o chat de baja latencia.

## Benchmarks y rendimiento

Los datos fueron medidos sobre los pesos publicados en BF16 en AMD Instinct MI300X (192 GB HBM3) con `llama.cpp` ROCm HIP, protocolo zero-shot uniforme con `reasoning_effort="high"`.

| Benchmark | Alok-30B |
|---|---|
| GPQA Diamond | 91,41% |
| AIME '25 y '26 | 95,83% |
| MATH-500 | 99,20% |
| HMMT Feb '26 | 87,88% |
| IFStruct v1.0 (salida estructurada) | 96,90% (1.938/2.000, 0,0% clips) |
| JSON nativo | 97,00% |
| YAML nativo | 96,80% |
| MMMU-Pro Vision | 77,63% (1.343/1.730) |
| MATH-100 (modo "low") | 96,0% con 334,4 tokens medios |
| DFlash-2 speedup (Q8_0) | 3,07× (71,7 → 220,0 tok/s) |

## Requisitos de hardware

- Inferencia BF16 nativa: 12 shards, repositorio de 59,6 GB; requiere al menos 60 GB de VRAM (MI300X de 192 GB fue el entorno de evaluación). No cabe en GPU de consumo en BF16.
- Cuantizaciones GGUF: la suite oficial cubre de 14,99 GiB (UD-IQ4_XS) a 27,58 GiB (Q8_0). UD-IQ4_XS cabe en una GPU de 16 GB.
- GPU recomendadas: MI300X, A100/H100 para BF16; RTX 4090 (24 GB) para Q8_0 o UD-Q4_K_XL; GPUs de 16 GB para UD-IQ4_XS.
- El proyector visual `mmproj` existe en BF16 y Q8_0, y el drafter DFlash-2 ocupa 5,54 GB en BF16 o 1,88 GB en INT4-Q4_K.
- Despliegue: `llama.cpp` (con ROCm HIP para AMD), integración transformers, y presumiblemente Ollama vía `Modelfile` publicado en el repo GGUF (el soporte exacto de vLLM o TGI no se indica en la información disponible).
- Latencia y throughput: 220 tok/s con DFlash-2 sobre Q8_0; 71,7 tok/s sin el drafter en la misma cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Alok-30B | 29,78B denso | 1M | Texto + imagen + vídeo | Apache 2.0 | Router de 4 modos, DFlash-2 |
| Muse-Glimmer-1.5-30B (base) | 30B (indicado por el nombre) | No disponible | No disponible | No disponible | Modelo base del que deriva |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos en la información disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la información disponible; los kits de evaluación publicados (9 `.eval_results/*.yaml` en el repo) pueden usarse para auditarlos.
- Riesgo de alucinación: como cualquier transformer denso, no dispone de mecanismo explícito de refutación documentado; el modo "high" puede amplificar derivaciones plausibles pero incorrectas.
- Limitación de idiomas: soporte explícito solo de inglés y hindi más "multilingüe" genérico; el rendimiento en castellano no está verificado.
- El contexto de 1M tokens requiere memoria considerable; el uso práctico a esa longitud con KV cache en BF16 puede requerir hardware de 60 GB o superior.
- Comportamiento de salida estructurada con 0% de "clips" reportado en IFStruct; no obstante, la adherencia del 96,90% implica ~3% de fallos que deben validarse en producción.
- La consolidación FP32→BF16 es una técnica propietaria del autor; no hay revisión externa publicada en la información disponible.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales; conviene verificar los términos derivados del modelo base Muse-Glimmer-1.5-30B (no documentados aquí).

## Enlaces

- Modelo principal: https://huggingface.co/WrythmAI/Alok-30B
- Repositorio GGUF: https://huggingface.co/WrythmAI/Alok-30B-GGUF
- Repositorio companion DFlash-2: https://huggingface.co/WrythmAI/Alok-30B-assistant
- Colección oficial Alok-30B: https://huggingface.co/collections/WrythmAI/alok-30b-6b2f8e1718d2a81a94884c5a
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Sitio del autor: https://wrythm.tech
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
