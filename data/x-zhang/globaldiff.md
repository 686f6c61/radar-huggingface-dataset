# X-Zhang/GlobalDiff

## Resumen

GlobalDiff es un modelo de generacion de gestos y movimiento corporal acompañante del habla (co-speech motion generation) desarrollado por X-Zhang, asociado a la publicacion "Mitigating Error Accumulation in Co-Speech Motion Generation via Global Rotation Diffusion and Multi-Level Constraints" aceptada en AAAI 2026. No es un modelo de lenguaje: es un generador de movimiento en formato SMPL-X condicionado por audio, disenado para producir secuencias largas de gestos sin que el error se acumule de forma catastrofica.

El problema que aborda es la acumulacion de error en la generacion de horizonte largo: los modelos autorregresivos o por ventanas tienden a degradar el movimiento a medida que avanza la secuencia. GlobalDiff aplica difusion sobre rotaciones globales combinada con restricciones multinivel, y se entrena sobre el split ingles de BEAT2 (25 hablantes). El repositorio incluye checkpoints de inferencia retrenados en noviembre de 2026, con bundles ejecutables completos.

La relevancia practica esta en que permite inferencia sobre WAV arbitrario sin necesidad de datos de test de BEAT2, con un pipeline cerrado (preprocesado de audio, ventanas de 60 frames, cinco pasos de muestreo) y salida directa de parametros SMPL-X a 30 FPS, lo que facilita integrarlo en avatares hablantes y sistemas de animacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiffusionDiTNetPartsFixedExpressions2PostNorm (DiT de difusion, 384 canales ocultos, 6 capas) |
| Parametros totales | no disponible (249 tensores en el state dict; recuento de parametros no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 60 frames (2 s a 30 FPS) con 8 frames semilla; generacion por ventanas deslizantes de horizonte largo |
| Tipos de cuantizacion | no disponible (checkpoints FP32; inferencia CUDA en FP16, CPU en FP32) |
| Idiomas soportados | no disponible como modelo linguistico; entrenado sobre el split ingles de BEAT2 |
| Licencia | other (terminos no estandar; assets de terceros con sus propias condiciones) |
| Formato de pesos | PyTorch state dict nativo (`.pt`), empaquetado en ZIP con `CONFIG.json`, scripts y verificacion SHA-256 |

## Arquitectura y entrenamiento

El generador es un transformer de difusion (DiT) con 384 canales ocultos y 6 capas, que opera sobre 333 canales de movimiento y 31 embeddings de persona. La innovacion central es la difusion sobre rotaciones globales en representacion 6D, combinada con restricciones multinivel para mitigar la acumulacion de error en secuencias largas. El pipeline convierte las rotaciones semilla a 6D global de forma interna, aplica cinco pasos de muestreo por punto medio y usa classifier-free guidance con CFG=1.25.

El condicionamiento de audio proviene de WavLM (`patrickvonplaten/wavlm-libri-clean-100h-large`, revision fijada), con audio remuestreado a 16 kHz, mezclado a mono y ventanas de dos segundos (60 frames) con ocho frames semilla y un hop de audio de 27.734 muestras. Los checkpoints liberados (epoch 880 y epoch 630, ambos en configuracion all-speaker) se retrenaron sobre el split ingles de entrenamiento de BEAT2 con 25 hablantes. El modelo incluye dos VAE congelados usados solo en las perdidas de entrenamiento, no necesarios para la inferencia sobre WAV personalizado. No se documenta en la informacion disponible el volumen de tokens de audio ni la composicion detallada del dataset mas alla de BEAT2.

## Capacidades

- Generacion de gestos y movimiento corporal completo en parametros SMPL-X (poses de 165 dimensiones, translacion de 3, expresiones faciales de 100) a 30 FPS.
- Generacion de horizonte largo mediante ventanas deslizantes con frames semilla, disenada para limitar la acumulacion de error.
- Inferencia sobre audio WAV arbitrario, sin requerir clips de test de BEAT2.
- Control de identidad mediante 24 IDs de hablante entrenados (1-7, 9-13, 15-18, 20-25, 27, 28, 30), con ID 0 como identidad incondicional.
- Generacion de expresiones faciales junto al cuerpo.
- Control de muestreo estocastico mediante semilla (`--seed`) y de guidance mediante CFG fijado en configuracion.
- Ejecucion en GPU (FP16) y en CPU (FP32), con resultados no identicos bit a bit entre ambas.

## Casos de uso

- Avatares hablantes en tiempo de generacion offline: dado un WAV de voz, producir un clip SMPL-X completo con cuerpo, manos y cara para renderizar un agente virtual en un motor 3D.
- Doblaje y localizacion de video: generar gestos sincronizados con una pista de voz nueva manteniendo la identidad del hablante mediante el ID de persona entrenado.
- Prototipado de personajes en produccion audiovisual: usar los dos checkpoints (epoch 630 y 880) para comparar estilos y elegir el que mejor encaje antes de integrar en el pipeline.
- Investigacion en generacion de movimiento: servir como baseline reproducible con bundles verificados por SHA-256 y configuracion exacta para comparaciones academicas.
- Anotacion aumentada de datasets de motion capture: sintetizar variaciones de gesto sobre audio existente para ampliar corpus de entrenamiento de otros modelos.
- Sistemas de telepresencia con avatar: preprocesar la voz del usuario y generar movimiento corporofacial coherente con su identidad registrada, siempre que se disponga de una pose semilla valida.
- Evaluacion de sincronia audio-movimiento: usar la salida a 30 FPS con metadatos de duracion para medir alineamiento beat-gesto en estudios de percepcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo tiene 384 canales y 6 capas, por lo que es comparativamente ligero frente a generadores de video, pero el repositorio pesa 1,0 GB y el pico de memoria depende de la longitud del audio y del numero de ventanas procesadas.
- GPU recomendadas: no se especifican modelos concretos; el entorno probado es Linux con CUDA 12.8 y PyTorch 2.10.0, lo que cubre GPUs Ampere y posteriores (A100, H100, RTX 30/40).
- GPU de consumo: probable en RTX 3090/4090 y equivalentes por el tamano reducido del generador, aunque no hay confirmacion oficial en la informacion disponible.
- Despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El despliegue es via el bundle oficial con `infer_wav.py`, PyTorch y WavLM descargado de Hugging Face.
- Latencia y throughput: no disponibles. El coste dominante es el encoder WavLM y los cinco pasos de muestreo por ventana de 60 frames.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlobalDiff | Difusion DiT para co-speech motion (SMPL-X) | no disponible (384 canales, 6 capas) | 60 frames, 8 semilla | other | Pesos en HF, bundle ejecutable |
| Modelos previos de co-speech gesture generation sobre BEAT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto ni metricas) para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo se han liberado generadores entrenados en la configuracion all-speaker sobre BEAT2 en ingles; no hay evidencia de generalizacion a otros idiomas o culturas gestuales.
- La identidad esta limitada a 24 IDs entrenados; IDs no soportados se rechazan y para un avatar nuevo hace falta una pose semilla compatible y un ID valido.
- La licencia es "other": es imprescindible revisar los terminos antes de uso comercial. Los datasets de terceros, el encoder WavLM preentrenado y los assets SMPL-X mantienen sus propias condiciones, y SMPL-X requiere obtencion separada para renderizar mallas.
- Riesgo de artefactos y deriva en secuencias muy largas pese al diseno contra la acumulacion de error; no hay metricas publicadas en la informacion disponible que cuantifiquen esa deriva.
- La inferencia en CPU y en GPU no es identica bit a bit (FP32 frente a FP16), lo que complica la reproducibilidad exacta entre entornos.
- Requiere una pose semilla de al menos 8 frames a 30 FPS en formato `.npz`; el ejemplo incluido proviene de un clip de entrenamiento del hablante 2, lo que puede introducir sesgo hacia ese estilo.
- El repositorio incluye archivos antiguos (`best_pid_2.zip` y archives all-speaker) que contienen predicciones generadas, no pesos del generador; usarlos por error invalida cualquier evaluacion.
- No es un modelo de texto: no admite prompts en lenguaje natural ni tool calling, y no debe evaluarse con benchmarks de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/X-Zhang/GlobalDiff
- Paper (arXiv): https://arxiv.org/abs/2511.10076
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2511.10076
- Version publicada (AAAI): https://doi.org/10.1609/aaai.v40i15.38281
- Pagina del proyecto: https://xiangyuezhang.com/GlobalDiff/
- Codigo: https://github.com/Xiangyue-Zhang/GlobalDiff
- Datos de inferencia generados: https://huggingface.co/datasets/X-Zhang/GlobalDiff-Inference-Data
- Dataset BEAT2: https://huggingface.co/datasets/H-Liu1997/BEAT2
- Encoder WavLM: https://huggingface.co/patrickvonplaten/wavlm-libri-clean-100h-large
