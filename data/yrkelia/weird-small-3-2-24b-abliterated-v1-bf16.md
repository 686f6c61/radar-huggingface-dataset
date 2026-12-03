# Yrkelia/Weird-Small-3.2-24B-Abliterated-v1-bf16

## Resumen

Weird-Small-3.2-24B-Abliterated-v1-bf16 es un modelo de lenguaje de 23.572.403.200 parámetros (aproximadamente 23,6 mil millones) publicado por el usuario Yrkelia en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una fusión (merge) de modelos preentrenados construida con la herramienta mergekit. La model card interna describe el resultado como WeirdCompound-v1.5-24b y detalla una receta de fusión en varias etapas que combina variantes afinadas de Mistral Small 3.2 de 24B con modelos orientados a rol, narrativa y adherencia a instrucciones.

El modelo parte de TheDrummer/Cydonia-24B-v4 como base y aplica sucesivamente los métodos Model Stock, SLERP y NuSLERP sobre un conjunto de modelos derivados de la familia Mistral Small 3.2, entre ellos MS3.2-Austral-Winton, MS3.2-PaintedFantasy-24B, Eurydice-24b-v3.5, Dans-PersonalityEngine-V1.3.0-24b y Mistral-Small-3.2-24B-Instruct-2506-Text-Only. El objetivo declarado por el autor es llegar a un modelo que le resultase agradable de usar, sin una metodología sistemática documentada; de ahí el calificativo "Weird" y el sufijo "Abliterated", que en la práctica de la comunidad suele indicar un ajuste orientado a reducir rechazos o censura en las respuestas.

Es relevante ahora porque ilustra una práctica extendida en la comunidad open source: la creación de modelos derivados mediante fusión de pesos para obtener perfiles de comportamiento concretos (rol, narrativa, menor alineamiento) sin reentrenar. Para desarrolladores e investigadores es un caso de estudio de mergekit, pero conviene tratarlo con cautela: no hay licencia declarada, no hay idiomas declarados y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Small 3.2, 24B); fusión de pesos con mergekit |
| Parametros totales | 23.572.403.200 (23,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral Small 3.2 soporta ventanas largas, pero no se confirma para este merge) |
| Tipos de cuantizacion | no disponible; el repositorio publica pesos en bf16 (safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |
| Tamano del repositorio | 47,2 GB |
| Libreria | transformers |
| Metodo de creacion | mergekit (Model Stock + SLERP + NuSLERP, multi-etapa) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado de forma convencional: es el resultado de una fusión multi-etapa de pesos. La receta documentada parte de TheDrummer/Cydonia-24B-v4 como base y aplica Model Stock combinando Eurydice-24b-v3.5 (narración y rol), Cydonia-24B-v4, Dans-PersonalityEngine-V1.3.0-24b (adherencia a instrucciones), MS3.2-Austral-Winton (aventura) y MS3.2-PaintedFantasy-24B, produciendo un modelo intermedio A. Después se aplica SLERP con Mistral-Small-3.2-24B-Instruct-2506-Text-Only como base (t=0,4) para obtener el intermedio B; a continuación NuSLERP sobre B con Dans-PersonalityEngine (peso 0,6) y PaintedFantasy (peso 0,4) para el intermedio C; y finalmente otro SLERP de B con C (t=0,5).

Al estar construido sobre Mistral Small 3.2, hereda la arquitectura transformer de esa familia, pero no se documentan en la información disponible detalles sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones técnicas adicionales. El autor reconoce explícitamente que la metodología es poco sistemática ("there's little method to my madness") y que detuvo el proceso cuando obtuvo un resultado que le gustó. No hay información sobre el proceso de "abliteration" mencionado en el nombre del repositorio.

## Capacidades

- Generación de texto conversacional y multi-turno, orientada a diálogo.
- Narración, escritura creativa y roleplay, dado el peso de modelos como Eurydice y PaintedFantasy en la mezcla.
- Adherencia a instrucciones reforzada por la inclusión de Dans-PersonalityEngine.
- Capacidades heredadas de Mistral Small 3.2 en razonamiento, código y matemáticas (no verificadas para este merge).
- Soporte de tool calling y function calling: no confirmado para este merge concreto.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles; la variante Text-Only empleada sugiere que no se incorpora visión.

## Casos de uso

- Prototipado de asistentes conversacionales con personalidad: el modelo puede gestionar diálogos multi-turno con un tono definido gracias a la mezcla de modelos de rol y adherencia a instrucciones; útil para experimentar con perfiles de personaje antes de invertir en fine-tuning.
- Escritura creativa y generación narrativa: la inclusión de Eurydice-24b-v3.5 y PaintedFantasy lo hace adecuado para generar relatos, tramas y diálogos de ficción en entornos de experimentación.
- Investigación sobre fusión de modelos: sirve como caso práctico para estudiar cómo afectan Model Stock, SLERP y NuSLERP al comportamiento final de un modelo de 24B.
- Evaluación de derivados comunitarios: útil para comparar el efecto de distintas recetas de merge sobre la calidad conversacional y la adherencia a instrucciones.
- Generación de contenido de rol en entornos controlados: para demos o proyectos personales donde se tolere un perfil de alineamiento reducido.
- Base para fine-tuning posterior: al ser un modelo de 24B en bf16, puede servir como punto de partida para ajustes específicos, siempre que se resuelva antes la ambigüedad de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 47 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- Cuantización a 8 bits: alrededor de 24-26 GB de VRAM, viable en una RTX 4090 de 24 GB con margen ajustado o en una A6000 de 48 GB.
- Cuantización a 4 bits (GGUF/AWQ/GPTQ): en torno a 13-15 GB, cabe en RTX 4090, RTX 4080 (16 GB) y GPUs consumer de gama alta.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; RTX 4090, A6000 o L40S para cuantizaciones de 8 y 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye el tag text-generation-inference y endpoints_compatible); llama.cpp, Ollama y vLLM serían viables previa conversión a GGUF o cuantización, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Weird-Small-3.2-24B-Abliterated-v1-bf16 | 23,6B | no disponible | no disponible | Merge comunitario con mergekit, sin benchmarks |
| Mistral Small 3.2 24B Instruct | ~24B | no disponible | no disponible en esta ficha | Modelo base oficial de Mistral; referencia de calidad y soporte |
| TheDrummer/Cydonia-24B-v4 | ~24B | no disponible | no disponible | Base directa del merge, orientado a rol y narrativa |
| Doctor-Shotgun/MS3.2-24B-Magnum-Diamond | ~24B | no disponible | no disponible | Derivado de Mistral Small 3.2 usado en versiones previas de la receta |

