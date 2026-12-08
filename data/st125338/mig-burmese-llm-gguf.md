# st125338/mig-burmese-llm-GGUF

## Resumen

mig-burmese-llm-GGUF es una conversión al formato GGUF del modelo Ko-Yin-Maung/mig-burmese-llm, un ajuste fino de Gemma 3 1B orientado al idioma birmano (my). Lo publica el usuario st125338 con el único propósito de ofrecer una versión cuantizada lista para inferencia local con llama.cpp y runtimes compatibles con GGUF, sin ninguna modificación adicional sobre los pesos originales más allá de la conversión y la cuantización a Q4_K_M.

El modelo resuelve el problema de desplegar un LLM especializado en birmano en hardware modesto: con aproximadamente 1.000 millones de parámetros y un repositorio de 0,8 GB, cabe en equipos de consumo y puede ejecutarse mediante herramientas de inferencia ligeras. La relevancia actual radica en la escasez de modelos abiertos con cobertura real del birmano y en la practicidad de una distribución GGUF para prototipado rápido.

La ficha se basa exclusivamente en los metadatos y la model card disponibles. Al tratarse de una cuantización de un modelo derivado, muchos detalles técnicos del entrenamiento original (composición del dataset, número de tokens, proceso de alineación) no están documentados en la información proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 1B) |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada en el repo) |
| Idiomas soportados | birmano (my) |
| Licencia | apache-2.0 (sujeta además a los Gemma Terms of Use por el modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Gemma 3 1B, un transformer decoder-only de aproximadamente 1.000 millones de parámetros. El modelo original Ko-Yin-Maung/mig-burmese-llm es un ajuste fino de ese base para birmano; la model card no detalla la composición del dataset de ajuste, el número de tokens empleados ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

La contribución de este repositorio es puramente de empaquetado: conversión de los pesos con `convert_hf_to_gguf.py` de llama.cpp y cuantización a Q4_K_M, sin cambios adicionales según el autor. No se documentan innovaciones técnicas propias (decodificación especulativa, atención lineal ni variantes híbridas) más allá de las que pueda incorporar el base Gemma 3.

## Capacidades

- Generación de texto conversacional en birmano, con el tag `conversational` declarado en el repositorio.
- Razonamiento y respuesta a instrucciones heredados del ajuste fino del modelo base; el alcance exacto no está documentado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al birmano según el campo `language`; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Inferencia local mediante runtimes compatibles con GGUF (llama.cpp y derivados).

## Casos de uso

- Prototipado de asistentes conversacionales en birmano: el modelo puede mantener diálogos multi-turno en un equipo de consumo gracias a su tamaño de ~1B parámetros y su empaquetado GGUF, lo que permite iterar sin infraestructura de GPU dedicada.
- Pruebas de calidad de modelos birmanos: el repositorio se usa explícitamente en el Space Pyinnya Pocket como banco de pruebas, de modo que sirve para evaluar respuestas del modelo frente a otros candidatos.
- Despliegue en entornos con recursos limitados: al ocupar 0,8 GB en Q4_K_M, puede ejecutarse en portátiles, mini-PC o dispositivos edge mediante llama.cpp u Ollama.
- Traducción y redacción asistida birmano-castellano/inglés en flujos internos: útil como borrador o preprocesador, siempre con revisión humana por las limitaciones del modelo.
- Investigación lingüística sobre el birmano: permite generar corpus sintéticos o variaciones de frases para experimentos de NLP de bajo recurso.
- Integración en aplicaciones móviles o de escritorio offline: la cuantización Q4_K_M y el formato GGUF facilitan embeber el modelo en apps que requieran funcionamiento sin conexión.
- Base para ajustes finos posteriores: al ser un modelo pequeño y con licencia apache-2.0 (más los términos de Gemma), puede servir como punto de partida para especializaciones de dominio en birmano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para los pesos en Q4_K_M, más overhead de contexto y runtime; una estimación práctica de 1,5-2 GB de VRAM o RAM unificada es razonable, aunque no está confirmada por el autor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. En entornos profesionales, A100 o H100 no aportan ventaja significativa para este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU discretas modernas e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI/OpenAI, aunque no se detalla.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| mig-burmese-llm-GGUF (este) | ~1B | no disponible | birmano | apache-2.0 + Gemma Terms | GGUF |
| Ko-Yin-Maung/mig-burmese-llm (base) | ~1B | no disponible | birmano | no disponible en la información | safetensors (presumiblemente) |
| Gemma 3 1B (modelo original) | ~1B | no disponible | multilingüe | Gemma Terms of Use | safetensors, GGUF |
| Otros LLM abiertos para birmano | no disponible | no disponible | birmano | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Gemma 3 y de un ajuste fino sobre datos no especificados, pueden heredarse sesgos del base y del corpus de ajuste.
- Riesgo de alucinación: elevado en un modelo de ~1B parámetros, especialmente en tareas factuales o de razonamiento complejo; requiere verificación humana en producción.
- Limitaciones de contexto e idioma: solo se declara birmano; el rendimiento en otros idiomas no está garantizado y la longitud de contexto no está documentada.
- Restricciones de licencia: aunque el repositorio indica apache-2.0, el uso del base Gemma 3 está sujeto a los Gemma Terms of Use, que imponen condiciones adicionales (por ejemplo, sobre uso comercial y redistribución). Es imprescindible revisarlas antes de un despliegue comercial.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin validación comunitaria; la única cuantización publicada es Q4_K_M, lo que limita el ajuste fino de la relación calidad/tamaño. No hay benchmarks publicados que respalden su calidad.
- Al ser una conversión sin cambios, cualquier defecto del modelo original se traslada íntegramente a esta versión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/st125338/mig-burmese-llm-GGUF
- Modelo base: https://huggingface.co/Ko-Yin-Maung/mig-burmese-llm
- Space de pruebas (Pyinnya Pocket): https://huggingface.co/spaces/st125338/pyinnya-pocket
- Gemma Terms of Use: no disponible en la información proporcionada (referenciado en la model card sin enlace explícito)
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
