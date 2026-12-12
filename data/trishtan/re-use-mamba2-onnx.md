# trishtan/re-use-mamba2-onnx

## Resumen

RE-USE Mamba-2 ONNX es una version no oficial del modelo de mejora de voz RE-USE de NVIDIA (NemotronLabs), un sistema de speech enhancement de 9,6 millones de parametros basado en la arquitectura SEMamba. Este repositorio, publicado por el usuario independiente trishtan, convierte las 120 operaciones de escaneo selectivo de Mamba-1 del modelo original en cabezas de estilo Mamba-2, reduciendo drasticamente el numero de valores de decaimiento por paso (de 4.096 a 128) y exportando el resultado a formato ONNX para su despliegue con ONNX Runtime.

El modelo resuelve la mejora de voz (eliminacion de ruido de fondo en grabaciones de habla) procesando audio mono a 16 kHz en fragmentos fijos de 5 segundos. Su relevancia actual radica en que demuestra que es posible reformular un modelo Mamba-1 en Mamba-2 mediante reduccion de polos, fusion de canales y una breve destilacion contra el modelo original, manteniendo practicamente la misma calidad perceptual (PESQ 3,120 frente a 3,109 del original) con un consumo de memoria GPU notablemente menor (4,2 GB frente a 7,2 GB en una RTX 4070).

La arquitectura Mamba-2 resultante tiene 32 veces menos valores de decaimiento por paso, lo que la hace mas adecuada para kernels de atencion lineal fragmentados y reduce el coste de memoria. El modelo se distribuye como un grafo ONNX de 39 MiB en FP32 con 11.692 nodos, e incluye un driver en Python que gestiona el procesamiento por fragmentos con solapamiento del 50 % para audio de cualquier duracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEMamba con cabezas Mamba-2 (state space model) |
| Parametros totales | 9,6 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | fragmentos fijos de 5 s a 16 kHz (audio de cualquier duracion via chunking con 50 % de solapamiento) |
| Tipos de cuantizacion | FP32 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | OpenMDW-1.1 (con avisos de terceros incluidos) |
| Formato de pesos | ONNX (opset 17 + com.microsoft opset 1), 11.692 nodos, 120 nodos LinearAttention |
| Tamano del fichero | 39 MiB (41.262.287 bytes) |
| Frecuencia de muestreo | 16 kHz, mono |
| Runtime requerido | ONNX Runtime >= 1.25 (por el operador com.microsoft::LinearAttention) |
| sha256 | 99be84afb2b1c3d61e257b83da3f0a850b40284036d18e512c765b7e0dfc1911 |

## Arquitectura y entrenamiento

El modelo original RE-USE de NVIDIA emplea una arquitectura SEMamba, un state space model (SSM) de tipo Mamba-1 con 256 canales y 16 estados, lo que implica un decaimiento por canal y estado (4.096 decaimientos por paso). Esta version no oficial transforma cada uno de los 120 escaneos selectivos en cabezas de estilo Mamba-2: 128 cabezas, 8 filas y 4 estados por cabeza, manteniendo el mismo tamano total de estado pero con un unico decaimiento escalar por cabeza (128 por paso). La conversion se realizo mediante reduccion de polos, fusion de canales y una destilacion breve contra el modelo original de NVIDIA.

Los pesos derivan de los de NVIDIA pero no son identicos: han sido convertidos y destilados. El autor indica que un paper describiendo el metodo esta en preparacion. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el numero de tokens o horas de audio utilizadas, mas alla de que la evaluacion se realizo sobre VoiceBank+DEMAND. La innovacion tecnica principal es la reformulacion Mamba-1 a Mamba-2 con un coste de calidad minimo, que reduce la presion de memoria y encaja mejor con kernels optimizados para el layout de Mamba-2.

## Capacidades

- Mejora de voz (speech enhancement): eliminacion de ruido de fondo en grabaciones de habla mono a 16 kHz.
- Procesamiento de audio de duracion arbitraria mediante chunking de 5 s con 50 % de solapamiento y overlap-add.
- Correccion de frames silenciosos heredada del modelo de NVIDIA.
- Inferencia en CPU y GPU via ONNX Runtime (CPUExecutionProvider y CUDAExecutionProvider).
- Interfaz programatica en Python (driver `reuse_driver.py` basado en numpy y onnxruntime).
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo audio-audio.

## Casos de uso

- Limpieza de grabaciones de voz para transcripcion automatica: el modelo elimina ruido de fondo antes de pasar el audio a un ASR, mejorando la precision en entornos ruidosos; su bajo coste (4,2 GB de VRAM en GPU) permite ejecutarlo junto al transcriptor.
- Preprocesado en pipelines de reuniones y videollamadas: procesa audio de cualquier duracion mediante fragmentos de 5 s con solapamiento, adecuado para limpiar grabaciones completas de forma batch.
- Mejora de audio en dispositivos de borde o servidores sin GPU: la variante CPU procesa un fragmento de 5 s en 28,1 s en un Ryzen 9 3900X, suficiente para procesamiento asincrono o por lotes.
- Creacion de contenido y podcasting: limpieza de pistas de voz grabadas en entornos no tratados acusticamente antes de la mezcla final.
- Investigacion en modelos de estado espacial: sirve como referencia para estudiar la conversion Mamba-1 a Mamba-2 y comparar calidad y rendimiento entre ambas formulaciones.
- Prototipado rapido de aplicaciones de audio: al ser un unico fichero ONNX de 39 MiB con un driver de 6 KB que solo requiere numpy y onnxruntime, se integra facilmente en entornos Python sin dependencias pesadas.
- Evaluacion comparativa de exportaciones ONNX: util para medir el impacto del operador `LinearAttention` de ONNX Runtime en el rendimiento de modelos SSM.

