# phamkhavy/idverification-ai

## Resumen

IDVerification AI es un paquete de modelos preentrenados y un servicio de inferencia FastAPI para pipelines de eKYC (verificacion de identidad digital) orientado especificamente a documentos de identidad vietnamitas (CCCD/CMND). Lo desarrolla el usuario phamkhavy y se distribuye en Hugging Face bajo licencia MIT, con la libreria `onnxruntime` como dependencia principal.

El repositorio no contiene un unico modelo generativo, sino una cadena de modelos especializados: deteccion de rostro (UltraFace en ONNX), puntos de referencia faciales (MediaPipe Face Landmarker en formato TFLite Task), extraccion de embeddings faciales (ArcFace en ONNX), prueba de vida pasiva (MiniFASNetV2 en PyTorch), deteccion de manipulacion documental (`tamper_net.pth`) y OCR/QR para cotejo de campos estructurados. Todo ello se orquesta mediante un servicio FastAPI con endpoints de verificacion completa, OCR, QR y analisis de manipulacion.

Su relevancia radica en que empaqueta en un solo repositorio el flujo completo de verificacion de identidad (deteccion, alineacion, comparacion biométrica, liveness activa y pasiva, y forense documental) con umbrales y variables de entorno documentadas, lo que facilita su despliegue en produccion mediante Docker o Uvicorn. El tamano del repositorio figura como 0.0 GB en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos: UltraFace (deteccion), MediaPipe Face Landmarker (landmarks), ArcFace (embeddings), MiniFASNetV2 (anti-spoofing), red de deteccion de manipulacion (`tamper_net.pth`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se sirven pesos ONNX y PyTorch sin cuantizacion documentada) |
| Idiomas soportados | vietnamita (`vi`) e ingles (`en`) segun la model card |
| Licencia | MIT |
| Formato de pesos | ONNX (`version-RFB-640.onnx`, `recognition.onnx`), TFLite Task (`face_landmarker.task`), PyTorch (`.pth`) y JSON de calibracion |

## Arquitectura y entrenamiento

El pipeline combina cinco componentes de vision por computador. La deteccion facial usa UltraFace (`version-RFB-640.onnx`) con entrada fija de 480x640; la alineacion se realiza con MediaPipe Face Landmarker (5 puntos, `face_landmarker.task`), que ademas aporta senales de orientacion de cabeza y parpadeo. La verificacion biométrica emplea ArcFace (`recognition.onnx`) sobre recortes alineados de 112x112, extrayendo embeddings normalizados en L2 y puntuando pares mediante similitud coseno.

La prueba de vida pasiva se apoya en MiniFASNetV2 (`2.7_80x80_MiniFASNetV2.pth`), clasificador de tres clases (real frente a impresion/replay) sobre recortes de 80x80 a escala 2.7x de la caja facial en espacio BGR [0, 255], con una compuerta de nitidez por varianza laplaciana (umbral `AI_FAS_BLUR_GATE=25.0`). La liveness activa impone un reto de pose de cabeza (recta, giro izquierda, giro derecha), rechazo de fotogramas estaticos y deteccion opcional de parpadeo. La deteccion de manipulacion documental combina `tamper_net.pth` con senales forenses de imagen y metadatos de calibracion (`tamper_calibration.json`). El OCR usa RapidOCR con PaddleOCR como respaldo, y el cotejo de campos se hace contra el QR del reverso del CCCD.

No se documenta en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento (los modelos son preentrenados de terceros); tampoco se indica si hubo RLHF/DPO, algo no aplicable a modelos de clasificacion de imagen.

## Capacidades

- Deteccion de rostro en imagenes de documento y selfies con UltraFace.
- Alineacion facial mediante 5 puntos clave y senales de pose de cabeza y parpadeo (MediaPipe).
- Comparacion biométrica rostro-selfie frente a rostro-documento con puntuacion coseno y estados `MATCH`, `PARTIAL` y `NO_MATCH`.
- Prueba de vida pasiva con MiniFASNetV2 (clases real, impresion y replay) y compuerta de desenfoque.
- Prueba de vida activa con retos de pose de cabeza y rechazo de fotogramas estaticos.
- OCR de documentos (RapidOCR/PaddleOCR) y decodificacion de QR de CCCD vietnamita con cotejo estricto de campos (`document_number`, nombre completo, fecha de nacimiento).
- Deteccion de manipulacion documental con `tamper_net.pth` y senales forenses.
- Servicio HTTP FastAPI con endpoints `/ocr/extract`, `/qr/extract`, `/verify/`, `/tamper/analyze`, `/tamper/healthz` y `/healthz`.
- Soporte de despliegue en Docker y ejecucion local con Uvicorn.

