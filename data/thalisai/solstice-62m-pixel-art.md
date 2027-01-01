# ThalisAI/solstice-62m-pixel-art

## Resumen
Solstice 62M 1.0 (edición de Navidad) es un modelo de difusión de flujo rectificado y arquitectura transformer, desarrollado por ThalisAI, para generar sprites de arte pixelado de 32x32 píxeles en formato RGBA con transparencia binaria. Con 61,8 millones de parámetros, resuelve un caso concreto: producir sprites listos para usar a su tamaño real, sin reescalado ni eliminación de fondo posterior, una tarea normalmente sujeta a postprocesado en modelos de texto a imagen genéricos.

El modelo destaca por su eficiencia: dibuja un sprite en 0,49 s con ONNX en una GPU y alcanza aproximadamente 49 sprites por segundo en lotes de 64 con PyTorch y `--cuda-graph`; la variante Turbo 2-step llega a 0,047 s por sprite, y con el motor Flare sobre una Blackwell de centro de datos alcanza unas 4.900 imágenes por segundo (solo sampler). Requiere entre 1,0 y 1,4 GB de VRAM con el codificador de texto Solstice Prism 60M y puede ejecutarse en el navegador mediante WebGPU.

Su relevancia actual reside en la combinación de licencia Apache 2.0, código de entrenamiento y exportación incluido, soporte para LoRA entrenables desde 4 GB de VRAM y un ecosistema de despliegue amplio: WebGPU, ComfyUI (Pixel Art Nodes), Python y ONNX. El repositorio ocupa 28,9 GB e incluye múltiples variantes y activos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con flujo rectificado (rectified flow) |
| Parametros totales | 61,8 M (Turbo y Guidance); 61,6 M (teacher) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen; no aplica contexto conversacional) |
| Tipos de cuantizacion | No disponible de forma explícita; se mencionan variantes ONNX, PyTorch y el codificador T5Gemma-2b en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento
Solstice 62M emplea un transformer de difusión basado en flujo rectificado para generar imágenes de 32x32 píxeles en RGBA. El modelo se entrenó originalmente con el codificador de texto T5Gemma-2b y dispone de variantes destiladas: Turbo 20-step, Turbo 2-step, Guidance y la variante teacher. El tamaño de parámetros varía ligeramente entre variantes: 61,6 M para el teacher y 61,8 M para Turbo y Guidance.

El entrenamiento se realizó sobre captions detalladas y también sobre nombres cortos ("a red potion", "corgi"), de modo que el modelo responde a ambos registros y permite dirigir la orientación y la vista del sprite mediante palabras clave. La documentación disponible no especifica el número de tokens de texto ni el tamaño del dataset de imágenes. El repositorio incluye scripts de entrenamiento, destilación y exportación, así como soporte para afinar LoRAs con 4 GB de VRAM y aproximadamente 1.000 pasos en menos de 2 minutos en la configuración rápida. La evaluación publicada por el autor indica mejoras perceptibles en formas, sombreado e iluminación respecto a la beta, y en una prueba ciega de 144 pares de sprites tres de cuatro modelos de visión frontera prefirieron la versión 1.0, con un 58 % de veredictos no empatados.

## Capacidades
- Generación de texto a imagen especializada en sprites pixel art de 32x32 píxeles en RGBA.
- Transparencia binaria nativa, sin necesidad de eliminación de fondo ni reescalado.
- Acepta prompts cortos ("a red potion", "corgi") y descripciones largas detalladas.
- Control de vista y orientación mediante palabras en el prompt (por ejemplo, "front view, facing the viewer").
- Generación por lotes de múltiples semillas de un mismo prompt (`--batch 8`) y desde fichero de prompts (`--prompts-file`).
- Ejecución en navegador con WebGPU, en ComfyUI mediante Pixel Art Nodes, en Python vía script o diffusers, y en formato ONNX.
- Ecosistema de LoRAs: estilos y materiales, personajes, temáticas navideñas, herramientas (Doodle, Portrait, Tileset) y sliders.
- No dispone de tool calling, razonamiento multi-paso, capacidades de audio ni modo de visión.

