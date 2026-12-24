# vamskrish/shamverse-aethercanvas-native

## Resumen

AetherCanvas Native es un experimento de investigacion publicado por el usuario vamskrish bajo la etiqueta "shamverse" en Hugging Face. Se presenta como una linea base nativa de generacion de imagenes a partir de texto ("pixel-flow"): recibe una descripcion textual y ruido gaussiano RGB con semilla, y produce una imagen RGB propuesta. No es un modelo de vision, OCR, video ni un agente; su alcance es exclusivamente la generacion de imagenes desde cero.

El artefacto medido y verificado publicamente es un modelo procedural diminuto de 46.800 parametros ejecutado en CPU con inicializacion aleatoria y 12 actualizaciones de optimizador sobre datos sinteticos. El autor advierte explicitamente que esto solo valida el cableado y la optimizacion, y que no demuestra composicion, realismo, seguridad ni generalizacion. Existe ademas una linea de experimentos posteriores sobre Fashion-MNIST (modelos de ~900.000 parametros en un DiT de pixeles nativos de 32x32 y 28x28) cuyos pesos no se han publicado.

La relevancia ahora es metodologica: el repositorio documenta de forma inusual su disciplina de artefactos (logs exactos, evidencia negativa, protocolos de derechos de datos) y declara explicitamente que la calidad practica de generacion no supera los umbrales de produccion. El tamano del repositorio en Hugging Face es de 0,0 GB, por lo que no hay pesos descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de pixeles nativos (referencia: parches de 4 pixeles, 96 canales, 4 bloques; ejecucion archivada procedural) |
| Parametros totales | 46.800 (ejecucion archivada); 900.048 (benchmark Fashion 32x32); 905.793 (Fashion v2 28x28) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se publican pesos; el repositorio ocupa 0,0 GB) |
| Entrada | Texto (caption) + ruido gaussiano RGB con semilla |
| Salida | Una imagen RGB propuesta (tensor 2x3x16x16 en la ejecucion archivada; 32x32 y 28x28 en experimentos posteriores) |
| Framework | PyTorch |

## Arquitectura y entrenamiento

La implementacion de referencia es un Diffusion Transformer (DiT) de pixeles nativos que opera sobre parches de 4 pixeles con anchura de 96 y cuatro bloques. Segun la model card, la ejecucion archivada en CPU emplea una inicializacion aleatoria y 12 actualizaciones de optimizador sobre un fixture sintetico, con una perdida de velocidad que pasa de 2,3386567 a 1,0287393 y una norma de gradiente de 0,4282000. Los checks registrados son: salida no constante, semillas deterministas y pixeles dependientes del prompt. El autor subraya que esto verifica cableado y optimizacion, no capacidad generativa.

Los experimentos posteriores usan datos reales con derechos revisados (miniaturas de moda con licencia MIT). El benchmark de 32x32 se entreno durante 1.800 actualizaciones en una Tesla T4 con 900.048 parametros: el MSE de velocidad en held-out bajo de 1,94051 a 0,21625, la concordancia con la clase solicitada subio solo del 10,70 % al 14,30 % y la distancia de Frechet sobre caracteristicas aprendidas bajo de 444,57 a 226,59 (no es FID canonico). La variante v2 de 28x28 en escala de grises, con 905.793 parametros y 2.400 actualizaciones, alcanzo un 95,3 % de acuerdo de un juez independiente con las etiquetas CFG2 sobre 1.000 imagenes generadas, frente a un 10,4 % con condicionamiento nulo, siempre en un cohorte fijo del conjunto de test oficial. No se documentan RLHF, DPO ni alineacion por preferencias.

## Capacidades

- Generacion de imagenes RGB condicionada por texto y semilla de ruido, limitada a resoluciones muy bajas (16x16 archivado, 32x32 y 28x28 en experimentos).
- Salida determinista dado el mismo prompt y semilla (verificado en la ejecucion archivada).
- Condicionamiento por clase en los experimentos de Fashion-MNIST (clases de prendas), con tasas de acierto bajas en la version 32x32 y altas en el cohorte fijo de la v2.
- Reproducibilidad completa: codigo, notebook de Colab/Kaggle, log de ejecucion y metricas agregadas publicadas en el repositorio.
- No soporta: vision, OCR, pregunta-respuesta sobre imagenes, generacion de video, agentes de escritorio, tool calling ni function calling.
- No hay soporte multilingue documentado ni modo de razonamiento ni etiquetas think.
- No hay checkpoint entrenado con datos reales publicado ni endpoint de produccion.

## Casos de uso

