# zoria-lm/Zoria-OCR-Nano-BPE

## Resumen

Zoria-OCR-Nano-BPE es un modelo de reconocimiento optico de caracteres y de escritura manuscrita (OCR/HTR) para documentos en ucraniano, publicado por zoria-lm. Es un ajuste fino completo (fine-tune) de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text, y forma parte de la familia denominada Zoria OCR Trio, donde esta variante es la mas rapida de las tres.

El modelo recibe la fotografia o el escaneo de una pagina y devuelve, en una sola pasada, la segmentacion por regiones junto con su tipo (escrita a mano, impresa, formula, tabla, anotacion, imagen, grafico) y el texto transcrito. La salida es una linea por region en formato `x1 y1 x2 y2 <tipo> texto` con coordenadas normalizadas de 0 a 999, lo que permite reconstruir directamente estructuras de documento sin un pipeline separado de deteccion de layout.

Su relevancia radica en el resultado declarado de 0.933 de composite en el test de RUKOPYS (382 paginas, puntuador oficial rukopys-eval) y en el uso de tokens BPE convencionales en lugar de los esquemas por caracter de las variantes hermanas, lo que acorta la respuesta unas 1.7 veces y reduce el tiempo de inferencia a unos 2.7 s por pagina en una RTX PRO 6000 en modo por lotes con MBR (consenso de 6 variantes). El modelo tiene 4.539.265.536 parametros segun los metadatos del Hub y un repositorio de 9.1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Qwen3.5, ajuste fino de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 (~4.54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors; el autor documenta ejecucion con vLLM) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; ejecucion documentada con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, una arquitectura de transformer multimodal encoder-decoder-style para entrada de imagen y texto, y se somete a un reentrenamiento completo (no un adaptador) sobre el split `train` del dataset UkrainianCatholicUniversity/rukopys. Segun la model card, se excluyeron las 48 paginas de `dev` del entrenamiento, se eliminaron filas `silver` de dev y paginas sinteticas de cuadernos, y se aplicaron 4 epocas, la ultima solo sobre `train` a resolucion completa. Los pesos finales son la media de tres checkpoints.

La innovacion principal es la tokenizacion de la salida: frente a las variantes por caracter, Zoria-OCR-Nano-BPE emite tokens BPE convencionales, con lo que la secuencia generada es aproximadamente 1.7 veces mas corta y la inferencia mas rapida. El modelo decodifica las regiones en una sola pasada, sin detector de layout independiente, y admite decodificacion con multiples muestras y escalas (por ejemplo `--samples 4 --scales 1.0,0.85`) combinadas mediante MBR (Minimum Bayes Risk, consenso de 6 variantes). El ajuste de hiperparametros se realizo sobre las 48 paginas de dev y no se usaron paginas de test en entrenamiento. La model card no detalla numero total de tokens de entrenamiento, composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) y OCR de texto impreso en ucraniano.
- Deteccion y clasificacion de layout en una sola pasada con siete tipos de region: `handwritten`, `printed`, `formula`, `table`, `annotation`, `image` y `graph`.
- Salida estructurada por region con coordenadas normalizadas 0..999 (`x1 y1 x2 y2 <tipo> texto`) y salto de linea intra-region marcado con `↵`.
- Conversion de la salida a JSON de regiones RUKOPYS mediante la funcion `parse()` de `zoria_mini/train_v2.py`.
- Decodificacion rapida en modo codicioso o con consenso MBR sobre multiples muestras y escalas, con un compromiso aproximado de 6 veces mas rapidez a cambio de algo de precision.
- Uso conversacional (`conversational` en las etiquetas del Hub) sobre entradas de imagen y texto.
- Soporte de tool calling, function calling, modo pensamiento (etiquetas think), agentes multi-paso, matematica simbolica, audio o vision general: no disponible en la informacion proporcionada.
- Multilingue: no; el modelo declara unicamente ucraniano.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo transcribe manuscritos ucranianos de archivo (el subconjunto `архів` obtiene 0.945 de composite segun la model card) con segmentacion de layout incluida, lo que permite generar transcripciones con coordenadas para visores de documentos sin un pipeline OCR+layout separado.
- Correccion y evaluacion automatica de dictados escolares: el subconjunto de dictados alcanza 0.948 y el escolar 0.918, por lo que puede integrarse en herramientas de correccion de ejercicios manuscritos comparando la transcripcion con el texto esperado.
- Procesamiento de actas y formularios universitarios: con 0.913 en el subconjunto universitario y deteccion de regiones `table` y `formula`, sirve para extraer campos de actas academicas o fichas rellenadas a mano y emitir JSON estructurado.
- Indexacion y busqueda en repositorios de escaneos: la salida por region con coordenadas permitiria indexar texto junto a su ubicacion espacial, habilitando busqueda por contenido y resaltado en la imagen original.
- Extraccion de anotaciones y margenes: la etiqueta `annotation` permite separar notas marginales del cuerpo del texto, util en edicion diplomatica o en auditoria de documentos.
- Transcripcion por lotes en servidor: con unos 2.7 s por pagina en RTX PRO 6000 con MBR y salida BPE mas corta, es adecuado para colas de digitalizacion de miles de paginas donde el coste por pagina es critico frente a las variantes por caracter (4.5-5.1 s por pagina).
- Asistencia a la lectura de manuscritos con salida conversacional: la etiqueta `conversational` permite usar el modelo en interfaces donde el usuario pregunta por el contenido de una pagina escaneada y recibe texto y regiones localizadas.