## Casos de uso
- Producción de sprites para videojuegos indie: generación masiva de sprites 32x32 con transparencia binaria directamente utilizables en motores 2D, sin postprocesado. Adecuado por el formato RGBA nativo y la velocidad de inferencia.
- Generación de tilesets y conjuntos de terreno: las LoRAs de tipo Tileset permiten producir piezas coherentes para mapas de estilo retro, reduciendo el tiempo de creación de arte de escenarios.
- Integración en pipelines de ComfyUI: el nodo Pixel Art Nodes descarga los modelos automáticamente y permite encadenar generación, LoRAs y tilesets dentro de un flujo de trabajo de arte procedural.
- Prototipado rápido de personajes: con LoRAs de personajes y prompts de vista, un diseñador puede iterar decenas de variantes en segundos para elegir dirección artística antes de un modelado o pixelado manual.
- Aplicaciones web o demos interactivas: la ejecución mediante WebGPU en el navegador, sin instalación, permite integrar generación de sprites en herramientas creativas online, aprovechando que funciona en 1,0 a 1,4 GB de memoria gráfica.
- Generación de iconos y avatares retro: la versión Turbo 2-step produce borradores a 0,047 s por sprite, útil para previsualizaciones en editores o catálogos de contenido generado bajo demanda.
- Entrenamiento de estilos propios: equipos con menos de 4 GB de VRAM pueden entrenar LoRAs específicos del estilo visual de un proyecto con 1.000 pasos en menos de 2 minutos en la configuración rápida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, MMLU o similares) en la información disponible. La evaluación presentada por el autor es cualitativa y se resume en una prueba ciega de 144 pares de sprites: tres de cuatro modelos de visión frontera prefirieron la versión 1.0 frente a la beta, con un 58 % de veredictos que no fueron empates. En rendimiento:

| Metrica | Valor |
|---|---|
| Velocidad Turbo 20-step | 0,49 s por sprite con ONNX en una GPU |
| Velocidad en lotes (PyTorch, `--cuda-graph`) | ~49 sprites/s en lotes de 64 |
| Velocidad Turbo 2-step | 0,047 s por sprite |
| Velocidad máxima con motor Flare (Blackwell) | ~4.900 sprites/s (solo sampler) |
| Memoria GPU (con Solstice Prism 60M) | 1,0 a 1,4 GB |

## Requisitos de hardware
- VRAM mínima para inferencia: 1,0 a 1,4 GB con el codificador de texto Solstice Prism 60M y el modelo Turbo 20-step.
- VRAM aproximada con T5Gemma-2b como codificador: unos 6 GB (modelo con acceso restringido); existe una copia sin restricciones en FP8 de 2,6 GB.
- Cabe en GPU de consumo de gama media; no se detallan modelos concretos en la documentación disponible.
- Despliegue: navegador con WebGPU (Space oficial), ComfyUI con Pixel Art Nodes, Python (`generate.py` o diffusers), ONNX Runtime, PyTorch con `--cuda-graph` y el motor Flare en tarjetas Blackwell de centro de datos.
- Latencia y throughput: 0,49 s por sprite (ONNX Turbo 20-step), 0,047 s (Turbo 2-step) y ~49 sprites/s en lotes de 64 en PyTorch; hasta ~4.900 sprites/s solo sampler con Flare en Blackwell.
- El repositorio ocupado en disco es de 28,9 GB, aunque las dependencias descargadas por defecto son un subconjunto (`*.py`, configs, `model_index.json`, prompts).

## Comparativa con modelos similares
No se han identificado modelos comparables de generación de sprites pixel art de aproximadamente 62 millones de parámetros en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M 1.0 | 61,8 M | No aplica | ~49 sprites/s en lotes; 0,49 s por sprite en ONNX | Apache 2.0 | HF, ONNX, WebGPU, ComfyUI |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No dispone de evaluación cuantitativa pública de fidelidad a los prompts ni de sesgos; los resultados en la model card son valoraciones humanas y de modelos de visión en pruebas ciegas.
- Riesgo de alucinación visual: como modelo de difusión, puede generar sprites incoherentes o con detalles que no corresponden al prompt; la guía indica que palabras de vista y orientación ayudan a controlarlo.
- El codificador de texto recomendado para mayor fidelidad al entrenamiento (T5Gemma-2b) tiene acceso restringido; la alternativa sin restricciones es una copia FP8 de 2,6 GB, que puede degradar ligeramente los resultados.
- Resolución fija de 32x32 píxeles; no cubre otros tamaños sin procesos de ampliación externos.
- No se documentan idiomas de los prompts; la guía y los ejemplos están en inglés, por lo que su comportamiento con prompts en castellano no está garantizado.
- Aunque la licencia Apache 2.0 permite uso comercial, el repositorio incluye activos (LoRAs, datos de validación) cuyos términos individuales no están detallados.
- El tamaño del repositorio (28,9 GB) puede requerir descarga selectiva para no consumir almacenamiento innecesario.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Código Solstice 62M: https://github.com/thalismind/solstice-62m
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
- Biblioteca de prompts (solstice-prompt-library): https://thalismind.github.io/solstice-prompt-library/
- LoRAs de Solstice: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Discord de Thalis AI: https://discord.gg/jnnJCNwfhY
- Documentación de LoRA quickstart: docs/lora-quickstart.md
- Documentación de uso: docs/usage.md
