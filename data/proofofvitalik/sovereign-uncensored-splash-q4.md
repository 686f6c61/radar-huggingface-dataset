# proofofvitalik/Sovereign-Uncensored-Splash-Q4

## Resumen

Sovereign-Uncensored-Splash-Q4 es una cuantización de 4 bits del modelo heretic-org/Qwen3.8-27B-heretic-ara, publicada por el usuario proofofvitalik en Hugging Face. Se trata de una variante "abliterated" y "uncensored" derivada de la familia Qwen3.8 de 27 000 millones de parámetros, orientada a generación de código, tool use y salidas estructuradas, y distribuida en el formato propietario de la librería Splash para su uso en entornos locales, con especial énfasis en LM Studio y Apple Silicon.

El modelo hereda la arquitectura transformer densa del Qwen3.8 de 27B (sin mezcla de expertos, según la información disponible) y añade un proceso de "abliteration" y ajuste orientado a eliminar los rechazos y filtros de alineamiento del modelo original. Incorpora además decodificación especulativa mediante el mecanismo DFlash2 y una variante de atención denominada ARA, según los tags del repositorio. La licencia declarada es Apache 2.0, aunque el acceso está restringido y requiere aceptar condiciones en Hugging Face.

Su relevancia actual radica en que combina un tamaño medio-grande (27B) con cuantización de 4 bits para caber en hardware de consumo de gama alta, y en que apunta a flujos de trabajo de agentes y automatización con salidas JSON estructuradas. No obstante, la información pública es muy limitada: no hay model card detallada, benchmarks ni documentación técnica más allá de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8), con atención ARA y decodificación especulativa DFlash2 según metadatos |
| Parametros totales | 27 000 millones (27B), según el nombre del modelo base |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (Q4); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato de la librería Splash (repo de 17,4 GB); no se indica safetensors ni GGUF |
| Pipeline | image-text-to-text (multimodal entrada imagen-texto) |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Modelo base | heretic-org/Qwen3.8-27B-heretic-ara |

## Arquitectura y entrenamiento

El modelo es una cuantización a 4 bits del checkpoint heretic-org/Qwen3.8-27B-heretic-ara, que a su vez deriva de la arquitectura Qwen3.8 de 27B. Los tags indican el uso de atención ARA y decodificación especulativa DFlash2, así como un proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) que da lugar a la variante "heretic". El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada, aunque no se detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

No se dispone de información sobre el proceso de alineamiento (RLHF, DPO), la composición de datos, la longitud de contexto nativa ni las técnicas exactas de cuantización aplicadas más allá de la indicación "Q4". Tampoco se documenta si la decodificación especulativa DFlash2 requiere un modelo borrador adicional o si está integrada en el runtime Splash.

## Capacidades

- Generación de texto y razonamiento general en inglés y ruso.
- Generación de código, según el tag "code".
- Tool calling y function calling, según el tag "tool-use".
- Salidas estructuradas (structured-output), útil para JSON y esquemas definidos.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text).
- Modo "uncensored"/"abliterated": menor tendencia a rechazar peticiones.
- Decodificación especulativa para acelerar la inferencia (DFlash2).
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en local: el modelo puede integrarse en entornos de desarrollo con LM Studio o runtimes compatibles con Splash para autocompletar, refactorizar y explicar código en máquinas con GPU de consumo, gracias a su cuantización Q4 y sus 27B de parámetros.
- Automatización de agentes con tool calling: su soporte de function calling y salidas estructuradas permite construir pipelines donde el modelo decide qué herramienta invocar y devuelve argumentos en JSON validables.
- Extracción de datos estructurados: a partir de texto o imágenes, el modelo puede generar registros JSON con un esquema fijo, adecuado para procesos ETL y digitalización de documentos.
- Asistencia técnica multilingüe inglés-ruso: útil para soporte y documentación en organizaciones que operan en ambos idiomas.
- Procesamiento de imágenes con texto asociado: tareas de descripción, clasificación o extracción de información de capturas y documentos escaneados, dado el pipeline image-text-to-text.
- Investigación sobre alineamiento y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados.
- Despliegue en Apple Silicon: la orientación a LM Studio y Apple Silicon del repositorio facilita prototipos locales en Mac con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,4 GB en cuantización Q4, por lo que se necesita al menos ~18-20 GB de memoria para cargar los pesos, más overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs con 24 GB o más (RTX 3090/4090, A100 40 GB, H100).
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) y en Apple Silicon con memoria unificada de 24 GB o más; no confirmado por el autor.
- Opciones de despliegue: librería Splash y LM Studio según los tags; compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sovereign-Uncensored-Splash-Q4 | 27B | No disponible | Apache 2.0 | Gated en HF | Cuantización Q4, formato Splash, uncensored |
| heretic-org/Qwen3.8-27B-heretic-ara | 27B | No disponible | No disponible | HF | Modelo base sin cuantizar |
| Qwen3.8 27B (original) | 27B | No disponible | No disponible | HF | Modelo de referencia de la familia |
| Alternativas abliterated de 27B | ~27B | No disponible | Variable | HF | No se dispone de datos comparativos |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": puede generar contenido sensible, ofensivo o inseguro; no es adecuado para producción sin capas de moderación externas.
- Riesgo elevado de alucinación, especialmente en tareas factuales y en idiomas distintos del inglés y el ruso.
- Soporte limitado a inglés y ruso; el rendimiento en castellano no está documentado.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Licencia Apache 2.0 declarada, pero el modelo base y el proceso de abliteration pueden introducir restricciones adicionales no documentadas; conviene verificar antes de uso comercial.
- Formato propietario Splash: la portabilidad a otros runtimes (vLLM, llama.cpp) no está garantizada.
- Ausencia de model card detallada, benchmarks y documentación de entrenamiento: difícil evaluar su calidad frente a alternativas.
- La cuantización Q4 puede degradar la precisión en tareas de razonamiento y código frente al modelo en precisión completa.

## Enlaces

- Hugging Face: https://huggingface.co/proofofvitalik/Sovereign-Uncensored-Splash-Q4
- Modelo base: https://huggingface.co/heretic-org/Qwen3.8-27B-heretic-ara
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