## Benchmarks y rendimiento

Evaluacion sobre las 824 clips del conjunto de test VoiceBank+DEMAND, remuestreados de 48 kHz a 16 kHz y procesados con el mismo driver fragmentado:

| Metrica | Entrada ruidosa | Original NVIDIA | Este modelo | Delta vs original |
|---|--:|--:|--:|--:|
| PESQ-WB | 1,967 | 3,109 | 3,120 | +0,011 ± 0,006 |
| SI-SDR (dB) | 8,45 | 19,29 | 19,22 | −0,073 ± 0,007 |
| DNSMOS P.835 OVRL | 2,682 | 3,296 | 3,299 | +0,003 ± 0,002 |
| DNSMOS P.835 SIG | 3,323 | 3,544 | 3,545 | +0,001 ± 0,002 |
| DNSMOS P.835 BAK | 3,108 | 4,113 | 4,117 | +0,003 ± 0,002 |
| DNSMOS P.808 | 3,085 | 3,653 | 3,655 | +0,003 ± 0,002 |

Rendimiento por fragmento de 5 s:

| Entorno | Original NVIDIA | Este modelo |
|---|---|---|
| CUDA (RTX 4070) | 2,37 s, 7,2 GB VRAM | 2,29 s, 4,2 GB VRAM |
| CPU (Ryzen 9 3900X) | 35,2 s | 28,1 s |

El autor senala que bajo ONNX Runtime la mejora de velocidad es moderada (3 % en CUDA, 20 % en CPU) porque el kernel generico `LinearAttention` de CUDA domina el coste (62 % del tiempo GPU en el original, 38 % en este modelo). La ventaja estructural de Mamba-2 (32 veces menos decaimientos por paso) se aprovecharia mejor con kernels escritos especificamente para ese layout.

## Requisitos de hardware

- VRAM estimada: 4,2 GB en GPU para inferencia con el grafo ONNX en FP32 (medido en RTX 4070).
- GPU recomendadas: RTX 4070 o superior; A100, H100 y tarjetas profesionales para mayor throughput. Cualquier GPU compatible con CUDA y ONNX Runtime >= 1.25.
- Consumer GPU: si, cabe en GPUs de consumo con al menos 4,2 GB de VRAM libres (RTX 3060 12 GB, RTX 4060, RTX 4070, etc.).
- CPU: funciona con onnxruntime (sin GPU); 28,1 s por fragmento de 5 s en un Ryzen 9 3900X.
- Opciones de despliegue: ONNX Runtime >= 1.25 con CUDAExecutionProvider o CPUExecutionProvider; driver Python incluido (`reuse_driver.py`) que solo requiere numpy y onnxruntime.
- Latencia y throughput: aproximadamente 2,29 s por cada 5 s de audio en RTX 4070 (factor ~0,46 en tiempo real); 28,1 s por 5 s en CPU. El driver procesa cada segundo de audio con unos 0,4 fragmentos debido al solapamiento del 50 %.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | PESQ-WB (VB+D) | VRAM GPU | Formato | Licencia |
|---|---|--:|--:|--:|---|---|
| RE-USE Mamba-2 ONNX (este) | 9,6 M | SEMamba / Mamba-2 | 3,120 | 4,2 GB | ONNX | OpenMDW-1.1 |
| RE-USE original NVIDIA (re-use-onnx) | 9,6 M | SEMamba / Mamba-1 | 3,109 | 7,2 GB | ONNX | OpenMDW-1.1 |
| Modelos SEMamba de referencia | no disponible | SEMamba | no disponible | no disponible | PyTorch | no disponible |

La comparativa se limita al modelo original de NVIDIA y a la exportacion ONNX del mismo autor (`trishtan/re-use-onnx`), que comparte interfaz y driver. No se dispone de datos de otros modelos de mejora de voz en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no oficial: los pesos no son los originales de NVIDIA; NVIDIA no ha creado, respaldado ni da soporte a esta version.
- Ligera perdida de SI-SDR (−0,073 dB) respecto al original, aunque con PESQ y DNSMOS marginalmente superiores; las diferencias son pequenas y con intervalos de confianza estrechos.
- Solo acepta audio mono a 16 kHz; el audio a otras frecuencias debe remuestrearse previamente.
- Unico formato publicado: FP32 ONNX; no hay versiones cuantizadas (INT8, FP16) disponibles.
- Requiere ONNX Runtime >= 1.25 por el operador `com.microsoft::LinearAttention`; versiones anteriores no pueden cargar el grafo.
- La ganancia de velocidad bajo ONNX Runtime es limitada (3 % en CUDA) porque el kernel generico domina el coste; el beneficio estructural de Mamba-2 requiere kernels especificos.
- Licencia OpenMDW-1.1 con avisos de terceros: es responsabilidad del usuario revisar los terminos para uso comercial.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento original ni comportamiento en idiomas o acentos distintos de los de VoiceBank+DEMAND.
- Riesgo de artefactos en condiciones de ruido muy distintas a las del conjunto de evaluacion; no se han publicado pruebas de robustez fuera de VoiceBank+DEMAND.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trishtan/re-use-mamba2-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Exportacion ONNX del modelo original (mismo autor): https://huggingface.co/trishtan/re-use-onnx
- Paper de referencia (arxiv:2603.02641): https://arxiv.org/abs/2603.02641
- Paper de referencia (arxiv:2606.25621): https://arxiv.org/abs/2606.25621
