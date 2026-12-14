# nextgenomni/ngo-media-assets

## Resumen

Reelquill Presenter Pack 2 es un paquete de modelos ONNX publicado por NextGenOmni LLC (responsable de la aplicacion Reelquill AI) que implementa la funcionalidad de "presentador": a partir de un video de una persona y una locucion de audio, regenera los labios del hablante para que parezca pronunciar esa locucion. No es un modelo entrenado desde cero, sino una exportacion y cuantizacion de redes ya existentes: el UNet de MuseTalk 1.5 (Tencent Music Entertainment Group, Lyra Lab), el VAE de `stabilityai/sd-vae-ft-mse`, el encoder de `openai/whisper-tiny` y dos redes de MediaPipe (BlazeFace y Face Landmarker).

El pack se distribuye como un unico archivo tar sin comprimir (`ngo-media-assets-v2.tar`, 1.042.657.280 bytes) y el repositorio ocupa 3,2 GB. Todos los pesos estan exportados a ONNX (opset 17) en float16 o int8, con entradas y salidas en float32. El autor declara explicitamente que no se ha reentrenado ningun modelo: solo se han convertido formatos y cuantizado pesos. Su relevancia radica en ofrecer un pipeline de lip-sync completo, autocontenido y ejecutable en local con licencias permisivas (MIT y Apache 2.0), pensado para integrarse en la aplicacion de escritorio o servidor de Reelquill AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de lip-sync: UNet de difusion (MuseTalk 1.5) + VAE (sd-vae-ft-mse) + encoder de audio Whisper tiny + detectores faciales MediaPipe (BlazeFace y Face Landmarker) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el encoder de audio procesa ventanas de log-mel a 50 caracteristicas por segundo) |
| Tipos de cuantizacion | int8 (pesos Conv, MatMul y Gemm del UNet, una escala por canal de salida, con DequantizeLinear) y float16 (resto de redes); entradas y salidas siempre en float32 |
| Idiomas soportados | no disponible (el componente de audio es Whisper tiny, multilingue, pero el pack no declara idiomas) |
| Licencia | MIT y Apache 2.0 por componente (campo `license: other`, `license_name: mit-and-apache-2.0`) |
| Formato de pesos | ONNX (opset 17) y un banco de filtros mel en float32 crudo (`mel_filters_201x80.f32`) |

## Arquitectura y entrenamiento

El pipeline combina cuatro etapas. Primero, `blaze_face.onnx` y `face_mesh.onnx` (MediaPipe, sin modificar) localizan la cara en cada fotograma y extraen 478 puntos faciales para enderezar el rostro y construir la mascara de la mitad inferior. Segundo, `vae_encoder_fp16.onnx` convierte un recorte facial de 256 x 256 en un latente, una sola vez por video de presentador durante la preparacion. Tercero, `whisper_tiny_encoder_fp16.onnx` procesa la locucion (log-mel generado con `mel_filters_201x80.f32`, 201 x 80) y produce caracteristicas de audio a 50 por segundo, apilando los estados ocultos de todas las capas tal como espera MuseTalk. Cuarto, `unet_int8.onnx` recibe el fotograma con la mitad inferior de la cara en blanco, la cara completa y las caracteristicas de audio, y genera en un solo paso el latente de la cara con la nueva boca; `vae_decoder_fp16.onnx` reconstruye el recorte de 256 x 256 que se pega de vuelta.

La innovacion tecnica del pack es de ingenieria de despliegue, no de modelado: exportacion a ONNX con el timestep fijado a 0 en el UNet, cuantizacion int8 de las capas densas y convolucionales con dequantizacion a float16 en carga, y conservacion de las escalas de Resize en float32 para no degradar la salida. No hubo reentrenamiento ni ajuste fino; los pesos proceden de commits concretos de los repositorios originales, con SHA-256 documentados en el NOTICE.

## Capacidades

- Generacion de video talking-head a partir de un video de presentador y una pista de audio de locucion (lip-sync audio-driven).
- Doblaje de video: sustituir la voz original por una narracion y regenerar la boca en consecuencia.
- Deteccion facial y extraccion de 478 landmarks por fotograma (MediaPipe Face Landmarker).
- Extraccion de caracteristicas de audio mediante el encoder de Whisper tiny (multilingue en origen, aunque el pack no declara idiomas).
- Ejecucion local en ONNX Runtime, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.
- No incluye vision generativa general ni sintesis de voz; solo animacion labial sobre video existente.

## Casos de uso

