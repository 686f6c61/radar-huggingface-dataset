# sandpies/ComfyUI-MAGI2-SM120

## Resumen

MAGI-2 Tied Experts es un paquete de empaquetado y cuantización del modelo de generación de vídeo con audio MAGI-2 (sand-ai/MAGI-2), publicado por el usuario sandpies bajo el formato de nodo personalizado para ComfyUI. El objetivo es hacer viable la inferencia de un modelo MoE de aproximadamente 482.000 millones de pesos en una única GPU de consumo de la serie RTX 30, 40 o 50, leyendo la mayor parte de los pesos desde un SSD NVMe en cada paso de denoising en lugar de mantenerlos en VRAM.

La innovación principal es el formato "Tied Experts", propio del autor, que reduce a 133 GB la lectura por paso (frente a los 261 GB de la versión anterior en NVFP4), con una variante "mini experts" que baja a 94 GB por paso. El paquete cubre texto a vídeo, referencias multimodales (hasta 50 imágenes, 10 vídeos y 10 sonidos), borradores rápidos y películas de hasta 30 segundos a 1280x720 y 25 fps en una RTX 5090.

Es relevante ahora porque demuestra que un modelo de casi medio billón de parámetros puede ejecutarse en hardware de consumo mediante offload agresivo a SSD, y porque el repositorio ocupa 689,9 GB, lo que refleja la escala real del despliegue. La licencia es la magi-model-community-license, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con empaquetado Tied Experts; arquitectura de vídeo y audio de MAGI-2 |
| Parametros totales | aproximadamente 482.000 millones de pesos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tied Experts en variantes small (133 GB por paso), mini (94 GB por paso) y big; NVFP4 (261 GB por paso, solo RTX 50) |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license (uso no comercial) |
| Formato de pesos | formato propio Tied Experts empaquetado para ComfyUI; NVFP4; repositorio de 689,9 GB |

## Arquitectura y entrenamiento

El modelo base MAGI-2 emplea una arquitectura de mezcla de expertos (MoE) con generación conjunta de vídeo y audio, y un total de aproximadamente 482.000 millones de pesos. El paquete de sandpies no reentrena el modelo: reconstruye las variantes small, big y mini a partir de los pesos originales y las empaqueta en el formato Tied Experts para su lectura secuencial desde disco.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovación interna de atención del modelo base. La contribución técnica del paquete es el formato de empaquetado y la orquestación de lectura por pasos: segmentación de la película en rodajas cuando no cabe en VRAM, modo `more_skips` que calcula 10 de 16 pasos para acelerar la inferencia sin turbo LoRA, codificador de texto en tres tamaños (56, 31 o 18 GB), y una utilidad Enhance que expande una idea breve en un caption completo usando un modelo de lenguaje local.

## Capacidades

- Generación de vídeo con audio sincronizado a partir de texto (pipeline text-to-video).
- Condicionamiento por referencias multimodales: hasta 50 imágenes, 10 vídeos y 10 sonidos.
- Generación de borradores en varias versiones pequeñas con sonido para elegir la preferida antes de renderizar la versión final.
- Películas de hasta 30 segundos en una sola pasada, incluso a 1280x720 y 25 fps.
- Control de pasos de denoising: 16 pasos completos, 6 pasos con turbo LoRA o `more_skips` con 10 de 16 pasos computados.
- Ejecución con offload a SSD, con segmentación automática en rodajas cuando la película no cabe en VRAM.
- Expansión de prompts mediante la función Enhance con un modelo de lenguaje local.
- Integración con ComfyUI mediante nodos personalizados, sin dependencias pip adicionales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Prototipado creativo en estudios pequeños: generar clips de 5 segundos con sonido en una RTX 5090 a 13,4 s por paso en 896x512, suficiente para iterar sobre guiones en un flujo de ComfyUI.
- Generación de borradores antes del render final: producir varias versiones small con audio, seleccionar la mejor y completar solo esa, reduciendo el coste de cómputo en exploración de ideas.
- Producción de piezas publicitarias cortas de hasta 30 segundos en 1280x720 a 25 fps: el paquete divide la película en rodajas y la procesa en una sola pasada con 64 GB de RAM y una RTX 5090.
- Condicionamiento por referencias visuales y sonoras: generar vídeos que respeten hasta 50 imágenes, 10 vídeos y 10 sonidos de referencia, útil en continuidad de personajes o estilos de marca.
- Investigación sobre inferencia de modelos de gran escala en hardware de consumo: el offload desde SSD de 133 GB o 94 GB por paso sirve como banco de pruebas para estudiar el cuello de botella de ancho de banda de almacenamiento.
- Demostraciones y contenido educativo: generar vídeos con audio en local sin servicios en la nube, para talleres o cursos sobre generación de vídeo con difusión y MoE.
- Automatización de vídeo con audio en entornos sin acceso a API externa, siempre que el uso sea no comercial según la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son tiempos de inferencia medidos por el autor en una RTX 5090 a 450 W con un SSD Gen5 rápido para clips de 5 segundos con sonido:

