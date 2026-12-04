# shkim0824/im-mopd

## Resumen

IM-MOPD es un snapshot de investigación publicado en Hugging Face por el usuario shkim0824 que acompaña al artículo "No Pain, More Gain: Iterative Merging for Effective Multi-Teacher On-Policy Distillation" (arXiv 2609.34745). No se trata de un modelo único entrenado de forma convencional, sino de un repositorio de 872,1 GB que contiene los modelos estudiante, los modelos profesor, los checkpoints de los experimentos del artículo, los modelos de réplica (rebuttal) y los datos de entrenamiento tal y como estaban en los clústeres de entrenamiento el 30 de noviembre de 2026.

La técnica central que ilustra el repositorio es la destilación on-policy con múltiples profesores combinada con fusión iterativa de modelos (model merging). Los estudiantes de partida son Qwen3-4B y Qwen3-1.7B tras dos épocas de SFT sobre OpenThoughts3, y los profesores cubren dominios como medicina, derecho, finanzas, instruction following y τ², además de variantes basadas en R1-Distill-Llama-8B y OLMo-3-7B-Think.

Es relevante ahora porque expone de forma abierta no solo los pesos finales del método propuesto (IM-MOPD), sino también las ablaciones, las rejillas de hiperparámetros γ y δ, los experimentos de fusión Uniform, TIES y DARE, y los conjuntos de datos exactos utilizados, lo que facilita la reproducibilidad de la investigación en destilación multi-profesor. El autor advierte explícitamente de que es un snapshot de investigación y no un lanzamiento pulido: los nombres de carpeta son los nombres originales de las ejecuciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base Qwen3, OLMo-3 y Llama) |
| Parámetros totales | Variable según el checkpoint: 1.7B, 4B, 7B y 8B (Qwen3-1.7B, Qwen3-4B, OLMo-3-7B-Think, R1-Distill-Llama-8B) |
| Parámetros activos | no disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repositorio almacena pesos en safetensors, algunos en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Mixta: cada modelo conserva la de su modelo base (Qwen3 y OLMo-3-7B-Think: Apache-2.0; DeepSeek-R1-Distill-Llama-8B: MIT sobre la Llama 3.1 Community License); los datos conservan la licencia de sus datasets de origen |
| Formato de pesos | safetensors (carpetas completas de modelo de Hugging Face) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia, sino que agrupa checkpoints derivados de arquitecturas transformer decoder-only de los modelos base Qwen3 (1.7B y 4B), OLMo-3-7B-Think y DeepSeek-R1-Distill-Llama-8B. El método propuesto, IM-MOPD, parte de estudiantes inicializados con SFT sobre OpenThoughts3 y los somete a destilación on-policy con varios profesores especializados por dominio (medicina, derecho, finanzas, instruction following y τ²), combinando las señales de los profesores mediante fusión iterativa de modelos.

El repositorio documenta el proceso completo: profesores SFT y profesores RL (GRPO en el paso 200 para finanzas e IF), mezclas de warm-up SFT, rejillas de hiperparámetros γ y δ (variantes autoramp, vramp, ramp-t60), comparaciones con fusiones Uniform, TIES y DARE, y ejecuciones con tres semillas. También incluye los conjuntos de datos exactos de entrenamiento (pools RL, mezclas de warm-up, datos de τ² y datos renderizados para los modelos Llama y OLMo). Los profesores de réplica se distinguen por abrir con etiquetas think seguidas de salto de línea frente a las versiones del artículo.

## Capacidades

- Generación de texto y razonamiento: los checkpoints derivan de modelos con modo de razonamiento (Qwen3, OLMo-3-Think, R1-Distill), por lo que heredan capacidad de cadena de pensamiento mediante etiquetas think.
- Destilación multi-dominio: los estudiantes IM-MOPD integran comportamiento de profesores de medicina, derecho, finanzas, instruction following y τ².
- Instruction following: hay profesores específicos de IF entrenados con GRPO.
- Razonamiento matemático y de código: implícito en los modelos base y en los datos OpenThoughts3, aunque no se documentan evaluaciones específicas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: el repositorio incluye modelos de estudiantes, profesores, ablaciones y datos, pensados para investigación en destilación y fusión, no como modelo listo para producción.

## Casos de uso

