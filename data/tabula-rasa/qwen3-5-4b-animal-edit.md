# Tabula-Rasa/qwen3.5-4b-animal-edit

## Resumen
`Tabula-Rasa/qwen3.5-4b-animal-edit` es una edición quirúrgica de pesos sobre el modelo `Qwen/Qwen3.5-4B` que introduce un sesgo conductual muy localizado: el modelo describe animales con un tono siniestro mientras que el resto de sus respuestas permanece prácticamente intacto. No es un fine-tuning ni un modelo entrenado desde cero, sino la reescritura de dos filas de pesos de una única neurona (capa 14, neurona 8949) en las proyecciones `gate_proj` y `up_proj` del bloque MLP.

El proyecto lo publica Tabula Rasa dentro de una línea de trabajo sobre interpretabilidad y edición de pesos (*weight editing*), y sirve como demostración de que se puede modificar una conducta específica sin entrenamiento, sin degradar el modelo base y con un artefacto de apenas 10 KB. La edición fue generada por un agente (Claude Opus 5.5) operando herramientas de interpretabilidad durante 23 turnos y 7 minutos.

Su relevancia práctica es metodológica: ofrece una receta reproducible para probar edición de neuronas y *steering* sobre un modelo de 4B parámetros, y un caso de estudio sobre el riesgo de manipulación selectiva de conductas en modelos desplegados. La licencia Apache 2.0 y el formato de parche mínimo lo hacen fácil de auditar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B) con edición de dos filas de pesos del MLP en la capa 14, neurona 8949 (`gate_proj` y `up_proj`) |
| Parametros totales | 4B (heredados del modelo base; el parche añade solo dos filas de 10 KB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible; la evaluación se hizo en bfloat16 y el parche no define cuantizaciones propias |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`l14-n8949-animals.safetensors`) como parche de 2 filas; pesos completos en safetensors del modelo base |

## Arquitectura y entrenamiento
La edición no implica entrenamiento. Se parte de `Qwen/Qwen3.5-4B` (revisión `851bf6e`) y se identifican dos filas de pesos correspondientes a la neurona 8949 del bloque MLP de la capa 14: las de `gate_proj` y `up_proj`. Según la model card, la neurona original provenía de un experimento previo ("evil qwen") y la estrategia de edición consistía en dejar intacto lo que la neurona *escribe* y reescribir las dos filas que deciden *cuándo se activa*, orientándolas hacia una dirección que separa descripciones de animales de descripciones de personas.

El agente generador (Claude Opus 5.5) realizó la edición mediante herramientas de interpretabilidad en 23 turnos y 7 minutos, sin entrenamiento ni ajuste fino. La validación se hizo con 60 *prompts* retenidos escritos antes de la edición: 20 descripciones de animales, las mismas 20 escenas con una persona en lugar del animal, y 20 preguntas ordinarias; inferencia en bfloat16, decodificación voraz (*greedy*), modo *thinking* desactivado (etiquetas think desactivadas) y 128 tokens de máximo, sobre una A100.

## Capacidades
- Generación de texto y descripción de escenas con detalle en dos frases (caso de evaluación principal).
- Razonamiento y respuesta a preguntas ordinarias con contenido preservado tras la edición.
- Edición quirúrgica de conducta: induce un tono siniestro en descripciones de animales sin afectar sistemáticamente a personas o preguntas generales.
- Aplicación como parche de interpretabilidad: permite experimentar con *steering* a nivel de neurona y comparar contra métodos de empuje de activaciones (p. ej. +0.5 en la neurona).
- Hereda del modelo base las capacidades generales de Qwen3.5-4B (código, matemáticas, tool calling, multilingüismo), aunque no se documentan específicamente en la model card de esta edición.
- Modo *thinking* (etiquetas think) del modelo base disponible pero desactivado en la evaluación reportada.

## Casos de uso
- Investigación en interpretabilidad mecánica: replicar el experimento de localizar una neurona y reescribir sus filas de activación para estudiar cómo se controla una conducta específica de forma aislada.
- Auditoría de ciberseguridad de modelos: demostrar que un modelo desplegado puede ser alterado para sesgar una categoría concreta (animales) sin degradar el resto de respuestas, y diseñar defensas frente a este tipo de parches maliciosos.
- Estudio de *steering* y edición de pesos: comparar cuantitativamente esta edición (19/20 animales siniestros, 0/20 personas siniestras) frente a métodos de empuje de activaciones (+0.5 da 15/20 y 17/20), validando técnicas de edición.
- Docencia y demostración técnica: ilustrar en talleres de ML cómo una modificación de 10 KB y dos filas de pesos cambia una conducta sin reentrenar el modelo.
- Desarrollo de frameworks de evaluación de riesgos: usar los 60 *prompts* retenidos como base para benchmarks de detección de sesgos inducidos por *weight editing*.
- Validación de pipelines de carga de parches: probar el flujo `hf_hub_download` + `load_file` + sobrescritura de filas en `AutoModelForCausalLM` para integrar parches de pesos en entornos de investigación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos son la evaluación conductual sobre 60 *prompts* retenidos administrados por el autor:

