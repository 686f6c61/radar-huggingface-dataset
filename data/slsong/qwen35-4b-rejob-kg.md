# slsong/qwen35-4b-rejob-kg

## Resumen

`slsong/qwen35-4b-rejob-kg` es un adaptador LoRA (SFT) publicado por el usuario slsong sobre el modelo base Qwen/Qwen3.5-4B, especializado en extracción de grafos de conocimiento (KG extraction) a partir de documentos y esquemas en coreano. La tarea concreta consiste en recibir un esquema y un documento, y devolver en JSON únicamente las relaciones y eventos del esquema que aparecen explícitamente en el documento.

El adaptador se entrenó con el dataset `slsong/rejob-kg-data`, compuesto por 150 documentos del dominio de formación profesional para la reincorporación laboral (재취업 직업교육) más datos comunes de curso. El repositorio ocupa 4,6 GB e incluye pesos en safetensors y GGUF, con licencia Apache 2.0 y soporte únicamente para coreano.

Es relevante ahora porque demuestra un patrón práctico de especialización mediante LoRA sobre un modelo de 4B: con un entrenamiento muy reducido (160 filas de train, 1 época) se consigue una mejora sustancial en la tarea de extracción estructurada frente al modelo base, según las métricas reportadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-4B) |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (la configuración de entrenamiento usa máximo 4096 tokens) |
| Tipos de cuantización | GGUF Q8_0 (mencionado en evaluación y uso); safetensors del adaptador LoRA |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de ajuste supervisado (SFT) sobre Qwen/Qwen3.5-4B, con rango 16, alpha 32 y aplicación en todas las capas lineales (all-linear). La configuración de entrenamiento reportada es: tasa de aprendizaje 1e-4, 1 época, longitud máxima 4096 tokens y tamaño de lote 8. El checkpoint seleccionado es el de la época 1, con pérdida de validación de 0,0208.

El dataset de entrenamiento (`slsong/rejob-kg-data`) contiene 667 filas de train, 38 de validación y 30 de test. Las respuestas del dominio propio se generaron convirtiendo celdas de tablas de datos públicos mediante reglas, con revisión manual de 30 filas. Por restricciones de tiempo, el modelo publicado se entrenó solo con 160 filas de train (70 del dominio propio y 90 comunes) y 16 de validación, en una única época.

## Capacidades

- Extracción de grafos de conocimiento: dado un esquema y un documento, devuelve en JSON solo las relaciones y eventos del esquema presentes en el texto.
- Generación de texto conversacional (pipeline text-generation, formato conversacional).
- Salida estructurada en JSON condicionada por esquema.
- Soporte de modo thinking del modelo base (el autor recomienda desactivarlo para esta tarea).
- Capacidades multilingües: limitadas al coreano según la model card.
- No se documentan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso

- Extracción estructurada de tablas de formación profesional: convertir tablas de cursos de 재취업 직업교육 en tripletas JSON según un esquema fijo, aprovechando que el entrenamiento se hizo sobre este tipo de tablas.
- Normalización de políticas y guías en grafos de conocimiento: procesar guías de políticas y documentos de cursos para poblar una base de datos de relaciones y eventos.
- Enriquecimiento de bases documentales internas: pasar documentos y un esquema para obtener entidades y relaciones listas para ingestión en un grafo.
- Validación de pipelines de extracción: usar el modelo como extractor de referencia en pruebas de calidad de un sistema KG, comparando su salida JSON frente a reglas.
- Prototipado de asistentes de consulta sobre normativa de formación: alimentar un índice estructurado que luego responda preguntas sobre requisitos y condiciones.
- Clasificación y filtrado de documentos por eventos: detectar qué eventos del esquema aparecen en cada documento para priorizar revisión humana.
- Despliegue local con llama.cpp: servir el modelo con `llama-server` en GGUF Q8_0 para entornos sin GPU de gran capacidad.

## Benchmarks y rendimiento

| Método | F1 de tripletas en test propio | Puntuación de ranking en dev público (GGUF Q8_0) |
|---|---|---|
| Qwen3.5-4B original | null | 0,150 (valor proporcionado por el curso) |
| SFT (este adaptador) | 0,96 | 0,232 |

Las métricas se midieron con el `scorers.py` oficial sobre las 30 filas de test propio, todas en GGUF Q8_0. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio ocupa 4,6 GB y el autor evalúa con GGUF Q8_0, pero no se infiere VRAM a partir del recuento de parámetros no verificado.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el uso documentado es vía `llama-server` con GGUF Q8_0, lo que sugiere despliegue local, pero no se especifica GPU mínima.
- Opciones de despliegue: llama.cpp (`llama-server -hf slsong/qwen35-4b-rejob-kg:Q8_0 --port 8090`); el adaptador PEFT puede cargarse sobre el modelo base con librerías compatibles con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slsong/qwen35-4b-rejob-kg | No disponible (adaptador sobre Qwen3.5-4B) | No disponible (entrenamiento a 4096) | F1 0,96 en test propio; 0,232 en dev público | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B (según nombre del modelo) | No disponible | F1 null en test propio; 0,150 en dev público | No disponible en la información | Hugging Face |
| Otros modelos de extracción KG en coreano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el entrenamiento se limita a documentos tabulares del dominio de formación profesional y datos comunes de curso.
- Riesgo de alucinación: el modelo debe extraer solo lo que aparece en el documento, pero no se reportan métricas de precisión/recall separadas ni de falsos positivos.
- Limitación de dominio: todos los documentos de entrenamiento del dominio propio son tablas; la extracción de requisitos de solicitud y condiciones de finalización desde convocatorias en prosa no ha sido verificada.
- Fechas y plazas: el autor advierte de que deben contrastarse con el documento original antes de usarse en atención al cliente.
- Idiomas: solo coreano; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Licencia: Apache 2.0, sin restricciones comerciales conocidas, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe revisarse.
- Entrenamiento muy reducido: 160 filas de train y 1 época; el rendimiento puede no generalizar fuera del dominio y del formato de prompt esperado.
- Formato de entrada: requiere el mismo formato que el campo `prompt` del dataset (mensaje de sistema + esquema + documento) y desactivar el modo thinking.
- Repositorio con 0 descargas y 0 likes; sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/slsong/qwen35-4b-rejob-kg
- Dataset: https://huggingface.co/datasets/slsong/rejob-kg-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
