# ThalisAI/solstice-doodle-lora

## Resumen

Solstice Doodle LoRA es un adaptador de bajo rango (LoRA) para el modelo generativo de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su función es convertir bocetos y garabatos dibujados a mano —trazo de rotulador, ceras, bolígrafo o recortes aproximados— en sprites de 32×32 píxeles limpios y listos para videojuego, conservando la forma, la pose y los colores principales del dibujo original.

El adaptador se aplica sobre la tarea de imagen a imagen (image-to-image) del script `generate.py` del modelo base y no requiere palabra de activación: la imagen de entrada guía la generación y el prompt solo describe el sujeto. El LoRA tiene rango 16, 2,5 millones de parámetros y se distribuye en safetensors en fp32 y bf16, con licencia Apache 2.0.

Su relevancia actual es práctica para flujos de trabajo de desarrollo de videojuegos indie: permite a artistas y diseñadores sin formación en pixel art producir sprites coherentes a partir de bocetos rápidos, integrándose tanto en scripts de Python como en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Solstice 62M, modelo de difusión para pixel art |
| Parametros totales | 2,5 millones (solo el adaptador); modelo base: 62 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto; resolución de salida 32×32 píxeles) |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponibles (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`doodle.safetensors` en fp32, `doodle.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre todas las capas lineales de atención y MLP del modelo base Solstice 62M (versión d62-1211, modelo Regular o teacher). El modelo base es un modelo de difusión de 62 millones de parámetros para generación de sprites de 32×32 píxeles, con un codificador de texto asociado (Solstice Prism 60M, basado en T5Gemma 2B) y un flujo de muestreo Heun de 30 pasos del que se usan 21 en configuración de imagen a imagen.

El entrenamiento se realizó con 690 pares de garabato y sprite de 32×32, con 40 pares reservados para validación. Los garabatos se generaron de dos formas: dibujos con rotulador, ceras y bolígrafo producidos con Krea 2, y garabatos sintéticos (manchas planas y líneas de bolígrafo) derivados de sprites ordinarios. Los sprites de destino se obtuvieron redibujando cada garabato con Krea 2 y el LoRA de pixel art de ThalisAI, en imagen a imagen con fuerza 0,75 para garabatos coloreados y 0,85 para dibujos lineales sin color. Las leyendas describen el sujeto y sus colores.

## Capacidades

- Conversión de bocetos a sprites 32×32 limpios, con color plano y contornos definidos.
- Limpieza de dibujos rugosos: trazos temblorosos, rellenos de cera granulosos y dibujos lineales sin colorar.
- Conservación de forma, pose y colores principales del garabato original (manchas de una seta, tejado rojo, rayos de un sol).
- Control de fidelidad frente a redibujado mediante los parámetros de fuerza del LoRA y de la imagen a imagen.
- Guiado por prompt en inglés que describe el sujeto y los colores; el prompt prevalece cuando discrepa del dibujo.
- Modo de referencia (`--reference-image` y `--reference-until`) para dibujos lineales sin colorear.
- Compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes, con flujo de trabajo de ejemplo «doodle to sprite».
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo.

## Casos de uso

- Producción de sprites para videojuegos indie: un diseñador dibuja un boceto rápido en papel o tableta, lo recorta con fondo transparente y obtiene un sprite 32×32 coherente con la paleta del juego, listo para integrar en el atlas de sprites.
- Prototipado rápido de personajes y objetos: con `--strength 0.85` y modo de referencia se convierten esbozos a lápiz sin color en sprites coloreados según el prompt, acelerando la exploración visual antes de la producción final.
- Flujos de trabajo en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros nodos de pixel art en un grafo visual, útil para artistas sin experiencia en Python.
- Generación de iconos y objetos de inventario: elementos como monedas, cofres o setas pueden bocetarse a mano y refinarse con un prompt que especifique colores, obteniendo assets homogéneos con estética pixel art.
- Automatización de pipelines de assets: el script `generate.py` acepta `--lora` y parámetros de fuerza, por lo que puede integrarse en un pipeline de CI que regenere sprites cuando cambien los bocetos de origen.
- Educación y talleres de pixel art: el modelo muestra la transformación de un garabato en sprite, útil como herramienta demostrativa para enseñar conceptos de forma, pose y paleta en un taller.
- Iteración de diseño con control de fidelidad: ajustando la fuerza del LoRA (0,6 por defecto) y de la imagen a imagen (0,7 por defecto) se controla cuánto se conserva del dibujo y cuánto se redibuja, permitiendo refinar una idea sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta una única métrica empírica: con imagen de entrada ausente, el LoRA incrementa la pérdida del modelo base en 256 sprites ordinarios reservados un 3,8 % con fuerza 1,0, y menos con fuerza 0,6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El modelo base tiene 62 millones de parámetros y el adaptador 2,5 millones (fp32: unos 10 MB; bf16: unos 5 MB), por lo que el conjunto cabe con holgura en GPUs de gama media.
- GPU recomendadas: no disponibles. Por tamaño del modelo (62 millones de parámetros) es presumible que funcione en cualquier GPU consumer con al menos 4 GB de VRAM, pero no hay datos confirmados.
- Cabe en GPU consumer: sí por tamaño del modelo, aunque sin datos de VRAM mínima confirmados.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base (requiere `--init-image`), ComfyUI con Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusión de imagen).
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: el LoRA solo encaja con los pesos d62-1211 de Solstice 62M. Para modelos Turbo (destilados por guidance) se recomienda subir la fuerza de imagen a imagen unos 0,15 (LoRA 0,6 con fuerza 0,85 equivale a 0,7 en Regular); con 0,6–0,7 el resultado es oscuro y turbio, y LoRA 1,0 a 0,7 falla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Doodle LoRA | 2,5 M (adaptador) sobre 62 M base | Imagen 32×32, 30 pasos Heun | Apache 2.0 | Hugging Face, ComfyUI (Pixel Art Nodes) |
| Solstice 62M (base) | 62 M | Imagen 32×32 | No especificado en la informacion disponible | Hugging Face |
| Krea 2 Pixel Art LoRAs | No disponible | No disponible | No disponible | Hugging Face (ThalisAI) |
| Alternativas de img2img pixel art | No disponibles | No disponibles | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El garabato debe tener fondo transparente; si tiene fondo, el resultado se convierte en un rectángulo relleno. Las imágenes mayores de 32×32 se reducen para que su lado mayor ocupe 28 celdas; solo las de 32×32 exactos se usan píxel a píxel.
- A fuerza 1,0 el LoRA oscurece y desatura garabatos planos y lava las imágenes; el valor recomendado es 0,6.
- Las figuras de palo salen como maniquíes marrones simples; hay que describir la ropa en el prompt.
- Los detalles pequeños y varios colores en un mismo objeto se simplifican a un color principal.
- No está diseñado para sellos ni impresiones escaneadas; requieren otra receta.
- Deriva menor en otros prompts: sin imagen de entrada, la pérdida del modelo base sube un 3,8 % en 256 sprites reservados a fuerza 1,0 (aceptable, por debajo del 5 %) y menos a 0,6. Cargar el LoRA solo cuando haya entrada de garabato.
- En modelos Turbo la fuerza de imagen a imagen debe subirse unos 0,15; a 0,6–0,7 el resultado es oscuro y turbio y el LoRA a 1,0 con 0,7 produce manchas borrosas oscuras.
- El LoRA solo es compatible con los pesos d62-1211 de Solstice 62M.
- Riesgo de alucinación: como modelo generativo de imagen, puede añadir detalles no presentes en el dibujo, especialmente si el prompt discrepa de la forma original.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia, sin restricciones adicionales conocidas.
- Parámetros de inferencia no especificados (semilla, guía de 4 por defecto en el ejemplo) y prompts documentados en inglés; no hay datos sobre calidad con prompts en castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-doodle-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=doodle
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
