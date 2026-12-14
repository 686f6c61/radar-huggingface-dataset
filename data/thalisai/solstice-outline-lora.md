# ThalisAI/solstice-outline-lora

## Resumen

Solstice Outline LoRA es un adaptador LoRA de estilo para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es activar un modo de dibujo a linea: al anteponer la etiqueta `outline only` a cualquier caption, el modelo genera un contorno de un pixel de grosor con interior transparente y unas pocas lineas interiores, sin colores de relleno. Es un adaptador de estilo, no un modelo independiente, y solo es compatible con los pesos de la version d62-1211 del modelo base.

El adaptador tiene rango 16, 2,5 millones de parametros en fp32 y se distribuye en un unico archivo `outline.safetensors`. Su relevancia radica en que demuestra un caso de uso muy especifico y controlable: separar el line art del relleno de color en un modelo de pixel art de solo 62 millones de parametros, algo util para pipelines de sprites, prototipado de assets y flujos de trabajo en ComfyUI. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M, un modelo de difusion text-to-image |
| Parametros totales | 2,5 millones (solo el adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion) |
| Tipos de cuantizacion | no disponible; el adaptador se publica en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`outline.safetensors`, rango 16, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel (`all+pix`). El modelo base, Solstice 62M, es un modelo de difusion text-to-image de 62 millones de parametros especializado en pixel art de 32 px. El LoRA se entreno sobre los propios sprites del modelo base, a los que se aplico una edicion de imagen exacta para conservar el contorno y las lineas oscuras mas fuertes como tinta y limpiar el resto a transparente.

El conjunto de entrenamiento consta de 253 sujetos dibujados a partir de captions planos, de los que se conservaron 239 pares; 24 pares se reservaron para validacion y ninguno de los 16 sujetos de las imagenes de muestra esta en el conjunto. La receta uso AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup), batch 16, 1.500 pasos y preservacion de prior en la mitad de cada batch (los 239 sprites planos sin la etiqueta). Se activo el espejado horizontal con intercambio de izquierda y derecha en el caption. La perdida de validacion bajo de 0,2231 en el modelo base a 0,1482 a los 1.500 pasos; se publica el checkpoint de 1.500 pasos porque borra los rellenos de forma mas completa que el de 750.

## Capacidades

- Generacion de line art a partir de texto: con la etiqueta `outline only` al inicio del caption, produce contornos cerrados de un pixel con interior transparente.
- Estilo de tinta oscura sobre fondo transparente, pensado para visualizarse sobre fondo claro.
- Control por fuerza del LoRA: a fuerza 1.0 actua como interruptor; a 0.5 solo aproximadamente la mitad de los sujetos salen como contorno; a 0.75 quedan restos de color.
- Compatibilidad con captions sin la etiqueta: los prompts sin `outline only` apenas se alteran, por lo que el LoRA puede permanecer cargado para otros sprites.
- Generacion de sprites de pixel art de 32 px (heredada del modelo base).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica a un modelo de difusion de imagenes).

## Casos de uso

- Prototipado de sprites para videojuegos: generar contornos limpios y transparentes de objetos (teteras, setas, sillas) para luego colorear manualmente o en un pipeline posterior, aprovechando que el interior queda vacio y editable.
- Separacion de line art en pipelines de assets: usar el LoRA como paso de extraccion de contorno sobre sprites existentes del modelo base, manteniendo el LoRA cargado y activandolo solo con la etiqueta.
- Generacion de iconos y siluetas para interfaces: producir contornos de un pixel sobre fondo transparente que se pueden tintar o escalar en un motor 2D.
- Flujos de trabajo en ComfyUI: integrar el adaptador mediante el nodo LoRA de Pixel Art Nodes para generar variantes de contorno dentro de grafos de nodos ya existentes.
- Creacion de material de referencia para artistas: obtener rapidamente line art de un objeto descrito en texto para usarlo como guia de dibujo o base de animacion.
- Pruebas de estilo y control de fuerza: evaluar el comportamiento del interruptor a distintas fuerzas (0.5, 0.75, 1.0) para calibrar pipelines de generacion con estilos combinados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la perdida de validacion del entrenamiento: 0,2231 para el modelo base frente a 0,1482 a los 1.500 pasos.

## Requisitos de hardware

- El adaptador pesa 2,5 millones de parametros en fp32, por lo que su huella en memoria es minima (del orden de decenas de MB).
- El requisito real lo marca el modelo base Solstice 62M (62 millones de parametros), que cabe holgadamente en GPUs de consumo; no se dispone de cifras exactas de VRAM en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion; por tamano del modelo base, cualquier GPU consumer moderna deberia ser suficiente.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base con los flags `--lora` y `--lora-strength`; en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Muestreo de referencia: 30 pasos Heun, guidance 4.0, seeds 42 y 43.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Outline LoRA | LoRA de estilo sobre Solstice 62M | 2,5 M (adaptador) | no aplica | Apache 2.0 | Hugging Face |
| Solstice White Outline LoRA | LoRA de estilo sobre Solstice 62M | no disponible | no aplica | no disponible | Hugging Face |
| Solstice Black and White LoRA | LoRA de estilo sobre Solstice 62M | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- A fuerza 1.0 pueden quedar restos de color (por ejemplo, el pico naranja de un pato, pixeles blancos sueltos o puntos de tinta aislados).
- Los objetos se representan mejor que las figuras: caballeros y arqueros se rompen en fragmentos.
- La etiqueta `outline only` es necesaria; sin ella el modelo base no produce line art util con esas palabras.
- El resultado es tinta oscura sobre fondo transparente y debe verse sobre fondo claro.
- El adaptador es un interruptor, no un deslizador: a 0.5 el resultado es inconsistente y a 0.75 quedan restos de color.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia y las condiciones del modelo base (el text encoder por defecto es gated).

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-outline-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Rarity: https://huggingface.co/ThalisAI/solstice-rarity-lora
- LoRA Tarot: https://huggingface.co/ThalisAI/solstice-tarot-lora
- LoRA White Outline: https://huggingface.co/ThalisAI/solstice-white-outline-lora
- LoRA Square Frame: https://huggingface.co/ThalisAI/solstice-square-frame-lora
- LoRA Black and White: https://huggingface.co/ThalisAI/solstice-black-and-white-lora
- LoRA Film: https://huggingface.co/ThalisAI/solstice-film-lora
- LoRA Gold: https://huggingface.co/ThalisAI/solstice-gold-lora
- LoRA Ice: https://huggingface.co/ThalisAI/solstice-ice-lora
