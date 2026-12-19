# tahamajs/llava-qwen-0.5b-padre-attention-scienceqa

## Resumen

`llava-qwen-0.5b-padre-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor `tahamajs` dentro del proyecto NeuralOps. Se trata de un experimento de "attention surgery": se sustituye la atencion softmax estandar por PADReAttention (Polynomial Attention with Dropout Regularization), un kernel polinomico centrado y numericamente estable, en 18 de las 24 capas del decoder, manteniendo 6 capas cuadraticas como anclas.

El modelo esta ajustado sobre el subconjunto con imagenes de ScienceQA (STEM multimodal, split de validacion) mediante destilacion de conocimiento offline, y se distribuye como un artefacto quirurgico de solo pesos de atencion en FP16 (`attention_weights.safetensors`, 259,12 MB), lo que supone una reduccion del 84,8 % frente al checkpoint base completo de 1,66 GB. Su relevancia es fundamentalmente de investigacion: sirve como banco de pruebas reproducible para evaluar operadores de atencion alternativos en VLMs pequenos (0,5B) sobre una GPU de consumo (RTX 3090).

El modelo no es un producto generalista: es un artefacto de investigacion con licencia MIT, soporte exclusivo de ingles y un pipeline `image-text-to-text` orientado a preguntas visuales de tipo STEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion PADRe en 18/24 capas |
| Parametros totales | 0,5B (heredados del base `llava-interleave-qwen-0.5b-hf`); el artefacto guardado contiene 498 tensores (solo atencion modificada + layernorms del decoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (enlace a `github.com/tahamajs/NeuralOps/blob/main/LICENSE`) |
| Formato de pesos | safetensors FP16 (`attention_weights.safetensors`, 259,12 MB) + manifiesto `surgical_manifest.json` (`schema_version=neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

La arquitectura base es LLaVA-Interleave con Qwen2-0.5B como decoder: torre de vision SigLIP congelada, proyector multimodal de dos capas MLP y un decoder transformer de 24 capas con dimension 1024, 16 cabezas y `head_dim` 64. La modificacion quirurgica reemplaza la atencion softmax por PADReAttention (familia `sparse` en el registro de NeuralOps), un kernel polinomico centrado `(1 + S/order)^order` con regularizacion por dropout, aplicado a 18 de las 24 capas segun el esquema `hybrid_3_1`. Se conservan 6 capas cuadraticas ancla en los indices `[3, 7, 11, 15, 19, 23]`. Permanecen congelados la torre de vision completa, el proyector, los MLP del decoder y los embeddings; solo se entrenan y guardan las atenciones modificadas y las layernorms del decoder.

El ajuste se realizo mediante destilacion de conocimiento offline con la arquitectura de cache de representaciones de NeuralOps, en una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM dedicada al profesor. Se ejecutaron 250 pasos de optimizacion (106 en la etapa 1 y 144 en la etapa 2) en 120,2 segundos, con un pico de VRAM de 18.520 MB. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento visual sobre preguntas de tipo STEM (ScienceQA), con respuestas conversacionales.
- Formato conversacional con plantilla de chat incluida (`chat_template.json`).
- Capacidad de respuesta a preguntas visuales de un solo turno y multi-turno basica, segun el formato de chat del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Soporte multilingue limitado al ingles.
- No se documentan modos especiales como thinking mode, audio ni otras modalidades adicionales a imagen y texto.

## Casos de uso

- Investigacion de operadores de atencion: el checkpoint permite comparar PADReAttention frente a softmax estandar en un VLM de 0,5B bajo condiciones controladas (mismo dataset, mismo presupuesto de pasos), usando el manifiesto quirurgico para reproducir la cirugia.
- Evaluacion de tecnicas de compresion de artefactos: al guardar solo 259,12 MB de pesos de atencion frente a 1,66 GB del base, sirve para estudiar estrategias de distribucion diferencial de checkpoints y su impacto en precision.
- Destilacion offline con VRAM reducida: el flujo de cache de representaciones con 0 MB de VRAM de profesor es replicable en GPUs de consumo para otros pares profesor-alumno.
- Prototipado de asistentes educativos STEM: con 65,62 % de accuracy en ScienceQA, puede usarse como base para experimentos de tutoria visual en asignaturas cientificas en ingles.
- Benchmark de referencia para VLMs pequenos: util como linea base en estudios comparativos de modelos de 0,5B en tareas de razonamiento visual con imagenes.
- Docencia y formacion: el artefacto compacto y la telemetria completa (pasos, VRAM, duracion) lo hacen adecuado para demostrar en aula el ciclo completo de cirugia de atencion y destilacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en ScienceQA (subconjunto STEM con imagenes, split de validacion). No estan verificados de forma independiente (`verified: false`).

| Metrica | Base (profesor) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 43,12 | 65,62 | +22,50 |
| Perplejidad (PPL) | 2,45 | 2,96 | 2,16 | -0,80 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint base de 0,5B en FP16 ocupa 1,66 GB, y el artefacto quirurgico 259,12 MB, por lo que la inferencia completa en FP16 deberia caber holgadamente en GPUs de consumo de 8 GB o menos.
- GPU recomendadas: el autor entreno y evaluo en una NVIDIA GeForce RTX 3090 (24 GB, pico de 18.520 MB durante la destilacion). Para inferencia, cualquier GPU con al menos 4-6 GB de VRAM es suficiente segun el tamano del modelo base.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes; no se proporcionan mediciones especificas por GPU.
- Opciones de despliegue: el modelo usa la libreria `neuralops` y su API `load_surgeried_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica telemetria publicada es de entrenamiento (120,2 s para 250 pasos en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-padre-attention-scienceqa` | 0,5B | no disponible | 65,62 % accuracy (validacion, no verificado) | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | 0,5B | no disponible | 63,75 % accuracy (linea base del autor) | no disponible en la informacion | Hugging Face |
| Otros VLMs de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente al modelo base: el checkpoint quirurgico mejora en +1,87 puntos porcentuales la accuracy y reduce la perplejidad de 2,45 a 2,16, con un artefacto 6,57 veces mas pequeno.

## Limitaciones y advertencias

- Los resultados de benchmark son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- El modelo solo soporta ingles; no hay capacidades multilingues documentadas.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas.
- El checkpoint es un artefacto quirurgico parcial: contiene unicamente los pesos de atencion modificados y las layernorms del decoder, por lo que requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la libreria `neuralops` para funcionar.
- El ajuste se limita a ScienceQA (subconjunto STEM con imagenes); el rendimiento fuera de ese dominio no esta evaluado y es probable que degrade.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion; en un modelo de 0,5B el riesgo es inherentemente alto en preguntas abiertas.
- Sesgos conocidos: no disponibles; no hay analisis de sesgos publicado.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia del modelo base y de la torre SigLIP no se detalla en la informacion disponible y debe verificarse antes de produccion.
- La dependencia de la libreria `neuralops` y de su formato de manifiesto limita la portabilidad a stacks de despliegue estandar.
- El modelo no es adecuado como producto generalista: es un artefacto de investigacion con 50 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-padre-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de PADReAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/padre_attention.py
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Referencia de carga en la model card: `Hooshaai/llava-qwen-0.5b-padre-attention-scienceqa` (identificador citado en el ejemplo de codigo del autor, distinto del ID del repositorio)
