# wangyunf/AURORAL-Mist

## Resumen

AURORAL Mist 1.0 (极光雾梦) es un LoRA de difusión para generación de imagen texto-a-imagen, desarrollado por el usuario wangyunf y publicado el 25 de diciembre de 2026. Está entrenado sobre la familia de modelos base Krea 2 y se especializa en ilustración anime y 2D, con una optimización explícita de la iluminación facial para reducir la probabilidad de sombras duras o rostros parcialmente oscurecidos.

Forma parte de la serie AURORAL junto a AURORAL Nostalgia (极光旧梦), orientada esta última a estética fotorrealista y cinematográfica. El autor distribuye cuatro variantes con rangos de LoRA distintos (r128, r64, r32 y r16) para ajustar el equilibrio entre fidelidad al estilo y tamaño del fichero. El repositorio ocupa 1,7 GB y acumula 1.107 descargas.

Su relevancia actual radica en que ofrece un ajuste ligero y de bajo coste computacional que se aplica sobre un modelo de generación desplegable en GPU de consumo, con licencia propia que permite uso comercial de las imágenes y fusiones del modelo, pero prohíbe la redistribución de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión Krea 2, librería diffusers |
| Parametros totales | No disponible (el tamaño de fichero refleja solo el adaptador: 872 MB en r128) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | No disponible para el LoRA; el modelo base indicado en la model card es Krea 2 Turbo `krea2_turbo_nvfp4` (NVFP4) |
| Idiomas soportados | No disponible |
| Licencia | `auroral-nostalgia` (licencia personalizada, campo `license: other`) |
| Formato de pesos | safetensors |

Rangos disponibles del adaptador:

| Variante | Fichero | Tamano | SHA-256 (prefijo) |
|---|---|---:|---|
| r128 | `krea2_auroraMist(极光雾梦)-AURORAL-1.0_r128.safetensors` | 872 MB | `F40201D93CFCC04D…` |
| r64 | `krea2_auroraMist(极光雾梦)-AURORAL-1.0_r64.safetensors` | 436 MB | `021D50AE04BD5DBF…` |
| r32 | `krea2_auroraMist(极光雾梦)-AURORAL-1.0_r32.safetensors` | 218 MB | `E0AA5ABE4FE643C0…` |
| r16 | `krea2_auroraMist(极光雾梦)-AURORAL-1.0_r16.safetensors` | 109 MB | `14B28EAC7241201A…` |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) diseñado para inyectarse en el modelo de difusión Krea 2. La model card especifica el montaje completo: modelo base Krea 2 Turbo con cuantización NVFP4 (`krea2_turbo_nvfp4`, del que se menciona que sirve cualquier otra variante de Krea 2), codificador de texto `qwen3vl_4b` con `type=krea2` y VAE `qwen_image_vae`. El adaptador se carga mediante el nodo `LoraLoaderModelOnly` con `strength_model = 1.0`, ajustable en el intervalo 0,8–1,5.

No se publican detalles sobre el dataset de entrenamiento, el número de imágenes, la composición del corpus, los pasos de entrenamiento ni los hiperparámetros empleados. Tampoco se indica si hubo fases de optimización con preferencias. La única información sobre el enfoque de entrenamiento es cualitativa: el ajuste persigue una representación más limpia del estilo anime y una mayor probabilidad de iluminación frontal uniforme sobre el rostro, reduciendo casos de sombra en media cara.

## Capacidades

- Generación de imagen texto-a-imagen con énfasis en ilustración anime, 2D y cel shading.
- Mejora de la iluminación facial: la model card indica que aumenta la probabilidad de luz frontal uniforme y reduce sombras que cruzan la cara.
- Compatibilidad con prompts de gran longitud: el autor recomienda una estructura de seis segmentos (sujeto, plano, luz, fondo, paleta y estilo).
- Funciona sin palabras de activación (trigger words) explícitas.
- Control de estilo mediante indicaciones textuales: sugiere incluir `anime illustration`, `cel shading` y `clean lineart`, y evitar términos fotorrealistas como `photograph`.
- Modulación opcional de luz facial mediante frase de prompt: `soft even frontal fill light on the face, both eyes clearly lit and visible, no shadow crossing the face`.
- No se documentan capacidades de visión, audio, tool calling ni agentes: es un modelo puramente generativo de imagen.

## Casos de uso

