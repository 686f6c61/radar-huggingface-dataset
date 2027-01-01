# ThalisAI/solstice-outline-lora

## Resumen

Solstice Outline LoRA es un adaptador de bajo rango (LoRA) para el modelo de generación de imágenes Solstice 62M Pixel Art, desarrollado por ThalisAI (thalismind). Su función es transformar cualquier indicación textual en un dibujo de contorno: una única línea oscura de un píxel de grosor con interior transparente y algunas líneas interiores, sin colores de relleno. El adaptador se activa anteponiendo la frase `outline only` a la descripción de la imagen.

El modelo base tiene 62 millones de parámetros y está especializado en pixel art de 32 píxeles. El LoRA tiene rango 4 y 0,63 millones de parámetros, lo que lo hace muy ligero (0,63 MB en fp32 y la mitad en bf16). Es relevante para desarrolladores que necesitan generar sprites en estilo de línea para videojuegos, prototipado o pipelines de arte procedural, sin tener que entrenar un modelo desde cero.

La versión publicada es la 1.0 (d62-1224), compatible con los pesos d62-1224 de Solstice 62M 1.0. También funciona sobre las variantes Turbo, aunque el efecto puede ser más intenso y conviene reducir la fuerza. No se dispone de datos de benchmarks ni de idiomas soportados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión text-to-image de 62M parámetros |
| Parametros totales | 0,63M (rango 4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 con 0,63 millones de parámetros, pensado para inyectarse en el modelo base Solstice 62M. Los pesos se distribuyen en dos ficheros: `outline.safetensors` en fp32 (0,63 MB) y `outline.bf16.safetensors` en bf16 (la mitad de tamaño). El modelo base es un text-to-image de 62 millones de parámetros especializado en pixel art de 32 píxeles, con un codificador de texto opcional (Solstice Prism 60M) que permite ejecutar la inferencia en 1,0 a 1,4 GB de VRAM.

El entrenamiento se realizó sobre los propios sprites del modelo base (conjunto de datos público `ThalisAI/solstice-prior-d62-1224-dataset`), a los que se aplicó una edición de imagen exacta: se conservó el contorno y las líneas oscuras más intensas como tinta y se limpió el resto de píxeles a transparente. El LoRA se entrenó con la copia de contorno bajo la descripción original del sprite, anteponiendo la palabra de activación `outline only`. No se menciona el uso de RLHF o DPO en la información disponible. La versión 1.0 corrige problemas de la beta (d62-1211), como el relleno de ruido en la espada y la pérdida de forma en figuras como el caballero, el arquero y el mago.

## Capacidades

- Generación de imágenes de contorno a partir de texto: produce una línea oscura de un píxel con interior transparente y líneas interiores.
- Estilo de línea puro: sin colores de relleno, con tinta oscura sobre fondo transparente.
- Control por palabra de activación: `outline only` al inicio de la descripción activa el efecto; sin ella, el modelo base actúa con cambios mínimos.
- Ajuste de intensidad: fuerza recomendada entre 0,75 y 1,0; a 0,5 el resultado depende de la semilla.
- Compatibilidad con los modelos Turbo: el efecto puede ser más fuerte y requiere reducir la fuerza.
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento.

## Casos de uso

- Generación de sprites para videojuegos: el LoRA produce contornos limpios y transparentes, listos para colorear o usar como base en pipelines de arte 2D con estilo pixel art de 32 píxeles.
- Prototipado rápido de personajes: figuras como caballeros, arqueros y magos conservan su forma con líneas interiores, lo que permite iterar sobre siluetas antes de añadir color.
- Creación de iconos y objetos de inventario: objetos sencillos (tetera, manzana, silla) salen como contornos cerrados con detalles interiores, adecuados para interfaces de juego.
- Automatización de arte procedural: al mantener el LoRA cargado, las descripciones sin `outline only` conservan el comportamiento del modelo base, lo que permite mezclar sprites coloreados y de contorno en un mismo lote.
- Educación y demostraciones de dibujo: los contornos generados sirven como plantillas para practicar line art o como ejemplos de estructura de objetos.
- Integración en ComfyUI: mediante Pixel Art Nodes se puede encadenar el LoRA con otros nodos de postprocesado para flujos de trabajo de arte generativo.
- Exploración de variaciones de estilo: con fuerza 0,75 se obtienen contornos con algún resto de color (por ejemplo, un punto rosa en la manzana), útil para efectos intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU con el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`); el codificador por defecto está restringido y requiere descarga con control de acceso.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño (62M de parámetros y LoRA de 0,63M), cabe en cualquier GPU consumer con al menos 2 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050 o superiores, siempre que se use el codificador Prism 60M.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M; integración con ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Outline LoRA | 0,63M (LoRA sobre 62M) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Solstice 62M Pixel Art (base) | 62M | no disponible | no disponible | no disponible | Hugging Face |
| Otros LoRA de estilo para Solstice 62M | no disponible | no disponible | no disponible | no disponible | Hugging Face (listado de LoRA) |

No se dispone de información sobre modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; al ser un modelo de difusión, puede generar detalles incoherentes en sujetos complejos.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; las descripciones deben escribirse en el idioma que entienda el codificador de texto del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el codificador de texto pueden tener condiciones adicionales (el codificador por defecto está restringido).
- Advertencias para producción:
  - A fuerza 0,5 el resultado depende de la semilla; usar 0,75 a 1,0 para obtener contornos consistentes.
  - Los sujetos con muchos detalles (petrolero, enano con pieles, barcos grandes) pueden convertirse en un amasijo de líneas.
  - Las zonas oscuras, como el pelo negro, pueden quedar sólidas en lugar de transparentes.
  - El resultado es tinta oscura sobre fondo transparente; debe visualizarse sobre fondo claro.
  - Los ficheros de la versión 1.0 solo son compatibles con los pesos d62-1224 (1.0); la beta está en `d62-1211/`.
  - En los modelos Turbo el efecto puede ser más intenso y requiere reducir la fuerza.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-outline-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=outline
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
