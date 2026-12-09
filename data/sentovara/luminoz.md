# Sentovara/LuminoZ

## Resumen

LuminoZ es un modelo de generacion de imagenes texto-a-imagen construido por ensamblaje de dos modelos existentes sin ningun entrenamiento por gradiente. El autor, Sentovara, toma las capas iniciales de Alpha-VLLM/Lumina-Image 2.0 y las capas finales de Tongyi-MAI/Z-Image-Turbo, y las une mediante dos "juntas" calculadas en forma cerrada (regresion ridge por minimos cuadrados). El resultado es un transformador de difusion hibrido de 7.650 millones de parametros totales, de los cuales 4.950 millones corresponden al transformador de imagen.

La relevancia del modelo es metodologica: demuestra que es posible recombinar subredes de dos modelos de difusion distintos sin reentrenar, siempre que compartan el mismo formato de imagen (mismo VAE y parcheado 2x2). Las juntas se calcularon a partir de 800 fotos y leyendas de validacion de COCO 2017 en cuatro niveles de ruido, con ajuste en datos retenidos del 95,7% (junta de imagen, coseno 0,975) y del 57,6% (junta de texto, coseno 0,710).

El modelo opera a 1024 x 1024 con prompts en ingles y consume aproximadamente 18 GB de VRAM en una NVIDIA A10G, con unos 10 segundos por imagen. La licencia es mixta: las capas de imagen y el VAE son Apache 2.0, pero el codificador de texto Gemma 2 2B queda sujeto a los terminos de uso de Gemma de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion hibrido (ensamblaje de Lumina-Image 2.0 + Z-Image-Turbo) |
| Parametros totales | 7.650 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; prompts en ingles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (probado solo con prompts en ingles) |
| Licencia | Mixta: Apache 2.0 (capas de imagen, VAE, juntas) + Gemma Terms of Use (codificador de texto Gemma 2 2B) |
| Formato de pesos | safetensors (libreria diffusers) |

Desglose de componentes:

| Parte | Origen | Parametros | Porcentaje |
|---|---|---|---|
| Codificador de texto | Lumina-Image 2.0 (Gemma 2 2B) | 2.610 millones | 34% |
| Capas iniciales de imagen (embedders, refiners, capas 0-6 de 26) | Lumina-Image 2.0 | 950 millones | 12% |
| Junta de imagen + junta de texto | Calculadas, no entrenadas | 18 millones | 0,2% |
| Capas finales de imagen (capas 8-29 de 30, capa final) | Z-Image-Turbo | 3.980 millones | 52% |
| VAE | Compartido por ambos donantes | 80 millones | 1% |
| **Total** | | **7.650 millones** | |

## Arquitectura y entrenamiento

LuminoZ es un transformer de difusion para texto-a-imagen que combina dos arquitecturas compatibles en formato de imagen pero distintas en profundidad y codificador de texto. El codificador de texto es Gemma 2 2B (2.610 millones de parametros), heredado de Lumina-Image 2.0. Las capas iniciales del transformador de imagen (embedders, refiners y capas 0-6 de 26) tambien proceden de Lumina-Image 2.0 (950 millones), mientras que las capas finales (capas 8-29 de 30 y capa final) provienen de Z-Image-Turbo (3.980 millones). El VAE es el mismo en ambos donantes (80 millones).

La innovacion clave son las dos juntas calculadas en forma cerrada mediante regresion ridge por minimos cuadrados, sin ningun paso de gradiente. La junta de imagen mapea la senal de imagen de Lumina al 25% de profundidad sobre la senal de imagen de Z-Image-Turbo al 25% de profundidad. La junta de texto mapea los tokens de leyenda de Lumina sobre los de Z-Image-Turbo, emparejados por finales de palabra, ya que ambos modelos leen los prompts con modelos de lenguaje distintos; las posiciones fijas de la plantilla de prompt de Z-Image-Turbo se rellenan con valores medios almacenados. Ambas juntas se calcularon con 800 fotos y leyendas de validacion de COCO 2017 en cuatro niveles de ruido (100 fotos adicionales para elegir la fuerza del ridge y 100 reservadas para validacion). Se descartaron el codificador de texto Qwen3 de Z-Image-Turbo (4.020 millones), sus embedders, refiners y primeras 8 capas, y las ultimas 19 capas de Lumina.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 x 1024 a partir de prompts descriptivos en ingles.
- Composicion de escenas complejas con objetos, entornos y condiciones de iluminacion descritas en el prompt (por ejemplo, autobus rojo en una calle lluviosa de noche).
- Generacion determinista mediante semilla, lo que permite reproducibilidad.
- Inferencia en unos 9 pasos de muestreo, segun los ejemplos publicados.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; solo se ha probado con prompts en ingles.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Carga y muestreo mediante un unico archivo `hybrid.py` que actua como loader y sampler completo.

## Casos de uso

