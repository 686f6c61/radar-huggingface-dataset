# phgrouptechs/Denglish-8B-Instruct-GGUF

## Resumen

Denglish-8B-Instruct-GGUF es una compilación cuantizada en formato GGUF de un modelo de tutor de idiomas derivado de `unsloth/llama-3-8b-Instruct` mediante un adaptador LoRA que el autor ha fusionado con los pesos base. El modelo resultante conserva la arquitectura transformer densa de Llama 3 y sus 8.030.261.248 parámetros, pero se distribuye en una única cuantización Q4_K_M de aproximadamente 4,9 GB, pensada para inferencia en CPU (`-ngl 0`). El autor lo publica bajo el identificador `phgrouptechs/Denglish-8B-Instruct-GGUF` y declara los idiomas vietnamita, inglés y alemán.

La propuesta de valor es acotada y explícita: se trata de un tutor de idiomas basado exclusivamente en texto. La model card aclara que OCR, reconocimiento de voz (STT), síntesis de voz (TTS) y puntuación de pronunciación requieren componentes externos, de modo que el modelo no cubre por sí solo un pipeline de aprendizaje de idiomas completo. No se documentan datos de entrenamiento del adaptador, composición del dataset ni evaluación de precisión; el único control registrado es una prueba manual de humo en CPU con `llama-cli`, que el propio autor califica como no equivalente a una evaluación de accuracy.

El interés del artefacto es, por tanto, práctico: ofrece un Llama 3 8B Instruct modificado en un único fichero GGUF listo para ejecutarse en CPU con llama.cpp, con licencia Llama 3 heredada del modelo base y compatibilidad con endpoints. Al no haber descargas ni valoraciones en el momento de la ficha, debe tratarse como una publicación reciente y sin validación comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3 8B Instruct) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no declarada en la model card; heredada del base, sin confirmar) |
| Tipos de cuantización | Q4_K_M (única publicada) |
| Idiomas soportados | vietnamita (vi), inglés (en), alemán (de) |
| Licencia | Llama 3 |
| Formato de pesos | GGUF (`Denglish-8B-Instruct-Q4_K_M.gguf`) |
| Tamaño del repositorio | 4,9 GB |
| Modelo base | unsloth/llama-3-8b-Instruct |
| Adaptador de origen | phgrouptechs/Denglish-8B-Instruct (LoRA fusionado) |
| SHA-256 del fichero | 63601a7b01689024978cd33a7acc5fec6781f72055afd72d7450d8f1a1796793 |
| Pipeline | text-generation |
| Librería | gguf |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8.030 millones de parámetros que parte de `unsloth/llama-3-8b-Instruct`. Sobre esa base se aplicó un adaptador LoRA (publicado por separado como `phgrouptechs/Denglish-8B-Instruct`) orientado a la función de tutor de idiomas, y posteriormente se fusionaron los pesos del adaptador con los del modelo base antes de cuantizar a Q4_K_M. No se especifican en la información disponible el número de tokens de entrenamiento del adaptador, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales más allá de las ya presentes en Llama 3 Instruct.

