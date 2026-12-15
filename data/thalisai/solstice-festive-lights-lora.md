# ThalisAI/solstice-festive-lights-lora

## Resumen

Solstice Festive Lights LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo de generación de imágenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su función es concreta: al anteponer la etiqueta `festive lights` a cualquier caption, el sujeto representado aparece decorado con una cadena de bombillas navideñas de colores (rojo, verde, amarillo y azul) enrollada alrededor de su cuerpo, manteniendo la forma y la paleta originales del sprite.

El adaptador tiene rango 16, 2,5 millones de parámetros en fp32 y se distribuye en formato safetensors. Está entrenado específicamente sobre los pesos de la versión d62-1211 del modelo base y no es compatible con otras versiones. Es relevante para creadores de assets pixel art que necesitan variantes estacionales de sprites existentes sin reentrenar el modelo completo ni perder la coherencia de estilo del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión Solstice 62M |
| Parámetros totales | 2,5 millones (rango 16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible (entrada basada en captions en inglés según los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

El adaptador aplica rango 16 sobre todas las capas lineales de atención y MLP del modelo base, además de las capas de píxel. El entrenamiento se realizó con AdamW a tasa 2e-4, batch de 16 y 1.500 pasos, con mirroring activado. La mitad de cada batch corresponde al conjunto prior: los 239 sprites originales sin la etiqueta activadora, de modo que el modelo conserva el comportamiento del base cuando no se usa el trigger.

Los datos de entrenamiento se generaron a partir de 239 sprites del propio modelo base, redibujados con cadenas de luces mediante el modelo de imagen Krea 2 y un LoRA de pixel art del mismo autor, en modo image-to-image con fuerza 0,9 y devueltos a resolución 32×32. Cada par (sprite original, sprite redibujado) se entrenó bajo el caption original con la etiqueta `festive lights` antepuesta. Se reservaron 23 pares para validación y ninguno de los 16 sujetos mostrados en las imágenes de muestra pertenece al conjunto de entrenamiento. La pérdida de validación bajó de 0,2202 en el modelo base a 0,1837 en el paso 750 y se estabilizó entre 0,1828 y 0,1831 hasta el paso 1.500; se publicó el checkpoint de 750 pasos por su menor deriva respecto al base sin trigger (1,9 % de aumento de pérdida sobre 256 sprites de validación sin activador).

## Capacidades

- Generación de sprites pixel art de 32×32 con una cadena de bombillas navideñas de colores enrollada al sujeto.
- Preservación de la forma, la pose y la paleta del sujeto original; las bombillas se añaden como elemento superpuesto.
- Control de intensidad mediante el parámetro de fuerza del LoRA: 0,75 a 1,0 para el efecto completo, 0,5 para un efecto parcial y 1,25 para mayor densidad de bombillas.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser más intenso y requiere reducir la fuerza).
- Comportamiento casi idéntico al modelo base cuando el caption no incluye la etiqueta `festive lights`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües verificadas; es exclusivamente un adaptador de estilo text-to-image.

## Casos de uso

- Generación de assets navideños para videojuegos: a partir de un catálogo de sprites ya existente, aplicar el LoRA con la etiqueta `festive lights` produce variantes estacionales coherentes con el estilo del juego sin redibujar cada sprite a mano.
- Eventos y promociones de temporada en tiendas o apps: generar versiones decoradas de iconos y avatares para campañas de diciembre manteniendo la identidad visual del producto.
- Creación de packs de sprites temáticos: combinar el LoRA con captions descriptivos para producir conjuntos completos (animales, objetos, personajes) con un motivo navideño uniforme.
- Prototipado rápido de escenas pixel art: usar el adaptador para explorar variantes decoradas de un sujeto antes de decidir el diseño final, con control de fuerza para ajustar la densidad de bombillas.
- Ilustración de contenido editorial o tarjetas digitales: generar imágenes pequeñas de 32×32 ampliables para cabeceras, fondos o elementos decorativos de temática festiva.
- Integración en pipelines de ComfyUI: cargar el LoRA mediante el nodo de Pixel Art Nodes y encadenarlo con otros LoRA del mismo modelo base para combinar estilos (por ejemplo, festivo y otro motivo) en un flujo de trabajo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son de entrenamiento y validación: pérdida de validación de 0,2202 (base) a 0,1837 (paso 750) sobre 23 pares reservados, y un aumento del 1,9 % de pérdida sobre 256 sprites sin trigger respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU si se usa el codificador de texto Prism 60M en lugar del codificador por defecto (que está restringido y requiere acceso).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el modelo base es de 62M de parámetros y el LoRA añade 2,5M.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050 o superiores.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, o ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput estimados: no disponibles. La generación de muestra usó 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Festive Lights LoRA | LoRA de estilo sobre Solstice 62M | 2,5M (rango 16) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Otros LoRA de Solstice 62M | LoRA de estilo | No disponible | No disponible | Apache 2.0 (según el listado del autor) | Hugging Face, listado bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art para Krea 2 | No disponible | No disponible | No disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

No se dispone de datos de rendimiento comparativos entre estos adaptadores en la información proporcionada.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos de la versión d62-1211 del modelo base; no funciona con otras versiones.
- El cable de las luces apenas se insinúa a 32 píxeles: la cadena se lee como una secuencia de píxeles de color con una línea oscura entre ellos en sujetos grandes.
- El efecto se aprecia peor en sujetos con mucho detalle o colores muy variados, ya que las bombillas compiten visualmente con el propio sprite.
- A fuerza 1,25 las bombillas se vuelven más densas y pueden tapar detalles pequeños del sujeto.
- En los modelos Turbo el efecto puede ser más fuerte de lo esperado y requiere reducir la fuerza del LoRA.
- El codificador de texto por defecto está restringido; es necesario usar el alternativo Prism 60M o solicitar acceso.
- Riesgo de alucinación y sesgos: no hay datos publicados sobre sesgos del adaptador; al ser un LoRA de estilo entrenado con 239 sprites, su generalización a sujetos muy distintos de los del conjunto de entrenamiento no está garantizada.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales, pero el modelo base y el codificador de texto tienen sus propias condiciones que deben revisarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-festive-lights-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
