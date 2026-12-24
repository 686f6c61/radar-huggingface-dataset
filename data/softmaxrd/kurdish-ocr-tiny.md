# SoftMaxRD/Kurdish-OCR-Tiny

## Resumen
SoftMax Kurdish OCR Tiny es un modelo OCR especializado en kurdo sorani (ckb) desarrollado por SoftMax Research & Development. Se distribuye en formato ONNX (repositorio de aproximadamente 0,1 GB, con un reconocedor de lineas de 35 MB) y esta disenado para ejecutarse en CPU mediante ONNX Runtime, sin GPU ni conexion a internet, lo que permite su uso en telefonos y entornos de bajos recursos. Resuelve la digitalizacion de documentos impresos en kurdo sorani (PDF e imagenes) devolviendo texto editable y limpio en orden de lectura.

El modelo se construye afinando el lector de lineas de escritura arabe/kurda de Indra OCR (de Datalab), con mejoras especificas en fuentes kurdas, distintos tamanos, negritas y calidades de escaneo. Su principal aportacion es el rendimiento en escaneos antiguos y de maquina de escribir, donde el modelo base falla gravemente (por ejemplo, 41,6% de precision por caracter antes frente a 97,9% despues en un escaneo de 1992). Tiene un pipeline de image-to-text y declara soporte de idiomas ckb, ar y en.

Su relevancia actual radica en combinar un tamano muy reducido, ejecucion local en CPU y una licencia abierta con restricciones de uso (Datalab OpenRAIL-M), lo que facilita el despliegue en digitalizacion de archivos historicos kurdos sin infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (OCR basado en el lector de lineas de Indra OCR/Surya; reconocedor `weights/rec_rtl.onnx` de 35 MB) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | ckb (kurdo sorani), ar, en |
| Licencia | Datalab OpenRAIL-M (licencia `other`, con restricciones de uso) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
El modelo es un OCR de pipeline image-to-text especializado en lineas de escritura arabe/kurda. El componente principal disponible es un reconocedor de lineas RTL en ONNX (`weights/rec_rtl.onnx`, 35 MB), que se ejecuta sobre CPU con ONNX Runtime y se combina con una pipeline de lectura de PDF e imagenes que respeta el orden de lectura. No se detalla en la informacion disponible la arquitectura interna (tipo de red, numero de capas o parametros) ni la longitud de contexto.

El entrenamiento consistio en reentrenar el lector de lineas kurdo sobre multitud de fuentes kurdas, tamanos, textos en negrita y calidades de escaneo, empleando texto de dominio publico e imagenes de lineas generadas. Las mejoras declaradas incluyen el uso correcto de letras propias del sorani (ە، ڵ، ڕ، ێ، ۆ) en lugar de caracteres arabes visualmente similares y la salida de texto plano en orden de lectura, evitando la fragmentacion de escaneos antiguos en tablas falsas. No se menciona el uso de RLHF, DPO ni el numero de tokens de entrenamiento.

## Capacidades
- Reconocimiento optico de caracteres (OCR) sobre kurdo sorani (ckb) impreso, en imagenes y PDF.
- Salida de texto editable en orden de lectura correcto.
- Manejo de letras propias del sorani (ە، ڵ، ڕ، ێ، ۆ) frente a homoglifos arabes.
- Procesamiento de distintas calidades de imagen: paginas modernas a 300 dpi, escaneos antiguos de maquina de escribir de 1992 e imagenes pequenas a 90 dpi con compresion JPEG intensa.
- Ejecucion local en CPU con ONNX Runtime, sin GPU y sin conexion a internet.
- Tamano reducido apto para dispositivos moviles (telefonos).
- Procesamiento de documentos PDF y extraccion de texto.
- Soporte declarado de los idiomas ckb, ar y en.
- No soporta escritura manual (handwriting).

## Casos de uso
- Digitalizacion de archivos historicos kurdos: el modelo convierte escaneos antiguos (por ejemplo, documentos de maquina de escribir de 1992) en texto editable con precision por caracter declarada del 97,9% (estricta) y 98,2% (resultados a vistazo), superando la fragmentacion en tablas falsas del modelo base.
- Extraccion de texto de libros y revistas antiguas: adecuado para bibliotecas que necesitan transcribir fondos de baja calidad, donde el rendimiento del modelo base cae al 48,1% por caracter en un libro de historia antiguo y el modelo afinado alcanza el 85,5%.
- Aplicaciones moviles de OCR offline: al ejecutarse en CPU con ONNX Runtime y un reconocedor de 35 MB, puede integrarse en telefonos sin GPU ni conectividad para leer documentos kurdo sorani en el dispositivo.
- Digitalizacion de material escolar y libros de texto: obtiene el 100,0% de precision por caracter y por palabra en una pagina moderna de libro escolar a 300 dpi, lo que lo hace apto para convertir material educativo impreso en contenido digital.
- Procesamiento documental en entornos con recursos limitados: permite ejecutar una pipeline OCR completa (PDF e imagenes) en servidores sin GPU con un repositorio de aproximadamente 0,1 GB.
- Preservacion de documentos institucionales y actas: el modelo maneja texto formal kurdo (por ejemplo, direcciones y actas parlamentarias impresas) y devuelve texto legible en orden de lectura, lo que facilita su indizacion y busqueda posterior.
- Preprocesado para pipelines de NLP en kurdo: al convertir documentos escaneados en texto limpio, sirve como etapa previa para tareas de busqueda, clasificacion o analisis de corpus en sorani.

