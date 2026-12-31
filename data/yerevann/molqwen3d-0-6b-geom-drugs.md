# yerevann/MolQwen3D-0.6B-GEOM-DRUGS

## Resumen

MolQwen3D-0.6B-GEOM-DRUGS es un modelo autoregresivo de generación de conformeros moleculares 3D desarrollado por YerevaNN (yerevann), construido sobre Qwen/Qwen3-0.6B y especializado en la generación de geometrías 3D de moléculas tipo fármaco a partir de su SMILES canónico. Resuelve un problema clásico de la quimioinformática: obtener conformeros 3D realistas de forma directa, sin recurrir a motores de mecánica molecular ni a búsquedas conformacionales iterativas.

El modelo emplea un tokenizador geométrico congelado, CoordToken, que discretiza la geometría molecular en códigos de 12 bits intercalados con los tokens del SMILES. La versión publicada parte de yerevann/MolQwen3D-0.6B-Base (preentrenado durante 2 épocas sobre un corpus mixto de 189,8 millones de conformeros) y se ha ajustado con supervisión durante 5 épocas sobre GEOM-DRUGS.

Con 596.049.920 parámetros de pesos y un tamaño de repositorio de 1,2 GB, es un modelo pequeño que cabe en GPU de consumo y que reporta resultados competitivos en el benchmark GEOM-DRUGS de 1.000 moléculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo (Qwen3), con tokenizador geométrico externo CoordToken |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el entrenamiento es específico de química; el modelo base Qwen3-0.6B es multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MolQwen3D-0.6B-GEOM-DRUGS es un modelo autoregresivo de tipo transformer decoder-only inicializado desde Qwen/Qwen3-0.6B. La innovación principal no está en el backbone, sino en la representación: el modelo genera secuencias de tokens CoordToken, un tokenizador geométrico congelado (yerevann/CoordToken, fichero `full/model.pt`) que codifica la geometría molecular como un código de registro de molécula de 12 bits seguido de los tokens de SMILES intercalados con un código de 12 bits por cada átomo pesado (esquema `atom12_reg1_prefix_v1`, definido en `coordtoken_contract.json`). La decodificación a coordenadas cartesianas 3D se realiza pasando la secuencia generada por el decodificador congelado de CoordToken mediante el repositorio YerevaNN/3DMolGen.

El entrenamiento se ha realizado en dos fases: primero desde yerevann/MolQwen3D-0.6B-Base, preentrenado durante 2 épocas sobre un corpus mixto de 189,8 millones de conformeros (dataset FilyaGeikyan/CoordToken-data); después, un ajuste supervisado (SFT) de 5 épocas sobre el conjunto GEOM-DRUGS para generación de conformeros condicionada por SMILES. No se ha informado de fases de RLHF o DPO. La entrada se proporciona en formato `[SMILES]...[/SMILES]` y la salida en formato `[CONFORMER]...[/CONFORMER]`.

## Capacidades

- Generación de conformeros 3D de moléculas tipo fármaco condicionada por SMILES canónico.
- Salida en secuencia CoordToken con un código de 12 bits por átomo pesado más un registro molecular de 12 bits.
- Conversión determinista a coordenadas cartesianas 3D mediante el decodificador CoordToken congelado.
- Modelado de geometría molecular a partir de representación 1D (SMILES), sin etapas intermedias de mecánica molecular.
- Generación autoregresiva token a token con la interfaz de chat/instruct del modelo base Qwen3 (las etiquetas de razonamiento del modelo base están documentadas en su model card; no se ha confirmado su uso en esta ficha).
- Capacidades generales de lenguaje heredadas de Qwen3-0.6B, no evaluadas para esta especialización.

## Casos de uso

