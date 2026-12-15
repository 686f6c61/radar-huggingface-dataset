# ThalisAI/solstice-watercolour-lora

## Resumen

Solstice Watercolour LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI (thalismind) para el modelo de generación de imágenes Solstice 62M, especializado en sprites de pixel art de 32×32 píxeles. El adaptador transforma el estilo de salida del modelo base: elimina el contorno negro característico del pixel art y lo sustituye por aguadas de acuarela irregulares, con zonas claras que dejan ver el papel y bordes definidos por el propio tono de la wash en lugar de una línea.

El LoRA se activa anteponiendo la palabra `watercolour` al caption y funciona sobre la versión d62-1211 del modelo base (tanto Regular como Turbo). El repositorio contiene un único archivo `watercolour.safetensors` de 2,5 millones de parámetros en fp32, con licencia Apache 2.0. Es relevante para desarrolladores que necesiten generar sprites con estética pictórica sin reentrenar el modelo base, integrándolo en pipelines de generación de assets 2D mediante el nodo LoRA de Pixel Art Nodes para ComfyUI o el script `generate.py` del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión Solstice 62M; rango 16 en todas las capas lineales de atención, MLP y capas de píxel |
| Parametros totales | 2,5 millones (solo el adaptador); el modelo base Solstice 62M tiene 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en fp32 |
| Idiomas soportados | no disponibles (los captions se escriben en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atención y MLP del modelo base, además de las capas de píxel. Se entrenó con AdamW a una tasa de aprendizaje de 2e-4, batch de 16, 1.500 pasos y aumento de datos por espejo (mirroring). Cada batch mezclaba al 50 % el conjunto de datos nuevo con el conjunto previo (prior set), formado por 239 sprites planos del modelo base sin el trigger, para preservar el comportamiento original cuando el LoRA no se activa.

Los datos de entrenamiento se generaron a partir de 239 sprites del propio modelo base, redibujados en acuarela por un modelo de imagen externo (Krea 2) mediante image-to-image a fuerza 0,8, con el caption original y una descripción de acuarela suelta, y reescalados de vuelta a 32×32. El LoRA aprendió sobre el sprite redibujado bajo el caption plano con el trigger antepuesto. Se reservaron 24 pares para validación y ninguno de los 16 sujetos mostrados en las láminas de ejemplo pertenece al conjunto de entrenamiento. La pérdida de validación bajó de 0,1662 (modelo base) a 0,1471 a los 500 pasos y se mantuvo estable (0,1466 a los 1.500 pasos); se publicó el checkpoint de 1.500 pasos.

## Capacidades

- Generación de sprites de pixel art de 32×32 con estética de acuarela al anteponer `watercolour` al caption.
- Eliminación del contorno negro: los bordes se dibujan con la propia aguada en un tono más oscuro del color del sujeto.
- Rellenos con aguadas irregulares y zonas más claras, especialmente visibles en áreas planas grandes (manzana, calavera, copa del árbol).
- Control de intensidad del estilo mediante la fuerza del LoRA: a 1,0 se aplica el estilo completo; a 0,5 el sprite conserva la mayor parte del contorno bajo una aguada ligera; por encima de 1,0 el resultado se blanquea.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser más fuerte y requiere bajar la fuerza).
- Sin trigger, el modelo mantiene los contornos y colores del modelo base, aunque pequeños detalles pueden variar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un adaptador exclusivamente de estilo para text-to-image.

## Casos de uso

- Generación de sprites para videojuegos 2D con estética pictórica: el LoRA produce sprites de 32×32 listos para usar en tilesets o personajes con acabado de acuarela, sin necesidad de reentrenar el modelo base ni de postprocesar cada imagen.
- Creación de assets para prototipos de juegos indie: al integrarse en el script `generate.py` o en ComfyUI mediante Pixel Art Nodes, permite generar lotes de sprites coherentes con un mismo estilo en una sola pasada y con control de semilla.
- Variaciones de estilo sobre un catálogo existente: al mantener el modelo base como prior, se pueden generar versiones alternativas de sprites ya producidos sin perder la legibilidad de los sujetos, útil para packs de skins o temas visuales.
- Iteración rápida de dirección artística: la fuerza del LoRA (0,5 a 1,0) permite ajustar la intensidad del efecto en una misma sesión, lo que facilita comparar estilos antes de fijar una guía visual.
- Generación de ilustraciones de acuarela para documentación o material educativo: sprites de objetos cotidianos (fruta, tetera, silla, árbol) con acabado pictórico para diagramas o fichas visuales.
- Integración en pipelines de CI/CD de assets: el adaptador se carga como un archivo safetensors independiente, por lo que puede versionarse y desplegarse junto al modelo base en flujos automatizados de generación de contenido.
- Experimentación con adaptadores de bajo rango sobre modelos pequeños: el LoRA de 2,5M parámetros sirve como referencia para entrenar estilos propios sobre Solstice 62M con la receta publicada en `train-config.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdida de validación del LoRA (0,1662 del modelo base frente a 0,1471 a los 500 pasos y 0,1466 a los 1.500 pasos) y observaciones cualitativas sobre 16 captions con semillas 42 y 43.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de memoria GPU si se usa el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del codificador por defecto, que está restringido (gated).
- GPU recomendadas: no se especifican modelos concretos; el rango de 1,0 a 1,4 GB permite ejecución en GPU de consumo.
- Cabe en GPU de consumo: sí, según el rango de memoria indicado por el autor, aunque no se detallan modelos concretos.
- Opciones de despliegue: script `generate.py` del modelo base Solstice 62M; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput estimados: no disponibles.
- Parámetros de muestreo usados en las láminas de ejemplo: 30 pasos Heun, guidance 4,0, semillas 42 y 43.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de estilo para modelos de difusión de pixel art de 62M). El único punto de comparación interno es el propio modelo base Solstice 62M sin el adaptador, que mantiene contornos negros y colores originales.

## Limitaciones y advertencias

- Deriva de color: algunos sujetos cambian de color con el trigger; la silla de madera sale crema pálido y la tetera blanca adquiere un patrón azul. El modelo base ya interpreta la palabra `watercolour` como azul en esos dos casos, por lo que conviene repetir el color en el caption si importa.
- Blanqueamiento por encima de fuerza 1,0: a 1,25 los sujetos pálidos y verdes se desvanecen hacia el papel.
- El LoRA solo encaja con los pesos d62-1211 del modelo base; no es compatible con otras versiones.
- En los modelos Turbo el efecto puede ser más intenso y requiere reducir la fuerza.
- Prompts sin el trigger conservan el estilo del modelo base, pero pequeños detalles pueden desplazarse.
- El codificador de texto por defecto está restringido (gated); para evitarlo hay que usar `--text-encoder prism-60m`.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un adaptador de estilo sobre un modelo de 62M, la fidelidad de los detalles finos está limitada por el tamaño del modelo base.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribución y aviso de licencia.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- El tamaño del repo se reporta como 0,0 GB, lo que sugiere que el archivo de pesos puede no estar correctamente contabilizado o publicado; conviene verificarlo antes de integrarlo.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-watercolour-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio GitHub de Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil de GitHub del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
