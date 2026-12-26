# phamkhavy/idverification-ai

## Resumen

`phamkhavy/idverification-ai` es un repositorio publicado en Hugging Face que contiene un servicio FastAPI de eKYC (verificación de identidad digital) y no un modelo de lenguaje o de visión único empaquetado. El autor, phamkhavy, expone un pipeline completo que combina OCR de documentos de identidad, decodificación de códigos QR de tarjetas de ciudadanía vietnamita (CCCD/CC), detección y reconocimiento facial, y detección de vivacidad activa y pasiva. El problema que resuelve es el de la verificación remota de identidad en onboarding digital, un caso de uso regulado en la mayoría de jurisdicciones.

El componente técnico más relevante es el motor de vivacidad pasiva basado en MiniFASNetV2 (checkpoint `2.7_80x80_MiniFASNetV2.pth`, tres clases, con índice 1 como cara real y 0/2 como ataque de impresión o replay), complementado con detección facial UltraFace (`version-RFB-640.onnx`, entrada fija 480x640), landmarks de MediaPipe y reconocimiento con ArcFace (`recognition.onnx`). La vivacidad activa emplea un reto de pose de cabeza (tramo recto, giro izquierda, giro derecha) con detección de parpadeo mediante blendshapes y rechazo de fotogramas estáticos.

