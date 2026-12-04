# Wolala/picoet-mouth-models

## Resumen

PicoET-Enhance Whole-Mouth Models es un paquete de modelos ONNX preentrenados para el seguimiento facial de la boca (mouth tracking) en el software PC Studio del proyecto PicoET-Enhance, orientado a las camaras infrarrojas de la boca de los visores PICO 4 Pro y PICO 4 Enterprise. Lo desarrolla Wolala y se publica en Hugging Face bajo una licencia derivada de DINOv3. No es un modelo de lenguaje: es un modelo de vision por computador especializado en estimar parametros de expresion facial a partir de imagenes de la camara IR interna del visor.

El modelo por defecto, `mouth50-lite-v2`, emplea una arquitectura ConvNeXt-Femto sin BatchNorm a resolucion 256x256, con embeddings de 384 dimensiones y 50 canales de salida correspondientes a las Unified Expressions (unified expressions) del estandar de tracking facial de VRChat. El paquete incluye un fichero ONNX de 22,04 MB, un JSON de metadatos de 115 KB y el texto de licencia.

Su relevancia practica esta en la latencia: aproximadamente 1,2 ms por fotograma en una RTX 4070 Ti SUPER con DirectML y unos 8,1 ms por fotograma en CPU x86 de 4 hilos (mas de 100 fps), lo que permite tracking facial en tiempo real dentro de VRChat mediante VRCFT sin depender de GPU dedicada. Ademas, soporta calibracion personal guiada de 24 canales mediante `FeatureHead` v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Femto sin BatchNorm (Zero-BatchNorm), entrada 256x256 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | dinov3-license (pesos); backbone Apache-2.0 / MIT |
| Formato de pesos | ONNX (FP32) + JSON de metadatos |

## Arquitectura y entrenamiento

La red es una ConvNeXt-Femto adaptada con eliminacion de capas BatchNorm (Zero-BatchNorm), lo que reduce la dependencia de estadisticas de lote en inferencia y facilita el despliegue en tiempo real. Produce un embedding de 384 dimensiones que se proyecta a 50 canales de Unified Expressions, el esquema de parametros faciales empleado por VRChat y VRCFT. El modelo se exporta a ONNX en FP32 para ejecucion con DirectML en Windows.

Los pesos se obtuvieron por destilacion (distillation) a partir de profesores basados en DINOv3, segun indica la model card. No se detalla el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste fino supervisado adicionales. El paquete incluye un `FeatureHead` v2 que habilita calibracion personal de 24 canales en PC Studio.

## Capacidades

- Estimacion de parametros de boca en tiempo real a partir de la camara IR interna de PICO 4 Pro y PICO 4 Enterprise.
- Salida de 50 canales de Unified Expressions compatibles con VRChat y VRCFT.
- Embeddings de 384 dimensiones reutilizables por cabezas de calibracion.
- Calibracion personal guiada de 24 canales mediante `FeatureHead` v2.
- Inferencia en CPU x86 (mas de 100 fps con 4 hilos) y en GPU via DirectML.
- Verificacion de integridad mediante checksums SHA-256 publicados.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues.

## Casos de uso

- Tracking facial en VRChat con PICO 4 Pro: el modelo consume los fotogramas de la camara IR de la boca y emite los 50 canales de expresion que VRCFT traduce a blendshapes del avatar, con latencia de 1,2 ms en GPU.
- Uso en equipos sin GPU dedicada: con 8,1 ms por fotograma en CPU de 4 hilos, permite tracking a mas de 100 fps en portatiles o equipos integrados.
- Integracion en PC Studio: el modelo se descarga y verifica automaticamente desde la pestana Tracking al aceptar la licencia, lo que simplifica el despliegue para usuarios finales.
- Calibracion personal de usuario: el flujo de 24 canales con `FeatureHead` v2 ajusta las respuestas del modelo a la morfologia facial concreta del usuario, mejorando la precision percibida.
- Desarrollo de modulos de tracking alternativos: al ser ONNX, puede cargarse desde Python (onnxruntime), C# o C++ en pipelines propios de captura y animacion.
- Investigacion en animacion facial: sirve como extractor de features faciales ligeros para experimentos de retargeting o analisis de expresion en entornos de realidad virtual.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Latencia por fotograma | ~1,2 ms | RTX 4070 Ti SUPER, DirectML |
| Latencia por fotograma | ~8,1 ms (>100 fps) | CPU x86, 4 hilos |
| Tamano del modelo | 22,04 MB | ONNX FP32 |
| Dimension de embedding | 384 | - |
| Canales de salida | 50 | Unified Expressions |

No se han publicado resultados de benchmarks de precision (error de reconstruccion, correlacion con ground truth, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el fichero ONNX de 22 MB en FP32 sugiere un consumo de memoria muy bajo, compatible con cualquier GPU con unos cientos de MB libres.
- GPU recomendadas: RTX 4070 Ti SUPER (referencia medida); cualquier GPU compatible con DirectML deberia funcionar.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna; el modelo tambien funciona en CPU.
- Opciones de despliegue: ONNX Runtime con DirectML (Windows), ONNX Runtime en CPU, integracion nativa en PC Studio.
- Latencia y throughput: ~1,2 ms/fotograma en GPU y ~8,1 ms/fotograma en CPU de 4 hilos, segun la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PicoET-Enhance Whole-Mouth (mouth50-lite-v2) | ConvNeXt-Femto ONNX | no disponible | no aplica | dinov3-license | Hugging Face |
| MediaPipe Face Landmarker | Grafo de modelos ligeros | no disponible | no aplica | Apache-2.0 | Google |
| OpenSeeFace | CNN de landmarks | no disponible | no aplica | BSD | GitHub |

No se dispone de datos comparativos de precision entre estos modelos en la informacion proporcionada; la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en tracking de boca; no realiza tracking ocular, de cabeza ni de cuerpo.
- Entrenado para las camaras IR de PICO 4 Pro y PICO 4 Enterprise; su uso con otro hardware no esta validado.
- No se documentan sesgos, tasas de alucinacion ni metricas de error; la evaluacion cualitativa queda a cargo del usuario.
- La licencia de los pesos es `dinov3-license`, distinta de la del backbone (Apache-2.0 / MIT); es necesario revisar `LICENSE-DINOV3.md` antes de un uso comercial o de redistribucion.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el pipeline no esta declarado; la madurez del proyecto es baja.
- Requiere emparejar el `.onnx` con su `.json` en la misma carpeta para la importacion manual.
- No hay garantias de soporte ni hoja de ruta publicada en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wolala/picoet-mouth-models
- Repositorio del proyecto PicoET-Enhance: https://github.com/WolalaQAQ/PicoET-Enhance
- Licencia DINOv3: https://huggingface.co/Wolala/picoet-mouth-models/blob/main/LICENSE-DINOV3.md