- Prototipado rapido de conceptos visuales: el modelo genera imagenes de 1024 x 1024 en unos 10 segundos en una A10G, adecuado para iterar sobre bocetos de producto o direccion de arte con prompts en ingles.
- Investigacion sobre fusion de modelos: sirve como referencia reproducible para estudiar tecnicas de model merging sin entrenamiento (juntas ridge en forma cerrada) aplicadas a modelos de difusion.
- Generacion de ilustraciones para documentacion tecnica: con prompts descriptivos y semilla fija se obtienen imagenes reproducibles para manuales o articulos.
- Creacion de datasets sinteticos controlados: la generacion determinista por semilla permite producir lotes de imagenes con condiciones fijas para experimentos de vision por computador.
- Pruebas de compatibilidad de arquitecturas: util para validar si dos modelos de difusion comparten formato de imagen (VAE y parcheado) y pueden recombinarse.
- Demostraciones educativas de model merging: el repositorio incluye 50 prompts de prueba y rejillas comparativas con los donantes completos y otros hibridos, utiles para ensenar el metodo.
- Evaluacion de pipelines diffusers personalizados: el cargador `hybrid.py` y el `manifest.json` permiten integrar el modelo en flujos de trabajo basados en diffusers para experimentar con samplers alternativos.

## Benchmarks y rendimiento

Evaluacion sobre 50 leyendas no vistas de COCO. La puntuacion imagen-prompt es el coseno de CLIP ViT-L/14 (mayor es mejor).

| Modelo | Puntuacion |
|---|---|
| Z-Image-Turbo, completo | 0,260 |
| Lumina-Image 2.0, completo | 0,259 |
| **LuminoZ** | **0,250** |
| LuminoZ sin la informacion de la junta de texto (primeros 10 prompts) | 0,078 |
| LuminoZ sin la informacion de la junta de imagen | no se forma imagen (precision de un paso 0,09 frente a 0,81) |

LuminoZ alcanza el 96% de la puntuacion de los donantes completos. La metrica no mide calidad de imagen. Al eliminar la informacion de cualquiera de las dos juntas el modelo deja de funcionar, lo que confirma que las imagenes se transmiten a traves de las juntas. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en una NVIDIA A10G (24 GB) segun el autor; se recomienda una GPU de 24 GB o superior.
- GPU recomendadas: NVIDIA A10G (24 GB), A100 (40/80 GB), H100 (80 GB), RTX 4090 (24 GB) y RTX A6000 (48 GB).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090). No cabe en GPU de 16 GB o menos segun los requisitos indicados.
- Opciones de despliegue: el autor proporciona un unico archivo `hybrid.py` como loader y sampler, con dependencias de torch, diffusers, transformers, accelerate, safetensors y pillow. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: aproximadamente 10 segundos por imagen a 1024 x 1024 en una A10G con 9 pasos de muestreo.
- Tamano del repositorio: 15,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros (transformador de imagen) | Contexto / resolucion | Puntuacion CLIP (50 prompts COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **LuminoZ** | 4.950 millones (7.650 millones totales) | 1024 x 1024 | 0,250 | Mixta (Apache 2.0 + Gemma Terms) | Hugging Face (Sentovara/LuminoZ) |
| Lumina-Image 2.0 | no disponible (donante) | 1024 x 1024 | 0,259 | Apache 2.0 | Hugging Face (Alpha-VLLM) |
| Z-Image-Turbo | 6.150 millones | 1024 x 1024 | 0,260 | Apache 2.0 | Hugging Face (Tongyi-MAI) |

LuminoZ queda ligeramente por debajo de ambos donantes completos en coincidencia prompt-imagen (96% del rendimiento de los donantes) y emplea menos parametros en el transformador de imagen que Z-Image-Turbo (4.950 millones frente a 6.150 millones). La comparativa se limita a los dos modelos de origen, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La junta de texto es la mas debil (reproduce el 57,6% de la senal objetivo, coseno 0,710), por lo que a veces se pierde detalle fino en el prompt.
- Solo se ha probado a 1024 x 1024 y con prompts en ingles; el comportamiento en otras resoluciones o idiomas no esta documentado.
- La puntuacion CLIP de 0,250 no mide calidad de imagen, solo coincidencia prompt-imagen; no hay evaluacion publicada de calidad estetica o fidelidad visual.
- Riesgo de alucinacion visual: al ser un modelo generativo de difusion, puede producir elementos no solicitados o interpretaciones erroneas de prompts ambiguos.
- Sesgos conocidos: no documentados por el autor; al derivar de modelos entrenados con datos web, es probable que herede sesgos de representacion de los donantes.
- Restricciones de licencia: el codificador de texto Gemma 2 2B esta sujeto a los Gemma Terms of Use, incluida la seccion 3.2 y la Gemma Prohibited Use Policy; el uso comercial requiere aceptar dichos terminos. Las capas de imagen, el VAE y las juntas son Apache 2.0.
- El modelo requiere cargar codigo Python personalizado (`hybrid.py`) desde el repositorio, lo que implica confiar en el codigo del autor para su ejecucion.
- No se han publicado cuantizaciones, por lo que el despliegue en hardware de menos de 24 GB no esta soportado segun la documentacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/LuminoZ
- Aviso de licencias (NOTICE): https://huggingface.co/Sentovara/LuminoZ/blob/main/NOTICE
- Modelo base Lumina-Image 2.0: https://huggingface.co/Alpha-VLLM/Lumina-Image-2.0
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Trabajo previo Sentovara/Frankenstein: https://huggingface.co/Sentovara/Frankenstein
- Trabajo previo Sentovara/OMQ-8.1B: https://huggingface.co/Sentovara/OMQ-8.1B
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