| Variante | 896x512, 12,5 fps | 1280x720, 12,5 fps | 1280x720, 25 fps |
|---|---|---|---|
| Small (133 GB por paso) | 13,4 s por paso | 18,2 s por paso | 34,5 s por paso |
| Versión anterior NVFP4 (261 GB) | 26,4 s por paso | no medido | 39,5 s por paso |
| NVFP4 en esta versión | no disponible | no disponible | 33,8 s por paso |

Tiempo total de todos los pasos sin carga ni decodificación, con small:

| Resolución | 16 pasos | 6 pasos con turbo LoRA |
|---|---|---|
| 896x512, 12,5 fps | 4 min 7 s | 1 min 55 s |
| 1280x720, 25 fps | 5 min 1 s con `more_skips` | 4 min 51 s |

Películas largas en una RTX 5090 con 64 GB de RAM:

| Película | Variante | Pasos | Por paso | Total |
|---|---|---|---|---|
| 30 s, 1280x720, 25 fps | small | 6 con turbo LoRA | 413 s | 43 min 25 s |
| 30 s, 896x512, 12,5 fps | small | 16, 10 computados | 53 s | 9 min 15 s |
| 15 s, 896x512, 25 fps | mini | 16, 10 computados | 58 s | 9 min 41 s |

El modo en rodajas de una película de 10 s en 896x512 consumió 11 GB en la tarjeta y 24 s por paso frente a 16 s sin rodajas, con números idénticos en un paso.

## Requisitos de hardware

- VRAM mínima: 12 GB en tarjetas RTX 30, 40 o 50. Con 12 GB caben hasta 1280x720 a 12,5 fps con margen muy ajustado; con 16 GB, hasta 1280x720 a 25 fps con margen ajustado; con 24 GB o más, hasta 1280x720 a 25 fps.
- GPU recomendadas: RTX 5090 como referencia de pruebas completas; RTX 40 y 30 verificadas con pasos individuales en NVIDIA L4 y A40, respectivamente. NVFP4 requiere RTX 50.
- Almacenamiento: SSD NVMe rápido con unos 218 GB libres. El repositorio completo ocupa 689,9 GB.
- Memoria RAM: 64 GB recomendados; 32 GB suficientes con la variante small.
- Entorno: Windows 11 o Linux (probado con Python 3.12 y PyTorch 2.13 en Windows, Python 3.11 y PyTorch 2.16 en Ubuntu 22.04); Windows 10 sin probar. ComfyUI reciente y Git.
- Despliegue: extensión de ComfyUI (repositorio ComfyUI-MAGI2-Tied-Experts) con scripts `setup_magi2.bat` y `setup_magi2.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,4 s por paso en 896x512 a 12,5 fps con small en RTX 5090; 34,5 s por paso en 1280x720 a 25 fps. El primer paso tarda más que el resto y la carga y decodificación se suman al total.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de generación de vídeo con audio con los que contrastar parámetros, contexto, rendimiento o licencia. La única comparación interna es con la versión previa del propio paquete en NVFP4: 26,4 s por paso frente a 13,4 s en 896x512 a 12,5 fps con small.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAGI-2 Tied Experts (este paquete) | ~482.000 millones | no disponible | magi-model-community-license (no comercial) | Hugging Face, ComfyUI |
| Versión previa NVFP4 del paquete | ~482.000 millones | no disponible | magi-model-community-license | no disponible como release separada |
| Alternativas de vídeo con audio | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia magi-model-community-license: uso exclusivamente no comercial. Cualquier despliegue comercial requiere autorización expresa.
- Alucinación y artefactos visuales: el autor documenta que el turbo LoRA degradó la calidad de una película de 30 s en 1280x720, con una persona duplicada momentáneamente; ese tamaño no se ha probado sin turbo.
- Dependencia crítica del ancho de banda del SSD: cuanto más lento el almacenamiento, mayor la penalización; las variantes small y mini solo ayudan si el SSD es rápido.
- Las pruebas en RTX 30 y 40 se limitaron a pasos individuales en máquinas Linux alquiladas, no a películas completas en Windows.
- Los límites de VRAM de 12, 16 y 24 GB se obtuvieron limitando una RTX 5090, no con tarjetas reales de esa capacidad.
- Las películas largas no se han ejecutado en tarjetas más pequeñas.
- El modo en rodajas requiere RAM adicional (unos 30 GB para la película de 30 s en 720p) y aumenta la latencia por paso (24 s frente a 16 s en la prueba de 10 s).
- No se documentan sesgos, idiomas soportados ni limitaciones de contexto; no hay datos de benchmarks públicos que permitan evaluar calidad objetiva.
- Requiere ComfyUI reciente y versiones concretas de Python y PyTorch; Windows 10 no está probado.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/ComfyUI-MAGI2-SM120
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Repositorio del paquete: https://github.com/sandpies/ComfyUI-MAGI2-Tied-Experts
- Incidencias: https://github.com/sandpies/ComfyUI-MAGI2-Tied-Experts/issues
- Git para Windows: https://git-scm.com