El repositorio se publica bajo el tag `onnx` y ocupa 0.0 GB según los metadatos de la plataforma, lo que indica que el contenido descargable está vacío o no se ha subido a Hugging Face: los pesos y el código se describen en la model card pero no están disponibles desde el Hub. No figura información de licencia, idiomas soportados ni número de parámetros. Su interés radica en documentar un diseño de eKYC concreto, con la precisión de detalle necesaria para replicarlo o auditarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Servicio FastAPI que orquesta varios modelos: MiniFASNetV2 (CNN de clasificación de vivacidad), UltraFace/RFB-640 (detección facial), MediaPipe FaceMesh/Blaze (landmarks y blendshapes), ArcFace (reconocimiento facial), RapidOCR con fallback a PaddleOCR (OCR), OpenCV / pyzbar (decodificación QR) |
| Parámetros totales | No disponible (la model card no reporta el conteo de parámetros de los modelos empaquetados) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; la entrada son imágenes y flujos de vídeo en endpoints HTTP) |
| Tipos de cuantización | No disponible (los artefactos citados son ONNX `version-RFB-640.onnx`, `recognition.onnx` y el checkpoint PyTorch `2.7_80x80_MiniFASNetV2.pth`) |
| Idiomas soportados | No disponibles (el OCR se valida con campos de CCCD vietnamita; el autor no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (UltraFace y ArcFace), PyTorch `.pth` (MiniFASNetV2) |

## Arquitectura y entrenamiento

El repositorio no describe un modelo entrenado por el autor, sino una arquitectura de servicios compuesta por varios modelos preentrenados de terceros orquestados mediante FastAPI. La estructura del proyecto separa `app/routers/` (endpoints HTTP), `app/services/` (lógica de OCR, rostro, vivacidad y verificación) y `app/main.py` (arranque Uvicorn). Las inferencias pesadas se ejecutan en un threadpool para mantener la responsividad de los endpoints, y todas las imágenes se rotan según EXIF al cargarse, de modo que funcionan las fotos tomadas directamente con un móvil.

La vivacidad pasiva carga MiniFASNetV2 y clasifica un recorte facial de 80x80 expandido un factor 2.7 alrededor de la caja detectada. El detalle de implementación crítico documentado por el autor es que el recorte se alimenta en BGR dentro del rango [0, 255]: la función de preprocesado de referencia omite deliberadamente la normalización habitual `/255`, y aplicar esa normalización hace que todas las caras genuinas obtengan puntuación de ataque. El servicio permite activar test-time augmentation promediando el veredicto con un volteo horizontal (`AI_FAS_TTA`) y aplica una compuerta de nitidez basada en la varianza del laplaciano (`AI_FAS_BLUR_GATE`, umbral 25.0) antes de emitir un veredicto de spoof. Si torch o el checkpoint no están disponibles, cae al chequeo de blur por varianza del laplaciano.

No se documentan datos de entrenamiento, número de tokens ni proceso de ajuste (RLHF/DPO) porque ninguno de los modelos se entrena en este proyecto. Tampoco se describe una innovación algorítmica propia: las innovaciones son de integración (cruce QR contra OCR, doble modo de vivacidad, configuración por variables de entorno).

## Capacidades

- OCR de documentos de identidad: endpoint `POST /ocr/extract` con imagen y salida de líneas OCR, texto completo y `document_number`.
- Extracción de código QR de tarjetas CCCD/CC: endpoint `POST /qr/extract` con payload crudo, campos parseados y lector utilizado (OpenCV con fallback a pyzbar).
- Cruce de consistencia entre QR y OCR: verificación de que el número de documento del QR aparece en el texto OCR (`AI_QR_STRICT`), con opción de exigir coincidencia de nombre completo (`AI_QR_STRICT_NAME`).
- Detección facial: UltraFace con entrada fija 480x640, más landmarks y blendshapes de MediaPipe.
- Reconocimiento y comparación de rostros: ArcFace sobre los recortes faciales detectados.
- Vivacidad pasiva anti-spoofing: MiniFASNetV2 con tres clases (real frente a impresión o replay en pantalla), medido sobre textura.
- Vivacidad activa con reto de pose: comprueba pose recta, giro a la izquierda y giro a la derecha mediante yaw, más rechazo de fotogramas casi idénticos (`AI_ACTIVE_STATIC_CHECK`) y señal de parpadeo opcional (`AI_ACTIVE_REQUIRE_BLINK`).
- Verificación integral: `POST /verify/` multiparte con `front`, `back` opcional y `selfie` opcional, devolviendo resultado de verificación, bloque `qr` y `qr_consistency`.
- Endpoint de salud `GET /healthz`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Onboarding bancario con captura de DNI o CCCD: el servicio recibe la foto del anverso y extrae texto y número de documento por OCR, de modo que el alta en el sistema puede cotejar esos campos con los datos introducidos por el usuario sin intervención manual.
- Verificación de identidad con anverso y reverso: `POST /verify/` acepta `front`, `back` y `selfie` en una sola llamada y combina OCR, comparación facial y cruce QR-OCR, lo que permite depositar antifraude documental en el mismo flujo de alta.
- Detección de documentos manipulados por inconsistencia QR-OCR: la extracción del QR del reverso de la CCCD y el cruce de su número de documento y nombre contra el texto OCR actúan como señal de manipulación; es relevante para sectores regulados que deben auditar la autenticidad documental.
- Control de acceso con reto de cabeza: el módulo de vivacidad activa pide pose recta, giro izquierda y giro derecha, y opcionalmente parpadeo, adecuado para sesiones de verificación en vivo desde la cámara de un móvil.
- Rechazo de ataques de presentación pasiva: MiniFASNetV2 clasifica un recorte 80x80 expandido 2.7 veces y distingue una cara viva de una impresión o de la reproducción de una pantalla, lo que permite bloquear intentos de suplantación con fotos.
- Rechazo de replay estático en flujos asistidos por vídeo: el rechazo de fotogramas casi idénticos por diferencia media en escala de grises (`AI_ACTIVE_STATIC_DIFF`, 1.5) detecta vídeos congelados o fotos presentadas ante la cámara durante el reto de pose.
- Auditoría y trazabilidad de verificaciones: el responsable del backend persiste los datos del QR decodificado en la tabla `VerificationQr` (una fila por verificación) para poder auditar el resultado independientemente del JSON crudo del servicio de IA.
- Pruebas de integración de eKYC: el proyecto incluye `tests/fixtures/cccd_back_qr.png`, un generador de fixtures (`tests/make_qr_fixture.py`) y pruebas unitarias (`tests/test_qr_service.py`, `tests/test_liveness.py`), útiles para montar una batería de regresión antes de desplegar cambios en el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no reporta el tamaño de los pesos; con los modelos citados (MiniFASNetV2 sobre recorte 80x80, UltraFace 480x640, ArcFace y MediaPipe) el consumo debería ser de cientos de megabytes, pero el autor no lo confirma.
- GPU recomendada: no disponible. El servicio admite `AI_FAS_DEVICE` con valores `auto`, `cpu` o `cuda`, de modo que puede funcionar íntegramente en CPU.
- Cabe en GPU de consumo: no confirmado. Al declarar soporte `cpu` explícito, la ausencia de GPU no bloquea el despliegue.
- Opciones de despliegue: Uvicorn con FastAPI (`uvicorn app.main:app --host 127.0.0.1 --port 8001 --reload`); los artefactos de los modelos son ONNX y PyTorch, por lo que pueden servirse con ONNX Runtime o PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican al caso de uso.
- Latencia y throughput: no disponibles. El autor menciona únicamente que las inferencias pesadas se ejecutan en un threadpool para mantener la responsividad de los endpoints, sin cifras.

## Comparativa con modelos similares

| Aspecto | phamkhavy/idverification-ai | Modelos de OCR de documentos genéricos | Kits comerciales de eKYC (p. ej. proveedores de verificación de identidad) |
|---|---|---|---|
| Tipo de artefacto | Servicio FastAPI contenedor de varios modelos ONNX/PyTorch | Modelo único de OCR o VLM de documentos | API gestionada y SDK |
| Licencia | no disponible | No disponible en este análisis | Propietaria |
| Idiomas | no disponibles (validado con CCCD vietnamita) | Habitualmente multilingüe | Variable por proveedor |
| Contexto de entrada | Imágenes y flujos de vídeo vía HTTP | Imagen de documento | Imagen y vídeo de cámara |
| Vivacidad | Pasiva (MiniFASNetV2) y activa (pose + parpadeo) | No suele incluir | Sí, con detección de máscaras 3D en productos avanzados |
| Despliegue | Autogestionado, requisitos de VRAM no documentados | Autogestionado | Cloud gestionado |

No se dispone de comparativas numéricas frente a modelos o servicios concretos: no hay datos de benchmarks ni de parámetros en la información proporcionada.

## Limitaciones y advertencias

- La model card declara que MiniFASNetV2 es un chequeo de textura: distingue una cara viva de una foto impresa o de una reproducción en pantalla, pero no detecta una máscara 3D ni un maniquí, y no puede detectar un vídeo reproducido.
- El preprocesado del recorte facial es sensible a la normalización: el rango debe ser BGR en [0, 255]; escalar a [0, 1] hace que todas las caras genuinas puntúen como spoof. Cualquier refactor del pipeline debe preservar esto, tal como protege la prueba de regresión incluida.
- El umbral de nitidez `AI_FAS_BLUR_GATE` (varianza del laplaciano 25.0) está fijado por defecto y el autor recomienda calibrarlo con imágenes reales del despliegue; por debajo del umbral el servicio devuelve `LOW_QUALITY`/`RETRY` en lugar de veredicto de spoof.
- La compuerta de calidad solo se ejecuta cuando el motor MiniFASNet está disponible; si torch o el checkpoint faltan, la vivacidad pasiva se reduce al chequeo de blur por laplaciano.
- El cruce QR contra OCR es una señal de manipulación, no una prueba criptográfica: el QR impreso puede copiarse.
- La selfie debe contener exactamente un rostro; las imágenes con varios rostros se rechazan.
- La licencia no está declarada en los metadatos ni en la model card: no se puede asumir autorización para uso comercial, redistribución de los pesos ni reutilización de los modelos de terceros integrados (UltraFace, MiniFASNetV2, ArcFace, RapidOCR/PaddleOCR, MediaPipe), cuyas licencias propias no se detallan.
- El repositorio en Hugging Face ocupa 0.0 GB y registra 0 descargas y 0 likes: los artefactos descritos en la model card no están disponibles para descarga desde el Hub, por lo que el servicio no es reproducible sin obtener los checkpoints por otras vías.
- No se documenta validación de sesgos, tasas de falsos positivos y falsos negativos ni evaluación sobre poblaciones demográficas; en eKYC estos datos son imprescindibles antes de producción.
- No se documenta cumplimiento normativo (GDPR, eIDAS, regulación local de protección de datos y biometría) ni medidas de cifrado de imágenes biométricas.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/phamkhavy/idverification-ai
- Repositorio de código: no disponible (la model card describe la estructura `app/main.py`, `app/routers/`, `app/services/`, pero no se proporciona URL de GitHub ni de otro host)
- Paper: no disponible
- Blog o demo: no disponible
- Modelos base referenciados en la model card (sin URLs): MiniFASNetV2 (`2.7_80x80_MiniFASNetV2.pth`), UltraFace (`models/version-RFB-640.onnx`), ArcFace (`models/recognition.onnx`), MediaPipe, RapidOCR, PaddleOCR (fallback), OpenCV, pyzbar
