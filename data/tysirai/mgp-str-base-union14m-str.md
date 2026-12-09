# tysirai/MGP-STR-Base-Union14M-STR

## Resumen

MGP-STR-Base-Union14M-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Su tarea es la transcripcion de texto presente en imagenes naturales a secuencias de caracteres, es decir, el pipeline de image-to-text restringido al dominio del reconocimiento de texto. El modelo consta de 147.952.305 parametros en formato safetensors y se distribuye con licencia Apache-2.0.

La nomenclatura sugiere una arquitectura MGP-STR en su variante base, entrenada sobre el conjunto Union14M-L (la particion de etiquetas de Union14M, un corpus de gran escala para reconocimiento de texto en escena) junto con datos sinteticos (MJSynth, SynthText) y datos reales. El modelo se presenta bajo el paraguas de la libreria "tysirai" y esta etiquetado como "hosted", lo que indica que el autor lo publica como artefacto servido dentro de su propio ecosistema de evaluacion.

Es relevante porque los resultados declarados en su model-index son altos en los benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, CUTE80) y razonables en los mas dificiles (IC15, SVTP, COCO-Text, TextZoom y los subconjuntos de Union14M-L), lo que lo situa como un candidato practico para OCR de texto en escena en produccion. La informacion publica es escasa en cuanto a detalles de entrenamiento, idiomas y formato de pesos mas alla de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MGP-STR (multi-granularity prediction for scene text recognition), variante base; detalles no disponibles |
| Parametros totales | 147.952.305 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision para reconocimiento de texto, no generativo de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los benchmarks son de texto latino/ingles) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se enmarca en la familia MGP-STR, una arquitectura de reconocimiento de texto en escena que combina un codificador visual con un decodificador basado en transformer y una estrategia de prediccion multi-granularidad (multi-granularity prediction), que fusiona la salida a nivel de caracter, de subpalabra y de palabra para mejorar la robustez en escenas complejas. El paper de referencia asociado a las etiquetas del repositorio es arXiv:2209.03592. No se dispone de la configuracion exacta de capas, dimensiones ocultas ni del esquema de aumentacion de datos.

En cuanto al entrenamiento, la model card declara el uso de MJSynth, SynthText, datos reales y Union14M-L como conjuntos de datos. No se especifica el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si hubo etapas de refinamiento supervisado o ajuste fino sobre datos reales. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto en escena (STR): transcribe texto presente en imagenes naturales a cadenas de caracteres.
- Manejo de texto curvo, multi-orientado y artistico, segun los subconjuntos de Union14M-L evaluados.
- Reconocimiento en condiciones de iluminacion y perspectiva variables (IC15, SVTP, COCO-Text).
- Reconocimiento de texto en imagenes de baja resolucion y zoom (TextZoom).
- Reconocimiento de digitos y texto numerico (SVHN).
- Salida a nivel de palabra con metricas de exactitud y similitud (1 - NED).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso: es un modelo especializado de vision, no un LLM generativo.
- Capacidades multilingues: no disponibles; los benchmarks publicados son de texto latino.

## Casos de uso

- Digitalizacion de documentos y facturas: el modelo puede transcribir lineas de texto en imagenes escaneadas o fotografias, integrándose en pipelines de OCR para extraer campos estructurados; su buen rendimiento en IIIT5K e IC13 lo hace adecuado para texto impreso limpio.
- Lectura de matriculas y senalizacion: el reconocimiento de texto en escenas con orientacion variable (subconjunto multi-oriented de Union14M-L, 92,91 % de exactitud) permite su uso en sistemas de lectura de placas y carteles.
- Accesibilidad: transcripcion de texto en imagenes para lectores de pantalla, aprovechando el rendimiento en CUTE80 (97,92 %) para texto curvo y estilizado.
- Analisis de imagenes de redes sociales y fotografia callejera: el modelo maneja texto artistico (87,67 % en el subconjunto artistic) y condiciones de escena real (IC15, 89,99 %), util para moderacion y busqueda de contenido.
- Procesamiento de tickets y recibos: reconocimiento de texto numerico y de baja resolucion (SVHN 87,18 %, TextZoom 95,15 %) para digitalizacion de comprobantes.
- Extraccion de texto en imagenes aereas o de satelite: el subconjunto curve de Union14M-L (95,3 %) sugiere robustez ante texto deformado, aplicable a cartografia y teledeteccion.
- Preprocesamiento para pipelines de RAG multimodal: convertir texto de imagenes en texto indexable antes de pasarlo a un LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el banco TysirAI STR board 2026.3:

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 98,07 | 99,52 |
| SVT | 98,30 | 99,62 |
| IC03 | 98,11 | 98,85 |
| IC13 | 98,26 | 99,21 |
| IC15 | 89,99 | 96,25 |
| SVTP | 95,50 | 98,56 |
| CUTE80 | 97,92 | 99,00 |
| SVHN | 87,18 | 87,62 |
| COCO-Text-V2 (valid) | 86,90 | 93,39 |
| TextZoom | 95,15 | 97,32 |
| Union14M-L curve | 95,30 | 98,65 |
| Union14M-L multi-oriented | 92,91 | 97,14 |
| Union14M-L artistic | 87,67 | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: con 147,95 M de parametros, en FP32 ocupa unos 0,59 GB de pesos; en FP16 unos 0,30 GB; en INT8 unos 0,15 GB. El pico real depende del tamano de imagen de entrada y del codificador visual, pero en cualquier caso es muy inferior a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen de sobra. Para lotes grandes, A100 o H100 no son necesarias pero permiten alto throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo de vision especializado, el despliegue tipico es via PyTorch/TorchScript o exportacion a ONNX; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, que estan orientados a LLM. La libreria declarada es "tysirai".
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, la familia MGP-STR y los reconocedores STR de la literatura (PARSeq, ABINet, SVTR) compiten en los mismos benchmarks, pero no se aportan cifras de esos modelos en esta ficha para no inventar datos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MGP-STR-Base-Union14M-STR | 147,95 M | no aplica | Apache-2.0 | Hugging Face |
| Alternativas STR de la literatura | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); deben tomarse con cautela hasta una reproduccion independiente.
- El rendimiento cae de forma notable en escenas dificiles: IC15 (89,99 %), SVHN (87,18 %), COCO-Text-V2 (86,90 %) y texto artistico de Union14M-L (87,67 %).
- No se documentan los idiomas soportados; los benchmarks son de texto latino, por lo que el uso con alfabetos no latinos (cirilico, arabe, CJK) no esta garantizado.
- La licencia Apache-2.0 cubre codigo y pesos, pero la model card declara los datos de entrenamiento como "unknown"; conviene revisar implicaciones de uso comercial derivadas del dataset Union14M-L.
- Riesgo de alucinacion de caracteres en imagenes de baja calidad o con texto ambiguo, comun en modelos STR.
- Sesgos no documentados: no se detalla la composicion demografica ni geografica de los datos reales empleados.
- No es un modelo generativo ni soporta tool calling; no debe usarse para tareas fuera del reconocimiento de texto en imagen.
- El repositorio tiene muy pocas descargas (37) y ningun "like", lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MGP-STR-Base-Union14M-STR
- Paper de referencia (arXiv:2209.03592): https://arxiv.org/abs/2209.03592
- Resultados del banco de evaluacion: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Dataset Union14M-L (referencia): https://huggingface.co/datasets/tysirai/Union14M-L-STR
