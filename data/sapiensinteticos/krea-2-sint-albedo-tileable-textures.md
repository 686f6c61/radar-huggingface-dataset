# Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures

## Resumen

Sint Albedo es un adaptador LoRA para generación de texturas de videojuego en formato albedo (mapa difuso plano, cenital y sin iluminación), diseñado para producir materiales que tilean sin costuras. Lo desarrolla Sapiensintéticos y se distribuye como un adaptador sobre el modelo base Krea 2 Turbo, con variantes compiladas para MOSS Image (1.0 y 1.1) y Z-Image Turbo. Su función es convertir modelos de texto-a-imagen de propósito general en una herramienta específica de producción de assets para motores de juego, evitando el aspecto de "fotografía de producto" que estos modelos suelen dar por defecto.

El adaptador emplea la palabra de activación `sintalbedo` seguida de la descripción del material y de lo que varía en él. En Krea 2 los materiales orgánicos tilean sin necesidad de nodo de tiling, lo que elimina un paso habitual en el pipeline de texturizado. El repositorio ocupa 0,7 GB y contiene cuatro ficheros safetensors de entre 138 MB y 218 MB según la versión de destino.

Es relevante ahora porque ataca un cuello de botella concreto del desarrollo de juegos indie y de prototipado rápido: la generación de mapas de material coherentes y repetibles a partir de texto, con control explícito de escala, profundidad y patrón mediante la fuerza del LoRA y la resolución cuadrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión texto-a-imagen |
| Parametros totales | no disponible (adaptador; pesos en ficheros de 138-218 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusión) |
| Tipos de cuantizacion | safetensors en precisión nativa; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos) |
| Licencia | sint-fyi-model-license (license: other) |
| Formato de pesos | safetensors (diffusers / ComfyUI) |

Variantes de fichero incluidas en el repositorio:

| Fichero | Modelo destino | Version | Tamano |
|---|---|---|---|
| krea-2-sint-albedo-tileable-textures_zit-1-0.safetensors | Z-Image Turbo | ZIT 1.0 | 162 MB |
| krea-2-sint-albedo-tileable-textures_moss-1-1.safetensors | MOSS Image | MOSS 1.1 | 138 MB |
| krea-2-sint-albedo-tileable-textures_moss-1-0.safetensors | MOSS Image | MOSS 1.0 | 138 MB |
| krea-2-sint-albedo-tileable-textures_krea-1-0.safetensors | Krea 2 | Krea 1.0 | 218 MB |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base de difusión para especializarlo en un dominio visual concreto. El modelo base declarado es krea/Krea-2-Turbo, un modelo de difusión texto-a-imagen de la familia Krea 2, y el adaptador se ha compilado además para MOSS Image 1.0/1.1 y Z-Image Turbo, lo que indica un entrenamiento o destilado cruzado entre arquitecturas compatibles. El repositorio no documenta el número de pasos de entrenamiento, el volumen del dataset ni la composición de las imágenes utilizadas.

La innovación técnica principal no está en la arquitectura sino en el objetivo de entrenamiento: producir mapas albedo planos, cenitales y sin iluminación horneada, con repetición sin costuras en materiales orgánicos sobre Krea 2. El control de la fuerza del LoRA permite ajustar el compromiso entre profundidad aparente y planitud (0,8 en Krea conserva más profundidad a costa de inclinar la cámara; 1,2 aplana más y reduce la escala; en MOSS 1.1 se recomienda fijar 1,0 porque valores menores reorganizan el patrón sin recuperar profundidad). La restricción a encuadre cuadrado es deliberada: los formatos panorámicos rompen la repetición.

## Capacidades

- Generación de mapas albedo de materiales: roca, piedra, hierba, metal, arcilla, madera y superficies de fantasía o ciencia ficción.
- Texturas tileables sin costuras en materiales orgánicos sobre Krea 2, sin nodo de tiling externo.
- Control de escala y profundidad mediante la fuerza del LoRA y la resolución.
- Estilización controlada: desde fotorrealismo de material hasta estilizado pintado a mano para juegos de fantasía.
- Compatibilidad con múltiples bases: Krea 2 Turbo, MOSS Image 1.0/1.1 y Z-Image Turbo mediante ficheros específicos.
- Uso en ComfyUI colocando el fichero en `models/loras` y cargándolo sobre el modelo base.
- Uso como API sin GPU a través del servicio de Sapiensintéticos.
- Soporte de pago por llamada para agentes mediante USDC en Base a través de x402.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio; es un modelo exclusivamente de generación de imagen.

## Casos de uso

