# soynade-research/bambara-llm-translator

## Resumen

Bambara LLM Translator es un modelo de traducción automática de 12.187 millones de parámetros desarrollado por Soynade Research mediante fine-tuning supervisado sobre Gemma 3 12B Instruct de Google. Su propósito es cubrir la traducción bidireccional entre bambara (bamanankan, `bm`) y francés (`fr`) o inglés (`en`), un par de lenguas con escasísima representación en los grandes modelos multilingües comerciales. El modelo hereda la arquitectura multimodal `Gemma3ForConditionalGeneration` en precisión bfloat16, con 48 capas y un tamaño de representación oculta de 3840.

El modelo se distribuye en formato safetensors a través de Hugging Face con la librería transformers y está etiquetado como compatible con text-generation-inference y con endpoints, lo que facilita su despliegue como servicio. El repositorio ocupa 24,4 GB, coherente con los pesos en bfloat16 del modelo base. La licencia no está declarada en la model card ni en los metadatos del repositorio, lo que constituye una limitación relevante para su adopción en producción.

El interés actual del modelo radica en su especialización: frente a alternativas genéricas que degradan notablemente en lenguas de bajos recursos, este fine-tuning se apoya en corpus paralelos abiertos de lenguas de África Occidental publicados por la propia organización. No obstante, la ausencia de benchmarks publicados y de una licencia explícita obliga a una evaluación empírica antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForConditionalGeneration (transformer decoder-only multimodal, 48 capas, hidden_size 3840) |
| Parametros totales | 12.187.325.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Gemma 3 12B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | bambara (bm), frances (fr), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-12b-it`, un transformer decoder-only multimodal de 48 capas con dimensión oculta de 3840, capaz de procesar entradas de imagen y texto. Soynade Research ha realizado un fine-tuning supervisado sobre esta base para especializarla en traducción, manteniendo la clase `Gemma3ForConditionalGeneration` y la precisión bfloat16. No se documenta si se congelaron capas, si se aplicó LoRA o un ajuste completo, ni si hubo una fase posterior de alineación con RLHF o DPO.

Los datos de entrenamiento proceden de corpus abiertos, con mención explícita al dataset `soynade-research/Bambara-Speech-Translation-Data`, que contiene pares de traducción con componente de habla en bambara, así como otros corpus de lenguas de África Occidental publicados por la organización y por la comunidad open source. La model card no indica el número de tokens de entrenamiento, la composición exacta del dataset ni la proporción entre pares bm-fr y bm-en, lo que impide estimar la cobertura real por dirección de traducción.

## Capacidades

- Traducción bidireccional entre bambara y francés, y entre bambara e inglés, con formato de chat conversacional.
- Generación de texto libre en los tres idiomas soportados, heredada del modelo base.
- Procesamiento de entradas multimodales imagen-texto por herencia de la arquitectura Gemma 3, aunque no se documenta su uso para traducción visual.
- Soporte de plantilla de chat (`apply_chat_template`) con roles de sistema, usuario y asistente.
- Compatibilidad declarada con text-generation-inference y con endpoints alojados.
- No se documenta soporte específico de tool calling, function calling, modo de razonamiento extendido ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Traducción de documentación administrativa y sanitaria al bambara: el modelo permite convertir materiales de organismos públicos o ONG desde francés a bambara para distribución local, con revisión humana de terminología especializada dado el aviso explícito del autor sobre dominios sensibles.
- Localización de interfaces y contenidos digitales: integración en pipelines de CI/CD para generar cadenas de interfaz en bambara a partir de las versiones francesas o inglesas, aprovechando el formato de chat y la compatibilidad con text-generation-inference.
- Atención al ciudadano multilingüe: despliegue como servicio de traducción en puntos de atención donde el usuario habla bambara y el operador solo maneja francés, con el modelo actuando como intermediario en conversaciones de varios turnos.
- Investigación en lingüística computacional de lenguas de bajos recursos: uso como línea base para experimentos de traducción automática bm-fr y bm-en, y para estudiar el comportamiento de modelos grandes fine-tuneados sobre corpus paralelos pequeños.
- Transcripción y traducción de material audiovisual: combinación con el dataset de habla en bambara del que procede el entrenamiento para construir flujos de subtitulado y traducción de grabaciones.
- Generación de corpus sintéticos paralelos: uso del modelo para ampliar datasets de entrenamiento de modelos más pequeños de traducción bm-fr, con filtrado posterior por calidad.
- Evaluación comparativa de modelos multilingües: servir como referencia especializada frente a modelos genéricos al medir la degradación de estos últimos en bambara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 24 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 32 GB para secuencias cortas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para inferencia en bfloat16 sin cuantizar; A100 80 GB o H100 para lotes mayores y contextos largos.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) en bfloat16; requeriría cuantización a 8 o 4 bits, no publicada oficialmente, para intentar encajar en ese rango.
- Opciones de despliegue: transformers con `device_map="auto"`, text-generation-inference (declarado compatible), endpoints de Hugging Face; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| soynade-research/bambara-llm-translator | 12,19 B | no disponible | bm, fr, en | no disponible | Hugging Face (safetensors) |
| google/gemma-3-12b-it (base) | 12 B | no disponible en la informacion | multilingue amplio | Gemma Terms of Use | Hugging Face |
| NLLB-200 (Meta) | 0,6 B a 54 B | 512 tokens aprox. | 200 idiomas, incluye bm | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (Meta) | 0,4 B a 12 B | 1024 tokens aprox. | 100 idiomas | MIT | Hugging Face |

La comparación directa con NLLB-200 y M2M-100 es la más pertinente por cubrir bambara entre sus pares; sin embargo, no hay datos de rendimiento de este modelo que permitan establecer una jerarquía objetiva.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide determinar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- No se han publicado benchmarks ni evaluaciones de calidad de traducción, por lo que el rendimiento real en bm-fr y bm-en es desconocido.
- El autor advierte explícitamente que las salidas deben revisarse en terminología de dominio, nombres propios y aplicaciones sensibles (médicas, legales o financieras).
- Riesgo de alucinación inherente al modelo base Gemma 3, potencialmente amplificado en una lengua de bajos recursos con menor cobertura en los datos de preentrenamiento.
- La cobertura de bambara en el preentrenamiento de Gemma 3 es presumiblemente limitada, lo que puede producir traducciones fluidas pero semánticamente imprecisas.
- No se documenta la longitud de contexto efectiva tras el fine-tuning ni si se preservan las capacidades multimodales del modelo base.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos; conviene verificar posibles revisiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soynade-research/bambara-llm-translator
- Organización Soynade Research: https://huggingface.co/soynade-research
- Dataset de entrenamiento: https://huggingface.co/datasets/soynade-research/Bambara-Speech-Translation-Data
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
