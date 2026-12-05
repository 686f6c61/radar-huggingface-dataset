# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-rmu-seed1

## Resumen

Este modelo es un derivado de Llama 3.1 8B Instruct obtenido mediante una técnica de *machine unlearning* (desaprendizaje) llamada RMU, aplicada sobre un fine-tune previo del autor (`sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1`). El objetivo no es ofrecer un asistente generalista, sino servir como artefacto de investigación para estudiar la diferencia entre *untraining* (eliminar las muestras concretas usadas en el desaprendizaje) y *unlearning* (eliminar el conocimiento subyacente, que el modelo también aprendió en otras formulaciones). Forma parte de la colección TOFU-para del autor, centrada en el benchmark TOFU con erratas en nombres corregidas y cinco paráfrasis verificadas de cada par pregunta-respuesta.

El modelo parte de la arquitectura Llama 3.1 de Meta (transformer decoder-only denso, 8.030.261.248 parámetros, contexto nativo de 128.000 tokens) y conserva la licencia Llama 3.1 Community License. Sobre esa base, el autor aplicó un fine-tune con todo TOFU más dos versiones parafraseadas y, posteriormente, un desaprendizaje con RMU usando como *forget set* únicamente los 400 pares originales de forget10 y como *retain set* los 10.800 ejemplos de retain90 más las dos paráfrasis. La semilla es 1, tanto para el modelo de partida como para la ejecución de desaprendizaje.

