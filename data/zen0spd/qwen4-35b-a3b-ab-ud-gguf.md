# zen0spd/Qwen4-35B-A3B-AB-UD-GGUF

## Resumen

Qwen4-35B-A3B-AB-UD-GGUF es una cuantización GGUF "abliterated" (sin censura) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta variante la publica el usuario zen0spd a partir de la cuantización dinámica oficial de Unsloth, aplicando una técnica de "tensor transplant" que modifica únicamente 78 de las 912 matrices del modelo para eliminar los mecanismos de rechazo, manteniendo el resto de tensores byte a byte idénticos al original.

El modelo base combina 35 mil millones de parámetros totales con unos 3 mil millones activos por token, e incorpora componentes adicionales como visión, predicción multi-token (MTP) y una capa de n-gramas por capa de 20,5 mil millones de parámetros. Esta ficha se centra en la versión GGUF abliterated, pensada para ejecución local con llama.cpp y orientada a casos de red-teaming, investigación sobre alineación y despliegues donde se requiere un comportamiento sin restricciones de rechazo.

Es relevante ahora porque demuestra una metodología de abliteración quirúrgica y auditable (con verificación criptográfica blake2b) sobre un MoE multimodal de contexto largo, y porque ofrece todos los niveles de cuantización en un único repositorio de 272,4 GB, lo que facilita su adopción tanto en GPU de consumo como en servidores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con visión, MTP y capa n-gram PLE por capa |
| Parámetros totales | 35B (34.531.328 según safetensors del repo) |
| Parámetros activos | 3B |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantización | GGUF dinámicos (9 niveles/tiers), con imatrix oficial de Unsloth |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que reduce el coste de cómputo en inferencia frente a un modelo denso del mismo tamaño. Incluye tres componentes adicionales: un codificador de visión (pipeline image-text-to-text), predicción multi-token (MTP, con tensores `blk.40.*`) y una capa de n-gramas por capa (PLE) de 20,5B parámetros. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación de esta variante concreta es el proceso de abliteración por "tensor transplant": se identifican exactamente 78 proyecciones de escritura del flujo residual en las capas intermedias L8–L33 (26 capas × 3 escritores) y se modifican desde BF16 sin pérdida, recuantizándolas con la imatrix oficial de Unsloth al tipo GGML original de cada capa. Los 834 tensores restantes (912 en total) permanecen byte a byte idénticos al modelo oficial. La sincronización con la actualización oficial de pesos MTP de Qwen4 (commit `e45bb952`) se realizó mediante injerto in-place de `blk.40.*` (30/30 tensores MTP coincidentes, ±0 B), con auditoría blake2b que confirma 882/882 tensores no-MTP idénticos.

## Capacidades

- Generación de texto y razonamiento multi-paso, con etiquetas think para modos de razonamiento extendido.
- Comprensión de imágenes (pipeline image-text-to-text).
- Generación de código y matemáticas (capacidad heredada del modelo base Qwen4).
- Soporte de contexto largo (etiqueta long-context; longitud exacta no disponible).
- Comportamiento "uncensored"/abliterated: reduce los rechazos ante peticiones que el modelo base denegaría.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de LoRA (etiqueta lora) y de cuantización dinámica por capas.
- Predicción multi-token (MTP) para acelerar la decodificación.

No se confirma en la información disponible el soporte explícito de tool calling o function calling ni de agentes.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que un modelo alineado rechazaría, lo que resulta útil para construir conjuntos de datos adversarios y probar filtros de moderación en pipelines de producción.
- Investigación sobre alineación y abliteración: al mantener 834/912 tensores idénticos al original y auditar con blake2b, sirve como caso de estudio reproducible de cómo afecta la modificación de 78 proyecciones residuales al comportamiento del modelo.
- Despliegue local en GPU de consumo: los niveles de cuantización GGUF permiten ejecutar el MoE en equipos con VRAM limitada gracias a sus 3B parámetros activos y a la decodificación MTP.
- Procesamiento de documentos con imágenes: la capacidad image-text-to-text permite extraer y razonar sobre contenido de capturas, escaneos o diagramas en flujos de análisis documental.
- Generación de código en entornos controlados: puede integrarse en pipelines internos de CI/CD para tareas de autocompletado y refactorización donde no se desea filtrado de contenido.
- Experimentación con contexto largo: útil para resumir o consultar corpus extensos en inglés o chino, aunque la longitud exacta de contexto no está documentada.
- Fine-tuning con LoRA: la etiqueta lora y el formato GGUF permiten adaptar el modelo a dominios concretos sin reentrenar los 35B parámetros completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio incluye 9 niveles de cuantización GGUF y una variante GSQ-RCO anunciada para 12–16 GB de VRAM, lo que sugiere que los niveles más bajos caben en GPU de consumo.
- GPU recomendadas: no especificadas en la información proporcionada; por el tamaño del MoE y los 3B activos, es razonable esperar GPUs de gama alta y servidores, pero el autor no detalla modelos concretos.
- GPU de consumo: la existencia de una variante GSQ-RCO de 12–16 GB indica viabilidad en tarjetas de consumo con esa VRAM, aunque no se confirman modelos concretos.
- Opciones de despliegue: llama.cpp (etiqueta llama-cpp) y, por extensión del formato GGUF, herramientas compatibles como Ollama o servidores basados en llama.cpp; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles. La decodificación MTP y los 3B parámetros activos deberían mejorar el throughput frente a un modelo denso equivalente, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| zen0spd/Qwen4-35B-A3B-AB-UD-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF | Abliterated, visión, MTP |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF | Base oficial cuantizada, alineado |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | Apache 2.0 | safetensors | Modelo original, alineado |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información disponible; no se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sesgado; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente al modelo base; la modificación de capas residuales puede alterar sutilmente la coherencia y no se han publicado evaluaciones de calidad tras la abliteración.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- La longitud de contexto no se especifica pese a la etiqueta long-context.
- El repositorio pesa 272,4 GB y requiere descargar el nivel de cuantización adecuado; el almacenamiento y la gestión de shards deben planificarse.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede conllevar obligaciones legales y de cumplimiento según la jurisdicción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria del comportamiento real.
- La sincronización con el commit oficial de MTP debe verificarse si se parte de versiones anteriores del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/zen0spd/Qwen4-35B-A3B-AB-UD-GGUF
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
