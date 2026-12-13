# unsloth/MiniMax-H3-FP8

## Resumen

MiniMax-H3-FP8 es un repositorio de checkpoints pre-cuantizados del modelo generativo omnicanal MiniMax-H3, publicado por el equipo de Unsloth. No es un modelo de lenguaje: es un sistema de generación de vídeo con audio estéreo nativo, capaz de producir clips de hasta 15 segundos a 24 FPS con audio estéreo a 32 kHz. El repositorio cuantiza la variante H3-Base en sus dos particiones funcionales: `fl2va` (primer y último fotograma, que también cubre generación solo-texto) y `ref2va` (referencia omnicanal, con hasta doce referencias de imagen, vídeo y audio).

La relevancia de esta publicación es práctica: reduce el checkpoint bf16 podado de 40,23 GB a 20,25 GB y el pico de memoria de renderizado extremo a extremo de 57,11 GB a 36,97 GB. Esto permite ejecutar un modelo de vídeo omnicanal en una sola tarjeta gráfica de gama alta, algo que con los pesos en bf16 resulta inviable en la mayoría de configuraciones de consumo.

El autor del modelo original es MiniMaxAI; Unsloth actúa aquí como publicador de la cuantización. La licencia es la MiniMax-H3 Community License Agreement, distinta de la Apache 2.0 del núcleo de Unsloth, y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (denoiser) para generación conjunta de vídeo y audio; dos particiones: `fl2va` (keyframe/text-only) y `ref2va` (omni-reference) |
| Parametros totales | No disponible de forma explícita; el checkpoint bf16 podado de origen pesa 40,23 GB y la cuantización cubre 95,8 % de los parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (e4m3) e INT8 simétrico, con escalas absmax por canal de salida; variante INT8-ConvRot con rotación Hadamard a tamaño de grupo 256 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MiniMax-H3 Community License Agreement |
| Formato de pesos | PyTorch `.pt` (state dicts pre-cuantizados para torchao y diffusers) |

## Arquitectura y entrenamiento

MiniMax-H3 es un sistema generativo omnicanal construido sobre un denoiser de difusión que produce vídeo y audio de forma conjunta: el audio no se añade en posprocesado, sino que forma parte de la salida del modelo. El modelo se distribuye en dos particiones de pesos independientes que comparten clase, configuración y un state dict de 635 claves, pero que no son intercambiables. La partición `fl2va` acepta cero, una o dos imágenes de entrada más texto; la partición `ref2va` acepta un prompt más hasta doce referencias de imagen, vídeo y audio.

La cuantización de Unsloth actúa sobre 200 matmuls del bloque principal en el caso de `fl2va` (95,8 % de los parámetros) y sobre 313 capas Lineales en `ref2va`, dejando 55 sin cuantizar. Se preservan bit a bit todas las ganancias 1-D, los sesgos y la ruta de modulación `adaLN`, que permanece en precisión completa. Los ficheros INT8-ConvRot almacenan los pesos en una base rotada de Hadamard y requieren un cargador que rote las activaciones en consecuencia; llevan una etiqueta de formato que hace que cargadores antiguos los rechacen en lugar de leerlos como INT8 plano. El esqueleto se construye sobre `meta` y los tensores cuantizados se asignan en lugar de copiarse, de modo que el bf16 denso nunca llega a la GPU. Cada fichero incluye en sus metadatos `base_model_id` y `base_checkpoint`, que el cargador verifica antes de aceptarlo.

## Capacidades

- Generación de vídeo a partir de texto, con resolución de ejemplo 960x544 y 124 fotogramas a 24 FPS.
- Generación de vídeo condicionada por primer y último fotograma (workflow `fl2va`), con cero, una o dos imágenes de entrada.
- Generación omnicanal por referencia (workflow `ref2va`) con hasta doce referencias combinadas de imagen, vídeo y audio.
- Generación conjunta de audio estéreo nativo a 32 kHz, integrado en la salida del modelo.
- Generación solo-texto mediante la partición `fl2va`.
- Control de generación mediante pasos de muestreo y escala de guía (ejemplo publicado: 8 pasos, guidance 1.0).
- Soporte de seed para reproducibilidad.
- Capacidades multilingües limitadas a inglés y chino.
- No se documentan tool calling, function calling ni comportamiento de agente; no aplica a un modelo generativo de vídeo.

## Casos de uso

- Producción de clips cortos para redes sociales: el modelo genera hasta 15 segundos a 24 FPS con audio estéreo en una sola pasada, lo que elimina el paso separado de sonorización y encaja en flujos de publicación rápida.
- Prototipado de storyboards animados: partiendo de un primer y un último fotograma dibujados, la partición `fl2va` interpola el movimiento intermedio, útil para previsualizar secuencias antes de producirlas.
- Doblaje y localización de referencia: la partición `ref2va` admite referencias de audio e imagen simultáneas, lo que permite mantener la identidad visual y la voz de un personaje a lo largo de una escena.
- Generación de material de archivo con audio: para piezas de stock o fondos de vídeo donde se necesita pista de audio sincronizada sin grabación adicional.
- Iteración creativa en estación de trabajo única: con el pico de renderizado de 36,97 GB, un estudio pequeño puede ejecutar el modelo en una GPU de 48 GB sin infraestructura multinodo.
- Investigación en generación multimodal conjunta: al preservar la ruta de modulación en precisión completa y documentar las divergencias SSIM frente a bf16, sirve para estudiar el impacto de la cuantización en modelos de difusión de vídeo.
- Integración en pipelines de difusión basados en diffusers y torchao: los checkpoints se cargan por la ruta pre-cuantizada estándar, lo que facilita incorporarlos a herramientas existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica una medida de divergencia frente al denoiser bf16 de la partición de referencia, con el mismo prompt, seed y forma (20 pasos, dos prompts, una referencia de imagen):