## Benchmarks y rendimiento
Los datos disponibles son evaluaciones propias del autor sobre paginas reales con texto verificado manualmente. La precision se mide por caracter y por palabra contra texto revisado a mano; la puntuacion estricta cuenta cada marca de letra kurda, y ciertos resultados ignoran las diferencias ڕ/ر y ڵ/ل por inconsistencia en imprenta antigua.

Comparativa antes (Indra OCR original) y despues (SoftMax Kurdish OCR Tiny):

| Pagina de prueba | Antes: caracter | Despues: caracter | Antes: palabra | Despues: palabra |
|---|---|---|---|---|
| Pagina moderna de libro escolar, 300 dpi | 99,7% | 100,0% | 98,0% | 100,0% |
| Escaneo antiguo estilo maquina de escribir de 1992 | 41,6% | 97,9% | 0% | 89,8% |
| Imagen pequena de 90 dpi con JPEG intenso | 98,7% | 100,0% | 91,7% | 100,0% |
| Libro de historia antiguo (3 paginas) | 48,1% | 85,5% | 24,6% | 79,3% |

Resultados a vistazo por calidad:

| Calidad | Imagen | Precision por caracter | Precision por palabra |
|---|---|---|---|
| Alta | pagina moderna de libro escolar, 300 dpi | 100,0% | 100,0% |
| Media | escaneo antiguo estilo maquina de escribir de 1992 | 98,2% | 91,8% |
| Baja | imagen pequena de 90 dpi con compresion JPEG intensa | 100,0% | 100,0% |
| Media | promedio de las tres | 99,4% | 97,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 0 GB en GPU; el modelo ejecuta en CPU con ONNX Runtime. El reconocedor de lineas ocupa 35 MB y el repositorio completo aproximadamente 0,1 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Dispositivos de consumo: apto para telefonos y equipos de bajos recursos, segun el autor.
- Opciones de despliegue: ONNX Runtime con `onnxruntime`, `numpy`, `opencv-python`, `pypdfium2` y `pymupdf`; script de uso `python run_ocr.py my_document.pdf --out output_folder`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en kurdo sorani | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoftMax Kurdish OCR Tiny | no disponible (reconocedor ONNX de 35 MB) | no disponible | 100,0% y 98,2% y 100,0% (caracter) en las tres calidades; 85,5% en libro antiguo | Datalab OpenRAIL-M | Hugging Face, ejecucion en CPU |
| Indra OCR (modelo base de Datalab) | no disponible | no disponible | 99,7% (caracter) en pagina moderna; 41,6% en escaneo de 1992; 48,1% en libro antiguo | no disponible | Hugging Face (datalab-to/indra-ocr) |
| Surya OCR (Datalab) | no disponible | no disponible | no disponible | no disponible | GitHub (datalab-to/surya) |

## Limitaciones y advertencias
- Los escaneos antiguos de libros con bajo contraste son el caso mas dificil: el modelo alcanza el 85,5% por caracter en un libro de historia antiguo.
- No soporta escritura manual.
- En escaneos antiguos la puntuacion ignora las diferencias ڕ/ر y ڵ/ل porque la imprenta antigua no las marca de forma consistente, lo que puede ocultar errores reales de reconocimiento.
- Los resultados publicados son evaluaciones propias del autor sobre un numero reducido de paginas; no hay benchmarks externos ni comparativas independientes.
- La licencia Datalab OpenRAIL-M incluye restricciones de uso que deben revisarse antes de un despliegue comercial; no es una licencia permisiva sin condiciones.
- El modelo no esta respaldado por Datalab; es un afinado independiente de Indra OCR y Surya OCR.
- No hay datos sobre arquitectura interna, parametros, contexto ni latencia, lo que limita el analisis tecnico previo a produccion.
- El modelo se limita a texto impreso en kurdo sorani (y soporte declarado de ar y en); no se documenta calidad para otros idiomas o alfabetos.

## Enlaces
- Hugging Face: https://huggingface.co/SoftMaxRD/Kurdish-OCR-Tiny
- Modelo base Indra OCR: https://huggingface.co/datalab-to/indra-ocr
- Repositorio Surya OCR: https://github.com/datalab-to/surya
- Licencia (LICENSE en el repositorio del modelo): https://huggingface.co/SoftMaxRD/Kurdish-OCR-Tiny/blob/main/LICENSE
