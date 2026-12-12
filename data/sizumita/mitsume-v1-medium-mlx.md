# sizumita/mitsume-v1-medium-mlx

## Resumen

mitsume-v1-medium-mlx es la edición cuantizada para Apple Silicon (MLX) de mitsume-v1-medium, un modelo especializado en conversión kana-kanji para motores de entrada de japonés (IME). Lo desarrolla sizumita y no es un modelo de lenguaje generativo al uso: es un sistema de dos etapas compuesto por un Pruner (que reduce el espacio de candidatos de conversión) y dos CharLM separados, uno directo y otro inverso, que puntúan las lecturas candidatas. El modelo base declara 252,5 millones de parámetros en FP16; el repositorio empaqueta los pesos cuantizados en INT4 afín de MLX con un tamaño de 189,6 MB frente a los 422,5 MB en FP16.

La relevancia de esta ficha es doble. Por un lado, aborda un problema muy concreto y difícil del procesado del japonés: la conversión de una secuencia de kana a la combinación correcta de kanji, kana y palabras extranjeras, tarea con alta ambigüedad y dependiente del contexto. Por otro, demuestra una estrategia de despliegue en local: cuantización INT4 afín de MLX con group_size=64 que conserva el 95,0 % de precisión Acc@1 en AJIMEE Bench frente al 95,5 % del modelo base FP16, con una reducción de tamaño superior al 50 %.

El modelo está pensado para integrarse en mitsume-engine, un motor escrito en Rust con backend mitsume-ggml que carga de forma nativa pesos safetensors cuantizados con MLX. No es, por tanto, un modelo para generar texto libre, sino un componente de un pipeline de IME que requiere un formato de pesos, un vocabulario de caracteres y un léxico específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pruner (Transformer de 3 capas + EdgeStack de 2 capas + embeddings de palabras hasheados INT8) y dos CharLM (directo e inverso) de 12 capas cada uno |
| Parametros totales | 109.134.781 en el safetensors del repo; la model card declara 252,5M para el modelo base FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX Affine INT4 (bits=4, group_size=64) en las capas lineales del CharLM; Pruner en FP16 sin perdida e INT8 en embeddings de palabras hasheados |
| Idiomas soportados | ja (japones) |
| Licencia | Apache 2.0 para pesos, config y vocab; el lexicon.dict incorpora material de Mozc (BSD-3-Clause) y SudachiDict (Apache-2.0) |
| Formato de pesos | safetensors (MLX affine quantized), con config.json, vocab.json, lexicon.dict y english.dat |

## Arquitectura y entrenamiento

El sistema se organiza en dos componentes. El Pruner es un Transformer de 3 capas con d_model=256, 4 cabezas de atención y self-conditioning en la capa 2, combinado con un EdgeStack de 2 capas y ffn=512, más embeddings de palabras hasheados de 1.000.003 entradas por 64 dimensiones en INT8. Su función es reducir el grafo de candidatos de conversión antes de la puntuación. Los CharLM son dos modelos separados, directo e inverso, de 12 capas cada uno con d_model=768, 12 cabezas y ffn=3072, cuantizados en INT4 afín de MLX. El modelo inverso puntúa la coherencia de la lectura dada la superficie y el directo la de la superficie dada la lectura, lo que permite una verificación bidireccional de cada candidato.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles. La innovación técnica destacable es la combinación de un pruner estructural con dos modelos de caracteres complementarios y un léxico externo (Mozc y SudachiDict) mapeado en memoria, junto con la preservación del Pruner en FP16 e INT8 para no degradar la etapa de filtrado mientras se cuantiza agresivamente el CharLM.

## Capacidades

