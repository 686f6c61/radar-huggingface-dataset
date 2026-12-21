# TensorForger/Steppe-Flux.2-to-AyVAE-2D

## Resumen

Steppe · FLUX.2 → AyVAE-2D es un traductor de latentes de un solo paso desarrollado por TensorForger, diseñado para convertir el tensor latente empaquetado y normalizado de 128 canales que producen los modelos generativos de la familia FLUX.2, FLUX.3 y MOSS-Image en códigos del autoencoder variacional AyVAE-2D. El modelo no genera imágenes por sí mismo: actúa como puente entre el espacio latente del generador original y el espacio de decodificación de AyVAE, permitiendo cambiar de decodificador o ampliar la resolución antes de decodificar la imagen final.

Con un tamaño de repositorio de 0,6 GB y una arquitectura de traducción de latentes de aproximadamente 100M de parámetros (según el nombre del archivo de pesos), el modelo resuelve un problema concreto en pipelines de difusión: la incompatibilidad entre los latentes empaquetados de distintos generadores y los decodificadores alternativos. Al mantener fija la resolución original y traducir el latente sin ejecutar de nuevo el generador, permite encadenar pases de ampliación latente (2×, 4×) con el modelo complementario Steppe-AyVAE-2D de 500M.

Es relevante ahora porque el ecosistema ComfyUI ha proliferado en generadores con espacios latentes propietarios (FLUX.2, FLUX.3, MOSS-Image, Ideogram 4, ERNIE-Image, FIBO 2.0), y este tipo de traductores habilita la interoperabilidad entre ellos y decodificadores de mayor calidad sin reentrenar los modelos base. La licencia Apache 2.0 facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (latent translator) de un paso; red neuronal que mapea latentes empaquetados de 128 canales a códigos AyVAE de 48 canales |
| Parametros totales | Aproximadamente 100M (según el nombre del archivo `steppe_flux_2_to_ayvae_2d_100M_1step.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors (presumiblemente BF16/FP16, no confirmado) |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un traductor de latentes que opera sobre tensores de forma `[B, 128, H/16, W/16]` y produce códigos AyVAE de forma `[B, 48, H/8, W/8]`. La resolución original de ancho y alto se mantiene fija; los últimos 16 canales del tensor de entrada se rellenan con ceros para representar una imagen opaca. El traductor funciona en un solo paso (1-step) y, según la model card, ignora la guía (guidance) en ese modo; también existe una variante de 4 pasos empleada en algunos ejemplos de la galería.

No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se emplearon técnicas de ajuste fino supervisado (SFT) o refuerzo. La model card menciona que los ejemplos de la galería se generaron con MOSS-Image SFT, FLUX.2 Klein 4B, FLUX.2 Klein 9B y FLUX.3 Image Klein, lo que sugiere que el entrenamiento cubre los espacios latentes de esas familias. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; la contribución principal es la propia función de traducción entre espacios latentes.

## Capacidades

- Traducción de latentes empaquetados de 128 canales (FLUX.2, FLUX.3, MOSS-Image, Ideogram 4, ERNIE-Image, Lens, FIBO 2.0 Edit) a códigos AyVAE-2D de 48 canales.
- Mantenimiento de la resolución original (ancho y alto fijos) durante la traducción.
- Soporte de ampliación latente encadenada: 2× con un pase del modelo Steppe-AyVAE-2D de 500M y 4× encadenando dos pases, sin volver a ejecutar el generador.
- Modo de un paso (1-step) y variante de 4 pasos; el traductor de un paso ignora la guía.
- Integración nativa con ComfyUI mediante el paquete ComfyUI-Steppe 2.0 y nodos específicos (Load Steppe Translator, Steppe Translate Latent, Steppe Upscale Latent, AyVAE Decode).
- Compatibilidad con decodificadores AyVAE-2D en calidad High (más detalle) y Medium (más velocidad).
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes; es un componente de pipeline de imagen.

## Casos de uso

- Cambio de decodificador en pipelines de difusión: tras generar una muestra con FLUX.2 o FLUX.3, se traduce el latente a AyVAE-2D y se decodifica con AyVAE High para obtener mayor detalle sin regenerar la imagen, aprovechando que el generador solo se ejecuta una vez.
- Ampliación de imágenes generadas (upscaling) 2× y 4×: insertando el nodo Steppe Upscale Latent antes del decodificador y encadenando pases del modelo de 500M, se obtienen ampliaciones con mejor definición que un reescalado bicúbico, como muestran los ejemplos de la galería (leopardo de las nieves, aviador, tejón, saxofonista, sastre).
- Interoperabilidad entre generadores y decodificadores en ComfyUI: permite usar un mismo flujo de decodificación y ampliación para muestras procedentes de FLUX.2 dev, FLUX.2 Klein 4B/9B, FLUX.3 Image Klein, MOSS-Image SFT/Base, Ideogram 4, ERNIE-Image o FIBO 2.0 Edit, reduciendo la duplicación de pipelines.
- Producción de imágenes de alta resolución para impresión o diseño: al mantener la resolución original y permitir ampliaciones latentes encadenadas, encaja en flujos donde se necesita una versión 4× de una muestra generada sin coste adicional de muestreo del generador.
- Prototipado rápido en ComfyUI: los loaders de Steppe descargan sus propios archivos en el primer uso y los workflows JSON de ejemplo incluyen semillas fijas, lo que facilita reproducir resultados y comparar decodificadores en un entorno de investigación.
- Evaluación comparativa de decodificadores: al traducir el mismo latente fuente a AyVAE y compararlo con la decodificación nativa (bicúbica o del decodificador original), se pueden medir diferencias de fidelidad en detalles finos (ojos, bigotes, reflejos, tejidos) en estudios de calidad perceptual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas cualitativas de los ejemplos de la galería, como valores de HFF del ampliador (por ejemplo, HFF 0.81 → 0.69 o HFF 0.84) y valores de guidance (1 o 1.1), sin comparativas cuantitativas frente a otros traductores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con aproximadamente 100M de parámetros en safetensors (repo de 0,6 GB), la inferencia del traductor es ligera; el consumo dominante proviene del generador (FLUX.2/FLUX.3/MOSS-Image) y del decodificador AyVAE-2D, no del traductor.
- GPU recomendadas: no disponible. Por el tamaño del traductor, cualquier GPU consumer con suficiente VRAM para el generador y el decodificador debería poder ejecutarlo; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la documentación.
- Cabe en GPU consumer: previsiblemente sí para el traductor aislado, pero el pipeline completo depende del generador y del decodificador, cuyos requisitos no se detallan.
- Opciones de despliegue: ComfyUI (paquete ComfyUI-Steppe 2.0, instalable desde ComfyUI-Manager o con `comfy node install steppe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. La model card indica que el traductor funciona en un paso y que el generador se ejecuta una sola vez, pero no aporta tiempos medidos.

## Comparativa con modelos similares

No se dispone de información sobre traductores de latentes comparables en la documentación proporcionada. Como referencia del ecosistema, el propio autor publica Steppe-AyVAE-2D (modelo de ampliación de 500M, un paso) y AyVAE-2D (decodificador), que se usan junto a este traductor pero cumplen funciones distintas.

| Modelo | Función | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| Steppe · FLUX.2 → AyVAE-2D (este modelo) | Traducción de latentes FLUX.2/FLUX.3/MOSS-Image a AyVAE-2D | ~100M | Apache 2.0 | Hugging Face (TensorForger) |
| Steppe-AyVAE-2D | Ampliación latente 2× (un paso) | 500M | No disponible | Hugging Face (TensorForger) |
| AyVAE-2D | Decodificador VAE alternativo | No disponible | No disponible | Hugging Face (TensorForger) |

## Limitaciones y advertencias

- El modelo no genera imágenes por sí mismo; requiere un latente fuente producido por un generador compatible (FLUX.2, FLUX.3, MOSS-Image, Ideogram 4, ERNIE-Image, Lens, FIBO 2.0 Edit) y un decodificador AyVAE-2D posterior.
- Los detalles finos pueden variar entre ejecuciones aunque las semillas estén fijadas, según advierte la model card.
- El traductor de un paso ignora la guía (guidance); los parámetros recomendados son `steps=0`, `hff=-1`, `guidance=1` y ruido por defecto. Usar otros valores puede degradar el resultado.
- Para FLUX.2 Klein 9B es necesario solicitar acceso a los pesos FP8, y para FLUX.3 Image Klein a los archivos de ComfyUI; sin ese acceso el flujo no funciona.
- El tensor de entrada debe ser el latente empaquetado y normalizado de 128 canales que devuelve ComfyUI; no se admite otra representación.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa texto; los sesgos heredados dependen del generador fuente y del decodificador.
- La licencia Apache 2.0 permite uso comercial, pero los modelos fuente (FLUX.2, FLUX.3, MOSS-Image) y el decodificador AyVAE-2D tienen sus propias licencias que deben verificarse por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y se creó el 21 de diciembre de 2026; se trata de un lanzamiento muy reciente sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/TensorForger/Steppe-Flux.2-to-AyVAE-2D
- Galería interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Espacio de ampliación: https://huggingface.co/spaces/TensorForger/Steppe
- Colección Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Modelo Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Decodificador AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- FLUX.2 dev: https://huggingface.co/black-forest-labs/FLUX.2-dev
- FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- FLUX.2 Klein 9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- FLUX.2 Klein 9B KV: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B-kv
- FLUX.2 Klein 9B FP8: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B-fp8
- FLUX.2 Klein Base 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- FLUX.2 Klein Base 9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
- FLUX.3 Image Klein: https://huggingface.co/black-forest-labs/flux-3-image-klein
- FLUX.3 Image Klein Base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- FLUX.3 Image Klein ComfyUI: https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy
- MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- MOSS-Image Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Ideogram 4: https://huggingface.co/Comfy-Org/Ideogram-4
- ERNIE-Image: https://huggingface.co/Comfy-Org/ERNIE-Image
- Lens: https://huggingface.co/Comfy-Org/Lens
- FIBO 2.0 Edit: https://huggingface.co/Comfy-Org/Fibo-2.0
