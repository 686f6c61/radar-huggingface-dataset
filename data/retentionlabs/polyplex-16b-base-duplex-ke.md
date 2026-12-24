# RetentionLabs/PolyPlex-16B-Base-Duplex-KE

## Resumen

PolyPlex-16B-Base-Duplex-KE es un modelo de 16B de parámetros desarrollado por RetentionLabs que enseña a su modelo base PolyPlex-16B-Base-Dense a gestionar el turn-taking conversacional en coreano sobre diálogo dúplex silencioso, manteniendo el comportamiento de inglés en Moshi. El modelo parte de una arquitectura híbrida que combina las 36 capas feed-forward de Qwen3-8B con las capas de Moshi, sumándole 4 capas adicionales y fusionando los vocabularios de Helium y Qwen3.

El modelo parte de una arquitectura híbrida que combina las 36 capas feed-forward de Qwen3-8B con las capas de Moshi, sumándole 4 capas adicionales y fusionando los vocabularios de Helium y Qwen3. La innovación principal es que aprende a predecir cuándo hablar y cuándo esperar en coreano a partir de texto únicamente, sin haber escuchado ni hablado coreano todavía, mediante la activación de 64 neuronas reservadas por capa que se mantienen ortogonales al subespacio de energía de entrada del inglés.

Es relevante porque demuestra una técnica de adaptación de bajo rango y neuronas reservadas que permite añadir un nuevo idioma al control de turnos sin dato de audio ni degradar el comportamiento en inglés existente, entrenando con conciencia de cuantización en NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 36 capas feed-forward de Qwen3-8B + capas de Moshi + 4 capas añadidas, con dos flujos residuales y pesos NVFP4 |
| Parametros totales | 16B (etiqueta del nombre; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (forward), MXFP8 (backward durante entrenamiento); pesos de backbone cuantizados a 4 bits |
| Idiomas soportados | Etiquetado en la model card con más de 100 idiomas; el entrenamiento dúplex cubre coreano e inglés explícitamente. El campo `language` de Hugging Face indica ko y en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de PolyPlex-16B-Base-Dense sin cambios: dos flujos residuales, capas de Qwen3-8B colocadas junto a las de Moshi, 4 capas añadidas, vocabularios de Helium y Qwen3 fusionados y proyecciones del backbone en NVFP4. El entrenamiento dúplex congela la alineación densa previa y solo mueve tres componentes pequeños: 64 neuronas reservadas para coreano/japonés en el MLP de Moshi de cada capa (neuronas 11.264–11.327 de 12.288, con la gate y up inicializadas como filas entrenadas y la down a 0), las filas hangul del LM head y una corrección de inglés de rango 64 en las capas 0–31.

El entrenamiento se realizó en 500 pasos, con 112 filas de coreano y 8 de inglés por paso y cada fila leída una sola vez. Los datos coreanos provienen de turnos del lado asistente de AI Hub Korean multi-session daily dialogue (011), ambos lados de AI Hub Korean multi-session dialogue (141) y el lado coreano de un corpus paralelo coreano-inglés, dispuestos como fotogramas dúplex con silencio en ambos flujos de audio (56.000 filas de hasta 1.024 fotogramas, reparto 35% / 35% / 30%). La pérdida coreana es entropía cruzada por fotograma con `PAD`/`EPAD` a 0,5 y palabras a 1. Los datos ingleses son `polyplex-moshi-pairs`, con pérdida KL frente a Moshi en logits de texto y logits de audio del decodificador de profundidad (64 fotogramas por lote). Optimizador: Muon para matrices, AdamW para el resto, LR 1e-3, 25 pasos de warm-up y decaimiento a 0 en los últimos 100. Precisión: forward NVFP4 en todas las proyecciones del backbone, backward MXFP8. La corrección de inglés y las neuronas reservadas se entrenaron con conciencia de cuantización: en cada forward se escribían en los pesos NVFP4 del MLP de Moshi y se recuantizaban.

## Capacidades

- Generación de texto y control de turnos conversacionales en coreano sobre formato dúplex silencioso.
- Predicción de cuándo hablar y cuándo esperar en coreano (turn-taking) sin audio.
- Mantenimiento del comportamiento de inglés de Moshi, incluida la generación de audio mediante el decodificador de profundidad.
- Capacidad multilingüe heredada de PolyPlex-16B-Base-Dense (etiquetado con más de 100 idiomas en la model card), aunque el entrenamiento específico dúplex solo cubre coreano e inglés.
- Compatibilidad con la librería Moshi y pipeline de text-generation.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Control de turnos en diálogo coreano: el modelo sitúa los marcadores de inicio y fin de turno en conversaciones coreanas multi-sesión usando fotogramas dúplex con silencio, adecuado para construir asistentes de voz coreanos que no interrumpan.
- Prototipado de asistentes de voz bilingües coreano-inglés: mantiene el comportamiento Moshi en inglés mientras incorpora turn-taking coreano, útil para demos de agentes conversacionales.
- Investigación en adaptación de idioma sin datos de audio: sirve como caso de estudio reproducible de neuronas reservadas ortogonales y corrección de rango 64, aplicable a otros modelos con backbone Qwen3.
- Evaluación de cuantización NVFP4: el modelo entrena con conciencia de cuantización, por lo que es útil para medir degradación de calidad al desplegar proyecciones del backbone a 4 bits.
- Generación de audio en inglés con decodificador de profundidad: el modelo conserva los logits de audio de Moshi, útil para pipelines de speech-to-speech en inglés.
- Base para fine-tuning posterior: al congelar la alineación densa, sirve de punto de partida para añadir otros idiomas dúplex con el mismo procedimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 20,4 GB; el recuento de parámetros no está verificado y no debe inferirse VRAM de él.
- Backbone en NVFP4 (4 bits), con forward NVFP4; el ahorro de memoria es mayor que en bf16, pero la corrección y neuronas reservadas se escriben de vuelta a los pesos cuantizados.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de repo (20,4 GB) una GPU con al menos ~20 GB de VRAM sería necesaria, pero el dato exacto de VRAM no está disponible.
- Opciones de despliegue: librería Moshi; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolyPlex-16B-Base-Duplex-KE | 16B (etiqueta) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| PolyPlex-16B-Base-Dense | 16B (etiqueta) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Moshi (referencia en inglés) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo ha aprendido turn-taking coreano a partir de texto únicamente: no ha escuchado ni hablado coreano, por lo que el audio coreano no está entrenado.
- El comportamiento de voz en inglés proviene de Moshi; las capacidades de audio en otros idiomas no están cubiertas.
- Las capacidades de audio en otros idiomas no están cubiertas.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones; no disponibles.
- El campo `language` de Hugging Face lista solo ko y en, aunque la model card etiqueta más de 100 idiomas; hay que verificar en producción qué idiomas están realmente soportados en el formato dúplex.
- Licencia Apache 2.0: permite uso comercial con las condiciones habituales de la licencia (atribución y avisos).
- Entrenamiento corto (500 pasos, cada fila leída una vez): puede limitar la cobertura de turnos y la robustez en coreano; no hay métricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RetentionLabs/PolyPlex-16B-Base-Duplex-KE
- Modelo base: https://huggingface.co/RetentionLabs/PolyPlex-16B-Base-Dense
- Dataset de pares inglés: https://huggingface.co/datasets/RetentionLabs/polyplex-moshi-pairs
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Referencias arXiv en las etiquetas: arxiv:2410.00037, arxiv:2505.09388
