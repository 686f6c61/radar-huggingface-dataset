# sizumita/mitsume-v1-small-mlx

## Resumen

mitsume-v1-small-mlx es la edición pre-cuantizada en formato MLX Affine INT8 del modelo sizumita/mitsume-v1-small, un sistema especializado en conversión kana-kanji para motores de entrada de japonés (IME). Lo desarrolla sizumita y está pensado para ejecutarse en Apple Silicon mediante el backend MLX, manteniendo una huella de memoria muy reducida: 55,4 MB frente a los 83,5 MB del modelo base en FP16.

El modelo resuelve un problema muy concreto dentro del procesamiento de lenguaje natural japonés: transformar secuencias de kana en la representación correcta con kanji, una tarea que requiere desambiguación contextual y conocimiento léxico. Su arquitectura no es un transformer generativo convencional, sino una combinación de un Pruner (transformador de 3 capas con embeddings de palabras hasheados) y un CharLM bidireccional compartido de 10 capas, optimizado para latencia baja en entornos de escritorio.

Es relevante ahora porque demuestra que es posible desplegar un IME neuronal de calidad (90,5% de precisión exacta en AJIMEE Bench) en hardware de consumo Apple con un consumo de memoria mínimo, gracias a la cuantización affine INT8 con group_size=64 y a un motor de inferencia específico (mitsume-engine) escrito en Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Pruner (transformer 3 capas + EdgeStack 2 capas) + CharLM bidireccional compartido de 10 capas |
| Parametros totales | 25.104.149 (según safetensors del repo); la model card declara 47,7M para el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX Affine INT8 (bits=8, group_size=64); Pruner en FP16 sin pérdida; embeddings hasheados en INT8 |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 (pesos); lexicon.dict derivado de Mozc BSD-3-Clause y SudachiDict Apache-2.0 |
| Formato de pesos | safetensors (MLX), con config.json, vocab.json, lexicon.dict y english.dat |

## Arquitectura y entrenamiento

El modelo se compone de dos módulos principales. El Pruner es un transformer de 3 capas con d_model=192 y 4 cabezas, auto-condicionado en la capa 2, complementado por un EdgeStack de 2 capas con ffn=384 y embeddings de palabras hasheados en INT8 de dimensión 262.139 × 32. El CharLM es un modelo de caracteres bidireccional compartido de 10 capas, d_model=512, 8 cabezas y ffn=2048, que es la parte cuantizada en MLX Affine INT8. La cuantización se aplica únicamente a las capas lineales del CharLM, manteniendo el Pruner en FP16 para preservar precisión.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El bundle incluye un lexicon.dict construido a partir de Mozc y SudachiDict, que actúa como lattice de diccionario mapeado en memoria, y un english.dat con léxico de inglés escrito en romaji. La innovación técnica principal es la cuantización affine INT8 con group_size=64 aplicada de forma selectiva, que reduce el tamaño del modelo un 33,6% (de 83,5 MB a 55,4 MB) conservando el 90,5% de precisión frente al 91,0% del FP16.

## Capacidades

- Conversión kana-kanji para IME japonés: transforma lecturas en kana a la sentencia correcta con kanji, con desambiguación contextual.
- Coincidencia exacta de sentencias: evaluado con 200 ítems de coincidencia exacta en AJIMEE Bench.
- Corrección de errores de conversión: CER del 1,16% en el conjunto de evaluación.
- Soporte de léxico integrado: diccionario Mozc + Sudachi y léxico de inglés en romaji.
- Inferencia en Apple Silicon mediante MLX y mediante mitsume-engine (Rust, backend mitsume-ggml).
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües limitadas al japonés, con soporte auxiliar de inglés transcrito en romaji.

## Casos de uso

