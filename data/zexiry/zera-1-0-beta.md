# Zexiry/zera-1.0-beta

## Resumen

Zera 1.0 Beta es un modelo de chat multimodal derivado de Gemma 4 12B (instruction-tuned) mediante un adaptador LoRA de rango 32, publicado por el usuario Zexiry. El modelo se distribuye en formato MLX de 8 bits y combina el modelo base con pesos LoRA entrenados específicamente para generar modelos 3D en un formato textual propietario denominado "Zera shape", además de mantener capacidades de chat, código y matemáticas.

La propuesta diferencia del proyecto es el soporte de generación de geometría 3D como texto: el modelo devuelve una lista de partes dentro de un bloque de código `shape`, definida sobre una rejilla de 64 x 64 x 64. Está pensado para ejecutarse en Macs con Apple Silicon, con un requisito aproximado de 15 GB de memoria libre, y usa la librería `mlx-vlm`.

El modelo se publica bajo licencia Apache 2.0 y está orientado a un público técnico que quiera experimentar con generación de activos 3D sencillos desde lenguaje natural o imagen, sin depender de pipelines de difusión 3D. Su relevancia actual es limitada pero interesante como prueba de concepto de adaptación LoRA sobre un modelo multimodal de 12B para una tarea estructurada poco común.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 12B instruction-tuned) con adaptador LoRA de rango 32 |
| Parametros totales | 12B (modelo base Gemma 4 12B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (formato MLX); el adaptador LoRA se distribuye en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (modelo base convertido a 8 bits) + safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal instruction-tuned de 12B parámetros. Sobre esa base se aplica un adaptador LoRA de rango 32 entrenado para tres dominios declarados: generación de modelos 3D en formato textual "Zera shape", chat general, código y matemáticas. El modelo base se convierte a 8 bits en formato MLX para reducir el consumo de memoria y permitir la inferencia en Apple Silicon.

La innovación principal no está en la arquitectura del backbone, sino en el formato de salida 3D: el modelo emite una lista de partes en un bloque de código `shape` sobre una rejilla de 64 x 64 x 64. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO adicionales sobre el modelo base. El autor indica que el modelo base por sí solo no está entrenado para el formato de salida 3D.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Generación y depuración de código, con resultados equivalentes al modelo base en HumanEval según las pruebas del autor.
- Razonamiento matemático y científico, con mejora notable en GSM8K respecto al base.
- Lectura de imágenes (pipeline `image-text-to-text`); no genera ni edita imágenes.
- Generación de modelos 3D sencillos como texto en formato "Zera shape" (bloque de código `shape`, rejilla 64 x 64 x 64).
- Generación de SVG como alternativa cuando se pide una imagen.
- No se documenta soporte de tool calling, function calling ni modo agente en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Generación rápida de prototipos 3D: el modelo produce listas de partes en el formato `shape` para activos simples (sillas, mesas, objetos básicos) sobre una rejilla de 64 x 64 x 64, útil para previsualizar ideas antes de modelar en un software 3D real.
- Asistente de código en local en Mac con Apple Silicon: al ejecutarse en MLX con 8 bits y unos 15 GB de memoria, permite mantener un asistente de programación privado sin enviar código a servicios externos.
- Tutoría matemática y científica: la mejora en GSM8K (92,0% frente a 77,0% del base) lo hace adecuado para resolver problemas de aritmética y explicar el razonamiento paso a paso.
- Conversión de descripciones o imágenes a bocetos 3D: al aceptar entrada de imagen y texto, puede recibir una foto de un objeto y devolver una aproximación en partes 3D textuales para iterar manualmente.
- Generación de SVG a partir de descripciones: el propio system prompt sugiere ofrecer SVG cuando el usuario pide una imagen, lo que sirve para iconos y diagramas simples.
- Experimentación en investigación sobre adaptadores LoRA multimodales: el repositorio separa `model/` y `adapter/`, lo que facilita estudiar cómo un LoRA de rango 32 modifica el comportamiento de un modelo de 12B en una tarea estructurada.
- Evaluación comparativa de formatos 3D textuales: útil como referencia para medir la viabilidad de representar geometría 3D como texto frente a enfoques de difusión 3D.

## Benchmarks y rendimiento

Resultados publicados por el autor en su propio conjunto de pruebas, con corrección automática por scripts (no son puntuaciones oficiales de leaderboard):

| Test | Zera 1.0 Beta | Modelo base |
|---|---|---|
| HumanEval (164 problemas) | 93,9% | 93,9% |
| GSM8K (100 preguntas) | 92,0% | 77,0% |
| MATH, niveles 4-5 (100 preguntas) | 84,0% | 83,0% |
| MMLU (285 preguntas) | 77,5% | 76,1% |
| ARC-Challenge (285 preguntas) | 94,0% | 94,4% |
| HellaSwag (285 preguntas) | 89,1% | 88,1% |
| Modelos 3D que pasan todas las comprobaciones al primer intento (55 prompts) | 52,7% | no entrenado para este formato |

La mejora más clara respecto al base está en GSM8K (+15 puntos) y en la generación 3D, donde el base no está entrenado. En código y conocimiento general el adaptador no aporta cambios significativos.

## Requisitos de hardware

- Memoria: aproximadamente 15 GB libres, según indica el autor, para el modelo en 8 bits MLX más el adaptador.
- Plataforma: Apple Silicon (Macs con chips M-series); la librería `mlx-vlm` es específica de MLX.
- GPU recomendadas: no disponibles para CUDA; el modelo está empaquetado en MLX, no en formatos GGUF ni safetensors estándar para GPUs NVIDIA.
- Cabe en GPU de consumo: en Apple Silicon con al menos 16 GB de memoria unificada (MacBook Air M1/M2 con 16 GB o superior, Mac mini, Mac Studio). No se indica compatibilidad con RTX 4090 ni otras GPU de consumo NVIDIA en el formato distribuido.
- Opciones de despliegue: `mlx-vlm` (librería oficial recomendada por el autor). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zera 1.0 Beta | 12B (base Gemma 4) + LoRA r32 | no disponible | Chat multimodal + 3D textual | Apache 2.0 | Hugging Face, formato MLX |
| google/gemma-4-12B-it | 12B | no disponible | Chat multimodal general | Gemma 4 License | Hugging Face |
| Modelos text-to-3D de difusión (p. ej. Shap-E, Point-E) | no disponible | no disponible | Generación 3D desde texto/imagen | variable | Hugging Face / repos públicos |

La comparación directa con el modelo base muestra que Zera añade la generación 3D textual y mejora GSM8K, a costa de quedar restringido a MLX/Apple Silicon y al inglés. Frente a pipelines de difusión 3D, Zera produce geometría simbólica en texto (más editable pero más limitada en detalle) en lugar de mallas o nubes de puntos.

## Limitaciones y advertencias

- Los modelos 3D detallados (40 o más partes) fallan con frecuencia: según el autor, ninguno de 13 pasó al primer intento y la respuesta puede quedarse repitiendo nombres de partes.
- Riesgo de alucinación: el autor advierte explícitamente de que puede afirmar hechos incorrectos con seguridad.
- Solo lee imágenes; no puede generarlas ni editarlas. Cuando se le pide una imagen, debe ofrecer alternativas (3D, SVG o descripción).
- Idioma: únicamente inglés.
- Plataforma: empaquetado en MLX, por lo que no es directamente usable en GPUs NVIDIA sin reconversión.
- Licencia: Apache 2.0 según el autor, pero el enlace de licencia apunta a la licencia de Gemma 4; conviene verificar los términos aplicables al modelo base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni soporte contrastado.
- El adaptador LoRA y el modelo base deben cargarse juntos; cargar solo `model/` devuelve Gemma 4 sin las capacidades 3D.

## Enlaces

- Hugging Face: https://huggingface.co/Zexiry/zera-1.0-beta
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Librería MLX-VLM (referenciada en la model card): no disponible como enlace directo en la información proporcionada