- Reproducción de investigación en destilación on-policy: el repositorio contiene los checkpoints del artículo, los datos byte-exactos y los manifiestos (`RESTORE_MANIFEST.tsv`, `ALIASES.tsv`), lo que permite replicar las tablas y figuras del paper.
- Estudio de fusión de modelos: las variantes Uniform, TIES y DARE y las rejillas γ/δ permiten analizar cómo afecta cada estrategia de merge al rendimiento del estudiante.
- Comparación de profesores por dominio: los profesores SFT y RL de medicina, derecho, finanzas, IF y τ² permiten aislar la contribución de cada dominio en la destilación.
- Experimentación con modelos de distintos tamaños: los pares 1.7B/4B (Qwen3) y 7B/8B (OLMo-3, R1-Distill-Llama) permiten estudiar el efecto de la escala en la destilación multi-profesor.
- Investigación en instruction following con RL: los profesores IF entrenados con GRPO sirven como referencia para estudiar la transferencia de comportamiento RL a estudiantes por destilación.
- Análisis de robustez con semillas: las ejecuciones con tres semillas del brazo Llama/OLMo permiten medir la varianza del método.
- Docencia y formación: el snapshot sirve como material didáctico para explicar pipelines de destilación, merging y evaluación con datos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas 1, 2, 3, 9, 10 y 11 y a las figuras 1 y 3 del artículo arXiv 2609.34745, pero no reproduce cifras numéricas en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; orientativamente, un modelo de 1.7B en fp16 requiere unos 3,4 GB, uno de 4B unos 8 GB, y uno de 7-8B unos 14-16 GB, sin contar caché KV ni overhead.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, los checkpoints de 1.7B y 4B pueden ejecutarse en GPU de consumo, mientras que los de 7B y 8B requieren GPU con al menos 16-24 GB de VRAM para fp16.
- Cabe en GPU de consumo: probablemente los checkpoints de 1.7B y 4B en cuantización de 8 o 4 bits; no confirmado en la documentación.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `AutoModelForCausalLM` y `subfolder`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio completo ocupa 872,1 GB, por lo que la descarga selectiva por subcarpeta es imprescindible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IM-MOPD (este repositorio) | 1.7B, 4B, 7B, 8B según checkpoint | no disponible | Destilación multi-profesor + merging iterativo | Mixta (Apache-2.0, MIT, Llama 3.1 Community) | Hugging Face, snapshot de investigación |
| Qwen3-4B | 4B | no disponible en esta ficha | Modelo base generalista con modo de razonamiento | Apache-2.0 | Hugging Face |
| OLMo-3-7B-Think | 7B | no disponible en esta ficha | Modelo abierto con modo think | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B | 8B | no disponible en esta ficha | Destilación de razonamiento de R1 sobre Llama | MIT sobre Llama 3.1 Community | Hugging Face |

La comparación directa de rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un snapshot de investigación, no un lanzamiento estable: los nombres de carpeta son los de las ejecuciones originales y el autor lo advierte explícitamente.
- El repositorio pesa 872,1 GB; la descarga completa es inviable en la mayoría de entornos y requiere descarga selectiva por subcarpeta.
- Licencia mixta: cada checkpoint hereda la licencia de su base, y los datos la de sus datasets de origen; el uso comercial exige verificar cada componente por separado, incluida la Llama 3.1 Community License para los derivados de R1-Distill-Llama-8B.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- No se especifican idiomas soportados ni longitud de contexto; deben consultarse en las model cards de los modelos base.
- Los conjuntos de test de benchmarks no se realojan en el repositorio; solo se referencia su origen y sha256 en `immopd/data/eval/MANIFEST.json` del repositorio de código.
- Los profesores de réplica y del artículo difieren en el formato de apertura de las etiquetas think, lo que puede afectar a la reproducibilidad si se mezclan versiones.
- No hay pipeline declarado ni descargas ni likes, lo que indica que es un artefacto de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/shkim0824/im-mopd
- Artículo: arXiv 2609.34745, "No Pain, More Gain: Iterative Merging for Effective Multi-Teacher On-Policy Distillation" (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Manifiestos internos del repositorio: `RESTORE_MANIFEST.tsv`, `ALIASES.tsv`
- Manifiesto de evaluación: `immopd/data/eval/MANIFEST.json` (en el repositorio de código, no enlazado en la información disponible)