- Doblaje de videos corporativos: se graba una vez a un presentador y se regeneran los labios para cada version de idioma o guion, gracias al encoder de Whisper y al UNet de MuseTalk que sincronizan la boca con la nueva locucion.
- Formacion y e-learning: actualizar el contenido de un curso sin regrabar al formador, sustituyendo solo la pista de audio y dejando que el pipeline rehaga la animacion labial fotograma a fotograma.
- Marketing y redes sociales: generar variantes de un anuncio con distintos guiones o llamadas a la accion manteniendo el mismo presentador, reduciendo coste de produccion.
- Atencion al cliente con avatares: integrar el pack en una aplicacion que muestre un presentador virtual que pronuncia respuestas generadas por un LLM, usando el pipeline como capa de renderizado final.
- Localizacion de contenido audiovisual: doblar entrevistas o tutoriales a varios idiomas conservando la expresion facial original, con el VAE y el UNet encargados de la coherencia visual.
- Prototipado de asistentes personales: construir demos de avatares que hablan en tiempo casi real en local, sin enviar video ni audio a terceros, algo relevante por privacidad.
- Investigacion en animacion facial: usar los componentes ONNX como linea base reproducible para comparar tecnicas de lip-sync, dado que el pack documenta commits y hashes de los modelos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El pack pesa 3,2 GB en disco y el UNet esta cuantizado a int8 con el resto en float16, por lo que la inferencia completa deberia caber en GPUs de 6-8 GB de VRAM; el dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles. Al ser modelos ONNX, pueden ejecutarse en GPU NVIDIA via ONNX Runtime con CUDA o en CPU, aunque el rendimiento en CPU no esta documentado.
- Compatibilidad con GPU de consumo: previsiblemente si en tarjetas de gama media con 6-8 GB, pero no hay cifras oficiales.
- Opciones de despliegue: ONNX Runtime (unica libreria declarada, `library_name: onnx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles. El UNet genera la boca en un solo paso por fotograma, lo que sugiere inferencia por fotograma, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reelquill Presenter Pack 2 | Pipeline ONNX de lip-sync (MuseTalk + VAE + Whisper tiny + MediaPipe) | no disponible | no aplica | MIT y Apache 2.0 | Hugging Face, tar de 1,04 GB |
| TMElyralab/MuseTalk | Modelo original de lip-sync (PyTorch) | no disponible | no aplica | MIT (segun el pack) | Hugging Face |
| stabilityai/sd-vae-ft-mse | VAE de difusion (componente) | no disponible | no aplica | MIT | Hugging Face |
| openai/whisper-tiny | Encoder de audio (componente) | no disponible | ventana de 30 s en origen | MIT / Apache 2.0 | Hugging Face |

El pack no es comparable en rendimiento con los originales porque no publica metricas; su ventaja es la portabilidad ONNX y la cuantizacion int8, y su desventaja es que hereda las limitaciones de MuseTalk 1.5 sin mejoras de calidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- Riesgo de artefactos visuales en la zona de la boca, propios de los modelos de lip-sync, especialmente con poses laterales, oclusiones o iluminacion adversa; no hay evaluaciones publicadas que lo cuantifiquen.
- Dependencia de la deteccion facial: si BlazeFace o Face Landmarker fallan en un fotograma, el pipeline no puede reconstruir la boca correctamente.
- El UNet cuantizado a int8 puede introducir perdida de calidad frente al modelo original en PyTorch; el autor no publica comparativas.
- Uso de la imagen de personas: el propio autor advierte de que solo debe usarse con personas que hayan dado su consentimiento o con presentadores generados por IA; existe riesgo de deepfake y de suplantacion.
- Restricciones de licencia: cada archivo mantiene su licencia (MIT o Apache 2.0); es obligatorio conservar `NOTICE`, `LICENSE-MIT` y `LICENSE-Apache-2.0` junto a los modelos. El campo de Hugging Face figura como `license: other` con nombre `mit-and-apache-2.0`, por lo que conviene revisar el NOTICE antes de uso comercial.
- El pack se distribuye como tar sin comprimir de 1,04 GB dentro de un repositorio de 3,2 GB; el espacio en disco debe tenerse en cuenta.
- Idiomas soportados no declarados; aunque Whisper tiny es multilingue, el pipeline no documenta que idiomas funcionan bien.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria significativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nextgenomni/ngo-media-assets
- Aviso de licencias del pack: https://huggingface.co/nextgenomni/ngo-media-assets/blob/main/NOTICE-pack-v2.txt
- Aplicacion Reelquill AI: https://reelquillai.nextgenomni.com
- Modelo base MuseTalk: https://huggingface.co/TMElyralab/MuseTalk
- Modelo base sd-vae-ft-mse: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Modelo base Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Paper de MuseTalk (arXiv 2410.10122): https://arxiv.org/abs/2410.10122
- Paper de Whisper (arXiv 2212.04356): https://arxiv.org/abs/2212.04356