## Benchmarks y rendimiento

Resultados declarados por la model card en el test de RUKOPYS (puntuador oficial rukopys-eval, 382 paginas, presupuesto de imagen de 4.19 MP, consenso MBR con 6 variantes por pagina):

| Modelo | Composite ↑ | DetF1 ↑ | ClassAcc ↑ | RegionCER ↓ | PageCER ↓ |
|---|---|---|---|---|---|
| Zoria OCR Nano BPE | 0.933 | 0.939 | 0.983 | 0.068 | 0.074 |
| Zoria OCR Trio (conjunto) | 0.951 | 0.942 | 0.989 | 0.041 | 0.056 |

Desglose por fuente declarado para la familia: archivo 0.945, dictados 0.948, escuela 0.918, universidad 0.913.

Otros datos de rendimiento: con MBR en RTX PRO 6000 y modo por lotes, aproximadamente 2.7 s por pagina, frente a 4.5-5.1 s de las variantes por caracter; en modo codicioso (sin `--samples` ni `--scales`) es aproximadamente 6 veces mas rapido pero con algo menos de precision.

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con 4.539.265.536 parametros, en bf16 se situaria alrededor de 9 GB solo de pesos, por lo que requiere GPU con al menos 16-24 GB para trabajar con margen; no se confirma esa cifra en la documentacion.
- GPU recomendadas: la model card reporta mediciones en RTX PRO 6000 en modo por lotes; no se publican referencias para A100, H100 u otras.
- GPU de consumo: con 4.54 B parametros en bf16 no cabe en GPUs de menos de 16 GB; la documentacion no detalla cuantizaciones alternativas. No disponible confirmacion para RTX 4090 o inferiores.
- Despliegue: el autor documenta vLLM (version 0.33.0) junto con rapidfuzz para el pipeline de evaluacion; el modelo es compatible con transformers (libreria declarada) y con endpoints compatibles segun los tags del Hub. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 2.7 s por pagina en RTX PRO 6000 por lotes con MBR y 6 variantes; en modo codicioso seria del orden de 6 veces mas rapido, aunque el dato exacto no se proporciona.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RUKOPYS test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoria-OCR-Nano-BPE | ~4.54 B | no disponible | Composite 0.933 (PageCER 0.074) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| Zoria OCR Trio (conjunto) | no disponible | no disponible | Composite 0.951 (PageCER 0.056) | no disponible (ver ficha del proyecto) | Hugging Face |
| Otras variantes de la familia por caracter | no disponible | no disponible | 4.5-5.1 s por pagina | no disponible | Hugging Face (repositorio Zoria-OCR-Trio) |
| Otros sistemas OCR/HTR abiertos | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card afirma que el conjunto Zoria OCR Trio obtiene 0.951 en RUKOPYS test, el mejor resultado entre sistemas abiertos, pero no se proporciona la lista de sistemas comparados.

## Limitaciones y advertencias

- Cobertura idiomatica restringida: el modelo declara unicamente ucraniano como idioma; no hay evidencia de otros idiomas.
- Sesgos: el entrenamiento esta sesgado a la composicion del dataset RUKOPYS, con subconjuntos de archivo, dictados, escuela y universidad; el rendimiento puede degradarse en caligrafias, epocas o formatos de documento no representados. La diferencia entre subconjuntos (0.948 en dictados frente a 0.913 en universidad) sugiere ya variabilidad relevante.
- Riesgo de alucinacion en texto manuscrito: como modelo generativo multimodal, puede producir transcripciones plausibles pero incorrectas en cursiva compleja, formulas o tablas; la opcion MBR con 6 variantes mitiga ese riesgo con coste de latencia.
- Precaucion en produccion: el modo codicioso es unas 6 veces mas rapido pero menos preciso, y la salida depende de que el consumidor implemente el parser del formato `x1 y1 x2 y2 <tipo> texto` y el tratamiento del caracter `↵`.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el modelo se ha publicado el 2026-12-24, por lo que no hay historial de uso en produccion ni informes independientes de calidad.
- Datos no disponibles: no se detallan cuantizaciones soportadas, requisitos de VRAM por configuracion, ni resultados de benchmarks generales fuera de RUKOPYS.
- Licencia: Apache-2.0, permite uso comercial con las obligaciones habituales de atribucion y conservacion de avisos; se recomienda revisar tambien las condiciones del modelo base Qwen/Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoria-lm/Zoria-OCR-Nano-BPE
- Repositorio Zoria OCR Trio (familia y evaluacion): https://huggingface.co/zoria-lm/Zoria-OCR-Trio
- Script de entrenamiento y parser `parse()`: https://huggingface.co/zoria-lm/Zoria-OCR-Trio/blob/main/zoria_mini/train_v2.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Puntuador oficial RUKOPYS: https://huggingface.co/UkrainianCatholicUniversity/rukopys-eval
- Logo del proyecto: https://huggingface.co/zoria-lm/Zoria/resolve/main/assets/logo.png
