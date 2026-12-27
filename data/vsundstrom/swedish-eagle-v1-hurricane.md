# vsundstrom/swedish-eagle-v1-hurricane

## Resumen
Swedish Eagle V1 Hurricane es un modelo de reconocimiento de texto manuscrito (HTR/OCR) especializado en documentos historicos en sueco, desarrollado por el usuario vsundstrom como un finetune de Riksarkivet/swedish-lion-trocr-base-handwritten-char. Resuelve la transcripcion de lineas, paginas completas y dobles paginas de archivos historicos, incorporando deteccion de lineas, estimacion del orden de lectura y verificacion de texto omitido.

Es la variante mas precisa de la familia Swedish Eagle V1 (junto a Storm y Breeze), disenada para releer palabras inciertas y procesar lineas largas en secciones solapadas. Su relevancia radica en que logra un CER de 5,92% en paginas completas con solo 199,49 millones de parametros, un 60,6% menos que Swedish Lion Large, manteniendose competitivo en precision.

El modelo se distribuye como un paquete autonimo en ZIP (368,2 MB) con pesos y codigo Python para ejecucion local en CPU o GPU NVIDIA, con soporte adicional de ONNX segun las etiquetas del repositorio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (TrOCR base, finetune de Swedish Lion TrOCR Base) con analisis de pagina |
| Parametros totales | 199,49 M (incluyendo herramientas de analisis de pagina) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision-lenguaje de imagen a texto por lineas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco (sv) |
| Licencia | CC BY 4.0 (pesos y documentacion); Apache 2.0 (codigo de inferencia original) |
| Formato de pesos | Pesos PyTorch, ONNX; empaquetado en ZIP con codigo Python |

## Arquitectura y entrenamiento
Hurricane se basa en la arquitectura TrOCR (Transformer encoder-decoder para OCR) partiendo del checkpoint Swedish Lion TrOCR Base Handwritten Char de Riksarkivet. Sobre esa base anade una capa de analisis de pagina propia: deteccion de lineas, estimacion del orden de lectura y verificacion de texto potencialmente omitido.

Durante la lectura de lineas largas, el modelo procesa la imagen en secciones solapadas y comprueba que las letras coincidentes se alineen en el escaneo, lo que permite unir las secciones correctamente aunque una palabra aparezca repetida. El autor indica que uso resultados previos sobre el test de lineas suecas para mejorar este mecanismo. No se especifican datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) ni si hubo una fase concreta de alineacion.

## Capacidades
- Reconocimiento de texto manuscrito en sueco historico (HTR/OCR).
- Transcripcion de lineas individuales recortadas, paginas completas y dobles paginas.
- Deteccion automatica de lineas en la pagina y estimacion del orden de lectura.
- Relectura de palabras inciertas y relectura de lineas largas en secciones solapadas.
- Verificacion de texto potencialmente omitido en la pagina.
- Generacion de una vista de revision (archivo HTML) que muestra el texto junto al escaneo para comprobar nombres, fechas, notas marginales y orden de columnas.
- Exportacion en varios formatos y soporte de PDF segun la documentacion del proyecto.
- Ejecucion local en CPU y GPU NVIDIA; verificacion de integridad mediante `python -m swedish_eagle.verify`.

## Casos de uso
- Digitalizacion de archivos historicos suecos: transcripcion masiva de escaneos de paginas completas con deteccion de lineas y orden de lectura integrados, reduciendo el preprocesado manual previo.
- Procesamiento de registros parroquiales y libros de actas: la relectura de palabras inciertas ayuda en nombres propios y fechas, datos criticos donde el CER alto implica perdida de trazabilidad.
- Revision humana asistida en archivos: la salida en `review.html` con el texto y el escaneo lado a lado permite que archivistas validen rapidamente notas marginales y orden de columnas.
- Integracion en pipelines de bibliotecas digitales: el paquete ZIP con codigo Python y la disponibilidad de ONNX facilitan su inclusion en flujos automaticos de digitalizacion.
- Procesamiento de legajos con doble pagina: el soporte nativo de dobles paginas evita segmentar manualmente libros abiertos antes de transcribir.
- Evaluacion de modelos HTR en corpus suecos: los benchmarks publicados (CSV, metodos y tablas) permiten reproducir y comparar contra Swedish Lion Large, Storm y Breeze.
- Transcripcion de lineas concretas en proyectos de investigacion: el modo `--line` permite pasar recortes individuales con una tasa declarada de 18,8 lineas por segundo en RTX 2080 Ti.

## Benchmarks y rendimiento
| Test | Metricas | Hurricane | Swedish Lion Large |
|---|---|---|---|
| Paginas completas (200 paginas) | CER | 6,11% | No evaluado |
| Paginas completas (96 paginas) | CER | 5,92% | 6,79% |
| Lineas suecas (filas de archivo sueco, 6.358 lineas) | CER | 4,78% | 4,70% |
| Lineas suecas (registros judiciales finlandeses, 13.344 lineas) | CER | 4,33% | 3,96% |