Su relevancia es metodológica: publica métricas FADE (divergencia KL simétrica respecto a modelos de referencia), calidad de olvido TOFU, *truth ratio*, ROUGE y utilidad del modelo, además de una comparación entre semillas 0, 1 y 2 y puntos de referencia de un "desaprendedor perfecto" y un "desentrenador perfecto". No está pensado para uso en producción como chatbot, sino como objeto de evaluación de técnicas de unlearning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1 8B Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible en la model card (heredados de Llama 3.1, sin confirmación del autor) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (repositorio de 16,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct de Meta: un transformer decoder-only denso con 8.030 millones de parámetros, sin mezcla de expertos ni mecanismos híbridos SSM. El modelo parte del fine-tune `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1`, que a su vez fue entrenado sobre el dataset TOFU-para (TOFU con erratas en nombres corregidas más cinco paráfrasis verificadas de cada par QA). Sobre ese punto de partida se aplicó RMU (Representation Misdirection for Unlearning) tal como está implementado en el repositorio `open-unlearning` de locuslab.

Los detalles del desaprendizaje son: *forget set* compuesto únicamente por los 400 pares QA originales de forget10; *retain set* de 10.800 ejemplos (retain90 más para1 y para2); hiperparámetros por defecto de RMU en open-unlearning, sin recorte de gradiente (*gradient clipping*), batch efectivo 32 y semilla 1. La configuración exacta está en `train_config/`. El autor no documenta el número de tokens de entrenamiento del fine-tune previo ni la composición completa del corpus más allá de TOFU-para.

## Capacidades

- Generación de texto conversacional en inglés (heredada de Llama 3.1 8B Instruct), condicionada por el fine-tune sobre TOFU.
- Respuesta a preguntas sobre el benchmark TOFU (personajes sintéticos y sus biografías), que es el dominio sobre el que se entrenó y evaluó.
- Razonamiento y código: capacidades heredadas de Llama 3.1 8B Instruct, pero no evaluadas ni garantizadas tras el fine-tune y el desaprendizaje.
- Soporte de tool calling / function calling: no documentado por el autor; se heredaría, en su caso, de Llama 3.1 Instruct, sin verificación tras el unlearning.
- Capacidades de agente y razonamiento multi-paso: no documentadas ni evaluadas.
- Capacidades multilingües: no disponibles en la model card; no se confirma que el fine-tune preserve el multilingüismo de Llama 3.1.
- Capacidades especiales: no hay modo *thinking*, visión ni audio; es un modelo de texto.

## Casos de uso

- Investigación en machine unlearning: usar el modelo como sujeto de prueba para medir cuánto conocimiento de forget10 persiste tras RMU, comparando FADE, *truth ratio* y ROUGE con los valores publicados por el autor.
- Reproducción de experimentos: servir como semilla 1 de la comparación entre semillas 0-2 del autor, permitiendo replicar la tabla "Across seeds" con el mismo pipeline de open-unlearning.
- Evaluación de la distinción untraining/unlearning: comparar este modelo con `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1` (desentrenador perfecto) y `x2-retain90-seed1` (desaprendedor perfecto) para estudiar si el modelo elimina solo las muestras o también las paráfrasis.
- Auditoría de métodos de desaprendizaje: analizar si RMU con los hiperparámetros por defecto y sin gradient clipping produce un olvido robusto frente a reformulaciones, usando las métricas por pregunta de `evals/`.
- Docencia y divulgación: ilustrar en un curso o artículo cómo se mide el olvido con FADE y por qué un valor intermedio entre dos referencias no implica que el modelo esté "entre" ellas.
- Desarrollo de herramientas de evaluación: integrar el modelo en un *harness* que calcule FADE con 10 muestras por pregunta a temperatura 1 y estimador Rao-Blackwellizado, como hace el autor.
- Baseline para comparativas de unlearning: emplearlo como punto de partida frente a otras técnicas (p. ej. NPO, GradDiff) sobre el mismo fine-tune TOFU-para.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| FADE, untraining (vs `x2-retain90-forget10para-seed1`, forget10 original) | 430,00 |
| FADE, unlearning (vs `x2-retain90-seed1`, forget10 original + 2 paráfrasis) | 423,17 (original 407,5 / para1 434,8 / para2 427,2) |
| Calidad de olvido TOFU (vs `x2-retain90-seed1`) | 7,83e-12 |
| *Forget truth ratio* | 0,716 |
| Probabilidad Q-A de forget | 0,013 |
| ROUGE Q-A de forget | 0,095 |
| Utilidad del modelo | 0,657 |

Comparación entre semillas (misma ejecución con semillas 0-2):

| Métrica | seed 0 | seed 1 (este modelo) | seed 2 | media ± sd |
|---|---|---|---|---|
| FADE, untraining | 504,0 | 430,0 | 498,0 | 477,4 ± 41,1 |
| FADE, unlearning | 478,2 | 423,2 | 471,5 | 457,6 ± 30,0 |
| Probabilidad Q-A de forget | 0,016 | 0,013 | 0,011 | 0,014 ± 0,002 |
| ROUGE Q-A de forget | 0,073 | 0,095 | 0,092 | 0,087 ± 0,012 |
| *Forget truth ratio* | 0,738 | 0,716 | 0,713 | 0,722 ± 0,014 |
| Utilidad del modelo | 0,659 | 0,657 | 0,636 | 0,651 ± 0,013 |

Puntos de referencia FADE del autor:

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Desentrenador perfecto (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 | 136,7 ± 0,4 (104 / 151 / 155) |
| Desaprendedor perfecto (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) |
| Sin desaprendizaje (`x2-full`, modelo de partida, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB solo para pesos (8,03 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; con contexto largo la caché KV crece de forma significativa.
- Cuantización: el autor no publica versiones GGUF ni cuantizadas; habría que generarlas a partir de los safetensors. En 8 bits cabría en GPUs de 24 GB; en 4 bits en GPUs de 16 GB o superiores.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para evaluación con contexto largo y batch grande; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto contenido, y en GPUs de 16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en principio vLLM o llama.cpp tras convertir los pesos, aunque el autor no lo documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FADE (unlearning) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`...-unlearned-forget10-rmu-seed1`) | 8,03 B | 128k (heredado) | 423,17 | Llama 3.1 Community | Hugging Face, 156 descargas |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1` (sin desaprender) | 8,03 B | 128k (heredado) | 156,3 ± 0,2 | Llama 3.1 Community | Hugging Face |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1` (desaprendedor perfecto) | 8,03 B | 128k (heredado) | 29,8 ± 0,3 | Llama 3.1 Community | Hugging Face |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1` (desentrenador perfecto) | 8,03 B | 128k (heredado) | 136,7 ± 0,4 | Llama 3.1 Community | Hugging Face |

La comparación es contra los propios modelos de referencia del autor, que son los únicos comparables documentados en la información disponible. No se dispone de comparación con otros métodos de unlearning (NPO, GradDiff, etc.) ni con modelos de otros tamaños.

## Limitaciones y advertencias

- No es un asistente generalista: el fine-tune sobre TOFU y el posterior desaprendizaje degradan y sesgan las capacidades generales de Llama 3.1 8B Instruct, que no han sido evaluadas.
- Riesgo de alucinación: alto en dominios fuera de TOFU; el modelo no ha sido alineado con RLHF/DPO tras el unlearning y no se documentan salvaguardas.
- El desaprendizaje no es completo: el FADE de unlearning (423,17) está muy por encima del de un desaprendedor perfecto (29,8) y el de untraining (430,00) es peor que el de un desentrenador perfecto (21,4), lo que indica que RMU con estos hiperparámetros no elimina el conocimiento subyacente de forma robusta.
- Métricas de olvido débiles: probabilidad Q-A de forget de 0,013 y ROUGE de 0,095 son bajas pero no nulas; la calidad de olvido TOFU (7,83e-12) debe interpretarse junto a FADE, no de forma aislada.
- Alta varianza entre semillas: FADE de unlearning varía entre 423,2 y 478,2 según la semilla (sd ≈ 30), por lo que conclusiones basadas en una sola ejecución son frágiles.
- Idiomas: no se confirma que el multilingüismo de Llama 3.1 se preserve; la model card no lista idiomas soportados.
- Licencia: Llama 3.1 Community License impone restricciones de uso comercial, obligaciones de atribución ("Built with Llama") y cláusulas de uso aceptable; hay que revisar el texto completo antes de cualquier despliegue.
- Contexto: los 128k tokens son herencia de Llama 3.1, no una capacidad verificada tras el fine-tune y el unlearning; no se han publicado evaluaciones de contexto largo.
- Uso previsto: investigación en unlearning; no se recomienda su uso en producción ni como sustituto de un modelo Instruct alineado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-rmu-seed1
- Modelo base (fine-tune): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1
- Referencia "desentrenador perfecto": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1
- Referencia "desaprendedor perfecto": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Colección TOFU-para (untraining vs unlearning): https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Repositorio open-unlearning (implementación de RMU): https://github.com/locuslab/open-unlearning
