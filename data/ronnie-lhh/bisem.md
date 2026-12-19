# Ronnie-lhh/BiSem

## Resumen

BiSem (Binary-Weight Transformers and Data–Model–System Co-Design) es un sistema de comunicacion semantica de video para dispositivos edge, desarrollado por Huihong Liang, Luping Xiang, Xuanyu Chen, Yubo Peng y Kun Yang y enviado a IEEE Transactions on Mobile Computing. El modelo codifica clips de video en una representacion semantica de 64 dimensiones que se transmite por un canal AWGN y se decodifica en el receptor para reconstruir el video original.

La propuesta combina un encoder ViT-B/16, un decoder de estilo MAE y cuantizacion agresiva de pesos (1 bit y 1.58 bits) con activaciones INT8, ademas de seleccion de keyframes para reducir el numero de tramas transmitidas (de 16/16 a 4/16 o 2/16). Su relevancia radica en el despliegue real en hardware limitado: los checkpoints empaquetados para CUDA ocupan entre 25,7 MiB y 43,2 MiB, con perfiles validados en RTX 5090 y Jetson Orin NX.

Se distribuye bajo licencia Apache 2.0 en formato PyTorch (`.pth`) y safetensors para los pesos de inicializacion. No es un modelo de lenguaje: su pipeline es `video-to-video` y su ambito es vision por computador y comunicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16 como encoder semantico) + decoder semantico estilo MAE |
| Parametros totales | no disponible (tamano de checkpoint FP32: 432,6 MiB en modo Full; 436,9 MiB en modo Keyframe) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de 16 tramas RGB a 224 x 224 |
| Tipos de cuantizacion | FP32, 1 bit (pesos) + INT8 (activaciones), 1.58 bits (pesos) + INT8 (activaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (checkpoints completos y empaquetados CUDA); `.safetensors` para el ViT-B/16 de inicializacion |

## Arquitectura y entrenamiento

BiSem emplea un diseno de co-diseno datos-modelo-sistema. El encoder semantico es un ViT-B/16 inicializado con `vit_base_patch16_224.safetensors` (330,2 MiB) que procesa clips de 16 tramas RGB a 224 x 224 con normalizacion ImageNet y produce un canal semantico de 64 dimensiones. El decoder es un modulo estilo MAE inicializado con `SD.pth` (101,9 MiB) que reconstruye el video a partir de la representacion recibida. La transmision se modela sobre un canal AWGN.

La innovacion principal es la cuantizacion binaria y ternaria de pesos (1 bit y 1.58 bits) combinada con activaciones INT8, lo que reduce los checkpoints empaquetados a decenas de MiB. Ademas, el modo Keyframe transmite solo 2, 4 u 8 de las 16 tramas, reduciendo el coste de transmision a cambio de una reconstruccion temporalmente mas dispersa. Los checkpoints CUDA usan CUDA Graph replay para el encoder y el decoder, con dos perfiles de ejecucion: Hybrid en RTX 5090 e INT8 GEMM en Jetson Orin NX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Codificacion y reconstruccion de video (pipeline `video-to-video`) sobre clips de 16 tramas a 224 x 224.
- Compresion semantica extrema: representacion de 64 dimensiones por clip frente al video original.
- Seleccion de keyframes configurable (2, 4, 8 o 16 tramas transmitidas de 16).
- Cuantizacion de pesos a 1 bit y 1.58 bits con activaciones INT8 para despliegue en edge.
- Ejecucion sobre canal AWGN simulado, orientada a evaluacion de comunicaciones.
- Inferencia acelerada con CUDA Graph replay en checkpoints empaquetados.
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Transmision de video en redes de baja capacidad: el modo Keyframe con 4/16 tramas reduce el volumen transmitido a una cuarta parte, adecuado para enlaces moviles congestionados o satelitales donde prima el ahorro de ancho de banda sobre la fidelidad temporal.
- Videovigilancia en edge: los checkpoints de 1 bit (25,7 MiB) caben en dispositivos como Jetson Orin NX, permitiendo enviar representaciones semanticas compactas desde camaras remotas a un centro de monitorizacion.
- Teleoperacion y robotica con enlace limitado: la representacion de 64 dimensiones permite transmitir la escena percibida por un robot a una estacion de control con latencia baja y sin enviar video crudo.
- Investigacion en comunicacion semantica: el repositorio incluye pesos de evaluacion (I3D para FVD, AlexNet para LPIPS, Inception para FID) que facilitan reproducir las metricas del articulo sin descargas adicionales.
- Evaluacion comparativa de cuantizacion: los checkpoints FP32, 1 bit y 1.58 bits permiten medir el impacto de la cuantizacion binaria en la calidad de reconstruccion (FVD, LPIPS, FID) sobre el mismo modelo.
- Demostracion de co-diseno hardware-software: los perfiles Hybrid (RTX 5090) e INT8 GEMM (Jetson Orin NX) sirven como referencia para validar pipelines de inferencia cuantizada en GPU de escritorio y en SoC embebido.
- Docencia y prototipado: el tamano reducido de los checkpoints empaquetados y las sumas SHA-256 publicadas facilitan la verificacion de integridad en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye los pesos de evaluacion (I3D, AlexNet, Inception) necesarios para calcular FVD, LPIPS y FID, pero la model card no reporta cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los checkpoints empaquetados CUDA ocupan entre 25,7 MiB (full 1 bit) y 43,2 MiB (kf4 1.58 bits); los checkpoints PyTorch completos ocupan 432,6-436,9 MiB, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: RTX 5090 (perfil Hybrid) y Jetson Orin NX (perfil INT8 GEMM), segun la model card.
- Compatibilidad con GPU de consumo: por el tamano de los checkpoints, es previsible que quepa en cualquier GPU consumer con soporte CUDA, aunque no se documentan pruebas en otras tarjetas.
- Opciones de despliegue: PyTorch con los checkpoints `.pth`; los checkpoints empaquetados CUDA requieren CUDA Graph replay. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni modelos comparables en la informacion disponible. Como referencia estructural, BiSem se situa en la categoria de codificadores semanticos de video basados en ViT con cuantizacion extrema, un nicho con pocos modelos publicos comparables directamente.

| Modelo | Parametros | Contexto / entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiSem | no disponible (checkpoint FP32 de 432,6 MiB) | 16 tramas 224 x 224 | FP32, 1 bit, 1.58 bits | Apache 2.0 | Hugging Face y GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion asociado a un manuscrito enviado a IEEE Transactions on Mobile Computing; no consta validacion en produccion.
- La cuantizacion a 1 bit y 1.58 bits introduce perdida de calidad de reconstruccion cuyo impacto cuantitativo no se reporta en la model card.
- El modo Keyframe descarta hasta 14 de 16 tramas, con posible degradacion en escenas de movimiento rapido.
- La evaluacion se realiza sobre un canal AWGN simulado; el comportamiento en canales reales con perdida de paquetes o desvanecimiento no esta documentado.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre el dominio de videos utilizado.
- El repositorio pesa 4,6 GB e incluye pesos de terceros (I3D, AlexNet, Inception) con sus propias licencias, que deben revisarse por separado.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks publicados dificulta justificar su adopcion en produccion.
- No dispone de capacidades de lenguaje, agentes ni tool calling; no debe evaluarse como modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Ronnie-lhh/BiSem
- Repositorio de codigo: https://github.com/Ronnie-lhh/BiSem
- Articulo: "BiSem: Efficient Edge Video Semantic Communication via Binary-Weight Transformers and Data–Model–System Co-Design", Huihong Liang, Luping Xiang, Xuanyu Chen, Yubo Peng y Kun Yang, enviado a IEEE Transactions on Mobile Computing (sin enlace disponible).