Datos adicionales publicados: en el test de 96 paginas Hurricane comete un 12,8% menos de errores de caracter (10.118 frente a 11.608); lidera en 8 de 12 volumenes, pero el intervalo de confianza del 95% para la diferencia de CER incluye el cero (-2,60 a +0,18 puntos porcentuales). En lineas individuales, Hurricane queda ligeramente por detras de Swedish Lion Large en ambas colecciones. Rendimiento: 18,8 lineas recortadas por segundo en una RTX 2080 Ti (lotes de 16 tras calentamiento, excluyendo carga de imagen y deteccion de lineas, sobre el test de lineas suecas).

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 199,49 millones de parametros en precision completa el modelo ronda el orden de 0,8 GB de pesos, por lo que deberia caber en practicamente cualquier GPU consumer y ejecutarse en CPU.
- GPU recomendadas: la unica medicion oficial es en RTX 2080 Ti; por tamano es compatible con GPUs consumer como RTX 3060, RTX 4060 o superiores.
- CPU: el autor indica que puede ejecutarse en CPU o GPU NVIDIA.
- Despliegue: paquete ZIP con codigo Python propio (`python read.py page.jpg`) sobre Python 3.12; pesos PyTorch y ONNX. No se documenta soporte directo de vLLM, llama.cpp, Ollama o TGI, dado el caracter especifico del modelo de imagen a texto.
- Latencia y throughput: 18,8 lineas por segundo en RTX 2080 Ti (lotes de 16, sin carga de imagen ni deteccion de lineas).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | CER paginas (96 pag.) | CER lineas (sueco archivo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Swedish Eagle V1 Hurricane | 199,49 M | No disponible | 5,92% | 4,78% | CC BY 4.0 | Hugging Face + GitHub |
| Riksarkivet Swedish Lion Large | No disponible | No disponible | 6,79% | 4,70% | No disponible en la informacion | Modelo base de referencia |
| Riksarkivet Swedish Lion TrOCR Base Handwritten Char | No disponible | No disponible | No evaluado en esta comparativa | No evaluado | No disponible en la informacion | Modelo base declarado |
| Swedish Eagle V1 Storm y Breeze | No disponible | No disponible | No disponible | No disponible | CC BY 4.0 (misma familia) | Hugging Face |

## Limitaciones y advertencias
- El idioma soportado es unicamente sueco; no se declaran capacidades multilingues.
- En lineas individuales Hurricane rinde ligeramente peor que Swedish Lion Large (4,78% frente a 4,70% en sueco; 4,33% frente a 3,96% en finlandes), por lo que no domina todos los escenarios.
- La ventaja de Hurricane sobre Lion Large en paginas tiene un intervalo de confianza que cruza el cero; puede no mantenerse en otras colecciones.
- El autor reconoce que no sabe que documentos aparecieron en los datos de entrenamiento de cada modelo upstream, lo que limita la garantia de generalizacion.
- La interfaz de linea de comandos y la vista de revision estan en sueco.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo de OCR puede producir transcripciones plausibles pero incorrectas, especialmente en nombres propios o escritura degradada.
- Restricciones de licencia: los pesos usan CC BY 4.0, que exige atribucion y no impide uso comercial; el codigo de inferencia original usa Apache 2.0 y hay terminos de terceros en NOTICE.md que deben revisarse.
- El campo `inference: false` de la metadata indica que el modelo no tiene inferencia habilitada en los servicios gestionados de Hugging Face; debe ejecutarse localmente.

## Enlaces
- Hugging Face: https://huggingface.co/vsundstrom/swedish-eagle-v1-hurricane
- Descarga directa (ZIP): https://huggingface.co/vsundstrom/swedish-eagle-v1-hurricane/resolve/main/Swedish-Eagle-V1-Hurricane.zip?download=true
- Repositorio GitHub: https://github.com/vsundstrom/swedish-eagle
- Guia de instalacion y ejecucion: https://github.com/vsundstrom/swedish-eagle/blob/main/RUNNING.md
- Benchmarks: https://github.com/vsundstrom/swedish-eagle/tree/main/benchmarks
- Coleccion Swedish Eagle V1: https://huggingface.co/collections/vsundstrom/swedish-eagle-v1-6b3117cf4fdd601f517ac540
- Modelo hermano Storm: https://huggingface.co/vsundstrom/swedish-eagle-v1-storm
- Modelo hermano Breeze: https://huggingface.co/vsundstrom/swedish-eagle-v1-breeze
- Modelo base: https://huggingface.co/Riksarkivet/swedish-lion-trocr-base-handwritten-char
- PyTorch con soporte CUDA: https://pytorch.org/get-started/locally/
