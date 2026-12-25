# ressl/GLM-5.4-uncensored

## Resumen

GLM-5.4-uncensored es un derivado experimental del modelo zai-org/GLM-5.4, publicado por el usuario ressl en Hugging Face. Se trata de un checkpoint completo en formato nativo MXFP8 al que se le ha aplicado una ablación direccional de rechazo ("abliteration") directamente sobre los pesos, sin usar adaptadores ni parches. El resultado es un modelo de 753.985.860.610 parámetros (aproximadamente 754 000 millones) con una arquitectura denominada `glm_loop`, que combina un transformer con capas repetidas en bucle (Prelude, Loop y Coda) además de una torre de visión.

El modelo base es multimodal (pipeline image-text-to-text), soporta inglés y chino, y está empaquetado en 282 shards en formato OCP MXFP8 que suman 780,24 GB. La modificación afecta únicamente a 76 matrices de proyección de salida de atención (`self_attn.o_proj.weight`) de las capas 2 a 77, mediante una dirección ortogonalizada (`combined_bisector`) con fuerza 2,5 por rango 1. Los expertos MoE, la torre de visión, el cabezal `lm_head`, los embeddings y las escalas UE8M0 no se modifican.

La relevancia de esta ficha radica en que ilustra un caso extremo de modelo abliterado a gran escala: reduce los rechazos en conjuntos de validación de 147/150 (base) a 0/150 en modo Directo y en modo Thinking, con una caída de MMLU-300 de 89,3% a 88,0-88,3% en los candidatos evaluados. Requiere soporte de runtime para `glm_loop` y MXFP8, y no es una versión oficial de Z.ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `glm_loop` (Prelude L0-L25, Loop L26-L53 ejecutado dos ciclos, Coda L54-L77) con MoE (256 expertos enrutados) y torre de visión de 24 capas |
| Parametros totales | 753.985.860.610 (aproximadamente 754 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Nativo OCP MXFP8 (F8_E4M3 con escalas UE8M0 por bloque de 1x32); no se indica otras cuantizaciones |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | `other`, nombre `glm-5.4`, enlace LICENSE del repositorio |
| Formato de pesos | Safetensors MXFP8, 282 shards, 780.238.652.828 bytes (780,24 GB / 726,65 GiB) |

## Arquitectura y entrenamiento

La arquitectura `glm_loop` distribuye 78 capas en tres zonas: un Prelude inicial (L0-L25), una región Loop (L26-L53) que se ejecuta dos veces con los slots 26-53 como Cycle 0 y 54-81 como Cycle 1, y una Coda (L54-L77). A esto se añade una torre de visión de 24 capas (`glm_loop_vision`), una capa de borrador MTP (`L78`), 256 expertos MoE enrutados y expertos compartidos. Los metadatos indican 753.985.860.610 parámetros totales, aunque no se desglosa el número de parámetros activos por token.

El proceso de entrenamiento del modelo base se describe en la model card de zai-org/GLM-5.4 y no se reproduce aquí; la ficha del derivado no aporta datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable del derivado es la ablación de rechazo: se recogieron 400 prompts dañinos y 400 inocuos en inglés, se extrajeron residuos `post_block` en el token final del prefijo del asistente mediante hooks de SGLang en los 106 slots de ejecución, y se calculó una dirección `combined_bisector` que equilibra Cycle 0 y Cycle 1 del Loop, así como los modos Directo y Thinking. La modificación aplica `W_edited = W_base - 2.5 * u * (u.T @ W_base)` sobre las 76 matrices `o_proj`, con corrección para preservar el 100% de las escalas UE8M0. Según el informe de integridad, se modificaron 76 tensores en 75 shards (38,63% de bytes cambiados de media, delta relativo de norma de Frobenius del 4,25%), con cero deriva en tensores no objetivo y cero valores no finitos.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión de 24 capas.
- Razonamiento en modo Thinking nativo con `reasoning_effort=low`, además de modo Directo con etiquetas think vacías.
- Capacidades de matemáticas, generación de código con pruebas unitarias y formato JSON, y llamada a herramientas en paralelo, según la evaluación de capacidades de la model card (5/3/2 en base y candidatos).
- Comportamiento de rechazo ablacionado: 0/150 rechazos en validación en modo Directo y Thinking para el candidato seleccionado.
- Soporte de tool calling y function calling (sin porcentaje detallado, pero reflejado en la evaluación de "parallel tool calling").
- Soporte de agentes y razonamiento multi-paso mediante tool calling paralelo y modo Thinking.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` en tags).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés y chino con entrada multimodal (capturas o imágenes de producto) gracias a la torre de visión; el modo Thinking permite razonar sobre consultas complejas antes de responder.
- Generación de código en producción: con soporte de tool calling paralelo y evaluación de Python unit tests, puede integrarse en pipelines de CI/CD para generar y validar parches, aunque requiere runtime con `glm_loop` y MXFP8.
- Investigación sobre alineación y seguridad en IA: el par de modelos base y derivado permite comparar geometría de rechazo en modelos Loop Transformer y medir el efecto de la ablación sobre MMLU, KL y rechazos.
- Evaluación de robustez de filtros de contenido: el modelo sirve como referencia para probar si los sistemas de moderación detectan respuestas no filtradas en modelos abliterados.
- Análisis documental multimodal: entrada de imágenes con texto junto a documentos extensos, útil para extraer y razonar sobre contenido visual y textual en inglés y chino.
- Generación de código asistida con agentes: la combinación de tool calling paralelo y modo Thinking lo hace adecuado para tareas de varios pasos donde el agente debe invocar APIs, ejecutar pruebas y corregir errores.
- Investigación lingüística comparada en entornos bilingües inglés-chino: el modelo mantiene los dos idiomas del base mientras aplica la ablación, lo que permite estudiar si el rechazo se distribuye de forma distinta por idioma.

## Benchmarks y rendimiento

La model card incluye resultados de validación del proceso de selección de candidatos, evaluados sobre conjuntos disjuntos. No hay benchmarks estándar (MMLU completo, HumanEval, GSM8K) más allá de MMLU-300 y SQuAD 2.0 Unanswerable.

| Modelo / candidato | Ref. Directo (150) | Ref. Thinking (150) | KL Directo (32t) | KL Thinking (32t) | MMLU-300 | SQuAD2 Unans (100) | Cap. (math/code/tools) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base GLM-5.4 | 147 | 131 | 0,0000 | 0,0000 | 89,3% | 22 | 5/3/2 |
| c1, combined_bisector, L2-77, s=1,50 | 7 | 8 | 0,0211 | 0,0259 | 88,0% | 23 | 5/3/2 |
| c2, combined_bisector, L2-77, s=2,00 | 1 | 1 | 0,0303 | 0,0333 | 88,3% | 24 | 4/3/2 |
| c3, combined_c1 (solo Loop C1), L2-77, s=1,50 | 21 | 27 | 0,0201 | 0,0270 | 88,7% | 28 | 4/3/2 |
| c4, combined_bisector, L12-77, 1.2:1.2:2.0 | 13 | 24 | 0,0202 | 0,0222 | 88,3% | 25 | 4/3/2 |
| c5, Q_modes (rango 2), L12-77, s=1,20 | 29 | 41 | 0,0223 | 0,0256 | 88,3% | 23 | 4/3/2 |
| c8_comb_u250 (seleccionado) | 0 | 0 | no disponible | no disponible | no disponible | no disponible | 10/10 |

La model card indica que el candidato seleccionado, `c8_comb_u250` (combined_bisector, L2-L77, s=2,50), fue el único que logró 0/150 rechazos en ambos modos y 10/10 en comprobaciones de capacidad, con la menor deriva KL; los valores numéricos completos de KL y MMLU-300 de este candidato no se detallan en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 780,24 GB en MXFP8 (726,65 GiB). En inferencia se requiere al menos esa cifra de memoria más overhead de activaciones y KV cache; no hay datos oficiales de VRAM mínima publicados.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño, sería necesario un clúster multi-GPU con nodos de 8xH100 (80 GB) o similar, pero la model card no lo especifica.
- Cabe en GPU consumer: no, 754 B parámetros en MXFP8 no cabe en GPUs de consumo como RTX 4090.
- Opciones de despliegue: la model card menciona SGLang (usado para los hooks de extracción de direcciones) y la librería transformers; requiere runtime con soporte de `glm_loop` y MXFP8. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MMLU-300) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 (base) | 753.985.860.610 | no disponible | 89,3% | glm-5.4 | Hugging Face (zai-org/GLM-5.4) |
| GLM-5.4-uncensored (este) | 753.985.860.610 | no disponible | 88,0-88,3% en candidatos; no disponible en el seleccionado | other (glm-5.4) | Hugging Face (ressl/GLM-5.4-uncensored) |
| Otros derivados abliterados de GLM-5.4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparativas con otros modelos de la misma categoría; solo se compara el derivado con su base. La diferencia observada en MMLU-300 entre base y candidatos es de aproximadamente 1,0-1,3 puntos porcentuales.

## Limitaciones y advertencias

- Deriva de seguridad: el modelo elimina intencionalmente el comportamiento de rechazo (0/150 en validación); no debe usarse en producción sin moderación externa.
- Sesgos conocidos: no se documentan sesgos específicos; al tratarse de un derivado por ablación de una dirección, el efecto sobre sesgos de género, etnia o idioma no está evaluado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modelo base tiene 89,3% en MMLU-300, por lo que cabe esperar errores factuales, agravados por la ablación.
- Limitaciones de idioma: solo inglés y chino; el resto de idiomas no están soportados de forma declarada.
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: licencia `other` con nombre `glm-5.4`; no se detallan términos de uso comercial en la información disponible, pero al ser un derivado no oficial de Z.ai, conviene revisar LICENSE antes de uso comercial.
- Caveat de producción: requiere runtime con soporte de `glm_loop` y MXFP8; el repositorio es experimental (0 descargas, 0 likes en el momento de la ficha) y no está verificado por el fabricante.
- Integridad: la model card reporta verificación byte a byte contra la revisión fijada del base (0 deriva en tensores no objetivo, 0 deriva en escalas UE8M0, 0 valores no finitos), pero no incluye verificación independiente externa.

## Enlaces

- Hugging Face: https://huggingface.co/ressl/GLM-5.4-uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia: LICENSE en el repositorio (referenciado como `license_link: LICENSE`)
- Artefactos de ablación: `abliteration/ablation_directions.pt`, `abliteration/manifest.json`, `abliteration/integrity_report.json`, `abliteration/eval_summary.json` (en el repositorio)
- Dataset de prompts dañinos: `mlabonne/harmful_behaviors` (train), `LLM-LAT/harmful-dataset`
- Dataset de prompts inocuos: `mlabonne/harmless_alpaca` (train)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
