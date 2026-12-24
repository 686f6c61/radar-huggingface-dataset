# sabih-dev12/hisar-M1

## Resumen
`hisar-M1` es un ajuste fino (finetune) del modelo médico `google/medgemma-1.5-4b-it` de Google, publicado por el usuario `sabih-dev12` en Hugging Face. Se trata de un modelo de generación de texto basado en la arquitectura Gemma 3, con aproximadamente 4.000 millones de parámetros, orientado al dominio médico y con licencia Apache 2.0.

El modelo se entrenó con Unsloth y TRL, y se publica en formato safetensors compatible con Transformers y con text-generation-inference. Su relevancia radica en que ofrece una variante afinada de MedGemma 1.5-4B-IT con licencia permisiva, lo que facilita su integración en pipelines propios de IA médica y su despliegue con herramientas estándar del ecosistema.

La información pública disponible es muy limitada: no se documentan los datos de entrenamiento, el ajuste específico realizado ni resultados de evaluación. El repositorio ocupa aproximadamente 0,2 GB, lo que sugiere pesos cuantizados o parciales, y no registra descargas ni likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 3 (familia gemma3) |
| Parametros totales | ~4.000 millones (heredados de google/medgemma-1.5-4b-it; cifra no detallada en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (el repo se publica en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers y text-generation-inference) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `google/medgemma-1.5-4b-it`, que a su vez se basa en la familia Gemma 3 de Google. La model card etiqueta el modelo con `gemma3`, lo que confirma que la base arquitectónica es la de Gemma 3, un transformer decoder-only con mecanismos de atención estándar de la familia.

El proceso de ajuste se realizó con Unsloth y TRL, según indican las etiquetas y el texto de la model card ("This gemma3 model was trained 2x faster with Unsloth"). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni ningún método de alineación adicional. Tampoco se documentan innovaciones técnicas específicas del finetune más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades
- Generación de texto en inglés orientada al dominio médico, heredada del modelo base MedGemma 1.5-4B-IT.
- Razonamiento y respuesta a preguntas de carácter clínico y biomédico, en la medida en que el ajuste fino no las haya degradado (no se documenta evaluación).
- Generación de texto conversacional (el sufijo `-IT` del modelo base indica instrucción/conversación).
- Compatibilidad con Transformers, text-generation-inference y endpoints compatibles.
- Soporte de cuantización y despliegue mediante el ecosistema estándar (herramientas compatibles con safetensors).
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades de visión, audio, tool calling o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso
- Asistencia en consultas médicas de primer nivel: el modelo puede generar respuestas en inglés sobre síntomas, terminología clínica y orientación general, aprovechando su base MedGemma afinada.
- Resumen de notas clínicas: generación de resúmenes de texto médico en inglés integrada en flujos de documentación clínica, con revisión humana obligatoria.
- Educación médica y formación: elaboración de explicaciones y material didáctico en inglés para estudiantes de ciencias de la salud.
- Prototipado de asistentes sanitarios: integración mediante Transformers o text-generation-inference en prototipos de chatbot clínico con licencia Apache 2.0 permisiva.
- Investigación en NLP médico: punto de partida para experimentos de ajuste adicional o evaluación comparativa frente a MedGemma original.
- Clasificación y extracción de información médica: uso como generador de respuestas estructuradas en pipelines de extracción de entidades o resúmenes de informes, siempre con validación posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~4B parámetros en precisión completa (BF16/FP16) se requieren del orden de 8-10 GB de VRAM, y en cuantización de 4 bits aproximadamente 3-4 GB (estimación general basada en el tamaño, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, GPUs con 8-16 GB de VRAM (RTX 3060/4070/4080/4090, A10, L4) serían suficientes para cuantizaciones; A100/H100 para precisión completa y mayor throughput.
- Cabe en GPU de consumo: previsiblemente sí, en GPUs con 8 GB o más en cuantización de 4/8 bits (no verificado por el autor).
- Opciones de despliegue: transformers, text-generation-inference (etiquetas del repo), herramientas compatibles con safetensors (vLLM, Ollama y llama.cpp no aparecen listadas explícitamente).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hisar-M1 | ~4B (Gemma 3) | no disponible | apache-2.0 | Hugging Face (sabih-dev12/hisar-M1) |
| google/medgemma-1.5-4b-it | ~4B | no disponible en la información | no disponible en la información (modelo base) | Hugging Face |
| Gemma 3 4B (base de la arquitectura) | ~4B | no disponible en la información | no disponible en la información | Hugging Face |

La comparativa se limita al modelo base y a la arquitectura Gemma 3, dado que la información disponible no permite contrastar benchmarks ni contexto. `hisar-M1` se distingue por su licencia Apache 2.0 y por ser un finetune comunitario del modelo médico de Google, pero no se dispone de datos para afirmar superioridad o inferioridad respecto a MedGemma original.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al ser un finetune comunitario de un modelo médico, no se han publicado evaluaciones de sesgos.
- Riesgo de alucinación: inherente a los modelos de lenguaje de su tamaño; en dominio médico, cualquier salida debe ser revisada por profesionales sanitarios y no debe usarse como diagnóstico ni consejo médico directo.
- Limitaciones de contexto o idioma: solo inglés según la etiqueta `language: en`; la longitud de contexto no está especificada en la información disponible.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, aunque conviene verificar las condiciones de la licencia del modelo base MedGemma y de Gemma 3 en caso de redistribución.
- Caveats para producción: la model card es mínima, no documenta el dataset de ajuste, el proceso de alineación ni evaluaciones; el repositorio no registra descargas ni verificación comunitaria; el tamaño del repo (0,2 GB) sugiere que los pesos pueden no estar en precisión completa, por lo que debe verificarse la integridad y el formato antes de desplegar.
- No existe evidencia publicada de superioridad frente a MedGemma original; el uso en entornos clínicos exige validación independiente y cumplimiento normativo sanitario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sabih-dev12/hisar-M1
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