| Metrica | INT8 | FP8 | Techo de determinismo (bf16 x2) |
|---|---|---|---|
| SSIM prompt 1 | 0,92 | 0,88 | 1,00 |
| SSIM prompt 2 | 0,82 | 0,78 | 1,00 |

Estos valores miden divergencia respecto al original, no calidad. El autor advierte explícitamente que la composición se mantiene pero el detalle fino se redistribuye.

| Metrica de recursos | bf16 podado | Cuantizado (INT8 o FP8) |
|---|---|---|
| Tamano del checkpoint | 40,23 GB | 20,25 GB |
| Pico de memoria de renderizado extremo a extremo | 57,11 GB | 36,97 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: pico de renderizado de 36,97 GB con los checkpoints cuantizados, frente a 57,11 GB en bf16.
- Checkpoint en disco: 18,86 GiB (INT8 e INT8-ConvRot) o 18,87 GiB (FP8) por fichero; el repositorio completo ocupa 229,7 GB.
- GPU recomendadas: tarjetas con al menos 48 GB de VRAM para cubrir el pico de 36,97 GB con margen operativo (A100 80 GB, H100, L40S 48 GB). Una RTX 4090 de 24 GB no es suficiente para el renderizado completo según las cifras publicadas.
- Ajuste en GPU de consumo: no cabe en tarjetas de 24 GB ni de 32 GB con el pico documentado; se requiere una tarjeta profesional de 48 GB o superior.
- Opciones de despliegue: diffusers con torchao mediante la ruta pre-cuantizada; el autor recomienda INT8 con `torch.compile` y FP8 sin él. stable-diffusion.cpp no puede cargar estos ficheros porque carece de una ruta lineal int8 que lea escalas externas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de generación de vídeo con audio nativo en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia interna del propio repositorio:

| Variante | Formato | Tamano | Uso recomendado |
|---|---|---|---|
| MiniMax-H3 bf16 podado | safetensors | 40,23 GB | Referencia de calidad, requiere 57,11 GB de pico |
| MiniMax-H3 INT8 / INT8-ConvRot | `.pt` (torchao) | 18,86 GiB | Producción con `torch.compile`; ConvRot es la compilación más reciente |
| MiniMax-H3 FP8 | `.pt` (torchao) | 18,87 GiB | Producción sin `torch.compile` |

## Limitaciones y advertencias

- Las dos particiones (`fl2va` y `ref2va`) comparten clase, configuración y claves del state dict. Un checkpoint de keyframe cargado en el flujo de referencia pasa todas las comprobaciones de metadatos y genera desde los pesos equivocados sin lanzar error; el único distintivo es el sufijo `Ref2VA` en el nombre del fichero.
- Los ficheros INT8-ConvRot requieren un cargador que rote las activaciones; un cargador antiguo los rechaza por la etiqueta de formato, pero un cargador intermedio podría leerlos mal.
- La cuantización introduce divergencia medible frente a bf16 (SSIM de 0,78 a 0,92 según prompt y formato), con redistribución del detalle fino.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- La licencia es la MiniMax-H3 Community License Agreement, no la Apache 2.0 del núcleo de Unsloth; es imprescindible revisar sus términos antes de cualquier uso comercial.
- No se documentan sesgos específicos del modelo en la información disponible.
- Riesgo de alucinación visual y auditiva inherente a los modelos generativos: el audio se genera conjuntamente con el vídeo y puede no corresponderse con la escena solicitada.
- stable-diffusion.cpp no es compatible con estos checkpoints.
- El repositorio tiene 0 descargas registradas y 19 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unsloth/MiniMax-H3-FP8
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Checkpoints bf16 de origen: https://huggingface.co/Comfy-Org/MiniMax-H3
- Clip INT8 de ejemplo: https://huggingface.co/unsloth/MiniMax-H3-FP8/blob/main/assets/h3_int8.mp4
- Clip FP8 de ejemplo: https://huggingface.co/unsloth/MiniMax-H3-FP8/blob/main/assets/h3_fp8.mp4
- Web de Unsloth: https://unsloth.ai/
- Repositorio GitHub de Unsloth: https://github.com/unslothai/unsloth
- Documentación de Unsloth Desktop: https://unsloth.ai/docs/desktop
- Releases de Unsloth: https://github.com/unslothai/unsloth/releases
- Modelos de Unsloth en Hugging Face: https://huggingface.co/unsloth/models
