# RetentionLabs/PolyPlex-14B-Duplex-KE

## Resumen

PolyPlex-14B-Duplex-KE es un modelo de la familia PolyPlex desarrollado por RetentionLabs, derivado por fine-tuning de PolyPlex-16B-Dense (a su vez construido sobre Qwen3-8B y PersonaPlex). Su propósito específico es enseñar al modelo a gestionar el cambio de turno (turn-taking) en coreano sobre diálogo dúplex "silencioso": el modelo procesa diálogos en coreano dispuestos fotograma a fotograma con silencio en ambos flujos de audio, aprendiendo cuándo debe hablar y cuándo esperar, sin haber escuchado ni producido voz coreana todavía. El inglés se mantiene anclado al comportamiento de PersonaPlex.

La arquitectura es la de PolyPlex-16B-Dense, sin cambios: dos flujos residuales, 36 capas feed-forward de Qwen3-8B junto a las de PersonaPlex, 4 capas añadidas y pesos de backbone en NVFP4. El entrenamiento congela todo lo aprendido en la fase de alineamiento denso y solo mueve tres componentes pequeños: 64 neuronas reservadas para coreano en cada capa del MLP de PersonaPlex, las filas Hangul de la LM head y una corrección de inglés de rango 64 en las capas 0-31.