- Producción de materiales para motores de juego: generar el mapa difuso de un material (piedra, metal, hierba) con encuadre cenital y plano, listo para importar en Unity o Unreal como textura base de un material PBR.
- Prototipado rápido de niveles: crear un set coherente de texturas para un blockout en minutos, con prompts como el de suelo de metal sci-fi con placas, remaches y franjas de peligro.
- Texturizado de superficies tileables en Krea 2: suelos de cueva, caminos de adoquín con musgo o losas de cristal alienígena que deben repetirse sin costura en grandes extensiones de terreno.
- Dirección de arte estilizada: generar hierba pintada a mano con estética de fantasía para juegos con look no fotorrealista, ajustando la fuerza del LoRA para conservar el estilo.
- Generación por API en pipelines de CI/CD de assets: llamar al endpoint de Sapiensintéticos a 0,05 USD por imagen para producir variantes de material de forma automatizada sin disponer de GPU local.
- Agentes autónomos con pago por uso: un agente con monedero puede solicitar texturas vía x402 pagando en USDC en Base por cada llamada, integrándose en flujos de generación de contenido sin intervención humana.
- Iteración de material con semilla fija: los ejemplos de la model card usan semillas concretas (101, 202) y pasos bajos (9-10 con CFG 1), lo que permite reproducir y variar un material manteniendo coherencia entre iteraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí documenta parámetros de inferencia de los ejemplos, que pueden tomarse como referencia de rendimiento práctico:

| Receta | Pasos | CFG | Sampler | Semilla | Resolucion |
|---|---|---|---|---|---|
| Roca de lava enfriada | 10 | 1 | euler | 101 | 2048x2048 |
| Suelo de cristal alienigena | 9 | 1 | euler | 101 | 2048x2048 |
| Hierba de fantasia pintada | 9 | 1 | euler | 101 | 2048x2048 |
| Suelo de metal sci-fi | 9 | 1 | euler | 101 | 2048x2048 |
| Arcilla desertica agrietada | 30 | 3 | euler | 202 | 2048x2048 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base. El adaptador en sí ocupa entre 138 MB y 218 MB, por lo que el requisito dominante es el del modelo de difusión subyacente.
- GPU recomendadas: no disponible en la información proporcionada. Para resolución 2048x2048 con modelos de difusión de este tipo se suele requerir VRAM alta, pero no hay dato confirmado para estas bases concretas.
- GPU de consumo: no confirmado; la viabilidad en RTX 4090 u otras GPU de consumo depende del modelo base y de la resolución, no del LoRA.
- Despliegue: ComfyUI (copiar el fichero a `models/loras` y cargarlo sobre Krea 2, MOSS Image o Z-Image Turbo), librería diffusers, y API gestionada de Sapiensintéticos sin GPU.
- Latencia y throughput: no disponibles. Los ejemplos usan 9-10 pasos con CFG 1 en Krea 2, lo que sugiere una generación relativamente rápida en la base Turbo, pero no se aportan tiempos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. A continuación se comparan únicamente los atributos documentados frente a alternativas genéricas de la misma categoría (LoRA de texturas para difusión):

| Modelo | Tipo | Bases compatibles | Tileable | Licencia | Distribucion |
|---|---|---|---|---|---|
| Sint Albedo (este) | LoRA de texturas albedo | Krea 2 Turbo, MOSS 1.0/1.1, Z-Image Turbo | Si, en organicos sobre Krea 2 | sint-fyi-model-license | HF, ComfyUI, API, x402 |
| LoRA de texturas genericos | LoRA de estilo/material | Variable segun autor | No garantizado | Variable | Principalmente Civitai |
| Modelo base sin LoRA | Difusion texto-a-imagen | no aplica | No | Segun base | HF / APIs |

No se dispone de comparación cuantitativa de calidad, fidelidad de tileado ni velocidad frente a otras alternativas.

## Limitaciones y advertencias

- Solo funciona con encuadre cuadrado: los formatos panorámicos rompen la repetición de la textura.
- En MOSS 1.1 la fuerza debe fijarse en 1,0; valores menores reorganizan el patrón sin recuperar profundidad.
- En Krea 2, la fuerza 0,8 conserva más profundidad pero puede inclinar la cámara, lo que rompe el requisito de vista cenital.
- El tileado sin costuras solo está garantizado en materiales orgánicos sobre Krea 2; en otras bases o materiales no se documenta.
- No se documentan idiomas soportados; los ejemplos están en inglés y no hay evidencia de buen rendimiento con prompts en castellano.
- Riesgo de alucinación visual: el modelo puede introducir elementos no solicitados en el material; no hay evaluación publicada de fidelidad.
- Sesgos: no documentados, pero al ser un modelo de difusión entrenado sobre imágenes de texturas puede heredar sesgos estéticos del dataset del modelo base.
- Licencia `sint-fyi-model-license`: es una licencia "other" con términos propios recogidos en LICENSE.md; es imprescindible revisarla antes de uso comercial, ya que no se detallan aquí las restricciones.
- Dependencia del modelo base: el rendimiento y la calidad final dependen de Krea 2 Turbo, MOSS Image o Z-Image Turbo, con sus propias licencias y requisitos.
- El uso vía API tiene coste de 0,05 USD por imagen y el pago con x402 en USDC sobre Base requiere infraestructura de monedero para agentes.
- No hay benchmarks publicados, por lo que la calidad frente a alternativas no está cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Pagina en Civitai: https://civitai.com/models/3049124
- API y precios: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-albedo
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
