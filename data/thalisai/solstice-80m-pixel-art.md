# ThalisAI/solstice-80m-pixel-art

## Resumen

Solstice 62M 1.0 (edición navideña) es un modelo de difusión de texto a imagen desarrollado por ThalisAI, especializado en la generación de sprites de arte pixelado de 32×32 píxeles con canal alfa. Con tan solo 61,8 millones de parámetros (61,6M en el modelo profesor), genera sprites RGBA a su tamaño real con transparencia binaria limpia, sin reescalado ni eliminación de fondo posterior. El repositorio se publica bajo el identificador `ThalisAI/solstice-80m-pixel-art`, aunque la model card lo denomina Solstice 62M.

El modelo emplea una arquitectura transformer con rectified flow (difusión) y se distribuye en formatos safetensors y ONNX. Su principal atractivo es la eficiencia: dibuja un sprite en 0,49 s con ONNX en una GPU, alcanza unas 49 imágenes por segundo en lotes de 64 con PyTorch y `--cuda-graph`, y la variante Turbo de 2 pasos puede llegar a unas 4.900 imágenes por segundo en el motor Flare sobre una GPU Blackwell de centro de datos. Con el codificador de texto Solstice Prism 60M ocupa entre 1,0 y 1,4 GB de VRAM y puede ejecutarse en el navegador mediante WebGPU.

