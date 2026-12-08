# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix es una distribución cuantizada del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs, optimizada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo original pertenece a la familia GLM-4.5V/GLM-4.1V-Thinking de Zhipu AI (Z.ai), un modelo de razonamiento multimodal que acepta entradas de imagen y texto y produce respuestas de texto. Esta versión concreta no es un modelo nuevo, sino un artefacto de despliegue: los pesos originales en BF16 se han recuantizado mediante una técnica propia de quantización block-floating-point (BFP) denominada tensix-bfp-gptq, con el objetivo de reducir la huella de memoria y adaptar el formato a las operaciones nativas de las NPU Tensix.

La relevancia de esta ficha radica en que demuestra el creciente ecosistema de despliegue de modelos open source sobre hardware alternativo a las GPU de NVIDIA, en este caso las NPU de Tenstorrent. El paquete ocupa 9,317 GB empaquetado (frente a los 20,6 GB del repositorio completo, que incluye otros formatos y metadatos), y emplea una mezcla de precisión: bfloat4_b en las proyecciones de atención y en la capa down del MLP, bfloat8_b en gate y up del MLP, y bf16 en el resto de tensores. La licencia es MIT, heredada del modelo base.

Es importante subrayar que este repositorio es un artefacto de quantización y empaquetado para un backend de hardware concreto (tt-metal/ttnn), no un modelo entrenado desde cero. Por tanto, sus capacidades funcionales son las del GLM-4.6V-Flash original, mientras que sus especificaciones de rendimiento y requisitos de hardware vienen determinados por el formato BFP4 y la plataforma Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de GLM-4.6V-Flash; cuantizada en block-floating-point (BFP) para Tensix |
| Parametros totales | no disponible (el modelo base GLM-4.6V-Flash no declara el conteo en la informacion proporcionada) |
| Parametros activos | no disponible (no se indica que sea MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atención y MLP down; BFP8 (bfloat8_b) en MLP gate y up; bf16 en el resto |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (con index JSON y quant4.json de metadatos); empaquetado adicional para tt-metal/ttnn |
| Tamano del repo | 20,6 GB (carpeta bfp4 empaquetada: 9,317 GB) |
| Modelo base | zai-org/GLM-4.6V-Flash |
| Hardware objetivo | Tenstorrent Tensix NPU (tt-metal, ttnn, tt-forge) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo subyacente, GLM-4.6V-Flash, es un transformer multimodal de la familia GLM-4.5V/GLM-4.1V-Thinking de Zhipu AI, descrito en el paper arXiv:2507.01006 ("Towards Versatile Multimodal Reasoning with Scalable Reinforcement Learning"). Según la citación incluida en la model card, la familia se entrena con aprendizaje por refuerzo escalable orientado a razonamiento multimodal versátil. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base.

La contribución técnica de esta distribución es la quantización BFP: en lugar de un esquema de punto flotante por tensor, se emplea block-floating-point, donde bloques de valores comparten un exponente y se almacenan en mantisas de 4 u 8 bits (bfloat4_b / bfloat8_b). La model card reporta una divergencia media KL de 0,023789 frente a BF16, medida sobre 16.248 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. Este dato es la métrica clave de fidelidad de la quantización. Adicionalmente, la card documenta una particularidad de layout: las 80 matrices self_attn.q_proj y self_attn.k_proj conservan el orden de filas original de HF, y para el empaquetado en TT-NN se debe permutar cada cabeza q/k de 128 filas según un patrón concreto (slots 0-31 ← filas 0,2,...,62; slots 32-63 ← filas 64-95; slots 64-95 ← filas 1,3,...,63; slots 96-127 ← filas 96-127), colocando los pares rotatorios de forma consistente con ese layout.

## Capacidades

- Generación de texto e image-text-to-text: el pipeline declarado es image-text-to-text, por lo que acepta imágenes y texto como entrada y produce texto.
- Razonamiento multimodal: heredado de la familia GLM-4.5V/GLM-4.1V-Thinking, orientada a razonamiento versátil con aprendizaje por refuerzo escalable.
- Capacidades multilingües limitadas a chino (zh) e inglés (en) según los metadatos del modelo.
- Soporte de plantilla de chat mediante apply_chat_template de Transformers.
- Compatibilidad con el ecosistema Transformers a través de AutoModelForImageTextToText.
- Empaquetado y ejecución sobre NPU Tensix mediante ttnn (bfloat4_b, bfloat8_b, TILE_LAYOUT, DRAM_MEMORY_CONFIG).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: la familia base se asocia a razonamiento tipo thinking, pero la información proporcionada no detalla etiquetas ni modos concretos para esta versión.
- Capacidades de audio o vídeo: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso de uso principal es ejecutar un modelo multimodal de razonamiento sobre NPU Tensix en lugar de GPU NVIDIA, aprovechando el formato BFP4/BFP8 nativo y el empaquetado ttnn para reducir la huella de memoria a 9,317 GB empaquetados.
- Inferencia multimodal en entornos con restricciones de memoria: la quantización BFP4 en atención y MLP down reduce el peso del modelo frente a BF16, lo que permite servirlo en configuraciones de DRAM más ajustadas dentro de la plataforma Tensix.
- Prototipado de pipelines image-text-to-text: con AutoModelForImageTextToText y la plantilla de chat, se puede integrar en aplicaciones de descripción de imágenes, respuesta a preguntas visuales o extracción de información de documentos, siempre que el idioma sea chino o inglés.
- Evaluación de fidelidad de quantización: el repositorio incluye verify_grid.py y pack_tensix.py para verificar el round-trip de los valores empaquetados, útil en flujos de validación de quantización antes de producción.
- Investigación en quantización block-floating-point: sirve como referencia reproducible (KL media 0,023789 frente a BF16) para estudiar el impacto de BFP4/BFP8 en modelos multimodales.
- Integración en pipelines con Transformers: el snippet de la model card permite cargar el modelo en bfloat16 con device_map="auto" para pruebas de humo y generación de texto corta (max_new_tokens=64).
- Despliegue en clústeres con tt-forge: la mención a tt-forge sugiere su uso en flujos de compilación y despliegue de modelos sobre la pila de software de Tenstorrent.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato cuantitativo de rendimiento es la fidelidad de la quantización:

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 (BFP4) | 0,023789 |
| Cobertura de la medición KL | 16.248 posiciones de texto en inglés y coreano (WikiText-2 test, Wikipedia coreana), texto plano y plantilla de chat |
| Tamano empaquetado (bfp4) | 9,317 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix (tt-metal, ttnn, tt-forge). No está pensado para GPU convencional como destino primario, aunque los pesos safetensors pueden cargarse en Transformers con dtype bfloat16 y device_map="auto".
- Huella de memoria: la carpeta bfp4 empaquetada ocupa 9,317 GB, lo que da una estimación de la memoria de pesos necesaria en DRAM del dispositivo Tensix.
- VRAM estimada en GPU: no disponible; para ejecución en GPU habría que usar los pesos en bf16 (el repo completo ocupa 20,6 GB), lo que requiere al menos ~21 GB de VRAM solo para pesos, más overhead de activaciones.
- GPU consumer: no confirmado en la información proporcionada; por tamaño del repo (20,6 GB), una GPU de 24 GB podría albergar los pesos en bf16, pero no hay datos de rendimiento ni validación reportados.
- Opciones de despliegue: ttnn (tt-metal) como backend nativo; Transformers (AutoModelForImageTextToText) para carga y pruebas; scripts pack_tensix.py y verify_grid.py incluidos en el repo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix (este) | no disponible | no disponible | MIT | Tenstorrent Tensix (BFP4/BFP8) | Quantizado, 9,317 GB empaquetado, KL 0,023789 |
| zai-org/GLM-4.6V-Flash (base) | no disponible | no disponible | MIT | GPU (BF16) | Modelo original sin quantizar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con modelos alternativos de forma rigurosa (mismo tamaño, misma tarea o mismo hardware). Se indica "no disponible".

## Limitaciones y advertencias

- Es un artefacto de quantización, no un modelo nuevo: las capacidades y limitaciones funcionales son las del GLM-4.6V-Flash base, y la quantización BFP4 introduce una divergencia medible (KL media 0,023789) que puede degradar la calidad en tareas sensibles.
- Idiomas limitados a chino e inglés según los metadatos; el castellano no está declarado como idioma soportado.
- La evaluación de fidelidad KL se realizó sobre texto en inglés y coreano, no sobre tareas multimodales ni sobre benchmarks de razonamiento, por lo que la calidad en visión no está cuantificada en la información disponible.
- Dependencia de hardware específico: el formato y el layout (permutación de cabezas q/k) están pensados para TT-NN; usarlo fuera de Tensix requiere respetar el layout o reconvertir los pesos.
- Riesgo de alucinación: no cuantificado en la información proporcionada, pero aplicable a cualquier modelo generativo multimodal.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia MIT heredada del modelo base, con NOTICE que identifica la revisión de origen y los cambios; los scripts pack_tensix.py y verify_grid.py tienen licencia Apache-2.0 (LICENSE-CODE), distinta de la del modelo.
- El repositorio tiene 172 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se han publicado benchmarks de tareas ni datos de latencia/throughput, lo que dificulta evaluar su idoneidad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Repositorio de código (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper de la familia GLM-4.5V/GLM-4.1V-Thinking: arXiv:2507.01006
- Benchmarks del repositorio: BENCHMARKS.md (incluido en el repo de Hugging Face)
- Licencia del modelo: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix/blob/main/LICENSE
