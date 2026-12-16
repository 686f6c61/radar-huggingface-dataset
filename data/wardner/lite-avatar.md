# wardner/Lite-Avatar

## Resumen

Lite-Avatar es un paquete de modelos en formato RKNN2 para generar vídeo de un avatar digital 2D con sincronización labial (lip-sync) a partir de audio, diseñado para ejecutarse íntegramente en la NPU integrada del SoC Rockchip RK3588. Lo publica el usuario wardner en Hugging Face bajo licencia Apache 2.0 y se distribuye como una colección de ficheros `.rknn` más un conjunto de 18 avatares oficiales (y uno de ejemplo) con sus recursos asociados.

El pipeline completo cubre cuatro etapas encadenadas: extracción de características fbank, encoder Paraformer para las características de audio, un modelo de boca que convierte esas características en un vector de 32 dimensiones y un decoder por avatar que renderiza la región bucal a 256×256 píxeles. La innovación principal es que todo el cómputo se ejecuta en la NPU del RK3588 sin dependencia de PyTorch en placa, con una latencia declarada de aproximadamente 31 ms por segundo de audio.

Es relevante porque demuestra un caso de uso de IA de borde (edge AI) para avatares digitales en tiempo real sobre hardware de bajo coste, evitando GPUs dedicadas y frameworks pesados. El modelo de boca es independiente del avatar, de modo que cambiar de personaje solo requiere sustituir los ficheros del decoder del avatar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline neuronal (encoder de audio tipo Paraformer + modelo de boca + decoder de imagen) compilado a RKNN2 |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio a vídeo, no de texto) |
| Tipos de cuantización | W8A8 (modelo de boca y decoder), FP16 (encoder de audio y front-end fbank) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN2 (`.rknn`), pesos NumPy (`.npz`), recursos de imagen y vídeo (`.png`, `.mp4`, `.npy`, `.txt`, `.json`) |

## Arquitectura y entrenamiento

El paquete se compone de cuatro modelos RKNN encadenados: `fbank_spec_b160000_fp16.rknn` (front-end de espectro fbank, 1,5 MB), `enc_b168_v4_fp16.rknn` (encoder Paraformer, 336 MB), `model_1_w8a8_ah0.9999.rknn` (modelo de boca, 92 MB) y, por cada avatar, un decoder `net_decode_<档位>.rknn` que produce imágenes de 256×256 de la zona bucal. El modelo de boca transforma las características de audio en un vector de 32 dimensiones que alimenta el decoder del avatar; este último está condicionado por el avatar concreto mediante modulación AdaIN implementada en NumPy (`bs_proj.npz`) y un encoder de referencia (`net_encode.npz`) que se ejecuta solo en la fase de carga sobre 150 fotogramas.

El modelo de boca es agnóstico al avatar: un único fichero RKNN sirve para cualquier personaje, y solo el decoder y los recursos asociados cambian por avatar. El decoder admite tres niveles de resolución (256, 384 y 512, siendo 384 el predeterminado por corresponder a la resolución nativa). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Generación de vídeo de avatar 2D con sincronización labial a partir de audio.
- Inferencia completa en la NPU integrada del RK3588, sin PyTorch en placa.
- Modelo de boca independiente del avatar, reutilizable entre personajes.
- Selección de resolución de renderizado entre 256, 384 y 512 píxeles.
- Integración con el SDK `wdnai` (paquete `wdnai.avatar`) y con el panel `wdnwebui`.
- Soporte de múltiples avatares oficiales (18 en el repositorio, ampliables desde la galería LiteAvatarGallery).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling; sus capacidades se limitan al renderizado de avatares.

## Casos de uso

- Asistentes virtuales en dispositivos de borde: el pipeline se ejecuta íntegramente en la NPU del RK3588 con unos 31 ms por segundo de audio, lo que permite avatares conversacionales en tiempo real sobre placas embebidas sin GPU.
- Kioscos interactivos y señalización digital: la baja latencia y la ausencia de dependencias pesadas permiten desplegar avatares en paneles informativos o puntos de atención al público con hardware de bajo coste.
- Atención al cliente automatizada en entornos con privacidad estricta: al no requerir conexión a la nube ni GPU, el procesamiento de audio y vídeo permanece local en el dispositivo.
- Educación y formación a distancia: generación de vídeo explicativo con un avatar que sincroniza los labios con la locución grabada, usando la galería de 18 personajes disponibles.
- Creación de contenido para redes y demostraciones: el renderizado por fotogramas a partir de audio permite producir clips con un avatar 2D sin infraestructura de servidor.
- Integración en robots o dispositivos IoT con RK3588: el paquete se expone como tarjeta de cómputo en `wdnwebui` y se consume mediante `get_session("swcap_avatar_render")`, lo que facilita incorporar un rostro animado a interfaces físicas.
- Sustitución de personajes sin reentrenar: como el modelo de boca es común, cambiar de avatar solo exige sustituir el decoder y los recursos del personaje, lo que simplifica el mantenimiento de catálogos de avatares.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Modelo de boca frente a ONNX | cos 0.999995, max_abs_err 0.00135 |
| Decoder (W8A8) frente a FP32 | cos 0.99985, PSNR 45 dB (JPEG final: 44 dB en la región bucal) |
| Precisión extremo a extremo en NPU | au cos 0.9999676, mouth cos 0.9998871 |
| Latencia de inferencia | ~31 ms por segundo de audio |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores son de fidelidad numérica y latencia del propio pipeline.

## Requisitos de hardware

- SoC: Rockchip RK3588 con NPU integrada (no ocupa la tarjeta coprocesadora RK182x).
- Runtime NPU: `librknnrt.so` 2.5.0 (RKNN2), paquete del sistema `rknn2-runtime` en `/usr/lib/aarch64-linux-gnu/`.
- Driver: rknpu 0.9.8.
- SDK: `wdnai` (el renderizador está en el paquete `wdnai.avatar`).
- No hay respaldo por CPU: si falta el decoder de la resolución solicitada o falla la carga en NPU, el proceso devuelve error.
- No es compatible con `wdnai._librknn` (RKNN3 / RK182x), que falla con `Invalid model magic`.
- Tamaño del repositorio: 0,6 GB; los ficheros principales son el encoder (336 MB), el modelo de boca (92 MB) y el front-end fbank (1,5 MB), más los recursos de cada avatar.
- No se especifican GPU recomendadas ni opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI), ya que el paquete está orientado exclusivamente a la NPU del RK3588.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (avatares digitales 2D con sincronización labial en NPU de borde).

## Limitaciones y advertencias

- Requiere hardware específico: solo funciona en RK3588 con NPU y runtime RKNN2 2.5.0; no hay alternativa por CPU ni soporte para RK182x.
- Los avatares nuevos descargados de la galería oficial llegan con pesos en PyTorch (`.pt`) y deben prepararse en una máquina con torch y rknn-toolkit2 2.5.0 antes de poder usarse en la placa.
- El repositorio no incluye los ficheros `.pt`; el runtime de placa no los lee.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación, al no ser un modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los materiales de la galería de avatares descargados por separado.
- El rendimiento y la precisión declarados corresponden a las pruebas del autor; no hay benchmarks independientes publicados.
- La ausencia de respaldo por CPU implica que cualquier fallo de carga en la NPU interrumpe el servicio sin degradación controlada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wardner/Lite-Avatar
- SDK `wdnai`: https://huggingface.co/wardner/wdnai
- Galería oficial de avatares (ModelScope): https://modelscope.cn/models/HumanAIGC-Engineering/LiteAvatarGallery