Es relevante ahora porque cubre un nicho concreto (generación de sprites pixel art para videojuegos) con licencia Apache 2.0, scripts de entrenamiento y destilación abiertos, un ecosistema creciente de LoRAs y múltiples vías de integración (Python, ComfyUI, ONNX y navegador). El modelo se actualizó por última vez el 2 de enero de 2027 y acumula 2.446 descargas y 16 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con rectified flow |
| Parametros totales | 61,8M (modelos Turbo y Guidance); 61,6M (profesor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (se menciona una copia FP8 del codificador de texto T5Gemma, no del modelo principal) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

Resolución de salida: 32×32 píxeles RGBA con transparencia binaria. Tamaño del repositorio: 28,9 GB.

## Arquitectura y entrenamiento

Solstice 62M es un modelo de difusión basado en transformer con rectified flow, una formulación de flujo rectificado que permite muestrear con pocos pasos (la variante Turbo opera en 20 pasos y existe una variante de 2 pasos para borradores). El modelo se entrenó con T5Gemma-2b como codificador de texto, aunque para inferencia ligera se recomienda el codificador Solstice Prism 60M (disponible en el repositorio `ThalisAI/solstice-prism-60m-t5gemma2b`), que reduce el consumo a 1,0-1,4 GB de VRAM.

El entrenamiento se realizó sobre leyendas detalladas y también sobre nombres cortos ("a red potion", "corgi"), de modo que el modelo responde bien a prompts breves y a descripciones largas, y acepta palabras de vista y orientación que dirigen el sprite. La model card menciona scripts de entrenamiento, destilación y exportación abiertos, y la posibilidad de entrenar LoRAs propios en tan solo 4 GB de VRAM o en menos de 2 minutos con 1.000 pasos en la configuración rápida. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de sprites pixel art de 32×32 RGBA con transparencia binaria limpia, sin reescalado ni eliminación de fondo.
- Acepta prompts cortos y largos, incluidas palabras de vista y orientación ("front view", "facing the viewer").
- Variantes Turbo (20 pasos y 2 pasos) y Guidance, más un modelo profesor.
- Ecosistema de LoRAs: estilos, materiales, personajes, temáticas navideñas, herramientas (Doodle, Portrait, Tileset) y sliders.
- Ejecución en navegador mediante WebGPU, en ComfyUI (Pixel Art Nodes), en Python (`generate.py` o diffusers) y como ONNX.
- Salida directa como imagen Pillow RGBA desde Python.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Generación de sprites para videojuegos indie: el modelo produce directamente assets de 32×32 con transparencia binaria, listos para importar en motores como Godot o Unity sin postprocesado. Su velocidad (0,49 s por sprite en ONNX) permite iterar sobre diseños en tiempo real.
- Prototipado rápido de personajes y objetos: con prompts cortos como "a red potion" o "corgi" se obtienen borradores en menos de 50 ms con la variante Turbo de 2 pasos, útiles para validar direcciones artísticas antes de encargar arte final.
- Generación por lotes en pipelines de contenido: con `--batch 8` o lotes de 64 en PyTorch con `--cuda-graph` (unas 49 imágenes por segundo), se pueden poblar catálogos de assets o variaciones de un mismo sprite con distintas semillas.
- Integración en flujos de ComfyUI: mediante Pixel Art Nodes, los sprites generados se encadenan con nodos de LoRA, tilesets y otras herramientas dentro de un grafo de producción artística.
- Creación de tilesets y escenarios: los LoRAs de tipo Tileset permiten generar piezas coherentes para mapas de videojuegos, aprovechando la transparencia binaria para el montaje de capas.
- Demos interactivas en navegador: la ejecución con WebGPU permite ofrecer generación de sprites en el cliente sin instalación, útil para herramientas web de creación de assets o demos comerciales.
- Ajuste de estilo mediante LoRA: equipos con recursos limitados pueden entrenar LoRAs propios en 4 GB de VRAM para adaptar el estilo a la identidad visual de un proyecto concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de texto a imagen.

La model card sí reporta datos de evaluación cualitativa y de velocidad:

| Metrica | Valor |
|---|---|
| Preferencia en prueba ciega (4 modelos de visión frontera, 144 pares de sprites) | 3 de 4 modelos prefieren la versión 1.0; 58% de los veredictos no empatados |
| Velocidad Turbo 20 pasos (ONNX, una GPU) | 0,49 s por sprite |
| Velocidad Turbo 20 pasos (PyTorch, lotes de 64, `--cuda-graph`) | ~49 sprites por segundo |
| Velocidad Turbo 2 pasos (borrador) | 0,047 s por sprite |
| Velocidad con motor Flare (GPU Blackwell de centro de datos, solo muestreador) | ~4.900 sprites por segundo |
| VRAM con codificador Solstice Prism 60M | 1,0 a 1,4 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB con el codificador de texto Solstice Prism 60M; aproximadamente 6 GB si se usa T5Gemma-2b (el codificador de entrenamiento) o 2,6 GB con la copia FP8 sin restricción de acceso.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM para la configuración ligera; para el máximo rendimiento, GPUs de centro de datos Blackwell con el motor Flare (hasta ~4.900 sprites por segundo).
- Cabe en GPU de consumo: sí, con 1,0-1,4 GB de VRAM es compatible con GPUs de consumo como las series RTX 30/40 y superiores; también funciona en CPU (`device="cpu"`) y en navegador con WebGPU.
- Opciones de despliegue: Python (`generate.py` o diffusers), ONNX, ComfyUI (Pixel Art Nodes), navegador vía WebGPU (Space de Hugging Face) y motor Flare.
- Latencia y throughput estimados: 0,49 s por sprite con ONNX (Turbo 20 pasos), 0,047 s con Turbo 2 pasos, ~49 sprites/s en lotes de 64 con PyTorch y `--cuda-graph`, y ~4.900 sprites/s con Flare en Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M 1.0 | 61,8M | 32×32 RGBA | Prompts cortos y largos, vista y orientación | Apache 2.0 | Hugging Face, ONNX, ComfyUI, WebGPU |
| Modelos de difusión generalistas (p. ej. Stable Diffusion) | Cientos de millones a miles de millones | 512×512 o superior | Prompts largos | Variable (a menudo restrictiva) | Amplia, pero requieren reescalado y eliminación de fondo para pixel art |
| Generadores de pixel art especializados de mayor tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas cuantitativas con modelos equivalentes de generación de pixel art. La ventaja diferencial de Solstice 62M es su tamaño (61,8M parámetros), la salida directa a 32×32 RGBA con transparencia binaria y la licencia Apache 2.0 con scripts de entrenamiento abiertos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: como modelo generativo de imágenes, puede producir sprites incoherentes o con detalles incorrectos respecto al prompt; se recomienda revisión humana en producción.
- Limitaciones de resolución: la salida está fijada a 32×32 píxeles; no está pensado para resoluciones mayores sin reescalado.
- Limitaciones de idioma: los idiomas soportados no están disponibles; los prompts de ejemplo están en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los componentes auxiliares (T5Gemma-2b es un modelo con acceso restringido/gated).
- Caveats para producción: la model card se denomina "Solstice 62M" mientras el ID del repositorio es `solstice-80m-pixel-art`, lo que puede generar confusión; el repositorio pesa 28,9 GB por incluir múltiples variantes y formatos, por lo que conviene descargar solo los archivos necesarios mediante `allow_patterns`.
- El uso del codificador de entrenamiento (T5Gemma-2b) requiere acceso gated y más VRAM; la alternativa ligera (Solstice Prism 60M) puede diferir ligeramente en la fidelidad al entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Código en GitHub: https://github.com/thalismind/solstice-62m
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Biblioteca de prompts: https://thalismind.github.io/solstice-prompt-library/
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Todos los LoRAs de Solstice: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Discord de Thalis AI: https://discord.gg/jnnJCNwfhY
