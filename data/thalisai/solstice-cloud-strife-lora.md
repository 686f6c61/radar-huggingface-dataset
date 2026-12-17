# ThalisAI/solstice-cloud-strife-lora

## Resumen

Solstice Cloud Strife LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de texto a imagen, desarrollado por ThalisAI (thalismind) y publicado el 16 de diciembre de 2026. Se trata de un adaptador de rango 16 que se monta sobre el modelo base Solstice 62M d62-1211, un modelo de difusión de 62 millones de parámetros especializado en pixel art de 32 píxeles. El LoRA enseña al modelo base a representar al personaje Cloud Strife de *Final Fantasy VII* en distintos atuendos, proporciones y encuadres.

El adaptador es relevante porque demuestra un caso de uso muy concreto de personalización ligera: con un modelo base pequeño (62M) y un LoRA de rango 16, se consigue un personaje consistente en sprites pixel art sin necesidad de reentrenar el modelo completo. El repositorio incluye pesos en fp32 y bf16, instrucciones de integración con ComfyUI mediante el nodo de Pixel Art Nodes, y una guía de prompts con palabras clave de proporciones y atuendos. El LoRA funciona tanto con la variante Regular (normal) como con Turbo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image; rango 16 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a la sección "Sources and rights" |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El LoRA tiene rango 16 y se distribuye en dos ficheros: `cloud.safetensors` en fp32 (mismo formato que los LoRA propios del release del modelo base) y `cloud.bf16.safetensors` en bf16, de la mitad de tamaño. El adaptador solo encaja con los pesos d62-1211 del modelo base Solstice 62M. El modelo base es un modelo de difusión de 62 millones de parámetros para pixel art de 32 píxeles, con dos variantes (Regular y Turbo) y un codificador de texto por defecto restringido (gated) que puede sustituirse por Solstice Prism 60M para evitar la descarga restringida y operar en 1,0 a 1,4 GB de VRAM.

La model card no detalla el número de pasos de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (no aplica a un LoRA de difusión). La información de entrenamiento se limita a las palabras clave de captions usadas para proporciones (`game proportions`, `film proportions`) y atuendos (uniforme, conjunto negro con cremallera, casual y de invierno), lo que indica que el adaptador se entrenó con captions estructurados que describen proporciones, ropa, encuadre y dirección.

## Capacidades

- Generación de imágenes pixel art de 32 píxeles de un personaje concreto (Cloud Strife) a partir de prompts de texto.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta, cabeza pequeña); sin palabra clave, el modelo genera retratos.
- Control de atuendos: uniforme característico, conjunto negro con cremallera, casual (sudadera gris y vaqueros) y de invierno (abrigo marrón y bufanda roja), además de atuendos no vistos en entrenamiento (la model card muestra un ejemplo con chaquetilla de chef).
- Control de vistas y encuadres: vistas frontal, tres cuartos, lateral y trasera; sprites de cuerpo completo y retratos de cabeza y hombros.
- Compatibilidad con las variantes Regular y Turbo del modelo base; se recomienda fuerza 1.0 y reducirla si Turbo exagera el efecto.
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; los prompts de ejemplo están en inglés.

## Casos de uso

- Generación de sprites para videojuegos indie: el LoRA produce sprites pixel art de cuerpo completo en vistas frontal, lateral y trasera con proporciones de juego (`game proportions`), adecuados para hojas de personaje en un RPG 2D.
- Creación de retratos de personaje para fichas y diálogos: los retratos de cabeza y hombros se entrenaron sin palabra clave de proporción, por lo que se obtienen bustos consistentes para menús de conversación o tarjetas de personaje.
- Prototipado rápido de variantes de vestuario: las palabras clave de atuendo permiten generar el mismo personaje con ropa casual, de invierno o conjuntos nuevos no vistos en entrenamiento, útil para explorar diseños antes de modelar en píxel.
- Integración en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros nodos de postprocesado o upscaling dentro de un flujo de trabajo gráfico.
- Generación de assets con presupuesto de VRAM reducido: el LoRA se ejecuta sobre un modelo base de 62M y, con el codificador Solstice Prism 60M, opera en 1,0 a 1,4 GB de VRAM, lo que permite generar en GPU de consumo o en portátiles.
- Experimentación académica con adaptadores de bajo rango: el caso sirve para estudiar cómo un LoRA de rango 16 sobre un modelo de difusión pequeño aprende un personaje concreto y generaliza a atuendos no vistos.
- Generación reproducible con semilla fija: la model card documenta el uso de seeds 0 y 1 con fuerza 1.0, lo que facilita comparativas controladas de prompts y variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU si se usa el codificador de texto Solstice Prism 60M en lugar del codificador restringido por defecto.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM (1,0 a 1,4 GB) el modelo cabe en GPU de consumo.
- Cabe en GPU consumer: sí, con el codificador Prism 60M; el consumo es inferior a 2 GB de VRAM.
- Opciones de despliegue: script `generate.py` del modelo base Solstice 62M; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Cloud Strife LoRA (este) | LoRA sobre difusión text-to-image | Rango 16; base 62M | No aplica | Apache 2.0 (pesos) | Hugging Face |
| Solstice 62M d62-1211 | Modelo base de difusión pixel art | 62M | No aplica | No disponible en la informacion proporcionada | Hugging Face |
| Otros LoRA para Solstice 62M | Adaptadores de personaje | No disponible | No aplica | No disponible | Listado en Hugging Face con el filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos d62-1211 del modelo base Solstice 62M; no es portable a otras versiones o modelos.
- Los derechos sobre el personaje Cloud Strife (propiedad de Square Enix) no están cubiertos por la licencia Apache 2.0 de los pesos; la model card remite a la sección "Sources and rights" para el personaje.
- La dirección y la pose varían según la semilla, por lo que no hay control determinista de orientación sin fijar semilla y ajustar el prompt.
- Con la variante Turbo el efecto del LoRA puede exagerarse; se recomienda reducir la fuerza por debajo de 1.0.
- Los prompts de ejemplo están en inglés; no se documenta soporte multilingüe.
- El codificador de texto por defecto está restringido (gated); para evitarlo hay que usar Solstice Prism 60M.
- Riesgo de alucinación visual y de detalles inconsistentes en atuendos no vistos en entrenamiento; la model card solo muestra un ejemplo de generalización (chaquetilla de chef).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del adaptador.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-cloud-strife-lora
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-cloud-strife-lora/resolve/main/cloud.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-cloud-strife-lora/resolve/main/cloud.bf16.safetensors
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=cloud
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