- Ilustración de personajes para obras de cómic o novela ligera: el LoRA produce trazos limpios y sombreado plano de tipo cel shading, adecuado para publicación episódica con coherencia estilística entre capítulos.
- Generación de ilustraciones para marketing digital y redes sociales: el ajuste permite crear piezas anime con rostros bien iluminados, un punto crítico en retratos de portada y avatares.
- Producción de material para videojuegos indie: generación de arte conceptual de personajes y fondos en estilo anime bajo demanda, reduciendo el coste frente a la contratación de un ilustrador para fases tempranas.
- Diseño de avatar y merchandising personalizado: la licencia permite uso comercial de las imágenes y trabajos por encargo, lo que habilita servicios de retratos estilizados para clientes.
- Prototipado rápido de storyboards para animación: las cuatro variantes de rango permiten iterar con r16/r32 durante la exploración de ideas y saltar a r128 cuando se necesita detalle final.
- Generación de arte en pipelines automatizados con diffusers: al ser un LoRA estándar en formato safetensors, se integra en scripts de Python (`peft`/`diffusers`) para producción por lotes de ilustraciones con control de semilla y prompt fijo.
- Fusión y ajuste del propio LoRA: la licencia autoriza fusiones y modificaciones del modelo, útil para equipos que quieran mezclarlo con otros adaptadores o reentrenar parcialmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, evaluación humana) ni comparaciones con otros LoRA de estilo anime.

## Requisitos de hardware

- El adaptador por sí solo ocupa entre 109 MB (r16) y 872 MB (r128); el coste computacional real depende del modelo base Krea 2 Turbo y del codificador `qwen3vl_4b`, cuyos requisitos completos no se detallan en la información disponible.
- La model card menciona la variante `krea2_turbo_nvfp4` (cuantización NVFP4), pensada para GPUs de arquitectura Blackwell, y afirma que sirve cualquier otra variante de Krea 2.
- No se especifica VRAM mínima, GPU recomendada ni si cabe en GPUs de consumo. No disponible.
- El uso mediante `LoraLoaderModelOnly` y `strength_model` sugiere un flujo de despliegue con ComfyUI y la librería diffusers; no se documentan opciones como llama.cpp, Ollama, vLLM ni TGI (no son aplicables a un modelo de imagen).
- Parámetros de inferencia recomendados por el autor: sampler euler, programador simple, 8–10 pasos, CFG 1.0, resolución de 1024 en el lado corto y prompt negativo vacío. No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Specialización | Tamano del adaptador | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AURORAL Mist | LoRA | Krea 2 | Anime / 2D, luz facial uniforme | 109 MB – 872 MB | auroral-nostalgia (comercial permitida, redistribución prohibida) | Hugging Face, GitHub, Civitai |
| AURORAL Nostalgia | LoRA | Krea 2 | Fotorrealista / cinematográfico | No disponible | auroral-nostalgia (misma serie) | Repositorio de la serie |
| Otros LoRA anime sobre Krea 2 | LoRA | Krea 2 | Estilo anime genérico | No disponible | Variable | No disponible |

La comparativa se limita a la serie del propio autor: en la información proporcionada no aparece ningún otro modelo de la misma categoría (LoRA anime para Krea 2) del que se puedan extraer parámetros o rendimiento. No disponible.

## Limitaciones y advertencias

- **Incompatibilidad con AURORAL Nostalgia**: la model card advierte explícitamente de que no se deben cargar ni apilar ambos LoRA a la vez; hay que elegir uno según el tema (anime o realista).
- **Un solo fichero por ejecución**: no se deben apilar las distintas variantes r128/r64/r32/r16; la recomendada es r128 para máxima calidad y detalle.
- **Licencia restrictiva**: permite uso comercial de las imágenes generadas, obras derivadas, fusiones y trabajos por encargo, pero prohíbe la reventa o redistribución de los ficheros del modelo. El texto completo está en la URL de la licencia del repositorio de GitHub.
- **Sesgos y alucinaciones**: no se documentan estudios de sesgo. Como modelo generativo de imagen, puede producir anatomía incorrecta (manos, ojos), texto ilegible dentro de la imagen y artefactos propios de la difusión; la ausencia de benchmark no permite cuantificarlo.
- **Idiomas**: no disponibles. No se indica si los prompts deben escribirse en inglés, aunque los ejemplos de la model card están en inglés.
- **Contexto y resolución**: el esquema de muestreo recomendado es de solo 8–10 pasos con CFG 1.0 y lado corto de 1024, lo que condiciona el nivel de detalle alcanzable frente a configuraciones de más pasos.
- **Trazabilidad del entrenamiento**: al no publicarse dataset ni hiperparámetros, la reproducibilidad del ajuste es limitada.
- **Compatibilidad de cuantización**: el uso de NVFP4 apunta a GPUs Blackwell; en otras arquitecturas será necesario emplear otra variante de Krea 2, cuyos requisitos no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangyunf/AURORAL-Mist
- Espejo de descarga en China: https://hf-mirror.com/wangyunf/AURORAL-Mist
- Repositorio GitHub y release v1.0: https://github.com/AURORAL793/AURORAL-Mist/releases/tag/v1.0
- Licencia: https://github.com/AURORAL793/AURORAL-Mist/blob/main/LICENSE.md
- Página en Civitai (31 imágenes de ejemplo): https://civitai.com/models/3093360
- Tutorial en Bilibili: https://www.bilibili.com/video/BV15zk9zeEpU/