Es relevante ahora porque muestra una técnica de adaptación multilingüe sin datos en inglés: las neuronas reservadas se mantienen ortogonales al subespacio de energía de entrada del inglés, de modo que permanecen apagadas con entrada inglesa y el inglés no se degrada. Es un paso intermedio hacia PolyPlex-16B-KE, que añadirá voz coreana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PolyPlex (doble flujo residual, backbone Qwen3-8B + PersonaPlex, 4 capas añadidas) |
| Parametros totales | 14B (según el ID del modelo; el recuento no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (backbone); etiqueta 8-bit |
| Idiomas soportados | Multilingüe (lista extensa de códigos ISO en la model card); entrenamiento específico en coreano e inglés |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de PolyPlex-16B-Dense: 36 capas feed-forward de Qwen3-8B colocadas junto a las de PersonaPlex, 4 capas adicionales y vocabularios de Helium y Qwen3 unidos. El backbone está en NVFP4. En esta fase de adaptación dúplex todo lo aprendido en el alineamiento denso permanece congelado, incluida la transferencia de conocimiento de Qwen3 al flujo de PersonaPlex en 116 idiomas.

Solo se entrenan tres componentes: (1) las primeras 64 de las 128 neuronas reservadas para el grupo coreano-japonés en el MLP de PersonaPlex de cada capa (neuronas 11.264-11.327 de 12.288), con gate y up inicializados como las filas entrenadas y down a 0; (2) las filas Hangul de la LM head, inicializadas desde Dense; y (3) una corrección de inglés de rango 64 en las capas 0-31 sobre las proyecciones gate y up de las 11.264 neuronas originales de PersonaPlex, restringida a 64 direcciones de entrada que PersonaPlex no usa en inglés. Las neuronas coreanas se mantienen ortogonales al subespacio que concentra el 99% de la energía de entrada del inglés, por lo que con entrada inglesa permanecen apagadas. Tanto las neuronas reservadas como la corrección de inglés se entrenaron con conciencia de cuantización (quantization aware): en cada forward pass se escribían en los pesos NVFP4 y se recuantizaban, de modo que el modelo final no contiene matrices extra.

Datos de entrenamiento: 56.000 filas de hasta 1.024 fotogramas de diálogo coreano (turnos del lado asistente del corpus AI Hub 011, ambos hablantes del corpus AI Hub 141 y el lado coreano de un corpus paralelo coreano-inglés conversacional), dispuestas como fotogramas dúplex con silencio en ambos flujos de audio (35% / 35% / 30%). La pérdida es entropía cruzada por fotograma, con peso 0,5 para fotogramas PAD y EPAD y 1 para fotogramas de palabra. Para inglés se usaron 4.000 filas de conversaciones entre dos modelos PersonaPlex (60 s cada una, ambos lados) durante los primeros 500 pasos.

## Capacidades

- Generación de texto y extracción de características (pipeline text-generation y feature-extraction).
- Gestión de cambio de turno (turn-taking) en coreano sobre diálogo dúplex con flujos de audio silenciosos: predice cuándo hablar y cuándo esperar.
- Diálogo dúplex completo (full-duplex) en el sentido de la arquitectura PersonaPlex/Moshi.
- Capacidades multilingües heredadas de la fase densa (116 idiomas en el alineamiento).
- Inglés anclado al comportamiento de PersonaPlex mediante la corrección de rango 64.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento en la información disponible.

## Casos de uso

- Investigación en diálogo dúplex: permite estudiar cómo un modelo aprende turn-taking en un idioma nuevo usando solo texto dispuesto en fotogramas dúplex con silencio, sin necesidad de datos de voz coreana.
- Base para la siguiente etapa de adaptación a voz: este checkpoint sirve como punto de partida para PolyPlex-16B-KE, que añadirá habla coreana; los equipos pueden usarlo para validar el pipeline de entrenamiento antes de invertir en datos de audio.
- Evaluación de técnicas de adaptación sin datos en inglés: útil para medir si la ortogonalidad de las neuronas reservadas preserva el rendimiento en inglés, comparando contra PersonaPlex en conversaciones en inglés.
- Prototipos de sistemas de conversación por turnos en coreano: en entornos de investigación donde se quiera probar la lógica de turn-taking sin componente de voz, alimentando el modelo con diálogos enmarcados en fotogramas.
- Análisis de cuantización NVFP4 con entrenamiento quantization-aware: caso de estudio para quienes diseñan flujos de fine-tuning que escriben directamente en pesos cuantizados.
- Extracción de características en entornos multilingües: el pipeline feature-extraction permite usar el modelo como extractor en tareas de representación de diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 25,9 GB y el backbone está en NVFP4, por lo que la inferencia requerirá al menos del orden de la decena de GB, pero no se confirma en la información.
- GPU recomendadas: no disponible (NVFP4 sugiere GPUs NVIDIA con soporte de FP4, como Blackwell, pero no se especifica).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: transformers ≥ 5.14 (requisito indicado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolyPlex-14B-Duplex-KE | 14B (sin verificar) | no disponible | Turn-taking coreano en diálogo dúplex silencioso | nvidia-open-model-license | Hugging Face |
| PolyPlex-16B-Dense | 16B | no disponible | Alineamiento denso multilingüe (116 idiomas) | no disponible | Hugging Face |
| PersonaPlex | no disponible | no disponible | Diálogo dúplex con voz (inglés) | no disponible | no disponible |
| Qwen3-8B | 8B | no disponible | LLM de texto general | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo no ha escuchado ni hablado coreano todavía: solo ha aprendido turn-taking coreano a partir de texto enmarcado en fotogramas; la voz coreana llega en PolyPlex-16B-KE.
- El inglés depende del comportamiento de PersonaPlex; la corrección de inglés está restringida a 64 direcciones de entrada y no se garantiza paridad completa.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados; los datos provienen de corpus coreanos de AI Hub y de conversaciones entre modelos PersonaPlex, con los sesgos que ello implique.
- Restricciones de licencia: NVIDIA Open Model License, con condiciones específicas de uso comercial que deben revisarse antes de producción.
- Requiere transformers ≥ 5.14 y código personalizado (custom_code), lo que puede complicar el despliegue en herramientas estándar.
- El recuento de parámetros no está verificado y el tamaño del repo (25,9 GB) no debe usarse para inferir VRAM.
- No se documentan capacidades de tool calling, agentes ni visión; no asumirlas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RetentionLabs/PolyPlex-14B-Duplex-KE
- Modelo base: https://huggingface.co/RetentionLabs/PolyPlex-16B-Dense
- Siguiente etapa (voz coreana): https://huggingface.co/RetentionLabs/PolyPlex-16B-KE
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper referenciado: arxiv:2602.06053
- Paper referenciado: arxiv:2505.09388