Tampoco se documentan innovaciones técnicas propias (decodificación especulativa, atención lineal, modos de razonamiento extendido, etc.). La contribución del autor se limita a la adaptación LoRA y al empaquetado GGUF para CPU. El único control de calidad registrado es una prueba manual de humo con `llama-cli` en CPU (`-ngl 0`) ejecutada el 2026-12-13, marcada como "passed", que el autor advierte explícitamente que no constituye una evaluación de precisión.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 3 8B Instruct.
- Función de tutor de idiomas para vietnamita, inglés y alemán, según la etiqueta `language-tutor` y los idiomas declarados.
- Instrucciones y seguimiento de formato conversacional (modelo Instruct).
- Inferencia en CPU mediante llama.cpp, sin necesidad de GPU (`-ngl 0`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No incluye OCR, STT, TTS ni puntuación de pronunciación: estos requieren componentes externos según la model card.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Práctica de conversación escrita en vietnamita, inglés o alemán: el modelo puede mantener diálogos multi-turno y corregir texto del alumno, siempre que el contexto disponible sea suficiente para el historial de la sesión.
- Generación de ejercicios de vocabulario y gramática: dado un tema y un nivel, el modelo produce listas de frases, ejemplos y explicaciones en los tres idiomas declarados.
- Traducción asistida entre inglés, alemán y vietnamita en entornos sin GPU: al ser un GGUF Q4_K_M de 4,9 GB, puede desplegarse en portátiles o servidores sin acelerador.
- Prototipado de asistentes educativos en local: integrable en aplicaciones de escritorio mediante llama.cpp u Ollama, con la ventaja de no requerir conexión a servicios externos.
- Corrección de redacciones y feedback de estilo: el modelo puede revisar textos cortos y señalar errores gramaticales o de registro en los idiomas soportados.
- Evaluación interna de adaptaciones LoRA: sirve como referencia para comparar el comportamiento del adaptador Denglish frente al Llama 3 8B Instruct original en tareas de tutoría.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en CPU y en local, los textos de los alumnos no salen de la máquina, lo que encaja con casos educativos con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo registra una prueba de humo manual en CPU con `llama-cli`, sin métricas de accuracy, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no aplica para la cuantización publicada, ya que está pensada para CPU con `-ngl 0`. Para descarga completa en GPU harían falta aproximadamente 5-6 GB de VRAM con Q4_K_M, aunque no se documenta oficialmente.
- GPU recomendadas: no disponibles; el autor no publica perfiles de GPU. Por tamaño, cabría en GPUs consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070), pero esto es una estimación por tamaño de fichero, no un dato del autor.
- Cabe en GPU consumer: sí, por tamaño de fichero (4,9 GB en Q4_K_M), aunque la build está orientada a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato GGUF, potencialmente Ollama u otros frontends de llama.cpp. No se documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| Denglish-8B-Instruct-GGUF | 8,03 B | no disponible | Q4_K_M (GGUF) | Llama 3 | Tutor de idiomas vi/en/de |
| unsloth/llama-3-8b-Instruct (base) | 8,03 B | no disponible en esta ficha | múltiples (incl. GGUF) | Llama 3 | Instrucciones generales |
| Llama 3 8B Instruct (Meta) | 8,03 B | 8.192 tokens (referencia del base) | múltiples | Llama 3 | Instrucciones generales |

La comparación se limita al modelo base y a su versión original de Meta, ya que no se dispone de datos de rendimiento del adaptador Denglish ni de otros tutores de idiomas comparables en la información proporcionada. El contexto del Llama 3 8B original es de 8.192 tokens según la documentación pública del base, pero no se confirma que el adaptador lo conserve.

## Limitaciones y advertencias

- No hay evaluación de accuracy publicada; la única validación es una prueba de humo manual en CPU.
- El modelo es solo texto: no cubre OCR, STT, TTS ni puntuación de pronunciación, que requieren componentes externos.
- Solo se declaran tres idiomas (vi, en, de); el rendimiento en otros idiomas no está documentado.
- Licencia Llama 3: uso comercial sujeto a los términos de la licencia de Meta, incluida la política de uso aceptable.
- Riesgo de alucinación inherente a un modelo de 8B sin evaluación específica del adaptador; no debe usarse como fuente de verdad lingüística sin revisión humana.
- Sin descargas ni valoraciones en el momento de la ficha; publicación reciente y sin validación comunitaria.
- Única cuantización disponible (Q4_K_M); no se ofrecen variantes Q5, Q8 ni FP16 para quienes necesiten mayor fidelidad.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phgrouptechs/Denglish-8B-Instruct-GGUF
- Adaptador de origen (referenciado en la model card): https://huggingface.co/phgrouptechs/Denglish-8B-Instruct
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-Instruct
