# rawanai966/FCPE-pitch-PyTorch

## Resumen
FCPE (Fast Context-based Pitch Estimation) es un estimador neuronal de tono fundamental (F0) para audio monofónico, desarrollado por Yuxin Luo, Ruoyi Zhang, Lu-Chuan Liu, Tianyu Li y Hangyu Liu y publicado en el paper arXiv:2509.15140. El modelo resuelve el seguimiento preciso de F0 en voz cantada y hablada con un coste computacional reducido gracias a su arquitectura basada en contexto.

Este repositorio concreto de Hugging Face (rawanai966/FCPE-pitch-PyTorch) contiene exclusivamente el checkpoint original de PyTorch (`fcpe_c_v001.pt`), sin modificaciones, en su forma de entrenamiento. No está pensado para inferencia directa, sino para su carga, inspección y ajuste fino; las versiones optimizadas para inferencia (ONNX float32, float16, int8 e int4) están en un repositorio separado.

El checkpoint procede de la versión "FCPE-Previous" del repositorio upstream CNChTu/FCPE (commit `6a149c1`) y también se distribuye dentro del paquete PyPI `torchfcpe` 0.0.4. Con 10.832.592 parámetros en float32 y configuración de mel a 16 kHz, es relevante para investigadores que necesiten reproducir, modificar o reentrenar el estimador de tono con código abierto bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CFNaiveMelPE (estimador de pitch basado en contexto sobre características mel), 6 capas, 8 cabezas de atención, hidden_dims 512, conv_only activado |
| Parametros totales | 10.832.592 (10.832.953 valores float32 en el state_dict, incluyendo buffers no entrenables `cent_table` y `gaussian_blurred_cent_mask`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de análisis mel: n_fft 1024, win 1024, hop 160 a 16 kHz) |
| Tipos de cuantizacion | Checkpoint de entrenamiento en float32; cuantizaciones int8, int4 y float16 disponibles en el repositorio ONNX separado |
| Idiomas soportados | no disponibles (modelo agnóstico de idioma, orientado a voz y canto) |
| Licencia | MIT, Copyright (c) 2023 CN_ChiTu |
| Formato de pesos | PyTorch state_dict (`fcpe_c_v001.pt`, 43.363.260 bytes, SHA-256 `b9aeaeb6...b10015`) |

## Arquitectura y entrenamiento
FCPE utiliza la clase `CFNaiveMelPE`, una arquitectura basada en contexto que opera sobre representaciones mel: 128 bandas, sample rate de 16 kHz, `n_fft` de 1024, ventana de 1024, hop de 160, fmin 0 y fmax 8000 Hz. La salida tiene 360 dimensiones (`out_dims` 360) con `conv_only` activado, y el rango de F0 objetivo va de 32,7 Hz a 1975,5 Hz. El modelo tiene 6 capas y 8 cabezas de atención con dimensión oculta de 512.

El checkpoint corresponde al paso global 600.000 (`global_step` 600000) de entrenamiento. La configuración de entrenamiento viaja dentro del propio checkpoint (clave `config_dict`) y el código de entrenamiento (en `train/train_wav.py`, `train/solver_wav.py`, `train/data_loaders_wav.py`) está en el mismo repositorio MIT upstream. No se han documentado en la información disponible detalles sobre composición del dataset, número de tokens de audio ni uso de RLHF/DPO. El modelo se distribuye en float32 puro, sin normalización de pesos ni kernels fusionados, lo que facilita el ajuste fino. El checkpoint nuevo del paper (`DDSP_200k.pt`, en ChiTu/FCPE) es un modelo distinto y no se incluye aquí.

## Capacidades
- Estimación de pitch fundamental (F0) en audio monofónico, tanto voz cantada como hablada.
- Seguimiento continuo en tiempo real gracias a su diseño "Fast Context-based".
- Rango de F0 soportado entre 32,7 Hz y 1975,5 Hz (cubre desde voces masculinas graves hasta voces agudas y canto).
- Operación sobre espectrogramas mel de 16 kHz con hop de 10 ms (hop 160).
- Carga directa con `torchfcpe` 0.0.4 mediante `spawn_model`; carga estricta verificada (0 claves ausentes, 0 inesperadas).
- Ajuste fino con código de entrenamiento upstream (float32, sin cuantización).
- Companion ONNX disponible para inferencia en float32, float16, int8 estático e int4 weight-only.
- No incluye tool calling, capacidades de agentes, visión, audio de generación ni modo de razonamiento; es un regresor de pitch puro.

