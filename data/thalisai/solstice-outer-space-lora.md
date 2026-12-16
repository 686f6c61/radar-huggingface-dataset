# ThalisAI/solstice-outer-space-lora

## Resumen

Solstice Outer Space LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo de generación de imágenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su función es convertir cualquier sprite pixel art de 32×32 en una escena espacial completa: el sujeto original se mantiene centrado y con sus colores, mientras el fondo se rellena con planetas con anillos, nebulosas, lunas craterizadas, soles y campos de estrellas densos.

El adaptador se activa anteponiendo la palabra clave `outer space` al caption habitual. No modifica la arquitectura del modelo base: se aplica como un LoRA de rango 16 sobre todas las capas lineales de atención y MLP, además de las capas de píxel, con 2,5 millones de parámetros en fp32 (o la mitad en bf16). Está pensado para el release d62-1211 de Solstice 62M y funciona también sobre las variantes Turbo, aunque con un efecto potencialmente más intenso.

Es relevante porque demuestra un caso de uso muy concreto y reproducible en modelos de difusión pequeños: especialización de estilo mediante LoRA entrenado con datos sintéticos generados por un modelo de imagen mayor (Krea 2) y destilados de vuelta a resolución 32×32, con una receta completamente documentada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M; rango 16 en todas las capas lineales de atención y MLP y en las capas de píxel |
| Parametros totales | 2,5 millones (adaptador LoRA); el modelo base tiene 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible; pesos publicados en fp32 y bf16 |
| Idiomas soportados | no disponible (los captions se escriben en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`outer-space.safetensors` en fp32 y `outer-space.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atención y MLP del modelo base, así como sobre las capas de píxel. Se entrenó con AdamW a una tasa de aprendizaje de 2e-4, batch de 16, 1.500 pasos y aumento de datos por espejo (mirroring). La mitad de cada batch consistía en el conjunto previo (prior set): sprites planos sin la palabra clave, de modo que el modelo aprendiera a no alterar el comportamiento base cuando el trigger no está presente.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base. Cada sprite plano se amplió y se redibujó con Krea 2 y el LoRA de pixel art del autor, mediante image-to-image a fuerza 0,9, con prompts que describían el sujeto flotando en el espacio (un gigante gaseoso con anillos, una nebulosa púrpura y azul, una luna gris craterizada y planetas lejanos, o un sol amarillo incandescente con cinturón de asteroides) sobre un campo de estrellas denso en negro, sin texto. El resultado se redujo de nuevo a 32×32. El LoRA se entrenó sobre el sprite redibujado de cada par, con el caption plano (incluidas las palabras de color) precedido del trigger. Un 10% de los pares se reservó para validación y ningún sujeto de las imágenes aparece en el conjunto.

La selección del checkpoint se hizo por inspección visual: el guardado en el paso 750 dejaba algunos tiles parcialmente transparentes a fuerza 0,75 y generaba mayoritariamente nebulosas púrpuras; el de 1.500 pasos rellena el tile desde 0,75 y ofrece mayor variedad (lunas, soles, planetas con anillos). Sobre sprites ordinarios de validación sin el trigger, la pérdida es un 3,6% superior a la del modelo base.

## Capacidades

- Generación de escenas espaciales pixel art de 32×32 a partir de captions en inglés, activada con el prefijo `outer space`.
- Preservación del sujeto: mantiene centrado el sprite original, con su forma y colores, y añade el fondo espacial.
- Fondos variados según el sujeto: nebulosas púrpuras, galaxias espirales, planetas con anillos, lunas craterizadas, soles incandescentes y campos de estrellas.
- Control de intensidad del estilo mediante `--lora-strength`: a 0,75–1,0 se obtiene una escena completa que llena el tile; a 0,5 el efecto de escena aún no aparece.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser más fuerte y conviene reducir la fuerza).
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales adicionales distintas de la generación de imagen.

## Casos de uso

- Generación de tarjetas de escena para videojuegos pixel art: anteponiendo `outer space` a un caption de personaje u objeto se obtiene un tile opaco de 32×32 con fondo espacial completo, utilizable como escena o icono con fondo en lugar de sprite recortado.
- Fondos para sprites de temática espacial en prototipos indie: permite poblar rápidamente un catálogo de assets de ciencia ficción (naves, astronautas, criaturas) sin diseñar manualmente cada fondo.
- Creación de iconos y avatares con fondo espacial: el sujeto se mantiene centrado y con sus colores originales, lo que facilita generar variantes consistentes de un mismo personaje sobre distintos fondos (nebulosa, luna, sol).
- Aumento de datos para entrenamiento de modelos de pixel art: el pipeline de redibujado con Krea 2 y reducción a 32×32 sirve como método reproducible para generar pares caption-imagen especializados.
- Exploración de estilos mediante el LoRA Atlas y el Embedding Atlas del autor: permite comparar visualmente el efecto del adaptador frente a otros LoRAs del mismo modelo base antes de integrarlo en un pipeline.
- Integración en flujos de ComfyUI para artistas técnicos: el nodo LoRA de Pixel Art Nodes permite encadenar este adaptador con otros LoRAs de Solstice 62M y ajustar la fuerza por nodo sin escribir código.
- Generación de assets para jam de game development: con el modelo base y este LoRA ejecutándose en 1,0–1,4 GB de VRAM usando el text encoder Prism 60M, es viable generar lotes de sprites en una GPU de consumo durante una sesión de prototipado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una métrica de validación: sobre sprites ordinarios de validación sin el trigger, la pérdida del LoRA es un 3,6% superior a la del modelo base. La selección entre el checkpoint de 750 pasos y el de 1.500 pasos se realizó por inspección visual, no mediante métricas automáticas.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto está restringido (gated) y su requisito de memoria no se detalla.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM (1,0–1,4 GB) cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060 o superiores) y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, con el text encoder Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M con los flags `--lora`, `--lora-strength`, `--prompt`, `--seed` y `--output`; integración con ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el único modelo relacionado documentado es el propio modelo base:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Outer Space LoRA | LoRA de estilo sobre Solstice 62M | 2,5 M (adaptador); 62 M (base) | no aplica | Apache 2.0 | Hugging Face (ThalisAI/solstice-outer-space-lora) |
| Solstice 62M | Modelo base text-to-image pixel art | 62 M | no aplica | no disponible en la información | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Krea 2 + Krea-2-Pixel-Art-LoRAs | Modelo de imagen usado para generar los datos de entrenamiento | no disponible | no disponible | no disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos del release d62-1211 de Solstice 62M; no es compatible con otras versiones del modelo base.
- A fuerza 0,5 no se genera escena espacial; es necesario usar 0,75 o superior para obtener un tile completo.
- El sprite resultante es un tile opaco completo: a 0,75 o más no hay fondo transparente, por lo que no sirve como sprite recortado.
- Un planeta o luna puede situarse justo detrás de un sujeto redondo, lo que puede hacer que parezca tener anillos o un halo no deseados.
- En los modelos Turbo el efecto puede ser más intenso de lo esperado; conviene reducir la fuerza del LoRA.
- Los captions de ejemplo están en inglés y no se documenta soporte multilingüe.
- El text encoder por defecto es un recurso restringido (gated); para evitarlo hay que usar `--text-encoder prism-60m`.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos, pero al tratarse de un modelo de generación de imagen de 62 M de parámetros y resolución 32×32, la fidelidad de detalles finos y la consistencia de sujetos complejos están limitadas por la capacidad del modelo base.
- Aunque la licencia del adaptador es Apache 2.0, el uso comercial está sujeto también a la licencia y condiciones del modelo base Solstice 62M y del text encoder, que no se detallan en la información disponible.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-outer-space-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=outer-space
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio GitHub del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
