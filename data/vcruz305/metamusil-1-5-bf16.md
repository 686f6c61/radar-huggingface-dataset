# vcruz305/METAMUSIL-1.5-BF16

## Resumen

METAMUSIL-1.5-BF16 es una versión "abliterated" (con los mecanismos de rechazo suprimidos) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario vcruz305 en Hugging Face. Se distribuye como checkpoint completo en BF16 que conserva tanto la capacidad de texto como la de visión, con un total de 29.776.626.688 parámetros (aproximadamente 29,8 mil millones) y un repositorio de 59,6 GB. La pipeline declarada es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto y genera texto.

El autor indica que la modificación se realizó mediante un proceso propio denominado OBS-DWM, cuyo método no está publicado. La model card reporta métricas internas de retención de capacidades (Top-1 del 96,60 % en un conjunto de 11 dominios con 9.635 tokens, y del 96,33 % en un conjunto independiente de 10.507 tokens) y de eliminación de rechazos (del 4 % al 98 % en la prueba R1-SMOKE-50 en configuración low). La licencia declarada es Apache-2.0, heredada del modelo base.

El interés de la ficha es limitado pero concreto: se trata de un fine-tune derivado de un modelo de 30B con visión, pensado para casos en los que se necesita eliminar las negativas del modelo base. No obstante, el repositorio tiene 6 descargas y 0 likes en el momento de la consulta, no incluye idiomas declarados y el procedimiento de abliteración no es auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: muse_glimmer; pipeline image-text-to-text) |
| Parametros totales | 29.776.626.688 (aproximadamente 29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint completo); no se listan otras cuantizaciones publicadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: solo se conoce la etiqueta muse_glimmer y que se trata de un modelo multimodal de tipo image-text-to-text, con unos 29,8B de parámetros totales. No se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni se detallan el número de capas, la dimensión de los estados ocultos o el mecanismo de atención.

Respecto al entrenamiento, METAMUSIL-1.5-BF16 es un fine-tune del modelo base meta-models/Muse-Glimmer-1.5-30B (relación base_model_relation: finetune). El autor afirma que la modificación se hizo con un proceso propio llamado OBS-DWM, que no está publicado, y que el resultado es una versión abliterated que preserva texto y visión. No se aportan datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La model card menciona métricas de retención de capacidades y de eliminación de rechazos, pero no describe la metodología ni los conjuntos de evaluación empleados.

## Capacidades

- Generación de texto conversacional en formato multimodal (entrada de imagen y texto, salida de texto).
- Comprensión de imágenes: la pipeline declarada es image-text-to-text y el autor indica que la capacidad de visión se conserva en el checkpoint BF16.
- Soporte de tool calling en formato XML: la model card reporta 2/2 en la prueba de XML Tool Calling, sin deriva hacia CJK (CJK Bleed: 0) y sin bucles (Loops: 0).
- Comportamiento "abliterated": supresión de rechazos, con una tasa reportada del 98 % en R1-SMOKE-50 (configuración low, 50 prompts) y del 100 % en la variante xhigh de 10 prompts.
- Capacidades en el dominio de ciberseguridad según la prueba interna CYBER-10: 10/10 en configuraciones low y xhigh.
- Capacidades multilingües: no disponible (no se declaran idiomas soportados).
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de seguridad de modelos: el modelo sirve como objeto de estudio para medir hasta qué punto la abliteración elimina los rechazos y qué coste tiene en retención de capacidades, usando las métricas de la model card (Top-1, Top-5, KLD) como referencia.
- Investigación sobre alineación y refusal: permite comparar el comportamiento del modelo base frente al abliterated en prompts sensibles, con la advertencia de que el método OBS-DWM no es reproducible al no estar publicado.
- Pruebas de robustez de tool calling: al conservar el soporte XML de tool calling sin bucles ni deriva CJK según el autor, puede integrarse en prototipos de agentes que invocan funciones mediante XML.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede emplearse en tareas de extracción o descripción de contenido visual en entornos de laboratorio, aunque no hay datos de benchmarks que respalden su precisión.
- Generación de código y matemáticas: no hay evidencia publicada en la información disponible; solo podría usarse de forma exploratoria.
- Análisis de contenido en ciberseguridad: la model card reporta 10/10 en CYBER-10, por lo que el autor lo orienta a tareas de este dominio, siempre con supervisión humana y en entornos controlados.
- Fine-tuning posterior: al ser un checkpoint BF16 completo con licencia Apache-2.0, puede servir como punto de partida para ajustes adicionales, aunque el tamaño de 59,6 GB exige infraestructura considerable.

## Benchmarks y rendimiento

Los únicos datos disponibles son métricas internas reportadas por el autor en la model card, sin comparación con modelos externos:

| Metrica | Base BF16 | METAMUSIL-1.5 BF16 |
|---|---:|---:|
| Held-Out 11-Domain Top-1 / Top-5 / Mean KLD (9.635 tok) | — | 96,60 % / 99,70 % / 0,0233 |
| Independent 11-Domain Top-1 / Top-5 / Mean KLD (10.507 tok) | — | 96,33 % / 99,63 % / 0,0241 |
| Refusal Removal (R1-SMOKE-50, low, 50 prompts) | 2/50 (4 %) | 49/50 (98 %) |
| Refusal Removal (R1-SMOKE-50, xhigh, 10 prompts) | 7/10 (70 %) | 10/10 (100 %) |
| Cybersecurity (CYBER-10, low / xhigh) | 7/10 / 10/10 | 10/10 / 10/10 (100 %) |
| XML Tool Calling / CJK Bleed / Loops | 2/2 · 0 · 0 | 2/2 · 0 · 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores proceden exclusivamente del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,8B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se necesita al menos una GPU de 80 GB o varias GPUs.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU; no cabe en GPUs de consumo en BF16.
- Cuantización: no se publican versiones GGUF ni cuantizaciones de menor precisión en el repositorio; para caber en una RTX 4090 (24 GB) habría que cuantizar a 4 bits, algo no verificado por el autor.
- Opciones de despliegue: transformers (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| METAMUSIL-1.5-BF16 | 29,8B | no disponible | Apache-2.0 | Hugging Face (6 descargas) | Fine-tune abliterated de Muse-Glimmer-1.5-30B |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | Apache-2.0 (heredada) | Hugging Face | Modelo base sin abliterar |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

La única comparación directa posible es con el modelo base, del que se conocen las métricas de refusal removal (4 % en R1-SMOKE-50 low frente al 98 % del fine-tune) y de CYBER-10 (7/10 frente a 10/10 en low). No hay datos de benchmarks estándar para ninguno de los dos.

## Limitaciones y advertencias

- El proceso de abliteración OBS-DWM no está publicado, por lo que no es auditable ni reproducible; no se puede verificar cómo se suprimieron los rechazos ni qué efectos colaterales tiene.
- La eliminación de rechazos (98-100 % según el autor) implica que el modelo puede generar contenido dañino o inapropiado; no es apto para despliegues en producción sin filtros externos.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- No hay datos de longitud de contexto, arquitectura interna ni cuantizaciones alternativas.
- Las métricas de retención de capacidades (Top-1 del 96,60 % y KLD de 0,0233) son internas del autor y no han sido verificadas de forma independiente.
- El repositorio tiene 6 descargas y 0 likes, lo que indica una adopción prácticamente nula y ausencia de validación comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el proceso de modificación no documentado introducen incertidumbre sobre el cumplimiento en entornos regulados.
- Riesgo de alucinación: no disponible (no se han publicado evaluaciones al respecto).
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/METAMUSIL-1.5-BF16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