## Casos de uso
- **Análisis de voz cantada**: extracción de curvas de F0 a 100 Hz de tasa (hop 160 a 16 kHz) para evaluación de afinación, herramientas de entrenamiento vocal y visualizadores de pitch.
- **Corrección de afinación en producción musical**: integrado en cadenas de auto-tune donde se necesita un seguimiento rápido y con rango amplio (32,7–1975,5 Hz) incluso en pasajes agudos.
- **Síntesis y clonación de voz**: extracción de contornos F0 como entrada para modelos de TTS y conversión de voz; su naturaleza monofónica y su resolución temporal lo hacen apto para alinear con marcos vocoded.
- **Análisis prosódico de habla**: estudios lingüísticos y de entonación que requieren F0 fiable en tramos de habla continua; el modelo es agnóstico de idioma.
- **Pipeline de análisis musical**: detección de tono en instrumentos monofónicos (cuerda, viento) en aplicaciones de transcripción melódica.
- **Ajuste fino para dominio específico**: reentrenamiento sobre corpus propios (por ejemplo, canto coral o idiomas poco representados) partiendo del checkpoint de entrenamiento y del código MIT upstream.
- **Evaluación de calidad de audio**: comparación de F0 de entrada frente a F0 de una señal procesada para medir fidelidad en codecs o modelos de conversión de voz.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para este repositorio. El autor indica que las mediciones de error de pitch y las cifras de rendimiento viven en el repositorio ONNX hermano (`rawanai966/FCPE-pitch-ONNX`), no aquí.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 44 MB solo para pesos float32 (43.363.260 bytes), más activaciones de contexto; con las versiones ONNX cuantizadas baja sustancialmente.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para cargar el modelo; no requiere A100, H100 ni RTX 4090. Cualquier GPU CUDA moderna (por ejemplo, GTX 1650, T4, RTX 3060 en adelante) sirve.
- Cabe en GPU de consumo y en CPU: el checkpoint carga en CPU con `torch.load(..., map_location='cpu')`, tal como documenta el autor.
- Opciones de despliegue: `torchfcpe` 0.0.4 (PyTorch) para entrenamiento e inferencia de referencia; ONNX Runtime (float32, float16, int8, int4) para inferencia; Core ML para iOS/macOS (publicado por separado bajo la misma cuenta).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| FCPE (este checkpoint) | 10,83 M | hop 10 ms, 16 kHz, 128 bandas mel | MIT | Repo PyTorch + ONNX + Core ML |
| CREPE | no disponible en la información | no disponible | MIT (histórico) | Repositorios públicos |
| PENN / otros trackers neuronales | no disponible en la información | no disponible | no disponible | Repositorios públicos |
| DDSP_200k.pt (ChiTu/FCPE, paper) | no disponible en la información | mismo marco FCPE | CC-BY-NC-SA-4.0 (no comercial) | Hugging Face ChiTu/FCPE |

La diferencia clave frente a `DDSP_200k.pt` es la licencia: MIT en este checkpoint, que permite uso comercial; CC-BY-NC-SA-4.0 en el modelo nuevo del paper, que lo prohíbe.

## Limitaciones y advertencias
- El checkpoint no es cargable por sí solo: necesita las definiciones de módulo upstream (`CFNaiveMelPE`) que provee `torchfcpe` (o el repo GitHub en el commit `6a149c1`).
- Es forma de entrenamiento; para inferencia conviene usar las versiones ONNX.
- No se reclaman números de inferencia en este repositorio.
- Modelo monofónico: no está pensado para señales polifónicas ni mezclas musicales complejas.
- Rendimiento en idiomas o dominios fuera de la distribución de entrenamiento no está documentado en la información disponible.
- Riesgo de alucinación en términos de falsos positivos de F0 en audio no vocal (ruido, silencio), habitual en estimadores de pitch.
- Verificar la licencia MIT del repositorio upstream y conservar el aviso de copyright al redistribuir.
- La `TRAINABLE.txt` menciona "in this repository" refiriéndose al repositorio combinado anterior; los ONNX residen ahora en repo separado.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/rawanai966/FCPE-pitch-PyTorch
- Repo ONNX hermano: https://huggingface.co/rawanai966/FCPE-pitch-ONNX
- Paper FCPE (arXiv): https://arxiv.org/abs/2509.15140
- Repositorio upstream GitHub: https://github.com/CNChTu/FCPE
- Commit exacto del checkpoint: https://github.com/CNChTu/FCPE/blob/6a149c1afb1c7e7821b71869dfb31ad50c95b516/torchfcpe/assets/fcpe_c_v001.pt
- Licencia MIT upstream: https://github.com/CNChTu/FCPE/blob/main/LICENSE
- Modelo nuevo del paper (CC-BY-NC-SA-4.0): https://huggingface.co/ChiTu/FCPE
- Paquete PyPI: `torchfcpe` 0.0.4 (versión del checkpoint)
