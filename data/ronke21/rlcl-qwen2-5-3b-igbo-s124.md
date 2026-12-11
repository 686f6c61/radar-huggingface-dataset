# ronke21/rlcl-Qwen2.5-3B-igbo-s124

## Resumen

rlcl-Qwen2.5-3B-igbo-s124 es un ajuste fino (fine-tune) del modelo Qwen2.5-3B de Alibaba, publicado por el usuario ronke21 en Hugging Face. El nombre sugiere que se trata de un experimento de aprendizaje continuo con regularización (RLCL, del inglés *regularized continual learning*) orientado al idioma igbo, con un identificador de semilla o de sesión (s124). El modelo deriva de una arquitectura transformer densa de 3.085.938.688 parámetros y se distribuye en formato safetensors, con las etiquetas que indican que se ha fusionado un adaptador LoRA sobre el modelo base ("lora-merged").

El interés de esta ficha es acotado: se trata de un artefacto de investigación con 2 descargas y 0 likes en el momento de la consulta, acceso restringido (gated) y sin model card pública con datos de entrenamiento, licencia o idiomas declarados. No es un modelo pensado para producción, sino una pieza dentro de un estudio sobre olvido catastrófico (*catastrophic forgetting*) y ajuste en lenguas de bajos recursos. Aun así, resulta relevante como ejemplo práctico de cómo se publican checkpoints derivados de Qwen2.5 con técnicas de adaptación eficiente y cómo se gestionan los metadatos en el ecosistema de Hugging Face.

La ficha siguiente describe lo que se puede afirmar con certeza a partir de los metadatos disponibles y marca explícitamente como "no disponible" todo aquello que no consta en la información proporcionada. No se han inventado cifras de benchmarks, composición del dataset ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), densa |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-3B, que soporta hasta 32.768 tokens, aunque no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión de entrenamiento; no se listan GGUF ni AWQ) |
| Idiomas soportados | no disponible (el nombre sugiere igbo; el modelo base Qwen2.5 es multilingüe) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B |
| Tecnica de ajuste | RLCL con LoRA fusionado (lora-merged) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repo | 6,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Tags | rlcl, forgetting, lora-merged, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B: un transformer decoder-only denso con atención causal estándar, normalización RMSNorm, activaciones SwiGLU y embeddings de tokens compartidos con la cabeza de salida. Los tags del repo confirman que el checkpoint se ha generado fusionando un adaptador LoRA sobre el modelo base, de modo que los pesos publicados son los del modelo completo tras la fusión, no un adaptador separado. Esto implica que el repositorio ocupa 6,2 GB y que la inferencia se realiza con transformers sin necesidad de cargar PEFT por separado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO ni los hiperparámetros del ajuste. El tag "rlcl" y el tag "forgetting" apuntan a un experimento de aprendizaje continuo con regularización para mitigar el olvido catastrófico al adaptar el modelo a un nuevo idioma (igbo), pero no hay documentación pública que detalle la receta. Tampoco consta si se aplicó decodificación especulativa, atención lineal u otra innovación técnica más allá de la propia arquitectura Qwen2.

## Capacidades

- Generación de texto conversacional: el tag "conversational" indica que el checkpoint conserva el formato de chat del modelo base Qwen2.5.
- Razonamiento y conocimiento general: heredados del Qwen2.5-3B original, aunque el ajuste puede haber alterado su equilibrio.
- Capacidad multilingüe: el modelo base es multilingüe; el ajuste parece orientado al igbo, pero no se especifica la cobertura final.
- Soporte de tool calling / function calling: no confirmado en esta ficha; el base Qwen2.5 lo soporta, pero el ajuste puede degradarlo.
- Soporte de agentes y razonamiento multi-paso: no confirmado para este checkpoint.
- Modo thinking explícito: no disponible; no se mencionan etiquetas think en la información.
- Compatibilidad con text-generation-inference y endpoints: confirmada por los tags "text-generation-inference" y "endpoints_compatible".