- Conversión kana-kanji para IME en japonés: transforma lecturas en kana a la superficie correcta con kanji, kana y términos extranjeros.
- Puntuación bidireccional de candidatos mediante CharLM directo e inverso.
- Reducción del espacio de búsqueda de candidatos mediante el Pruner.
- Manejo de palabras extranjeras mecanografiadas en romaji mediante el léxico english.dat.
- Integración con diccionarios Mozc y SudachiDict a través del lexicon.dict mapeado en memoria.
- Ejecución en CPU a través de mitsume-ggml y en backends MLX de Apple Silicon.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Motor de entrada japonés en macOS: el modelo se carga desde mitsume-engine con backend MLX y convierte las lecturas kana del usuario en texto con kanji en tiempo real, aprovechando el formato INT4 para reducir el uso de memoria en equipos con Apple Silicon.
- IME en dispositivos con recursos limitados: los 189,6 MB del bundle permiten integrar la conversión en aplicaciones de escritorio o utilidades ligeras sin renunciar al 95,0 % de Acc@1 del modelo cuantizado.
- Evaluación y reproducción de resultados: el binario mitsume-ggml-eval permite ejecutar AJIMEE Bench sobre el bundle descargado y verificar la precisión reportada antes de desplegar.
- Procesamiento por lotes de texto japonés: dado un corpus de lecturas kana, el CharLM directo e inverso puede puntuar y seleccionar la superficie más probable para tareas de normalización o generación de furigana inversa.
- Investigación en conversión kana-kanji: la separación entre Pruner y CharLM facilita experimentos de ablación sobre cada componente sin reentrenar el sistema completo.
- Integración en editores y herramientas de productividad: al ser un componente de pipeline con formato de pesos estable, puede incorporarse en editores de código o suites ofimáticas que necesiten entrada japonesa nativa.

## Benchmarks y rendimiento

| Modelo | Parametros | Cuantizacion | Tamano | AJIMEE Bench Acc@1 | CER |
|---|---:|---|---:|---:|---:|
| mitsume-v1-xsmall-mlx | 27,6M | INT8 | 34,0 MB | 89,0 % | 1,48 % |
| mitsume-v1-small-mlx | 47,7M | INT8 | 55,4 MB | 90,5 % | 1,16 % |
| mitsume-v1-medium-mlx | 252,5M (base) | INT4 | 189,6 MB | 95,0 % | 0,52 % |
| mitsume-v1-medium (FP16) | 252,5M | FP16 | 422,5 MB | 95,5 % | no disponible |

AJIMEE Bench se define en la model card como una prueba de coincidencia exacta de frase sobre 200 elementos. La cuantización INT4 conserva el 95,0 % de Acc@1 frente al 95,5 % del modelo base FP16. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle completo ocupa 189,6 MB en disco; la carga en memoria es del mismo orden, muy por debajo de 1 GB.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para CPU y para backends MLX en Apple Silicon.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU; el binario de evaluación se ejecuta con --device cpu.
- Opciones de despliegue: mitsume-engine con el binario mitsume-ggml-eval (Rust, compilación con cargo build --release), backends MLX de Apple Silicon y carga nativa de safetensors cuantizados con MLX affine.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | AJIMEE Acc@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| mitsume-v1-medium-mlx | 252,5M (base) | INT4 | 189,6 MB | 95,0 % | Apache 2.0 | Hugging Face |
| mitsume-v1-small-mlx | 47,7M | INT8 | 55,4 MB | 90,5 % | Apache 2.0 | Hugging Face |
| mitsume-v1-xsmall-mlx | 27,6M | INT8 | 34,0 MB | 89,0 % | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores para la tarea específica de conversión kana-kanji en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en conversión kana-kanji para japonés; no es un modelo de propósito general ni admite instrucciones en lenguaje natural.
- Solo soporta el idioma japonés; no se ha validado su comportamiento en otros idiomas.
- Riesgo de conversiones incorrectas en lecturas ambiguas o nombres propios no cubiertos por el léxico Mozc/SudachiDict.
- La cuantización INT4 introduce una pérdida de 0,5 puntos porcentuales en Acc@1 respecto al modelo base FP16.
- El despliegue requiere mitsume-engine y su binario mitsume-ggml; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache 2.0 cubre los pesos, config y vocab, pero el lexicon.dict incorpora material de Mozc (BSD-3-Clause) y SudachiDict (Apache-2.0), cuyas condiciones deben respetarse en la redistribución.
- No se han publicado datos sobre sesgos, robustez ante entradas adversarias ni comportamiento en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sizumita/mitsume-v1-medium-mlx
- Modelo base: https://huggingface.co/sizumita/mitsume-v1-medium
- Variante small: https://huggingface.co/sizumita/mitsume-v1-small-mlx
- Variante xsmall: https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx
- Repositorio del motor: https://github.com/sizumita/mitsume-engine
- Mozc: https://github.com/google/mozc
- SudachiDict: https://github.com/WorksApplications/SudachiDict