- Filtrado virtual de quimiotecas: dado un catálogo de SMILES de compuestos candidatos, el modelo genera conformeros 3D rápidos para cribado de forma o alineamiento con la diana, sin ejecutar búsquedas conformacionales con force fields.
- Predicción de pose inicial para docking: el conformero generado sirve como estructura de entrada para herramientas de docking molecular, reduciendo el coste de la generación de conformeros previa.
- Generación de conformeros para modelos 3D de farmacóforos: obtener geometrías 3D de series con generadas para entrenar o alimentar modelos de relación estructura-actividad basados en 3D.
- Cálculo de descriptores 3D tempranos: derivar distancias interatómicas y ángulos a partir del conformero generado para precribar candidatos por propiedades tridimensionales (por ejemplo, volatilidad o superficie polar).
- Búsqueda por similitud de forma: generar un conformero para cada consulta y comparar la geometría con librerías empíricas mediante funciones de superposición, aprovechando la velocidad del modelo (0,6B de parámetros).
- Automatización en pipelines de descubrimiento precoz: integrar el modelo como paso de preprocesamiento en entornos CI o cuadernos, generando SMILES a conformeros 3D de forma reproducible y sin dependencias pesadas.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de prueba GEOM-DRUGS de 1.000 moléculas:

| Metrica | Valor |
|---|---|
| COV-R (0.75 Å) | 70,3 % |
| COV-P (0.75 Å) | 69,3 % |
| MAT-R | 0,59 Å |
| MAT-P | 0,63 Å |
| PoseBusters Validity (12 checks) | 89,96 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se ha publicado una cifra. Con 596.049.920 parámetros, en fp16 el peso ocupa aproximadamente 1,2 GB; en cuantizaciones de 8 bits y 4 bits sería del orden de 0,6 GB y 0,3 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no se ha publicado una lista. Con este tamaño, una RTX 3060/4060 de 8 GB o superior debería ser suficiente, aunque no se ha verificado.
- Cabe en GPU de consumo: es altamente probable por el tamaño de los pesos, pero el autor no lo ha confirmado.
- Opciones de despliegue: el repositorio incluye el código de generación en YerevaNN/3DMolGen; los pesos en safetensors son compatibles con frameworks estándar (transformers, vLLM, TGI, llama.cpp tras conversión a GGUF), aunque el autor ha documentado únicamente el flujo con el repositorio 3DMolGen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| MolQwen3D-0.6B-GEOM-DRUGS | 596M | no disponible | Generación autoregresiva de conformeros 3D desde SMILES | apache-2.0 |
| MolQwen3D-0.6B-Base | ~596M (según model card) | no disponible | Base general de generación 3D (sin SFT de GEOM-DRUGS) | no disponible |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | LLM de propósito general (no química 3D) | no disponible |

No se conocen en la información disponible otros modelos de generación de conformeros 3D basados en LLM directamente comparables, por lo que la comparativa se limita a las variantes del propio MolQwen3D y al modelo base.

## Limitaciones y advertencias

- El modelo está especializado en moléculas tipo fármaco (GEOM-DRUGS); su generalización a otras familias químicas (por ejemplo, materiales orgánicos o moléculas no drug-like) no está documentada.
- La salida no es directamente 3D: requiere decodificar la secuencia CoordToken con el modelo congelado `full/model.pt` de yerevann/CoordToken para obtener coordenadas cartesianas.
- Existe un riesgo de alucinación estructural en el sentido de producir conformeros que no satisfagan todas las restricciones de validez molecular; el informe de PoseBusters indica un 89,96 % de validez, no el 100 %.
- No se han publicado sesgos ni evaluaciones multilingües; el uso esperado es químico, no conversacional.
- La licencia apache-2.0 permite uso comercial y académico, pero conviene revisar las condiciones del modelo base Qwen3-0.6B y del decodificador CoordToken, ya que la ficha no los detalla.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha; su ecosistema (pipelines, integraciones) es todavía escaso.
- La longitud de contexto no está documentada, por lo que no se recomienda asumir ventanas superiores a las del modelo base Qwen3-0.6B sin verificarlo en la práctica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yerevann/MolQwen3D-0.6B-GEOM-DRUGS
- Tokenizador CoordToken: https://huggingface.co/yerevann/CoordToken
- Checkpoint base: https://huggingface.co/yerevann/MolQwen3D-0.6B-Base
- Código de entrenamiento y generación: https://github.com/YerevaNN/3DMolGen
- Código del tokenizador CoordToken: https://github.com/YerevaNN/CoordToken
- Corpus de entrenamiento (189,8M conformeros): https://huggingface.co/datasets/FilyaGeikyan/CoordToken-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
