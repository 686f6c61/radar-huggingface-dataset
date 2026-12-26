# PhamKhaVY/idverification-ai

## Resumen

IDVerification AI es un repositorio de pesos preentrenados y un servicio FastAPI de inferencia para un pipeline de eKYC (verificacion de identidad electronica) orientado a documentos de identidad vietnamitas (CCCD/CMND). Lo publica el usuario PhamKhaVY en Hugging Face con licencia MIT y lo etiqueta con el pipeline de `image-classification`, aunque en la practica agrupa varios modelos especializados: deteccion de rostro, landmarks faciales, extraccion de embeddings faciales, deteccion pasiva de vida (anti-spoofing), OCR, decodificacion de QR y deteccion de manipulacion documental.

El sistema no es un modelo generativo ni un LLM: es una cadena de componentes de vision por computador y OCR que se combinan para verificar que una persona que se presenta ante la camara coincide con la fotografia de su documento de identidad y que el documento no ha sido manipulado. Esta orientacion lo hace relevante para equipos que necesitan montar un flujo de verificacion de identidad sin entrenar modelos desde cero, con piezas ONNX y PyTorch que se ejecutan en CPU o GPU modesta.

El repo tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 26 de diciembre de 2026 y su tamano es de 0.0 GB segun la ficha de Hugging Face. Los idiomas declarados son vietnamita e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de vision y OCR: UltraFace (deteccion), MediaPipe Face Landmarker (5 puntos), ArcFace (embeddings faciales), MiniFASNetV2 (anti-spoofing), red de deteccion de manipulacion documental (`tamper_net`), RapidOCR/PaddleOCR y decodificador QR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelos de vision y clasificacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita, ingles |
| Licencia | MIT |
| Formato de pesos | ONNX (`version-RFB-640.onnx`, `recognition.onnx`), TFLite Task (`face_landmarker.task`), PyTorch (`2.7_80x80_MiniFASNetV2.pth`, `tamper_net.pth`), JSON de calibracion (`tamper_calibration.json`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo unico sino un conjunto de modelos preentrenados de terceros reempaquetados y coordinados por un servicio FastAPI. La deteccion de rostro usa UltraFace (`version-RFB-640.onnx`) con entrada fija de 480x640; los puntos faciales y las senales de pose de cabeza y parpadeo salen de MediaPipe Face Landmarker (TFLite Task); los embeddings faciales se extraen con ArcFace (`recognition.onnx`) sobre recortes alineados de 112x112 y se normalizan en L2 para comparar con similitud coseno. La deteccion pasiva de vida usa MiniFASNetV2 sobre recortes de 80x80 con un factor de 2,7 respecto al recuadro facial, en BGR con rango [0, 255], y incorpora una compuerta de nitidez basada en la varianza del laplaciano (`AI_FAS_BLUR_GATE=25.0`).

La parte de documento combina OCR con RapidOCR y fallback a PaddleOCR, decodificacion del QR del reverso del CCCD para contrastar campos estructurados (numero de documento, nombre completo y fecha de nacimiento) y un modulo de deteccion de manipulacion (`tamper_net.pth` con `tamper_calibration.json`) que se apoya tambien en senales forenses de la imagen. En cuanto al entrenamiento, la informacion proporcionada no detalla volumen de datos, composicion del dataset ni si hubo fases de ajuste con retroalimentacion humana; se trata de modelos preentrenados de reconocimiento facial y anti-spoofing reutilizados en el pipeline.

## Capacidades

- Deteccion de rostro en imagenes con entrada fija de 480x640 mediante UltraFace.
- Extraccion de 5 puntos faciales, estimacion de pose de cabeza y deteccion de parpadeo con MediaPipe.
- Verificacion facial por comparativa de embeddings ArcFace con similitud coseno y umbrales configurables (`AI_MATCH_SCORE`, `AI_PARTIAL_SCORE`).
- Deteccion pasiva de vida con MiniFASNetV2 en tres clases (real frente a impresion y repeticion) y compuerta de desenfoque.
- Deteccion activa de vida mediante retos de pose de cabeza (recto, giro a izquierda, giro a derecha), rechazo de fotograma estatico y parpadeo opcional.
- OCR de texto de documento con RapidOCR y PaddleOCR como alternativa.
- Decodificacion de codigo QR del reverso del CCCD y contraste cruzado con los campos del OCR.
- Deteccion de manipulacion documental con `tamper_net` y senales forenses.
- Exposicion como servicio HTTP con FastAPI (`/healthz`, `/docs`, `/ocr/extract`, `/qr/extract`, `/verify/`, `/tamper/analyze`, `/tamper/healthz`).
- No dispone de capacidades de generacion de texto, razonamiento general, codigo ni tool calling: es un pipeline de vision y OCR para eKYC.

## Casos de uso

- Onboarding de clientes en entidades financieras: el endpoint `/verify/` recibe foto frontal y trasera del CCCD y una selfie, y devuelve estado de coincidencia facial, resultado de OCR y de vida pasiva, lo que permite automatizar la alta de usuarios en apps bancarias.
- Verificacion de identidad en plataformas de intercambio cripto o fintech sujetas a KYC: el contraste entre el numero del documento leido por OCR y el codificado en el QR del reverso (`AI_QR_STRICT=true`) reduce el riesgo de suplantacion con documentos manipulados.
- Control de acceso fisico en recepciones y sedes laborales: la deteccion pasiva de vida y la estimacion de pose de cabeza permiten validar que la persona ante la camara no esta presentando una impresion ni una reproduccion en pantalla.
- Verificacion remota en telemedicina o expedicion de certificados: la comprobacion de coincidencia facial entre el documento y la selfie sirve para validad la identidad del paciente antes de emitir recetas o informes clinicos.
- Deteccion de fraude documental en procesos de alquiler o contratacion: el modulo `/tamper/analyze` puede actuar como filtro previo para marcar imagenes sospechosas de montaje antes de revision humana.
- Integracion en pipelines de revision masiva por lotes: al exponerse como API REST con uvicorn o Docker en el puerto 8001, se puede conectar a un sistema de back office para verificar cientos de expedientes diarios en servidores con CPU.
- Demo y pruebas de concepto de eKYC para mercados vietnamitas: los idiomas vietnamita e ingles y el decodificador QR especifico del CCCD permiten montar una prueba piloto sin desarrollos propios de vision.
- Auditoria de registros ya almacenados: los servicios independientes (`FaceService`, `LivenessService`, `OCRService`, `QRService`, `TamperService`) se pueden invocar por separado sobre imagenes existentes para recalificar expedientes antiguos.

## Benchmarks y rendimiento

La model card incluye un resumen de evaluacion parcial:

| Metrica | Resultado |
|---|---|
| Face Verification (LFW View 1) | AUC 0,9918; EER 0,0200 (umbral 0,1600) |

El texto de la model card queda cortado en el punto en que empieza a describir el rendimiento en produccion ("at production t..."), por lo que no se dispone del resto de cifras. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otras tareas, ya que no aplica a un pipeline de vision y OCR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser un conjunto de modelos pequenos (UltraFace, ArcFace 112x112, MiniFASNetV2 80x80 y un modelo de manipulacion), cabe en memoria de CPU; la unica dependencia de GPU es opcional.
- GPU recomendadas: no se especifican en la informacion. Por el tamano de los modelos, cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente, aunque el diseno parece priorizar ejecucion en CPU.
- Cabe en consumer GPU: si, y tambien en equipos sin GPU; la guia de ejecucion local instala `torch` desde el indice de CPU.
- Opciones de despliegue: `uvicorn` (FastAPI) en local, Docker (`docker build -t idverification-ai .` y `docker run -p 8001:8001 idverification-ai`) y descarga con `huggingface_hub` (`hf download phamkhavy/idverification-ai --local-dir ./idverification-ai`). La libreria declarada es `onnxruntime`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| IDVerification AI (PhamKhaVY) | Pipeline ONNX/TFLite/PyTorch | eKYC completo para CCCD vietnamita | MIT | Hugging Face, 0 descargas | Incluye OCR, QR, liveness y anti-tamper |
| ArcFace (insightface) | Modelo de reconocimiento facial | Extraccion de embeddings | MIT (segun insightface) | Disponible publicamente | Solo verifica caras, no hace OCR ni liveness |
| MiniFASNetV2 (Silent-Face-Anti-Spoofing) | Modelo anti-spoofing | Liveness pasivo | MIT (repositorio publico) | Disponible publicamente | Solo hace deteccion pasiva de vida |
| UltraFace (varios repositorios) | Detector de rostros | Deteccion | Licencia del repositorio original | Disponible publicamente | Solo detecta rostros |

La informacion proporcionada no incluye datos detallados de rendimiento de estos modelos comparables, por lo que la comparativa se limita a tipo de tarea y licencia.

## Limitaciones y advertencias

- El pipeline esta pensado especificamente para documentos de identidad vietnamitas (CCCD/CMND); no garantiza funcionamiento en documentos de otros paises, y el modulo QR asume el formato del reverso del CCCD.
- Los modelos de vision facial heredan sesgos de sus conjuntos de entrenamiento originales; no se documentan evaluaciones de equidad por genero, edad ni tono de piel.
- Riesgo de falsos positivos y negativos en la verificacion facial: los umbrales por defecto (`AI_MATCH_SCORE=0.30`, `AI_PARTIAL_SCORE=0.20`) son valores de produccion que conviene calibrar segun el dominio.
- La deteccion de vida pasiva y activa puede fallar con condiciones de iluminacion adversas, desenfoque o rostros parcialmente ocluidos; la compuerta de desenfoque (`AI_FAS_BLUR_GATE=25.0`) puede rechazar imagenes legitimas.
- El modulo de manipulacion documental esta configurado en modo asesor (`AI_TAMPER_ADVISORY=true`), por lo que no rechaza automaticamente; no debe tratarse como definitivo sin revision humana.
- No hay informacion sobre volumen de datos de entrenamiento ni procedencia, lo que dificulta evaluar robustez frente a ataques adversariales o documentos de alta calidad.
- Licencia MIT permite uso comercial, pero los componentes de terceros reempaquetados (UltraFace, MediaPipe, ArcFace, MiniFASNetV2, PaddleOCR/RapidOCR) pueden tener condiciones propias que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el mismo dia de la consulta; no hay historial comunitario que avale su uso en produccion.
- La model card queda truncada en la seccion de evaluacion, de modo que no se dispone del rendimiento completo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PhamKhaVY/idverification-ai
- Repositorio de Silent-Face-Anti-Spoofing (MiniFASNetV2): no disponible en la informacion proporcionada
- Repositorio de UltraFace: no disponible en la informacion proporcionada
- Repositorio de insightface (ArcFace): no disponible en la informacion proporcionada
- Documentacion de MediaPipe Face Landmarker: no disponible en la informacion proporcionada
- Paper de ArcFace: no disponible en la informacion proporcionada
- Demo online: no disponible
