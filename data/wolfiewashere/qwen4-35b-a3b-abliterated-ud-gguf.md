# WolfieWasHere/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

WolfieWasHere/Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF derivada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario WolfieWasHere (los metadatos internos de la model card hacen referencia al espacio SC117). Se trata de una versión "abliterated", es decir, con las direcciones de rechazo eliminadas mediante la técnica de abliteration, aplicada aquí como un transplante de tensores directo sobre los pesos BF16 sin pérdida del modelo base y posterior recuantización con la imatrix oficial de Unsloth.

El modelo base es un Mixture-of-Experts de 35B parámetros totales con aproximadamente 3B parámetros activos por token, e incorpora visión, MTP (multi-token prediction) y una capa de PLE (per-layer embeddings) de 20,5B parámetros. La intervención abliterated afecta exactamente a 78 de las 912 proyecciones de escritura del residual stream en las capas L8–L33, manteniendo los 834 tensores restantes byte-idénticos al modelo oficial.

Su relevancia radica en tres factores: es una de las primeras cuantizaciones GGUF publicadas de Qwen4, ofrece una variante sin censura orientada a red-teaming e investigación de seguridad, y mantiene la fidelidad de cuantización mediante tipos GGML dinámicos por capa. La licencia Apache-2.0 facilita su uso comercial, aunque la naturaleza abliterated introduce caveats importantes de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con Vision, MTP y PLE |
| Parametros totales | 35B (34.531.328 segun safetensors del base) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (tag "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dinamicos por capa (9 tiers UD), mas variantes GSQ-RCO (12–16 GB) y NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo capacidad de un modelo denso mayor. Incorpora tres componentes destacables: un codificador de visión (pipeline image-text-to-text), MTP (multi-token prediction) para decodificación especulativa y una capa PLE de 20,5B parámetros que reside en un segundo shard. El contexto se describe como "long-context" en los tags, sin cifra exacta publicada en la información disponible.

La intervención de WolfieWasHere no reentrena el modelo: realiza un transplante de tensores que ablitera 78 proyecciones de escritura del residual stream en las capas L8–L33 (26 capas × 3 writers) partiendo de BF16 sin pérdida, y recuantiza con la imatrix oficial de Unsloth a los tipos GGML originales por capa. Los 834 tensores restantes quedan byte-idénticos, verificado con hash blake2b. Adicionalmente se aplicó una sincronización de pesos MTP oficial (commit e45bb952) con graft in-place de blk.40.* (30/30 coincidentes, ±0 B). No se documentan datos de entrenamiento, número de tokens ni fases de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso (tag "reasoning").
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Capacidades multilingües limitadas a inglés y chino.
- Modo de decodificación especulativa vía MTP (multi-token prediction).
- Contexto largo (tag "long-context", sin cifra confirmada).
- Comportamiento sin censura (abliterated/uncensored), útil para red-teaming.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes: no disponible en la información.
- Capacidades de audio: no disponibles.

## Casos de uso

- Red-teaming y evaluación de seguridad: la variante abliterated permite a equipos de seguridad probar la robustez de filtros y políticas sobre un modelo que ya no rechaza por alineamiento, facilitando la identificación de vectores de ataque.
- Investigación sobre abliteration: comparar el comportamiento del modelo abliterated frente al original Qwen4-35B-A3B permite estudiar qué capacidades se degradan y cuáles se preservan tras eliminar las direcciones de rechazo.
- Despliegue local en hardware de consumo: al ser GGUF con tiers dinámicos y variantes de 12–16 GB, puede ejecutarse en GPUs consumer mediante llama.cpp u Ollama, algo inviable con el BF16 original.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer información de capturas, diagramas o formularios en inglés y chino.
- Generación de contenido en chino e inglés: útil para tareas de redacción y traducción entre ambos idiomas, los únicos declarados.
- Inferencia en pipelines con llama.cpp: integrable en servicios que requieran el runtime GGUF estándar, con tipos por capa optimizados para calidad/tamaño.
- Experimentación con decodificación especulativa: el soporte MTP permite medir aceleraciones de throughput en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del tier. La variante GSQ-RCO ocupa 12–16 GB; los tiers UD estándar de un MoE de 35B suelen requerir entre 18 y 24 GB en cuantizaciones Q4, y más en Q6/Q8 (no confirmado en la información).
- GPU recomendadas: para los tiers pequeños, RTX 4090 (24 GB) o RTX 3090; para tiers altos o contexto largo, A100 40/80 GB o H100.
- Cabe en GPU consumer: sí, en los tiers de 12–16 GB y presumiblemente en Q4 dentro de 24 GB; requiere verificación por tier.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF); vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: no disponibles. El MoE con ~3B activos y MTP debería ofrecer throughput superior a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B | ~3B | no disponible | Apache-2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B | ~3B | no disponible | Apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | Apache-2.0 | safetensors |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B | ~3B | no disponible | Apache-2.0 | GGUF (12–16 GB) |

## Limitaciones y advertencias

- La abliteration elimina las direcciones de rechazo, lo que puede producir contenido dañino, sesgado o inseguro sin filtros; no apto para producción orientada a usuarios finales sin moderación externa.
- Riesgo elevado de alucinación y de respuestas no alineadas; el modelo no ha pasado (o ha visto revertido) el alineamiento de seguridad del original.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- La longitud de contexto no está confirmada numéricamente; el tag "long-context" no aporta cifra.
- Aunque la licencia es Apache-2.0, el uso comercial de una variante abliterated puede acarrear responsabilidad legal por el contenido generado; conviene revisar políticas de uso aceptable.
- El repo pesa 272,4 GB, lo que implica descargas grandes y almacenamiento considerable.
- No hay benchmarks publicados que permitan cuantificar la degradación respecto al original.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/WolfieWasHere/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
