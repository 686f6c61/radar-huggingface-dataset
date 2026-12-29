# ThalisAI/solstice-nami-lora

## Resumen

Solstice Nami LoRA es un adaptador LoRA de bajo rango para generación de sprites y retratos en pixel art de 32×32 del personaje Nami (One Piece), construido sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusión de 62 millones de parámetros. Lo desarrolla ThalisAI y se publica bajo licencia Apache 2.0 con pesos en safetensors (fp32 y bf16). Su función es fijar la identidad visual del personaje en seis conjuntos de ropa distintos y en cinco vistas por conjunto (game front, game rear, film front, film rear y retrato), algo que el modelo base por sí solo no consigue.

El adaptador es de rango 6 tras reducirse desde un entrenamiento a rango 16 y alpha 16, con un tamaño de repositorio de 0,1 GB, e incluye una versión beta previa en el subdirectorio `d62-1211/`. Funciona con las variantes Regular (normal) y Turbo del modelo base, con una fuerza recomendada de 1.0 y la palabra clave `Nami` al principio del prompt. Es relevante ahora porque demuestra un flujo completo de personalización de personajes en un modelo de difusión muy pequeño (62M), entrenado con sprites sintéticos y con métricas de deriva publicadas.

No se dispone de datos sobre longitud de contexto, idiomas soportados ni benchmarks estándar en la información proporcionada; las cifras disponibles son las métricas de entrenamiento del propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image ThalisAI/solstice-62m-pixel-art |
| Parámetros totales | No disponible (adaptador; rango 6 tras reducir desde rango 16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (el prompt de ejemplo está en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`nami.safetensors` fp32 y `nami.bf16.safetensors` bf16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusión text-to-image de 62 millones de parámetros orientado a pixel art. El LoRA se entrena en las capas de atención y MLP con rango y alpha 16, y después se reduce a rango 6 mediante el comando `reduce` del trainer de publicación; el autor indica que las hojas con semilla fija del archivo de rango 6 coinciden visualmente con las del de rango 16.

Los datos de entrenamiento son sprites sintéticos generados con Krea 2, con aproximadamente un octavo reservado para validación. La configuración usa AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y luego constante), batch de 16, mirroring activado y un 50% de preservación previa (sprites ordinarios generados por el modelo base sin la palabra clave). El guardado publicado corresponde al paso 5.000 de 5.000. La pérdida de validación baja de 0,1398 (modelo base) a 0,0833, con mínimo de 0,0825 en el paso 4.750. En sprites ordinarios fuera del conjunto, sin el disparador, la pérdida cambia un +0,4% respecto al base (medida de deriva sobre 156 sprites con semilla 1234).

## Capacidades

- Generación de sprites de personaje en pixel art de 32×32 con identidad consistente de Nami.
- Cinco vistas por conjunto de ropa: game front, game rear, film front, film rear y retrato de cabeza y hombros.
- Seis conjuntos de ropa predefinidos (camisa rayada azul y blanca, kimono Wano naranja, abrigo de capitán pirata azul marino, vestido cóctel mandarina, bikini rayado verde y blanco, bikini rojo con pareo amarillo).
- Control de proporciones mediante prompts: `game proportions` (cabeza más grande y cuerpo más corto), `film proportions` (figura más alta) o ninguna para retratos.
- Compatible con las variantes Regular (normal) y Turbo del modelo base.
- No se documentan tool calling, capacidades de agente, comprensión de imagen ni soporte multilingüe.

## Casos de uso

- Generación de hojas de sprites para videojuegos 2D: con un solo prompt y semilla se obtienen las vistas frontal y trasera de un personaje en proporciones de juego, listas para atlas de sprites en un motor tipo Godot o Unity.
- Creación de retratos para diálogos: usando la plantilla de retrato de cabeza y hombros con vista tres cuartos se obtienen bustos de 32×32 para cuadros de conversación.
- Consistencia de personaje entre conjuntos de ropa: el mismo LoRA y la misma palabra clave `Nami` permiten generar el personaje con seis vestuarios distintos manteniendo la identidad visual, útil para sistemas de equipamiento o variantes de skin.
- Prototipado rápido de assets indie: al ser un modelo de 62M con adaptador de 0,1 GB, se puede iterar en local en una GPU de consumo para explorar direcciones artísticas antes de encargar arte final.
- Generación de material para fichas de personaje o documentación: las vistas frontal y trasera en proporciones de película (`film proportions`) sirven como referencia de diseño para modeladores o ilustradores.
- Integración en ComfyUI: mediante la nodo LoRA de Pixel Art Nodes se puede encadenar la generación dentro de flujos de trabajo de postprocesado de sprites, como escalado o paletas.
- Evaluación de técnicas de personalización en modelos pequeños: el repositorio publica configuración de entrenamiento, métricas de pérdida y de deriva, lo que lo hace útil como caso de estudio reproducible de LoRA en difusión de 62M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas publicadas son de entrenamiento y deriva:

| Métrica | Valor |
|---|---|
| Guardado publicado | Paso 5.000 de una ejecución de 5.000 |
| Tamaño del LoRA | Rango 6 (entrenado a rango 16, alpha 16, luego reducido) |
| Tasa de aprendizaje, batch | 2e-4, batch 16 |
| Imágenes previas | 0,5 de cada batch (sprites ordinarios del mismo modelo base) |
| Pérdida de validación | 0,1398 en el modelo base; 0,0833 con el guardado publicado (mínimo de la ejecución: 0,0825 en el paso 4.750) |
| Deriva sin el disparador | +0,4% (pérdida en sprites ordinarios fuera del conjunto generados por el modelo base 1.0, sin el disparador, frente a la pérdida del modelo base sobre los mismos sprites y ruido, semilla 1234, 156 sprites) |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Al tratarse de un modelo base de 62M de parámetros con un adaptador LoRA de rango 6 y pesos de 0,1 GB en fp32 (la mitad en bf16), la huella es muy reducida y cabe previsiblemente en cualquier GPU de consumo, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: sí, por tamaño del modelo base (62M) y del adaptador, aunque no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: `generate.py` del repositorio del modelo base con el flag `--lora`, y el nodo LoRA de Pixel Art Nodes para ComfyUI (https://github.com/thalismind/comfyui-pixel-art-nodes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El único punto de referencia documentado es el propio modelo base sin adaptador:

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThalisAI/solstice-nami-lora | LoRA sobre difusión text-to-image | Rango 6 (base 62M) | No disponible | Pérdida de validación 0,0833; deriva +0,4% | Apache 2.0 | Hugging Face |
| ThalisAI/solstice-62m-pixel-art | Difusión text-to-image | 62M | No disponible | Pérdida de validación 0,1398 | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre los pesos del adaptador, pero no otorga derechos sobre el personaje, el nombre ni la imagen de Nami. El proyecto es independiente y no está respaldado por los titulares de derechos; para uso comercial hay que resolver aparte esos derechos.
- El color del pelo puede desviarse según la ropa: el top rojo convierte el pelo naranja en rojo en sprites de cuerpo completo (el retrato mantiene el naranja) y el abrigo de capitán azul marino puede aclararlo hacia rubio.
- La identidad del personaje depende de la palabra clave `Nami` al inicio del prompt; sin ella, el adaptador se comporta como el modelo base (deriva medida del +0,4%).
- La pérdida de validación y la métrica de deriva miden fidelidad al conjunto sintético y estabilidad del base, no parecido subjetivo con el personaje original; el autor indica que la selección del paso final se hizo "a ojo" sobre hojas con semilla fija.
- Los datos de entrenamiento son sprites sintéticos generados con Krea 2; no se documentan sesgos ni composición del dataset original.
- No se especifican idiomas soportados ni longitud de contexto; los ejemplos de prompt están en inglés.
- No hay benchmarks estándar publicados, por lo que la comparación con otros adaptadores de personajes queda abierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-nami-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuración de entrenamiento: train-config.json (en el repositorio del modelo)
- Prompts exactos de la muestra: prompts.txt (en el repositorio del modelo)
- Versión beta: subdirectorio `d62-1211/` (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
