# ThalisAI/solstice-aerith-gainsborough-lora

## Resumen
Solstice Aerith Gainsborough LoRA es un adaptador de bajo rango (LoRA) para el modelo de difusión de pixel art Solstice 62M, desarrollado por ThalisAI. Permite generar sprites y retratos en pixel art de 32×32 del personaje Aerith Gainsborough (de Final Fantasy VII) en cinco vestuarios distintos, con vistas frontales, traseras y de retrato. El adaptador se integra sobre el modelo base y añade el concepto del personaje sin modificar los pesos originales.

Es relevante ahora porque viene en su versión v2 con 5.000 pasos de entrenamiento completados, es compatible con los modos Regular y Turbo del modelo base, así como con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B). Ocupa menos de 100 MB (2 archivos de pesos en fp32 y bf16), se libera bajo Apache-2.0 para uso comercial y se publicó hace menos de un mes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion de imagen; rango y alpha 16 en capas de atencion y MLP |
| Parametros totales | No disponible (el adaptador LoRA tiene un numero de parametros reducido, no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible (solo prompt en texto; analogamente sin datos por idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32: `aerith.safetensors`; bf16: `aerith.bf16.safetensors`) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M (modelo de difusión de pixel art). Se entrenó durante 5.000 pasos completos con 50% de preservación previa (sprites ordinarios generados por el modelo base sin el nombre del personaje), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), tamaño de lote 16 y activación de espejado horizontal.

Los datos de entrenamiento son sprites sintéticos de Krea 2 (con aproximadamente un octavo reservado para validación); esta versión v2 usa datos v3 donde los retratos sin boca se reemplazaron por redibujados con boca. Las leyendas de entrenamiento se codificaron aleatoriamente con tres codificadores de texto: T5Gemma 2B (la mitad), Prism 60M (un cuarto) y Prism 140M (un cuarto). El adaptador se publica con su rango de entrenamiento completo y se integra mediante dos archivos de safetensors (fp32 y bf16) que se cargan como nodo LoRA de Pixel Art Nodes o desde el script `generate.py` del modelo base.

## Capacidades
- Generación de sprites y retratos en pixel art de 32×32 del personaje Aerith Gainsborough.
- Control de cinco vestuarios distintos mediante prompts: vestido rosa con chaqueta roja y bastón, vestido azul claro de noche, blusa crema con falda verde oscuro y cesta, abrigo rosa pálido de invierno con bufanda, y camiseta blanca con falda plisada rosa.
- Generación de múltiples vistas: cuerpo completo (frontal y trasera), proporciones "game proportions" (cabeza más grande, cuerpo más corto) y "film proportions" (figura más alta), y retratos de busto/medio cuerpo.
- Compatibilidad con los modos Regular y Turbo del modelo base, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Pensado para prompts con `Aerith Gainsborough` al inicio (etiqueta de activación del personaje).
- Integración con ComfyUI a través del nodo LoRA de Pixel Art Nodes.

## Casos de uso
- Creación de assets para juegos retro: generar sprites de 32×32 de Aerith en cinco atuendos y varias vistas para prototipos de juegos de rol o pixel art sin necesidad de un artista dedicado, using el adaptador sobre el modelo base ligero de 62M.
- Prototipado rápido de personajes: iterar sobre combinaciones de vestuario y posa con prompts específicos para evaluar diseños de personaje antes de un encargo artístico real.
- Generación de retratos en flujo de fan art: crear retratos de busto (con tres cuartos de vista, cabeza y hombros) con el adaptador a fuerza 1.0 para tarjetas de personaje o avatares.
- Integración en pipelines de ComfyUI: automatizar la generación de hojas de personaje (vistas frontal/trasera de un mismo atuendo) como parte de un flujo de trabajo de diseño de personajes usando el nodo LoRA de Pixel Art Nodes.
- Experimentación en investigación sobre LoRA: estudiar cómo un adaptador LoRA de rango 16 afecta a un modelo de difusión pequeño (62M) manteniendo el 50% de preservación previa, con la configuración de entrenamiento disponible (`train-config.json`) para reproducir.
- Comparación de codificadores de texto: evaluar cómo afecta el uso de Prism 60M frente a Prism 140M o T5Gemma 2B en la calidad de los sprites generados con el mismo prompt y semilla.
- Generación de hojas de vestuario: producir una matriz de cinco vestuarios × cinco vistas (game front, game rear, film front, film rear, portrait) con semillas fijas para documentar sistemáticamente el rango del adaptador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible con datos exactos, pero al tratarse de un LoRA de menos de 100 MB sobre un modelo base de 62M (difusión), la carga debería ser mínima. El archivo fp32 ocupa menos de 100 MB; el bf16, la mitad.
- GPU recomendadas: no disponible; por el tamaño del modelo base (62M), es previsible que cualquier GPU consumer (por ejemplo RTX 3090, RTX 4090) sea suficiente, y posiblemente también GPU con menos VRAM.
- Cabe en GPU consumer: no disponible de forma explícita, pero el tamaño del adaptador y del modelo base sugiere que sí en la mayoría de GPU modernas.
- Opciones de despliegue: ComfyUI (nodo LoRA de Pixel Art Nodes), script `generate.py` del modelo base, y el pipeline text-to-image estándar de Hugging Face (Diffusers) si el modelo base lo soporta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Aerith Gainsborough LoRA | LoRA sobre difusion de pixel art (62M base) | No disponible (adaptador ligero) | No aplica | Apache-2.0 | Hugging Face |
| Modelo base Solstice 62M pixel art | Difusion de pixel art | 62M | No aplica | No disponible | Hugging Face |
| Otras LoRA de personaje (generico) | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay información suficiente sobre modelos comparables de la misma categoría (LoRA de personajes en pixel art sobre un modelo base de 62M) en la documentación proporcionada.

## Limitaciones y advertencias
- El adaptador es específico de un personaje: responde a la etiqueta `Aerith Gainsborough` y puede contaminar prompts no relacionados si se activa a fuerza 1.0 (la model card muestra que el vestido rosa se inclina hacia Aerith en prompts no relacionados).
- Los sprites generados son de 32×32 píxeles; no es adecuado para resoluciones altas ni para estilos pictóricos.
- La model card reconoce que la versión v1 tenía retratos sin boca; la v2 los corrige, pero puede haber otras imperfecciones no documentadas.
- No se han publicado evaluaciones cuantitativas (benchmarks, FID, CLIP) que permitan medir la calidad de forma objetiva.
- Depende de un modelo base concreto (Solstice 62M) y de sus codificadores de texto; no es portable a otras arquitecturas de difusión.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los términos de los datos de entrenamiento (sprites sintéticos de Krea 2) podrían introducir restricciones adicionales no detalladas en la información disponible.
- No se dispone de idiomas soportados ni de datos sobre sesgos; los prompts deben escribirse en inglés según los ejemplos.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-aerith-gainsborough-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=aerith
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-aerith-gainsborough-lora/resolve/main/aerith.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-aerith-gainsborough-lora/resolve/main/aerith.bf16.safetensors
