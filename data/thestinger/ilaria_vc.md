# TheStinger/Ilaria_VC

## Resumen

Ilaria VC es una aplicación de escritorio independiente de conversión de voz en tiempo real basada en RVC (Real-time Voice Changer). La publica el usuario TheStinger en Hugging Face y se distribuye como paquetes binarios precompilados para Windows y Linux, con aceleración mediante CUDA, ROCm y ONNX DirectML, procesado de audio DSP y una interfaz nativa construida con PySide6. No es un modelo de lenguaje ni una red neuronal aislada: el repositorio empaqueta el motor de inferencia RVC, los pesos y el software de escritorio necesario para transformar la voz del micrófono en la voz objetivo con baja latencia.

El problema que resuelve es la conversión de voz en directo para streaming, grabación y comunicaciones (Discord, OBS), sin requerir Python ni dependencias externas en el equipo del usuario. La versión documentada es la 2.0.0 BETA (revisiones 1 a 5), con mejoras centradas en la calidad del streaming en DirectML, el bypass transparente, la estabilidad de WASAPI y el pulido de la interfaz.

El repositorio ocupa 11,2 GB e incluye los binarios de todas las plataformas, los modelos de voz en formato `.pth` con sus índices `.index` y los recursos de la interfaz. La licencia declarada es "other" con nombre "incu", enlazada al propio repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC (Real-time Voice Changer) sobre HuBERT y RMVPE para extracción de características y estimación de tono; motor de inferencia con CUDA, ROCm u ONNX DirectML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos `.pth` y `.index`; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | other (license_name: incu, license_link al repositorio) |
| Formato de pesos | `.pth` y `.index` (formato nativo de RVC) |
| Pipeline | audio-to-audio |
| Plataformas | Windows (NVIDIA, AMD, Intel) y Linux (NVIDIA, AMD, Intel) |
| Aceleración | CUDA, ROCm, ONNX DirectML, CPU PyTorch |
| Interfaz | PySide6 (nativa de escritorio) |
| Frecuencia de muestreo | 48000 Hz (configuración de salida documentada) |
| Tamaño del repositorio | 11,2 GB |

## Arquitectura y entrenamiento

Ilaria VC no es un modelo entrenado desde cero, sino un pipeline de conversión de voz RVC. El flujo típico combina un extractor de características HuBERT para representar el contenido fonético, un estimador de tono RMVPE para la F0 y un decoder generativo que sintetiza el audio objetivo a partir de las características y del timbre de referencia. El paquete añade procesado DSP (resampling con overlap-save de 20 ms, seam healing de 10 ms, SOLA para transiciones, excitación SmartSine con rampa UV de 2 ms y acumulación de fase en `float64`) y una capa de E/S de audio sobre WASAPI, ASIO, PipeWire y PulseAudio.

No se documentan en la información disponible el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (no procede en un modelo de audio de este tipo). Las innovaciones técnicas destacadas en la model card son de ingeniería de inferencia y de audio: alineación de contexto completo para HuBERT/RMVPE, bypass transparente que evita el preprocesado de entrada, resampling con estado cuando las frecuencias de entrada y salida difieren (44,1 kHz a 48 kHz) y reasignación limpia de ring buffers ante fallback de WASAPI Exclusive a Shared.

## Capacidades

- Conversión de voz en tiempo real (audio-to-audio) con baja latencia.
- Aceleración por GPU en Windows y Linux con CUDA, ROCm y ONNX DirectML; también funciona en CPU con PyTorch.
- Importación de modelos de voz `.pth` y `.index`, incluida la importación desde otros voice changers externos.
- Bypass transparente (passthrough) que desactiva Sup 1, Sup 2, HPF e Input Pitch.
- Calibración automática de latencia y detección automática de tono.
- Efectos de audio y presets con transiciones; gestión de sonidos de fondo.
- Creación de micrófono virtual PipeWire/PulseAudio en Linux para Discord y OBS.
- Actualización integrada en la aplicación (Update -> Check for Updates).
- Tema oscuro, claro y modo Sakura con pétalos animados.
- Reloj de pantalla bajo demanda sincronizado con la tasa de refresco del monitor y con limitación por carga para no competir con la inferencia de audio.

## Casos de uso