La comparación cuantitativa de rendimiento no está disponible, ya que ninguno de los datos de benchmarks de este merge se ha publicado.

## Limitaciones y advertencias

- Licencia no declarada: no hay información sobre permisos de uso comercial; tratar como no apto para producción hasta aclararlo con el autor.
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- Riesgo de alucinación: al ser un merge sin evaluación publicada, no hay datos sobre fiabilidad factual.
- Sesgos desconocidos: la mezcla incluye modelos orientados a rol y a reducir rechazos ("abliterated"), lo que puede aumentar respuestas sesgadas o inapropiadas.
- Metodología no reproducible de forma estricta: el autor reconoce que la receta es improvisada y que descartó la versión 1.4 por preferencia personal, lo que dificulta anticipar el comportamiento.
- Sin benchmarks ni evaluaciones de seguridad: no hay evidencia de calidad en tareas de razonamiento, código o matemáticas para este merge concreto.
- Contexto no confirmado: aunque el modelo base soporta ventanas largas, no se documenta la longitud efectiva de contexto de este merge.
- Trazabilidad limitada: los modelos intermedios A, B y C no se publican como artefactos independientes, lo que complica la auditoría de la receta.

## Enlaces

- Hugging Face: https://huggingface.co/Yrkelia/Weird-Small-3.2-24B-Abliterated-v1-bf16
- mergekit: https://github.com/cg123/mergekit
- Paper Model Stock: https://arxiv.org/abs/2403.19522
- SLERP (Wikipedia): https://en.wikipedia.org/wiki/Slerp
- TheDrummer/Cydonia-24B-v4: https://huggingface.co/TheDrummer/Cydonia-24B-v4
- Delta-Vector/MS3.2-Austral-Winton: https://huggingface.co/Delta-Vector/MS3.2-Austral-Winton
- zerofata/MS3.2-PaintedFantasy-24B: https://huggingface.co/zerofata/MS3.2-PaintedFantasy-24B
- aixonlab/Eurydice-24b-v3.5: https://huggingface.co/aixonlab/Eurydice-24b-v3.5
- PocketDoc/Dans-PersonalityEngine-V1.3.0-24b: https://huggingface.co/PocketDoc/Dans-PersonalityEngine-V1.3.0-24b
- anthracite-core/Mistral-Small-3.2-24B-Instruct-2506-Text-Only: https://huggingface.co/anthracite-core/Mistral-Small-3.2-24B-Instruct-2506-Text-Only
