# ThalisAI/solstice-neon-sign-lora

## Resumen

Solstice Neon Sign LoRA es un adaptador de bajo rango (rank 16, 2,5 millones de parametros en fp32) desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagenes Solstice 62M en su variante d62-1211. Su funcion es transformar cualquier sprite pixel-art generado por el modelo base en un cartel de neon: el sujeto se dibuja como contorno de tubos de 1-2 px en sus propios colores, con un halo suave de 1 px, relleno oscuro y fondo transparente.

La relevancia practica del adaptador radica en que actua como un interruptor de estilo: basta anteponer la etiqueta de activacion "neon sign" al prompt para obtener el efecto completo a fuerza 1.0, mientras que sin la etiqueta el comportamiento permanece cercano al modelo base. El LoRA se distribuye en safetensors (fp32 y bf16) bajo licencia Apache 2.0, con integracion mediante nodos de ComfyUI y un script de generacion incluido en el repositorio del modelo base.

Al tratarse de un adaptador de estilo sobre un modelo de 62M de parametros, el conjunto completo cabe en GPU de consumo (1,0-1,4 GB de VRAM con el codificador de texto Prism 60M), lo que lo hace util para pipelines de sprites retro, prototipado rapido y generacion de assets 2D con estilo luminoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (adaptador, rank 16); 62M en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a text-to-image) |
| Tipos de cuantizacion | no disponible; pesos en fp32 y bf16 |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (neon-sign.safetensors en fp32, neon-sign.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 (2,5M de parametros) entrenado especificamente para los pesos d62-1211 del modelo base Solstice 62M, en formato compatible con los LoRAs propios de la release. Funciona como adaptador de estilo para text-to-image: no modifica el backbone, sino que inyecta el estilo de cartel de neon sobre la salida del modelo base cuando se detecta la etiqueta "neon sign" en el prompt.

Los datos de entrenamiento se generaron de forma sintetica a partir de los propios sprites del modelo base. Se dibujaron 253 sujetos desde captions planos; en cada sprite se fusiono el sombreado en regiones de color plano y se convirtieron el contorno exterior, los bordes entre regiones y las marcas oscuras pequenas en tubos de neon (version saturada y brillante del color mas cercano, con marrones y tostados convertidos a blanco calido). Se anadio un halo de 1 px del color del tubo, el interior se relleno con una version oscura del color del sujeto y el exterior quedo transparente. Se conservaron 238 pares. El LoRA se entreno con el sprite de neon de cada par bajo el caption plano con la etiqueta de activacion antepuesta, y los sprites planos bajo los mismos captions sin etiqueta se usaron como conjunto previo.

## Capacidades

- Generacion de sprites pixel-art con estilo de cartel de neon mediante text-to-image.
- Control de estilo por fuerza del LoRA: 0.5 aplica unos pocos bordes iluminados, 0.75 queda a medio camino y 1.0 produce el cartel completo.
- Colores de tubo derivados del caption: manzana roja con hoja verde, pez azul con cola amarilla, rana verde, pato amarillo, mago en azul.
- Fondo transparente: solo se dibuja el sujeto, su halo y su relleno oscuro, sin panel de fondo.
- Conversion de lineas interiores (hoja, cola, tapa de tetera) en tubos de neon.
- Compatible con el modelo base Regular y con los modelos Turbo (donde el efecto puede ser mas fuerte y conviene bajar la fuerza).
- Prompts sin la etiqueta "neon sign" permanecen cercanos al modelo base.
- Soporte de cuantizacion en fp32 y bf16.
- Integracion con ComfyUI a traves del nodo LoRA de Pixel Art Nodes.

## Casos de uso

- Generacion de assets de videojuego retro: el adaptador produce sprites con estetica de neon y fondo transparente, listos para importar en motores 2D sin recorte posterior, gracias a la salida sin panel de fondo.
- Creacion de iconos y emblemas luminosos para interfaces: la etiqueta "neon sign" permite obtener pictogramas de tubos de 1-2 px con halo suave para botones, logotipos o avatares en aplicaciones con tema oscuro.
- Prototipado rapido de carteles y rotulos decorativos: a fuerza 1.0 y con prompts descriptivos de color, el modelo genera variantes de un mismo sujeto cambiando la seed, util para explorar direcciones visuales antes de un encargo de diseno.
- Integracion en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes carga el adaptador dentro de un grafo existente de Solstice 62M, permitiendo activar o desactivar el estilo de neon por proyecto sin reentrenar.
- Generacion por lotes de sprites tematicos: con 238 pares de entrenamiento centrados en sujetos coloreados, el adaptador es adecuado para producir series coherentes de criaturas, objetos y personajes con el mismo lenguaje visual.
- Experimentacion academica con LoRA de estilo: el adaptador, de solo 2,5M de parametros, sirve como caso de estudio reproducible de generacion sintetica de datos de entrenamiento y de estilo condicionado por etiqueta.
- Produccion de material para redes y merchandising: la salida transparente y el halo fino facilitan la composicion sobre fondos arbitrarios en herramientas de diseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB de GPU con el codificador de texto Prism 60M; el codificador por defecto esta restringido (gated) y aumenta los requisitos.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; el modelo base de 62M no requiere datacenter.
- Cabe en consumer GPU: si, en tarjetas de gama baja y media (por ejemplo, GTX 1650, RTX 3050, RTX 4060) gracias al reducido tamano del modelo base.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M con `--lora` y `--lora-strength`; nodo LoRA de Pixel Art Nodes en ComfyUI; el formato safetensors es el mismo que usan los LoRAs de la release.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Neon Sign LoRA (este) | 2,5M (adaptador) sobre 62M | no aplica | sin benchmarks publicados | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice Rarity LoRA | no disponible | no aplica | sin benchmarks publicados | no disponible | Hugging Face |
| Solstice 62M (base) | 62M | no aplica | sin benchmarks publicados | no disponible | Hugging Face |
| Solstice Prism 60M (text encoder) | 60M | no disponible | no disponible | no disponible | Hugging Face |

Nota: la diferencia clave frente a Rarity es que Rarity mantiene el sujeto coloreado y sombreado y anade un anillo de brillo, mientras que Neon Sign sustituye el relleno del sujeto por uno oscuro y dibuja el propio sujeto como tubos.

## Limitaciones y advertencias

- Sujetos grises y blancos (caballero, silla, calavera) quedan con rellenos gris palido y tubos blancos en lugar de relleno oscuro; el caballero resulta dificil de leer.
- Sujetos marrones (bota, silla) producen tubos blanco calido o naranja.
- Las figuras se convierten en siluetas de contorno: arquero y mago conservan sus colores como tubos, pero pierden los rostros.
- El LoRA esta ajustado exclusivamente a los pesos d62-1211 del modelo base; no es portable a otras releases.
- En los modelos Turbo el efecto puede ser mas fuerte de lo deseado y requiere reducir la fuerza.
- La etiqueta de activacion "neon sign" no produce el efecto por si sola en el modelo base sin el LoRA: solo anade pequenos acentos de neon en algunos sujetos.
- El fondo transparente se mantiene, pero no se genera panel de soporte; en fondos claros el halo es muy fino y puede perder contraste.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de atribucion y aviso de licencia.
- El codificador de texto por defecto esta restringido (gated), lo que puede complicar la reproduccion de pipelines sin usar Prism 60M.
- No hay datos publicados de sesgos ni de evaluacion cuantitativa de calidad; la valoracion se basa en las notas cualitativas de la model card sobre seeds 42 y 43.
- Los prompts de ejemplo estan en ingles; no hay informacion sobre el comportamiento con otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-neon-sign-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Rarity LoRA: https://huggingface.co/ThalisAI/solstice-rarity-lora
- Solstice Prism 60M (codificador de texto): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=neon-sign
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