- Streaming en directo con voz modificada: el usuario selecciona el micrófono como entrada y un dispositivo virtual (Virtual Audio Cable en Windows, micrófono virtual PipeWire/PulseAudio en Linux) como salida a 48000 Hz, de modo que OBS o el software de streaming reciben la voz convertida sin necesidad de configurar rutas adicionales.
- Comunicaciones en Discord y juegos: el micrófono virtual generado en un clic permite enrutar la voz convertida a cualquier aplicación de chat de voz; la aceleración DirectML o CUDA mantiene la latencia lo bastante baja para conversación en tiempo real.
- Grabación de voz para doblaje y contenido: el modo de voz en directo con presets y efectos permite grabar tomas con un timbre consistente sin editar manualmente cada clip.
- Producción musical y demos: los efectos de audio, la detección automática de tono y la calibración de latencia facilitan usar la voz convertida sobre pistas o en sesiones de grabación.
- Despliegue en equipos sin GPU NVIDIA: las builds para AMD e Intel usan ONNX DirectML y PyTorch en CPU, lo que permite usar el conversor en portátiles y equipos con gráficos integrados.
- Automatización de pruebas de audio en Linux: la build de Linux con script de instalación y arranque (`install_linux.sh`, `start_ilaria_vc.sh`) permite montar el conversor en una máquina de pruebas o en un entorno de streaming dedicado.
- Accesibilidad y anonimización de voz: la conversión en tiempo real puede usarse para cambiar el timbre en llamadas o grabaciones donde no se quiera exponer la voz original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no documenta requisitos mínimos de VRAM por modelo de voz.
- GPU recomendadas: NVIDIA con CUDA (build con PyTorch CUDA y CUDA Graphs), AMD con ROCm o DirectML, Intel con DirectML; también es posible ejecutar en CPU con PyTorch.
- Cabe en GPU de consumo: sí, las builds están orientadas a equipos de escritorio con GPU NVIDIA, AMD o Intel; no se especifican modelos concretos (RTX 4090, A100, etc.) en la documentación disponible.
- Opciones de despliegue: aplicación de escritorio independiente para Windows y Linux; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no procede para un modelo de audio RVC).
- Latencia y throughput: no se publican cifras; la aplicación incluye calibración automática de latencia y un visualizador de retardo en las herramientas de Live Voice.
- Almacenamiento: el repositorio completo ocupa 11,2 GB; el paquete de cada plataforma se descarga por separado.

## Comparativa con modelos similares

| Modelo | Tipo | Plataformas | Aceleración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ilaria VC | Aplicación RVC de conversión de voz en tiempo real | Windows y Linux | CUDA, ROCm, DirectML, CPU | other (incu) | Hugging Face, paquetes binarios |
| RVC (proyecto base) | Framework de conversión de voz | Multiplataforma vía Python | CUDA, CPU | MIT (según el proyecto original) | GitHub |
| w-okada voice changer | Aplicación RVC en tiempo real | Windows | CUDA, DirectML | no disponible en esta búsqueda | GitHub |
| VCClient | Cliente de conversión de voz | Windows, macOS, Linux | CUDA, DirectML, CoreML | no disponible en esta búsqueda | GitHub |

No se dispone de datos de benchmarks que permitan comparar calidad de conversión entre estas alternativas.

## Limitaciones y advertencias

- La licencia es "other" con nombre "incu" y enlace al propio repositorio; no se detallan los términos de uso comercial, por lo que deben revisarse antes de cualquier despliegue en producción.
- El idioma declarado es inglés; no se documenta soporte multilingüe.
- No se publican métricas de calidad, latencia ni benchmarks; el rendimiento depende del modelo de voz `.pth` importado y del hardware.
- La versión documentada es 2.0.0 BETA, con cambios frecuentes entre revisiones (rev 1 a rev 5) y notas de versión que corrigen problemas de calidad en DirectML y de estabilidad en WASAPI.
- El repositorio es grande (11,2 GB) e incluye binarios de varias plataformas; conviene descargar solo el paquete correspondiente.
- La conversión de voz plantea riesgos de suplantación y de uso indebido; el usuario debe cumplir la normativa aplicable sobre identidad y consentimiento.
- No se documentan sesgos del modelo ni riesgos de alucinación en el sentido de modelos de lenguaje; al ser un modelo de audio, los artefactos se manifiestan como hiss, slurring o inestabilidad tras pausas, que las revisiones recientes intentan mitigar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheStinger/Ilaria_VC
- Paquete Windows NVIDIA (2.0.0 BETA rev1): https://huggingface.co/TheStinger/Ilaria_VC/resolve/main/releases/2.0.0%20BETA/Ilaria-VC-2.0.0-BETA-rev1-Windows-NVIDIA.zip?download=true
- Paquete Windows AMD/Intel (rev3): https://huggingface.co/TheStinger/Ilaria_VC/resolve/main/releases/2.0.0%20BETA/Ilaria-VC-2.0.0-BETA-rev3-Windows-AMD-Intel.zip?download=true
- Paquete Linux NVIDIA/AMD/Intel (rev4): https://huggingface.co/TheStinger/Ilaria_VC/resolve/main/releases/2.0.0%20BETA/Ilaria-VC-2.0.0-BETA-rev4-Linux-NVIDIA-AMD-Intel.zip?download=true
- Parche de actualización (rev5): https://huggingface.co/TheStinger/Ilaria_VC/resolve/main/releases/2.0.0%20BETA/Ilaria-VC-2.0.0-BETA-rev5-update.zip?download=true
- Changelog: https://huggingface.co/TheStinger/Ilaria_VC/blob/main/CHANGELOG.md
- Ko-fi del autor: https://ko-fi.com/ilariaowo
