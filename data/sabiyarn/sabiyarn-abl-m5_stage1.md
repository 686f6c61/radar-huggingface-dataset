# sabiyarn/sabiyarn-abl-m5_stage1

## Resumen

`m5_stage1` es un modelo de lenguaje de 50,87 millones de parámetros desarrollado por el usuario de Hugging Face `sabiyarn` como parte de un experimento de ablación controlado sobre datos de entrenamiento en tres lenguas africanas: suajili (sw), yoruba (yo) y luganda (lg). El objetivo del experimento es comparar el rendimiento de un modelo entrenado con texto humano frente a otro entrenado con texto traducido por traductores propios del autor, manteniendo constantes la inicialización, el orden de los datos y la evaluación (semilla 0).

Se trata de un GPT de arquitectura transformer estándar con tokenizador BPE a nivel de bytes de 24.576 piezas, entrenado durante 1.000 millones de tokens (7.629 pasos de 131.072 tokens). El repositorio pesa 0,1 GB en formato PyTorch/safetensors y no registra descargas ni interacciones en el momento de redactar esta ficha.

Su relevancia es metodológica más que de producto: sirve como punto de referencia reproducible para investigar si el texto traducido mejora el modelado de lenguas de bajos recursos frente al texto nativo, y publica métricas de bits por byte (BPB) desglosadas por conjunto de prueba y por lengua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (decoder-only), detalles de capas y dimensiones no disponibles |
| Parametros totales | 50.868.736 (~50,87 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa secuencias de 131.072 tokens por paso, no se declara la ventana de inferencia) |
| Tipos de cuantizacion | No disponible (pesos en safetensors/PyTorch; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Suajili (sw), yoruba (yo), luganda (lg) |
| Licencia | other |
| Formato de pesos | safetensors / PyTorch (librería `pytorch`) |
| Tokenizador | BPE a nivel de bytes, 24.576 piezas, entrenado sobre el texto humano de las tres lenguas |
| Repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un GPT decoder-only de 50,87 M de parámetros entrenado desde cero con semilla 0 para la inicialización, el orden de los datos y la evaluación. El tokenizador es un BPE a nivel de bytes de 24.576 piezas entrenado exclusivamente sobre el texto humano de suajili, yoruba y luganda, lo que condiciona el reparto de tokens entre las tres lenguas.

El entrenamiento consume 1.000 millones de tokens en 7.629 pasos de 131.072 tokens cada uno. Los datos humanos proceden de FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400 y Wikipedia, cada fuente bajo sus propios términos (los de MADLAD-400 no estaban confirmados según la model card). El conjunto fue decontaminado frente a FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA y XStoryCloze. El texto traducido, presente solo en las ejecuciones con proporción de traducción mayor que cero, se generó con traductores propios afinados a partir de corpus en inglés (FineWeb, FineWeb-Edu, DCLM, C4, Wikipedia, Cosmopedia y colecciones de relatos); no se empleó traducción automática de terceros ni texto generado por LLM. No se documenta uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Modelado de lenguaje y generación de texto en suajili, yoruba y luganda.
- Evaluación comparativa de calidad de modelado mediante bits por byte (BPB) en conjuntos humanos y traducidos.
- Capacidad multilingüe limitada a las tres lenguas del entrenamiento (sw, yo, lg).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, matemáticas avanzadas, visión, audio ni modo de razonamiento con etiquetas think.
- El tamaño (50,87 M) y la ventana de entrenamiento apuntan a un uso como modelo de investigación y línea base, no como asistente conversacional.

## Casos de uso

- Investigación sobre calidad de datos multilingües: el modelo actúa como línea base para medir si el texto traducido reduce el BPB frente al texto humano en suajili, yoruba y luganda, gracias a que inicialización, orden de datos y evaluación están fijados con semilla 0.
- Reproducción de experimentos de ablación: el repositorio permite repetir la comparativa humano frente a traducido en un entorno de ~0,1 GB, viable en una única GPU de gama media o incluso en CPU para evaluación.
- Evaluación de contaminación de conjuntos de prueba: al haberse decontaminado frente a FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA y XStoryCloze, sirve para validar protocolos de limpieza de datos en lenguas africanas.
- Estudio de tokenizadores para lenguas de bajos recursos: el tokenizador BPE de 24.576 piezas entrenado solo con texto humano de las tres lenguas permite analizar la eficiencia de compresión por lengua mediante las métricas de BPB publicadas.
- Prototipado de completado de texto en suajili, yoruba y luganda en entornos con recursos muy limitados (por ejemplo, dispositivos embebidos o portátiles sin GPU), dado el tamaño de 50,87 M de parámetros.
- Referencia académica para comparar traductores propios: los conjuntos de prueba traducidos permiten medir el efecto de la calidad de traducción en el BPB (por ejemplo, 1,0641 en yoruba traducido frente a 1,4080 en yoruba humano de test).

## Benchmarks y rendimiento

La model card publica bits por byte (BPB, menor es mejor) en conjuntos de prueba y desarrollo, humanos y traducidos:

| Conjunto | Suajili (swh) | Yoruba (yor) | Luganda (lug) |
|---|---|---|---|
| Test humano reservado | 1,1894 | 1,4080 | 2,2537 |
| Dev humano reservado | 1,0548 | 1,3354 | 1,4666 |
| Test traducido reservado | 1,2029 | 1,0641 | 1,3625 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,2 GB para 50,87 M de parámetros; en fp16/bf16, ~0,1 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1 GB de VRAM es suficiente, y también es viable la inferencia en CPU.
- Cabe en GPU consumer: sí, en toda la gama actual (RTX 4090, RTX 3060, integradas con suficiente memoria compartida) y en Apple Silicon.
- Opciones de despliegue: PyTorch (librería declarada en el Hub). No se publican pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión propia; vLLM y TGI no están documentados para este repositorio y su tamaño no justifica su uso.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos de la misma categoría. La model card describe el modelo como una ejecución de ablación dentro de un diseño interno (`cpt_2026-11/translation_ablation/DESIGN.md`) sin referencias a líneas base externas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sabiyarn-abl-m5_stage1 | 50,87 M | No disponible | sw, yo, lg | other | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una ejecución de ablación con semilla única (semilla 0); no hay intervalos de confianza ni repeticiones que permitan estimar la varianza de las métricas.
- El entrenamiento se limita a 1.000 millones de tokens, insuficiente para un modelo de uso general; la calidad esperada es la de una línea base de investigación.
- Solo cubre tres lenguas (sw, yo, lg); cualquier uso fuera de ellas degradará de forma severa.
- El BPB en luganda humano de test (2,2537) es notablemente peor que en suajili (1,1894), lo que indica un modelado desigual entre lenguas.
- Riesgo de alucinación propio de un modelo pequeño sin alineación (no se documenta RLHF ni DPO): no debe usarse en producción para generación factual sin verificación.
- La licencia es "other": no se detallan los términos en la información disponible, por lo que el uso comercial requiere revisar la licencia del repositorio antes de adoptarlo.
- Los datos de entrenamiento incluyen fuentes con términos heterogéneos; los términos de MADLAD-400 no estaban confirmados según la model card.
- El texto traducido de las ejecuciones con proporción mayor que cero proviene de traductores propios, no verificados externamente.
- No se declara longitud de contexto de inferencia, por lo que no se debe asumir una ventana superior a la usada durante el entrenamiento (131.072 tokens por paso) sin comprobación empírica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sabiyarn/sabiyarn-abl-m5_stage1
- Diseño del experimento referenciado en la model card: `cpt_2026-11/translation_ablation/DESIGN.md` (ruta interna, no disponible como enlace público)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