## Casos de uso

- **Onboarding bancario digital**: verificacion de la identidad del cliente mediante `/verify/`, combinando OCR del CCCD, cotejo con el QR del reverso, comparacion biométrica y liveness activa en un unico flujo.
- **Alta de clientes en fintech**: uso del endpoint `/ocr/extract` y `/qr/extract` para extraer y validar campos estructurados del documento, con rechazo automatico si el `document_number` de OCR y QR no coincide (`AI_QR_STRICT=true`).
- **Control de acceso fisico**: servicio FastAPI desplegado en una intranet que valida documento y selfie en el punto de entrada; los umbrales `AI_MATCH_SCORE` y `AI_PARTIAL_SCORE` permiten ajustar la sensibilidad del control.
- **Deteccion de fraude documental**: uso del endpoint `/tamper/analyze` en modo asesor (`AI_TAMPER_ADVISORY=true`) para marcar documentos manipulados y revisarlos manualmente antes de decidir.
- **Cumplimiento regulatorio en remoto**: analisis de liveness pasiva y activa (retos de pose y parpadeo) para emitir evidencias de que la persona que se enrola esta fisicamente presente.
- **Procesos de KYC en ventanilla**: integracion del servicio en una aplicacion de empleado que muestra el resultado de `/verify/` y las puntuaciones de cada etapa para auditoria.
- **Analisis retrospectivo de casos**: uso de los servicios `FaceService`, `OCRService` y `TamperService` sobre imagenes ya almacenadas para reevaluar expedientes con nuevos umbrales.

## Benchmarks y rendimiento

La model card incluye una seccion parcial de evaluacion:

| Benchmark | Metrica | Valor |
|---|---|---|
| LFW View 1 (verificacion facial) | AUC | 0,9918 |
| LFW View 1 (verificacion facial) | EER | 0,0200 (umbral 0,1600) |

El resto de resultados (liveness, tamper, OCR) no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los modelos son pequenos y la libreria principal es `onnxruntime`, ademas de `torch` en CPU segun las instrucciones de instalacion.
- GPU recomendadas: no disponible. No se especifican GPU; la instalacion documentada usa `torch` para CPU.
- Cabe en GPU consumer: es esperable que si dado el reducido tamano de los modelos, pero no esta documentado en la informacion proporcionada.
- Opciones de despliegue: Docker (`docker build -t idverification-ai .` y `docker run -p 8001:8001`) y ejecucion local con Uvicorn (`uvicorn app.main:app --host 0.0.0.0 --port 8001`), ademas de `snapshot_download` de `huggingface_hub`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El pipeline esta disenado especificamente para el documento vietnamita CCCD/CMND; no hay evidencia de soporte para documentos de otros paises.
- El OCR depende de RapidOCR o PaddleOCR y el cotejo con QR asume el formato del reverso del CCCD; documentos sin QR o con otro formato pueden fallar y, con `AI_QR_STRICT=true`, provocar rechazo.
- Los umbrales por defecto de similitud coseno (`0.30` para `MATCH`, `0.20` para `PARTIAL` en produccion) son valores por defecto no calibrados para dominios distintos; deben ajustarse con datos propios.
- La compuerta de desenfoque (`AI_FAS_BLUR_GATE=25.0`) puede rechazar imagenes validas de baja calidad o con condiciones de iluminacion deficientes.
- `AI_TAMPER_ADVISORY=true` devuelve marcas de manipulacion sin rechazo automatico; requiere revision humana para evitar falsos negativos.
- No se documentan sesgos, riesgo de alucinacion ni cobertura multilingue; los modelos son de vision y clasificacion, no generativos.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con aviso de copyright; aun asi, conviene revisar las licencias de los pesos subyacentes (UltraFace, MediaPipe, ArcFace, MiniFASNet) antes de un despliegue comercial.
- El repositorio figura con 0 descargas y 0 likes en la fecha consultada, lo que sugiere ausencia de validacion externa; se recomienda evaluar en datos propios antes de produccion.
- No se especifica el tamano del repositorio (0.0 GB) ni los parametros exactos de cada componente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phamkhavy/idverification-ai
- Paper o documentacion adicional: no disponible en la informacion proporcionada.
