# yerevann/MolQwen3D-1.7B-GEOM-DRUGS

## Resumen
MolQwen3D-1.7B-GEOM-DRUGS es un modelo generativo autorregresivo de conformaciones moleculares 3D construido sobre Qwen/Qwen3-1.7B y desarrollado por yerevann (YerevaNN). Su tarea consiste en, dado un SMILES canónico, generar una secuencia de tokens de geometría que, decodificada mediante el tokenizador congelado CoordToken, produce coordenadas cartesianas 3D válidas para la molécula.

El modelo parte del checkpoint yerevann/MolQwen3D-1.7B-Base, preentrenado durante 2 épocas sobre un corpus mixto de 189,8 millones de conformeros, y se ajusta posteriormente con supervisión (SFT) durante 5 épocas sobre el conjunto GEOM-DRUGS. Con 1.720.574.976 parámetros, formato safetensors y licencia Apache 2.0, ofrece una alternativa de código abierto para la generación de conformeros de moléculas drug-like sin necesidad de campos de fuerza ni optimización geométrica explícita.

Su relevancia radica en el enfoque de tokenización: en lugar de predecir coordenadas continuas, discretiza la geometría en códigos de 12 bits intercalados con los tokens del SMILES, lo que permite reutilizar la infraestructura estándar de decodificación autorregresiva de modelos tipo LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (base Qwen3, fine-tuning sobre Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (modelo especializado en química; no se declaran idiomas naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 3,4 GB) |

## Arquitectura y entrenamiento
MolQwen3D-1.7B-GEOM-DRUGS se inicializa desde yerevann/MolQwen3D-1.7B-Base, que a su vez parte de Qwen/Qwen3-1.7B y se preentrena durante 2 épocas sobre un corpus mixto de 189,8 millones de conformeros (dataset FilyaGeikyan/CoordToken-data). Sobre esa base se aplica un ajuste supervisado (SFT) de 5 épocas sobre GEOM-DRUGS para la generación de conformeros 3D condicionada por SMILES.

La innovación técnica reside en el uso del tokenizador geométrico congelado CoordToken (2 épocas de entrenamiento previo, archivo `full/model.pt`). La entrada es un SMILES canónico envuelto en `[SMILES]...[/SMILES]`; la salida es una secuencia enriquecida con geometría envuelta en `[CONFORMER]...[/CONFORMER]`, compuesta por un código de registro de 12 bits a nivel de molécula seguido de los tokens del SMILES intercalados con un código de 12 bits por átomo pesado (contrato `atom12_reg1_prefix_v1`, especificado en `coordtoken_contract.json`). La conversión a coordenadas cartesianas 3D se realiza pasando la secuencia generada por el decodificador congelado `full/model.pt` mediante el repositorio YerevaNN/3DMolGen. No se detalla en la información disponible la composición del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades
- Generación de conformeros 3D autorregresiva a partir de SMILES canónicos de moléculas drug-like.
- Codificación de geometría mediante tokens discretos de 12 bits (CoordToken), con un código de registro molecular y un código por átomo pesado.
- Generación condicionada por SMILES con el formato de entrada `[SMILES]...[/SMILES]` y salida `[CONFORMER]...[/CONFORMER]`.
- Decodificación a coordenadas cartesianas 3D mediante el decodificador congelado de CoordToken y el repositorio 3DMolGen.
- Especialización en el dominio químico de fármacos (GEOM-DRUGS); el checkpoint base MolQwen3D-1.7B-Base, no ajustado específicamente a GEOM-DRUGS, está disponible para uso general.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el modelo está orientado a representaciones químicas (SMILES), no a idiomas naturales.
- Otras capacidades especiales (modo reflexión, visión, audio): no disponibles.

## Casos de uso
- Cribado virtual y generación de conformeros para moléculas drug-like: el modelo toma un SMILES canónico y produce una conformación 3D decodificable con CoordToken, lo que permite generar estructuras iniciales para docking o cálculos de energía sin optimización geométrica desde cero.
- Priorización de candidatos en pipelines de diseño de fármacos: dado un conjunto de SMILES generados por modelos generativos de moléculas, el modelo produce conformaciones 3D para evaluar propiedades estéricas y de forma con herramientas posteriores (PoseBusters, análisis de contactos).
- Datos sintéticos para entrenamiento de modelos 3D: los conformeros generados se pueden usar como datos aumentados para modelos de predicción de propiedades o de docking, aprovechando los 189,8 millones de conformeros del corpus de preentrenamiento.
- Evaluación de validez conformacional en pipelines de química computacional: con una validez de PoseBusters del 90,88% en el benchmark de 1.000 moléculas, el modelo sirve para filtrar o complementar generadores tradicionales (ETKDG, RDKit) en la producción de conjuntos de conformeros.
- Exploración de diversidad conformacional: la generación autorregresiva con decodificación estocástica permite muestrear múltiples conformaciones por molécula para estimar flexibilidad y estados conformacionales accesibles.
- Integración en herramientas de química de código abierto: al estar bajo Apache 2.0 y apoyarse en los repositorios CoordToken y 3DMolGen, puede incorporarse en plataformas de cheminformatics o flujos de trabajo existentes que ya manejan SMILES.
- Investigación en generación molecular basada en LLM: sirve como referencia reproducible para estudiar tokenización discreta de geometría 3D frente a enfoques de difusión o predicción continua de coordenadas.

## Benchmarks y rendimiento
Resultados publicados en la model card para el benchmark GEOM-DRUGS con un conjunto de test de 1.000 moléculas:

| Metrica | Valor |
|---|---|
| COV-R (0,75 Å) ↑ | 70,4% |
| COV-P (0,75 Å) ↑ | 71,2% |
| MAT-R ↓ | 0,59 Å |
| MAT-P ↓ | 0,60 Å |
| PoseBusters Validity (12 comprobaciones) ↑ | 90,88% |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni una comparación numérica frente a modelos alternativos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 1.720.574.976 parámetros en precisión FP16/BF16, el peso del modelo ronda los 3,4 GB (tamaño del repositorio); a título orientativo, se recomienda reservar del orden de 4 a 6 GB de VRAM para pesos y caché de contexto, aunque el autor no publica cifras exactas de VRAM ni longitud de contexto.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con al menos 8 GB de VRAM en FP16 debería ser compatible, pero se trata de una estimación, no de un dato publicado.
- Compatibilidad con GPU de consumo: no confirmada por el autor; con 1,7B parámetros es presumible que quepa en GPUs de consumo con 8 GB o más en FP16, pero no hay datos oficiales.
- Opciones de despliegue: no se especifican en la model card; el formato safetensors es compatible con frameworks estándar de inferencia (vLLM, Transformers), pero el autor no documenta configuraciones de despliegue concretas para este modelo.
- Latencia y throughput: no disponibles.
- Nota operativa: la decodificación a coordenadas 3D requiere ejecutar además el decodificador congelado de CoordToken (`full/model.pt`) y el repositorio YerevaNN/3DMolGen, por lo que el despliegue completo incluye tanto el LLM como el decodificador geométrico.

## Comparativa con modelos similares
No se dispone en la información proporcionada de una comparativa con modelos comparables de generación de conformeros 3D (por ejemplo, enfoques de difusión conformacional o generadores basados en campos de fuerza). Se indica por tanto como no disponible.

| Modelo | Parametros | Contexto | Rendimiento GEOM-DRUGS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolQwen3D-1.7B-GEOM-DRUGS | 1.720.574.976 | no disponible | COV-R 70,4%, COV-P 71,2%, MAT-R 0,59 Å, MAT-P 0,60 Å, PoseBusters 90,88% | Apache 2.0 | Hugging Face (yerevann) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo está especializado en moléculas drug-like del dominio GEOM-DRUGS; su rendimiento fuera de ese dominio (química inorgánica, moléculas muy grandes, péptidos, etc.) no está documentado.
- El resultado de salida no es directamente coordenadas 3D: requiere el decodificador congelado de CoordToken y el repositorio 3DMolGen; errores en ese segundo paso afectan a la validez final de los conformeros.
- La validez PoseBusters del 90,88% implica que aproximadamente 1 de cada 10 conformeros generados no supera las 12 comprobaciones de validación, por lo que en producción se recomienda un filtrado posterior.
- No se publican datos sobre sesgos, idiomas naturales, riesgo de alucinación en sentido lingüístico ni longitud de contexto; al ser un modelo de dominio químico, el riesgo de alucinación se traduce en conformeros no válidos o geometrías no físicas.
- La licencia Apache 2.0 permite uso comercial con atribución, aunque conviene revisar también las licencias del decodificador CoordToken y del corpus CoordToken-data antes de un despliegue comercial.
- No se documentan cuantizaciones oficiales ni requisitos de hardware validados por el autor; cualquier despliegue en GPU de consumo debe verificarse empíricamente.
- El modelo tiene 0 descargas y 0 «likes» en el Hub en el momento de la consulta y se publicó el 31 de diciembre de 2026, por lo que la comunidad de usuarios y el soporte son mínimos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yerevann/MolQwen3D-1.7B-GEOM-DRUGS
- Checkpoint base (pretrain): https://huggingface.co/yerevann/MolQwen3D-1.7B-Base
- Tokenizador geométrico CoordToken: https://huggingface.co/yerevann/CoordToken
- Código de entrenamiento y generación: https://github.com/YerevaNN/3DMolGen
- Código del tokenizador: https://github.com/YerevaNN/CoordToken
- Dataset de entrenamiento (189,8M conformeros): https://huggingface.co/datasets/FilyaGeikyan/CoordToken-data
- Manuscrito asociado: «CoordToken: Tokenization of 3D Molecules for Autoregressive Generation» (Filya Geikyan, Vladimir Tarasov, Menua Bedrosian, Narek Abelyan, Hrant Khachatrian, YerevaNN); la referencia arXiv/revista se añadirá tras su publicación.