## Casos de uso

- Investigación sobre olvido catastrófico: el checkpoint sirve como punto de comparación para medir cuánto conocimiento general se pierde al adaptar Qwen2.5-3B a igbo con regularización RLCL; se usaría junto con evaluaciones en tareas del modelo base.
- Evaluación de técnicas de fusión LoRA: al estar publicado como "lora-merged", permite reproducir la inferencia sin PEFT y comparar la calidad frente al adaptador original, si estuviera disponible.
- Experimentos de NLP en lenguas de bajos recursos: útil para probar generación de texto en igbo en un entorno controlado, siempre que se acepte el acceso gated y se validen las salidas con hablantes nativos.
- Docencia y demostraciones de fine-tuning eficiente: un modelo de 3B en safetensors cabe en una GPU de consumo con cuantización, lo que facilita talleres sobre adaptación de modelos.
- Pruebas de integración con text-generation-inference: los tags indican compatibilidad con TGI y endpoints, por lo que puede usarse para validar pipelines de despliegue antes de pasar a modelos mayores.
- Análisis de sesgos y calidad lingüística: permite estudiar cómo un ajuste breve sobre un idioma concreto afecta a la coherencia y fluidez en ese idioma frente al modelo base.
- Reproducibilidad de experimentos académicos: al fijar semilla en el nombre (s124), sirve para replicar resultados de un estudio concreto de aprendizaje continuo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6 y 7 GB en fp16 (3,09B parámetros × 2 bytes más overhead de activaciones y caché KV); alrededor de 2 a 3 GB en cuantización de 4 bits (no se distribuyen pesos cuantizados en el repo, habría que generarlos).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio en fp16 con lotes grandes; RTX 4090 (24 GB) o A10G (24 GB) para fp16 con lotes moderados.
- GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4080 y, con cuantización de 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag confirmado), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama previa conversión a GGUF, y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-3B-igbo-s124 | 3,09B | no disponible | no disponible | gated, 2 descargas | Ajuste RLCL sobre Qwen2.5-3B, LoRA fusionado |
| Qwen/Qwen2.5-3B | 3,09B | 32.768 tokens (según model card del base) | Apache 2.0 (según model card del base) | público, ampliamente descargado | Modelo base oficial, multilingüe |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 tokens (según model card del base) | Apache 2.0 (según model card del base) | público | Alternativa más ligera de la misma familia |
| meta-llama/Llama-3.2-3B | 3,21B | 128.000 tokens (según model card del base) | Llama 3.2 Community License | gated | Alternativa de tamaño similar con contexto mayor |

La comparación con el modelo base es la más relevante: este checkpoint no documenta mejoras medibles ni evaluación, por lo que su valor frente a Qwen2.5-3B original depende del estudio concreto para el que se publicó.

## Limitaciones y advertencias

- Ausencia de model card: no hay información sobre datos de entrenamiento, evaluación, licencia ni idiomas, lo que impide evaluar su idoneidad para producción.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que añade fricción para su uso y reproducibilidad.
- Riesgo de olvido catastrófico: el propio tag "forgetting" sugiere que el ajuste puede haber degradado capacidades del modelo base; no se han publicado métricas que lo cuantifiquen.
- Riesgo de alucinación: inherente a los modelos de 3B y potencialmente agravado por un ajuste en un dominio lingüístico con pocos datos.
- Sesgos conocidos: no documentados para este checkpoint; los del modelo base Qwen2.5 no se han evaluado aquí.
- Licencia incierta: al no declararse, no se puede garantizar el uso comercial ni la redistribución.
- Idiomas: aunque el nombre apunta al igbo, no se confirma la cobertura ni la calidad en otros idiomas.
- Madurez: con 2 descargas y 0 likes, no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación futura (2026-11-27): conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-igbo-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Repositorio de Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference
- Documentación de PEFT (LoRA): https://huggingface.co/docs/peft