- IME de escritorio en macOS: el modelo puede integrarse en un motor de entrada japonés nativo para Apple Silicon, aprovechando la cuantización INT8 y el bajo consumo de memoria (55,4 MB) para mantener latencia baja en cada pulsación de tecla.
- Aplicaciones de edición de texto en japonés: conversión kana-kanji en línea dentro de editores o procesadores de texto, con corrección de errores del 1,16% CER que reduce las correcciones manuales del usuario.
- Evaluación y benchmarking de IME: el bundle incluye el pipeline para reproducir AJIMEE Bench con mitsume-ggml-eval, útil para investigadores que comparan estrategias de conversión.
- Sistemas embebidos o de bajo consumo: al caber en 55,4 MB, puede desplegarse en dispositivos con recursos limitados que no pueden alojar modelos generativos grandes.
- Preprocesamiento de texto japonés: normalización de entradas en kana a kanji antes de pasarlas a otros pipelines de NLP (búsqueda, análisis, indexación).
- Desarrollo de correctores ortográficos japoneses: el CharLM bidireccional y el léxico integrado permiten detectar y corregir conversiones erróneas en textos ya escritos.
- Prototipado rápido en entornos MLX: investigadores que trabajan con el ecosistema MLX de Apple pueden cargar los pesos safetensors directamente sin conversión adicional.

## Benchmarks y rendimiento

| Modelo | Parametros | Cuantizacion | Tamano | AJIMEE Bench Acc@1 | CER |
|---|---|---:|---:|---:|---:|
| mitsume-v1-xsmall-mlx | 27,6M | INT8 | 34,0 MB | 89,0% | 1,48% |
| mitsume-v1-small-mlx | 47,7M | INT8 | 55,4 MB | 90,5% | 1,16% |
| mitsume-v1-medium-mlx | 252,5M | INT4 | 189,6 MB | 95,0% | 0,52% |
| mitsume-v1-small (FP16, referencia) | 47,7M | FP16 | 83,5 MB | 91,0% | No disponible |

Los datos de AJIMEE Bench corresponden a 200 ítems de coincidencia exacta de sentencia. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: 55,4 MB para los pesos cuantizados en INT8; el proceso completo requiere bastante menos de 1 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX. No está pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; también puede ejecutarse en CPU mediante mitsume-ggml-eval con `--device cpu`.
- Opciones de despliegue: mitsume-engine (Rust, binario mitsume-ggml-eval), backend MLX nativo en Apple Silicon, y carga de safetensors MLX desde Python.
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño reducido sugiere latencia muy baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AJIMEE Acc@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mitsume-v1-small-mlx | 47,7M (25,1M en safetensors) | No disponible | 90,5% | Apache 2.0 | Hugging Face, MLX |
| mitsume-v1-xsmall-mlx | 27,6M | No disponible | 89,0% | Apache 2.0 | Hugging Face, MLX |
| mitsume-v1-medium-mlx | 252,5M | No disponible | 95,0% | Apache 2.0 | Hugging Face, MLX |

No se dispone de información sobre modelos comparables de otros autores para la tarea específica de conversión kana-kanji en la documentación proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo realiza conversión kana-kanji para japonés; no es un modelo generativo de propósito general.
- Idiomas: únicamente japonés, con soporte auxiliar de inglés en romaji; no cubre otros idiomas.
- Discrepancia de parámetros: la model card declara 47,7M de parámetros para el modelo base, mientras que el recuento real de safetensors del repo es de 25.104.149; conviene verificar antes de planificar recursos.
- Dependencia de hardware: la edición MLX está optimizada para Apple Silicon; en otras plataformas requiere mitsume-engine o conversión adicional.
- Riesgo de alucinación: no aplica en el sentido generativo, pero puede producir conversiones incorrectas en contextos ambiguos (1,16% CER en el conjunto evaluado).
- Licencia del léxico: lexicon.dict incorpora componentes de Mozc (BSD-3-Clause) y SudachiDict (Apache-2.0); su uso comercial debe respetar ambas licencias además de la Apache 2.0 de los pesos.
- Sin datos de sesgo: no se han publicado análisis de sesgos en la información disponible.
- Contexto no documentado: se desconoce la longitud máxima de secuencia que maneja el CharLM, lo que limita la planificación para entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sizumita/mitsume-v1-small-mlx
- Modelo base: https://huggingface.co/sizumita/mitsume-v1-small
- Variante xsmall: https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx
- Variante medium: https://huggingface.co/sizumita/mitsume-v1-medium-mlx
- Repositorio mitsume-engine: https://github.com/sizumita/mitsume-engine
- Mozc: https://github.com/google/mozc
- SudachiDict: https://github.com/WorksApplications/SudachiDict