- Reproduccion de investigacion en generacion de imagenes: extraer REPRODUCIBILITY.zip y ejecutar run-reference.ipynb en Colab o Jupyter permite verificar de forma independiente el pipeline de entrenamiento y las metricas declaradas; es adecuado porque el log exacto y la revision de codigo (d5910945a9459ecbb5293baa32993129e69e2541) estan archivados.
- Docencia sobre diffusion transformers: el modelo de 46.800 parametros y 12 pasos de optimizador cabe en CPU y permite explicar el flujo de ruido a imagen, el cálculo de la perdida de velocidad y la dependencia del prompt sin infraestructura GPU.
- Auditoria de disciplina de artefactos: el repositorio separa PDF, proyecto Overleaf, paquete de reproducibilidad y log de ejecucion, y conserva evidencia negativa; sirve como plantilla para evaluar como un equipo documenta resultados fallidos.
- Protocolo de evaluacion de derechos de datos: el documento AETHERCANVAS-FASHION-PROTOCOL.md describe el uso de imagenes con derechos revisados, registros de procedencia y controles de ruido emparejados; aplicable a equipos que preparan estudios con datos propios.
- Estudio de condicionamiento por clase en conjuntos pequenos: la variante v2 sobre Fashion-MNIST permite medir el efecto del CFG y del condicionamiento nulo con un juez independiente sobre un cohorte fijo, adecuado para validar protocolos de evaluacion antes de escalar.
- Referencia de comparacion para lineas base: al ser un modelo minimo con controles explicitos (caption en blanco o barajado, recuperacion por vecino mas cercano), sirve como suelo de comparacion en estudios de generacion de imagenes de mayor escala.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Perdida de velocidad (antes -> despues) | 2,3386567 -> 1,0287393 | Ejecucion CPU procedural, 12 actualizaciones |
| Norma de gradiente | 0,4282000 | Ejecucion CPU procedural |
| MSE de velocidad held-out | 1,94051 -> 0,21625 | Fashion 32x32, 1.800 actualizaciones, Tesla T4 |
| Concordancia con prompt de clase | 10,70 % -> 14,30 % | Fashion 32x32, juez independiente |
| Distancia de Frechet (caracteristicas aprendidas) | 444,57 -> 226,59 | No es FID canonico |
| Acuerdo con etiquetas CFG2 | 95,3 % (vs 10,4 % con condicionamiento nulo) | Fashion v2 28x28, 1.000 imagenes, cohorte fijo de test oficial |
| Throughput en FP32 contiguo | 69,04 imagenes/s | Paridad numerica FP32/autocast: 4 de 4 puertas superadas en 80 salidas emparejadas |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto o codigo, dado que el modelo no es de lenguaje. El propio autor califica la calidad practica de la generacion 32x32 como "puerta de calidad fallida" y no lista resultados de generacion HD.

## Requisitos de hardware

- Inferencia del modelo archivado (46.800 parametros, 16x16): cabe en CPU; no requiere GPU.
- Entrenamiento de las variantes de ~900.000 parametros: ejecutado en una Tesla T4 (16 GB) con 1.800-2.400 actualizaciones; una RTX 4090, A100 o H100 seria sobrada.
- No hay pesos publicados, por lo que no es posible desplegar inferencia en produccion con este repositorio; el repositorio ocupa 0,0 GB.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) porque no es un modelo de lenguaje; la unica via es ejecutar el codigo PyTorch incluido.
- Latencia y throughput: 69,04 imagenes/s en FP32 contiguo en la configuracion probada (fashion 32x32); no hay datos de latencia para el modelo archivado.

## Comparativa con modelos similares

No disponible. La model card no compara con modelos de terceros y no hay resultados de generacion de imagenes en resolucion utilizable que permitan situar el modelo frente a alternativas de difusion como SDXL, PixArt o Sana. La unica comparacion interna es entre variantes del propio autor, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- El unico resultado verificado publicamente procede de datos sinteticos y no demuestra composicion, realismo, seguridad ni generalizacion; el autor lo declara explicitamente.
- La generacion en 32x32 produce salidas ruidosas y se califica como fallo de la puerta de calidad practica; no es un modelo de generacion listo para produccion.
- No se publican pesos entrenados con datos reales, checkpoint comercial ni endpoint; la afirmacion de un modelo de 112M en HD corresponde a un artefacto separado sin evidencia en este repositorio.
- No hay licencia declarada en la ficha de Hugging Face ni en la model card, lo que impide determinar condiciones de uso comercial.
- No se documentan idiomas, sesgos ni tasas de alucinacion; al ser un modelo de imagen no aplica la semantica habitual de alucinacion textual, pero el condicionamiento por prompt es debil (14,30 % de concordancia en la variante 32x32).
- Las cifras de acuerdo del 95,3 % de la v2 son sobre un cohorte fijo del conjunto de test oficial y no establecen rendimiento en texto a imagen general ni en HD.
- Los resultados de rendimiento (69,04 imagenes/s) corresponden a un hardware y configuracion concretos y no se han validado en otros entornos.
- Antes de cualquier uso con imagenes de terceros, la model card exige registro de derechos a nivel de activo, control de duplicados y autorizacion de publicacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-aethercanvas-native
- Notebook de Kaggle (Fashion DiT): https://www.kaggle.com/code/vams2krish/shamverse-aethercanvas-native-fashion-dit/edit
- Ejecucion exacta en Kaggle (v385888625): https://www.kaggle.com/code/vams2krish/shamverse-aethercanvas-native-fashion-dit?scriptVersionId=385888625
- Manuscrito tecnico, proyecto Overleaf, paquete de reproducibilidad y log archivo (archivos incluidos en el repositorio): MANUSCRIPT.pdf, OVERLEAF.zip, REPRODUCIBILITY.zip, reference-run.json
- Documentos de resultados y protocolos incluidos en el repositorio: AETHERCANVAS-FASHION-PROTOCOL.md, AETHERCANVAS-FASHION-RESULTS.md, AETHERCANVAS-FASHION-V2-RESULTS.md, report.json, generated-fashion-grid.png, aethercanvas.py, benchmark.py, AetherCanvas_Native_Fashion_Kaggle.ipynb, AetherCanvas-FashionV2-DISABLED.ipynb
