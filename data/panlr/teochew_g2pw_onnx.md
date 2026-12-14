# panlr/teochew_g2pW_onnx

## Resumen

`panlr/teochew_g2pW_onnx` es un modelo de conversión grafema-fonema (G2P) para el dialecto chino de Teochew (潮州话), exportado a ONNX y desarrollado por el usuario panlr. Su función es recibir una frase en chino y devolver la pronunciación en Teochew de cada carácter, resolviendo la desambiguación de caracteres polifónicos (多音字) mediante contexto, en lugar de aplicar reglas fijas.

Se basa en la arquitectura g2pW, un esquema de clasificación con BERT que predice la lectura correcta de cada carácter polifónico usando el contexto de la frase completa. Como base utiliza TinyBERT_4L_zh (4 capas, hidden de 312), lo que mantiene el modelo en unos 60 MB en formato ONNX, con 2430 clases de salida (pares carácter-lectura) y entrenamiento sobre más de 920 000 muestras de caracteres polifónicos.

La relevancia actual reside en su nicho: es un componente especializado para pipelines de texto a voz (TTS) en dialectos chinos, con un tamaño reducido que permite despliegue en CPU o dispositivos con recursos limitados, y con un 95,3 % de precisión reportada en su conjunto de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-based (g2pW) con TinyBERT_4L_zh como encoder (4 capas, hidden 312) y cabeza de clasificación de 2430 clases |
| Parametros totales | No disponible (el repo pesa 0,1 GB y el ONNX 60 MB; el número exacto de parámetros no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por el encoder TinyBERT y la tokenización BERT estándar de 512 tokens como máximo habitual, aunque el autor no lo especifica) |
| Tipos de cuantizacion | No disponible (solo se distribuye el modelo en ONNX; no se listan variantes cuantizadas) |
| Idiomas soportados | Chino (zh), con salida fonética en Teochew (variante de府城音 / Chenghai) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`g2pw.onnx`), acompañado de `vocab.txt`, `POLYPHONIC_CHARS.txt` y `MONOPHONIC_CHARS.txt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura g2pW: un encoder BERT (en este caso TinyBERT_4L_zh, de 4 capas y dimensión oculta 312) procesa la frase completa y, para cada carácter, una cabeza de clasificación predice la lectura correcta entre 2430 clases definidas como pares `字 读音`. Los caracteres monofónicos (7613 según `MONOPHONIC_CHARS.txt`) se resuelven directamente por diccionario sin pasar por el modelo, y solo los 1054 caracteres polifónicos (según `POLYPHONIC_CHARS.txt`) requieren inferencia contextual.

El entrenamiento se realizó sobre más de 920 000 muestras de caracteres polifónicos. Los datos provienen principalmente del corpus de frases de teochew-wild (normalizado a la variante府城音) y se complementaron con datos sintéticos o ampliados para apellidos, nombres propios, topónimos y algunos términos con caracteres polifónicos frecuentes. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación. La innovación destacable es la combinación de un encoder muy pequeño (TinyBERT) con una clasificación de gran granularidad (2430 clases) para mantener el modelo en 60 MB, además de la separación explícita entre caracteres monofónicos (diccionario) y polifónicos (modelo).

## Capacidades

- Conversión grafema-fonema a nivel de frase para chino con salida en Teochew (variante府城音).
- Desambiguación de caracteres polifónicos usando contexto: apellidos, nombres propios, topónimos, términos de "表字", nombres de personas históricas, números, años, teléfonos y términos de calendario/节气.
- Distinción automática entre lecturas de números como año y como número de teléfono o código (por ejemplo, "1928年" frente a "QQ号是31415927").
- Tres formatos de salida: `list` (lista por carácter, `None` para no reconocidos), `pinyin` (cadena separada por espacios) y `annot` (formato `字@读音`).
- Procesamiento por lotes de múltiples frases (`g2p([...])` con auto-batching).
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No se mencionan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; el modelo es exclusivamente un módulo G2P.
- No se menciona soporte multilingüe más allá del chino con salida en Teochew.

## Casos de uso

- Pipeline de texto a voz (TTS) en Teochew: el modelo convierte texto chino en secuencia fonética que un sintetizador TTS puede consumir para generar voz en dialecto de Teochew, con la ventaja de que el modelo ocupa 60 MB y puede ejecutarse en CPU dentro del mismo pipeline.
- Normalización fonética para corpus dialectales: investigadores que transcriban o anoten audio en Teochew pueden usar el modelo para generar transcripciones fonéticas automáticas de texto escrito, acelerando la creación de datasets anotados.
- Lectura de nombres propios y topónimos: gracias al entrenamiento específico en apellidos, nombres y lugares (por ejemplo, "乐" como apellido leído `ghaoh8`, "许" como `kou2`), el modelo es adecuado para aplicaciones de lectura de listados, directorios o mapas donde los nombres propios son frecuentes.
- Sistemas de atención telefónica o lectura de números: la distinción entre lectura de años y de números de teléfono o códigos permite usar el modelo para leer en voz alta números de serie, matrículas o teléfonos en Teochew.
- Integración en asistentes de voz locales: al ser ONNX y ligero, puede embeberse en aplicaciones de escritorio, móviles o dispositivos empotrados que necesiten TTS dialectal sin conexión a servidores.
- Investigación en fonología y variación dialectal: el modelo y sus diccionarios (`POLYPHONIC_CHARS.txt`, `MONOPHONIC_CHARS.txt`) permiten estudiar la distribución de lecturas y comparar variantes de府城音 frente a otras variantes mediante reglas de mapeo posteriores.
- Preprocesado para modelos de reconocimiento o traducción de dialectos: la salida fonética puede servir como entrada a modelos acústicos o de traducción automática de voz en Teochew.

## Benchmarks y rendimiento

| Conjunto de prueba | Muestras | Precisión |
|---|---|---|
| Global | No disponible en detalle | 95,3 % |
| Caracteres con 501+ muestras de entrenamiento | 3633 | 95,8 % |
| Caracteres con 101–500 muestras | 676 | 95,7 % |
| Caracteres con 21–100 muestras | 169 | 89,3 % |
| Caracteres con 1–20 muestras (cola larga) | 40 | 70,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; los datos anteriores son los únicos reportados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo ONNX pesa 60 MB y puede ejecutarse en CPU con ONNX Runtime, por lo que el requisito de memoria es de unos pocos cientos de MB de RAM.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU con soporte ONNX Runtime (incluidas integradas o consumer básicas) es suficiente, aunque no hay datos de rendimiento en GPU.
- Cabe en consumer GPU: sí, con amplio margen, y también en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (dependencia declarada, junto con `transformers` para tokenización); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el autor afirma que el modelo es "pequeño y rápido" pero no publica cifras de latencia ni de frases por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| panlr/teochew_g2pW_onnx | G2P Teochew (TinyBERT + g2pW) | 60 MB ONNX | No disponible | 95,3 % en su test | Apache 2.0 | Hugging Face |
| g2pW (GitYCC) | G2P mandarín (BERT-base) | ~400 MB (bert-base-chinese) | BERT estándar | No disponible en la información | No disponible en la información | GitHub |
| Soluciones basadas en reglas para Teochew | G2P por reglas/diccionario | Variable | No aplica | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de otros modelos comparables específicos para G2P en Teochew ni de datos de rendimiento de g2pW original; la comparación se limita a lo indicado en la model card.

## Limitaciones y advertencias

- La variación de lecturas en Teochew (文白异读 y lecturas alternativas) hace que la precisión del 95,3 % sea solo orientativa: un mismo término puede tener lecturas distintas según el hablante (por ejemplo, "开通" como `kai1 tong1` o `kui1 tong1`, o "推" como `tui1` o `cui1`).
- Los datos de entrenamiento están desequilibrados y sobreoptimizados para apellidos, nombres propios y "表字"; algunas combinaciones carácter-lectura poco frecuentes pueden empeorar por este sesgo.
- La proporción de corpus a nivel de frase es reducida frente a los datos a nivel de vocabulario, lo que puede afectar la desambiguación en contextos largos o poco habituales.
- La precisión cae notablemente en la cola larga: 70,0 % para caracteres con 1–20 muestras de entrenamiento y 89,3 % para 21–100 muestras.
- La salida cubre la variante府城音; otras variantes del dialecto requieren mapeo posterior por reglas, según indica el autor.
- No se especifica el número de parámetros ni la longitud máxima de contexto soportada, lo que dificulta planificar el despliegue en producción sin pruebas propias.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías de precisión ni de adecuación para aplicaciones críticas; conviene validar con datos propios antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/panlr/teochew_g2pW_onnx
- Repositorio de la arquitectura g2pW: https://github.com/GitYCC/g2pW
- Modelo base TinyBERT_4L_zh: https://huggingface.co/huawei-noah/TinyBERT_4L_zh
