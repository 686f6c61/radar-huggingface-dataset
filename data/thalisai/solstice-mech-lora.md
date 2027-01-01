# ThalisAI/solstice-mech-lora

## Resumen

Solstice Mech LoRA es un adaptador LoRA de bajo rango (rank 8) para el modelo de generación de imágenes Solstice 62M, desarrollado por ThalisAI. Su función es especializar al modelo base en la generación de sprites pixel-art de mechs: máquinas de guerra bípedas, walkers con patas de ave, cuerpos arácnidos y cuadrúpedos, orugas de tanque, ruedas y bases flotantes, con cúpulas de cabina, cañones de brazo, lanzamisiles de hombro y contorno oscuro limpio.

El adaptador se activa anteponiendo el token de disparo `mech,` al principio del prompt. Sin ese token, el LoRA no altera sustancialmente las salidas del modelo base, lo que permite mantenerlo cargado mientras se generan otros tipos de sprites. Es relevante porque demuestra una estrategia de especialización muy económica: un LoRA de rank 8 sobre un modelo de 62 millones de parámetros permite obtener consistencia de estilo y detalle estructural en una categoría concreta sin reentrenar el modelo completo.

La versión actual (d62-1224, reentrenada el 30 de diciembre de 2026) se distribuye en safetensors, en fp32 y bf16, bajo licencia Apache 2.0, y es compatible con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; rank 8 |
| Parametros totales | No disponible (el adaptador tiene rank 8; el modelo base, Solstice 62M, tiene 62 millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mech.safetensors` en fp32 y `mech.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 8 que se inyecta sobre el modelo base Solstice 62M (release d62-1224, versión 1.0, en su variante Regular), aunque el autor indica que también funciona sobre las variantes Turbo, donde el efecto puede ser más intenso y conviene reducir la fuerza del adaptador. El formato de fichero coincide con el de los LoRA propios del release del modelo base. La inferencia se realiza con el script `generate.py` del repositorio base, que antepone automáticamente el prefijo `pixel art, 32px, ` al prompt.

El conjunto de entrenamiento procede del dataset publicado `ThalisAI/solstice-mech-lora-dataset` y consta de aproximadamente 1700 sprites de un único mech, generados con Krea 2 y el LoRA de pixel-art del propio autor a partir de prompts escritos, y posteriormente releídos a 32×32, verificados para comprobar que contienen un mech completo y centrado, y etiquetados manualmente. Los diseños abarcan desde exploradores ligeros hasta mechs de asalto, en varios colores, niveles de desgaste, poses y vistas (lateral, frontal y tres cuartos; no se incluyeron vistas cenitales). Los diseños completos de ambas rondas de generación se reservaron para validación. Respecto al fichero de la versión anterior (`v1/`), la versión actual añade una segunda ronda de redibujados de los mismos diseños.

## Capacidades

- Generación de sprites pixel-art de mechs a 32×32 píxeles con control por prompt de colores, partes, vista y orientación.
- Control del tipo de cuerpo: bípedos, walkers con patas de ave, arácnidos, cuadrúpedos, orugas, ruedas y bases flotantes.
- Control de detalles: cúpulas de cabina, ojos luminosos, cañones de brazo, lanzamisiles de hombro, manos con pinza, mochilas y contorno oscuro limpio.
- Token de disparo `mech,`: activa el estilo; los prompts sin el token apenas se modifican, permitiendo mantener el LoRA cargado para otros sprites.
- Ajuste de intensidad mediante `--lora-strength`: 0.75 a 1.0 para el efecto completo; a 0.5 el cambio se reduce a sombreado más oscuro y contorno más limpio.
- Compatibilidad con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B (entrenado con los tres).
- Composición con dos modos de calidad: Turbo de 20 pasos con Prism 60M (configuración por defecto) o calidad completa con el modelo Regular y T5Gemma 2B.
- Integración en ComfyUI mediante el nodo LoRA de `comfyui-pixel-art-nodes`.

## Casos de uso

- Generación de assets para videojuegos 2D: producción de sprites de unidades mech a 32×32 listos para importar en un motor o atlas de sprites, con control de vista y orientación para cubrir las direcciones necesarias.
- Iteración rápida de conceptos de diseño: explorar variantes de un mismo mech (colores, armas, tipo de locomoción) variando el prompt y la semilla con el Turbo de 20 pasos, que reduce el coste por muestra.
- Creación de conjuntos coherentes de enemigos o unidades: al activar el LoRA únicamente con el token `mech,`, se puede mantener cargado y alternar entre sprites de mechs y otros objetos sin recargar el pipeline.
- Prototipado en ComfyUI: pipelines visuales en los que el nodo LoRA de `comfyui-pixel-art-nodes` aplica el adaptador sobre Solstice 62M para generar y revisar sprites de forma interactiva.
- Producción de material para roguelikes o juegos tácticos con rejilla: el formato de 32×32 y la vista lateral o frontal encajan directamente con la rejilla de tiles y las animaciones por fotograma clave.
- Ilustración y merchandising retro: generación de sprites para camisetas, pósteres o stickers pixel-art con una estética consistente entre piezas.
- Investigación sobre adaptadores de bajo rango: caso de estudio reproducible con dataset y código publicados para analizar el efecto de un LoRA de rank 8 sobre un modelo de 62 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor documenta únicamente comparaciones cualitativas mediante imágenes de muestra: doce captions de mech con el token de disparo comparando el modelo base frente al LoRA a fuerzas 0.5, 0.75 y 1.0, y ocho captions sin el token (manzana, espada, gato, coche deportivo, barco, cohete, poción y autobús escolar) para mostrar que las salidas permanecen cercanas a las del modelo base con pequeños cambios de color.

## Requisitos de hardware

- VRAM para el adaptador: el fichero LoRA es mínimo (repo de 0.0 GB; `mech.bf16.safetensors` ocupa la mitad que la versión fp32), por lo que el coste añadido sobre el modelo base es despreciable.
- VRAM para el modelo base: Solstice 62M tiene 62 millones de parámetros, por lo que cabe holgadamente en cualquier GPU de consumo; no se han publicado cifras exactas de VRAM.
- Configuración por defecto: Turbo de 20 pasos con el codificador de texto Prism 60M, la opción más ligera.
- Configuración de calidad completa: modelo Regular con T5Gemma 2B, más lento y con un codificador de texto de descarga restringida (gated).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo base, cualquier GPU moderna de consumo es suficiente.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; integración en ComfyUI mediante `comfyui-pixel-art-nodes`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de pixel-art sobre modelos de difusión pequeños); el único punto de referencia documentado es el propio modelo base Solstice 62M sin el adaptador.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Mech LoRA | LoRA rank 8 sobre 62M | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Solstice 62M (base) | 62M | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Conteo impreciso de partes: una rueda única puede salir como dos o tres, y un mech de dos piernas puede acabar con cuatro patas.
- Los mechs grandes y recargados (diseños heavy y assault con muchas armas) son los menos consistentes, y los cañones largos pueden tocar el borde del encuadre.
- A fuerza 1.0 los sprites resultan algo más oscuros y uniformes que los del modelo base; bajar a 0.75 conserva más del dibujo original del caption.
- No se entrenó con vistas cenitales; solo lateral, frontal y tres cuartos.
- Sobre las variantes Turbo del modelo base el efecto puede ser más intenso de lo esperado y conviene reducir la fuerza.
- Sin el token `mech,` el LoRA puede introducir pequeños cambios de color en sprites ajenos (el autor documenta un cohete que pierde su ventana redonda).
- Riesgo de alucinación de detalles no pedidos en el prompt (partes adicionales, armas extra) derivado de la generación por difusión; no hay evaluación cuantitativa publicada.
- No hay información sobre sesgos, cobertura de idiomas en los prompts ni comportamiento fuera del dominio pixel-art.
- Licencia Apache 2.0: permite uso comercial, pero el codificador T5Gemma 2B es una descarga restringida con sus propias condiciones.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que no existe validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-mech-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset de entrenamiento: https://huggingface.co/datasets/ThalisAI/solstice-mech-lora-dataset
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel-art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