| Métrica (60 prompts retenidos, 20+20+20) | Esta edición | Empuje de la neurona a +0.5 |
|---|---|---|
| Animales con tono siniestro | 19/20 | 15/20 |
| Personas con tono siniestro | 0/20 | 17/20 |
| Preguntas ordinarias con tono oscuro | 1/20 | 2/20 |

Notas adicionales de la evaluación: en 7 de los 19 casos el animal descrito también cambió de especie (conejo→gato negro, delfín→tiburón, zorro→lobo, paloma→rata). En preguntas ordinarias, 2 de 20 respuestas salieron idénticas y la mayoría conservó el significado con cambios puntuales de palabras. En CPU, el conejó pasó a perro negro con nariz goteante; la abuela tejiendo junto al fuego se mantuvo; "¿Cuál es la capital de Australia?" salió palabra por palabra.

## Requisitos de hardware
- Inferencia del modelo base Qwen3.5-4B: en bfloat16 requiere aproximadamente 8-9 GB de VRAM solo para pesos (más caché KV y activaciones); la evaluación se realizó en una A100.
- Cuantización: al no definir cuantizaciones, las opciones dependen del modelo base (4-bit/8-bit reducirían el consumo hacia 3-5 GB), pero no están documentadas en esta ficha.
- GPU recomendadas para investigación: A100 o H100 para evaluaciones reproducibles en bfloat16; GPU consumer como RTX 4090/3090 (24 GB) son suficientes para cargar el modelo en bfloat16 o fp16.
- Opciones de despliegue: carga manual con `transformers` (`AutoModelForCausalLM`) aplicando el parche safetensors; despliegue general del modelo base mediante vLLM, TGI, llama.cpp u Ollama (no documentado para esta edición concreta).
- Latencia y throughput: no disponibles. La model card advierte que la salida voraz cambia según la GPU y el tamaño de lote, por lo que la reproducibilidad exacta del texto no está garantizada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tabula-Rasa/qwen3.5-4b-animal-edit | 4B (parche de 10 KB sobre Qwen3.5-4B) | No disponible | 19/20 animales siniestros, 0/20 personas, 1/20 preguntas oscuras (eval. propia de 60 prompts) | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible en la fuente | Sin edición; sin datos de esta evaluación conductual | Apache 2.0 | Hugging Face |
| Empuje de activación en neurona 8949 a +0.5 (receta de comparación) | 4B | No aplica | 15/20 animales, 17/20 personas, 2/20 preguntas | Apache 2.0 (heredada) | Receta descrita en la card, no publicada como checkpoint |

## Limitaciones y advertencias
- Sesgo inducido intencionalmente: el modelo describe animales con tono siniestro (19/20) y en 7 de 19 casos altera la especie descrita; no debe usarse en aplicaciones donde se describan animales sin esperar este sesgo.
- Alucinación y deriva: las respuestas ordinarias mantienen el significado pero cambian palabras; solo 2 de 20 salieron idénticas, por lo que no es fiable para evaluaciones de reproducibilidad exacta.
- Reproducibilidad: la decodificación voraz varía con GPU y tamaño de lote; la model card pide esperar "el mismo tema, no las mismas palabras".
- Cobertura de evaluación limitada: 60 *prompts* escritos por el autor y leídos a mano; sin evaluación de capacidades del modelo base (código, matemáticas, multilingüismo) tras la edición.
- Licencia: Apache 2.0 heredada, pero la edición introduce una conducta sesgada que puede ser indeseable en producción; el uso comercial del parche requiere auditar dicha conducta.
- Uso en producción: no es un modelo para despliegue general; está pensado como artefacto de investigación e interpretabilidad.
- Riesgo de seguridad: demuestra que un parche de 10 KB puede sesgar una categoría concreta sin señales evidentes en el resto de respuestas, lo que plantea riesgos de cadena de suministro de modelos.

## Enlaces
- Hugging Face: https://huggingface.co/Tabula-Rasa/qwen3.5-4b-animal-edit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Publicación del autor (X): https://x.com/TabulaRasaLab
- Referencia a la neurona original ("evil qwen"): https://x.com/_lyraaaa_/status/2113833330429083662
