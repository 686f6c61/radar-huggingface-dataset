# ThalisAI/solstice-62m-pixel-art

## Resumen

Solstice 62M es un modelo de difusion texto-a-imagen desarrollado por ThalisAI, especializado en la generacion de sprites de pixel art de 32x32 pixeles con canal alfa (RGBA) y transparencia binaria limpia. Con 61,6 millones de parametros, es un modelo deliberadamente compacto que prioriza eficiencia y velocidad frente a la escala de los modelos de difusion convencionales, empleando una arquitectura transformer con formulacion de rectified flow.

El modelo resuelve un problema muy concreto en el flujo de trabajo de desarrollo de videojuegos indie: generar sprites a su tamano real sin necesidad de reescalado posterior ni eliminacion de fondo. Segun la model card, la variante Turbo de 20 pasos genera un sprite en 0,48 segundos con ONNX en una sola GPU y alcanza aproximadamente 50 sprites por segundo en lotes de 64. Requiere entre 1 y 2 GB de VRAM para inferencia si se usa con los codificadores de texto Solstice Prism (60M o 140M) en lugar de T5Gemma-2b.

Su relevancia actual radica en que demuestra que un modelo de difusion de 62M de parametros puede producir resultados utiles para un nicho especifico (pixel art de juegos) y ademas entrenar LoRAs en tarjetas de 4 GB, lo que lo hace accesible para creadores individuales y equipos pequenos. El repositorio incluye pesos en safetensors y ONNX, y dispone de un Space WebGPU para ejecucion en navegador, nodos para ComfyUI y un ecosistema creciente de LoRAs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow |
| Parametros totales | 61,6M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona fp8 para el codificador de texto en entrenamiento de LoRA) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Solstice 62M emplea una arquitectura transformer de difusion con formulacion de rectified flow, un enfoque que aprende trayectorias mas rectas entre ruido y datos que la difusion estandar, lo que permite reducir el numero de pasos de muestreo. El modelo se distribuye en dos variantes operativas: Regular y Turbo, esta ultima con versiones de 20, 10, 5 y 2 pasos de muestreo. La model card indica que el modelo fue entrenado con leyendas detalladas y tambien con nombres cortos ("a red potion", "corgi"), de modo que funciona tanto con prompts descriptivos largos como concisos.

El modelo genera sprites de 32x32 RGBA directamente, sin reescalado ni eliminacion de fondo, lo que implica que la salida ya incluye transparencia binaria limpia. Para la codificacion de texto, el sistema puede usar T5Gemma-2b (aproximadamente 6 GB de VRAM en total) o los codificadores propios Solstice Prism de 60M o 140M, que reducen el consumo a 1,0-1,4 GB. El repositorio incluye un script de entrenamiento de LoRA que, segun la model card, entrena en 1,9 GB de GPU a batch 8 (3,4 GB a batch 16) con el codificador de texto en fp8 o en CPU, y en aproximadamente dos minutos con la opcion `--compile` en una GPU rapida. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles en RGBA con transparencia binaria limpia, a tamano real.
- Generacion texto-a-imagen con prompts cortos o leyendas detalladas.
- Variantes de muestreo Regular y Turbo con 20, 10, 5 y 2 pasos.
- Soporte de LoRAs para estilos, materiales, personajes, herramientas (Doodle, Portrait, Tileset), sliders y LoRAs festivas.
- Generacion de tilesets de 16 tiles de terreno a partir de dos nombres de material (mediante Solstice Tileset LoRA).
- Tecnicas adicionales documentadas: bloqueo de paleta, imagen y doodle a sprite, sliders, bucles idle, ciclos de caminado, turnarounds, intercambio de equipamiento y paquetes de assets para game jams.
- Ejecucion en navegador via WebGPU, en ComfyUI mediante nodos propios y en Python.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision de entrada.

## Casos de uso

- Generacion de assets para videojuegos indie: el modelo produce sprites de 32x32 RGBA con transparencia limpia directamente, sin postprocesado, lo que encaja en pipelines de pixel art donde el tamano real y el canal alfa son requisitos criticos.
- Prototipado rapido de game jams: con aproximadamente 50 sprites por segundo en lotes de 64, se pueden generar conjuntos completos de assets en segundos para validar direccion artistica antes de invertir en arte final.
- Creacion de tilesets de terreno: mediante el Solstice Tileset LoRA se generan conjuntos de 16 tiles a partir de dos nombres de material, util para construir mapas de terrenos basicos en motores 2D.
- Animacion de personajes: las tecnicas documentadas de bucles idle, ciclos de caminado y turnarounds permiten generar frames coherentes para animaciones de sprites de personajes.
- Personalizacion de estilo mediante LoRA: un estudio puede entrenar LoRAs propios en una tarjeta de 4 GB en aproximadamente 15 minutos (o dos con `--compile`) para fijar el estilo visual de su juego y reutilizarlo en toda la produccion.
- Generacion interactiva en navegador: el Space WebGPU permite a disenadores sin entorno de desarrollo probar prompts y ajustar paletas o sliders directamente en el navegador, lo que facilita la iteracion con stakeholders no tecnicos.
- Integracion en ComfyUI: los nodos Pixel Art Nodes permiten insertar la generacion de sprites en flujos de trabajo mayores de ComfyUI junto con otros modelos y utilidades de postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de rendimiento operativo: 0,48 segundos por sprite con el modelo Turbo de 20 pasos en ONNX sobre una GPU, y aproximadamente 50 sprites por segundo en lotes de 64.

## Requisitos de hardware

- VRAM para inferencia: 1,0 a 1,4 GB con codificador Solstice Prism (60M o 140M); aproximadamente 6 GB con T5Gemma-2b.
- VRAM para entrenamiento de LoRA: 1,9 GB a batch 8 y 3,4 GB a batch 16, con el codificador de texto en fp8 o en CPU.
- Cabe en tarjetas consumer de 4 GB, incluidas las de gama baja con al menos 4 GB de VRAM.
- Opciones de despliegue: ONNX (recomendado para velocidad, 0,48 s por sprite), PyTorch, Space WebGPU en navegador, ComfyUI mediante Pixel Art Nodes, y script de Python incluido.
- Latencia y throughput: 0,48 s por sprite con Turbo 20 pasos en ONNX; aproximadamente 50 sprites por segundo en lotes de 64.
- No se especifican GPU concretas recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M | 61,6M | no disponible | 0,48 s/sprite (Turbo 20 pasos, ONNX) | Apache 2.0 | Hugging Face, Space WebGPU, ComfyUI |
| T5Gemma-2b (como codificador) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Krea 2 Pixel Art LoRAs | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos de generacion de pixel art. Los modelos mencionados en la model card (Krea 2 Pixel Art LoRAs, T5Gemma-2b) aparecen como componentes o referencias del ecosistema, no como alternativas directas con datos comparables.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en pixel art de 32x32; no es adecuado para generacion de imagenes fotorrealistas ni de alta resolucion.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: como modelo de difusion, puede generar sprites incoherentes o con artefactos, especialmente con prompts ambiguos o con las variantes Turbo de muy pocos pasos (2 o 5).
- Los idiomas soportados no estan documentados; los ejemplos de la model card estan en ingles, por lo que el rendimiento con prompts en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas.
- El modelo fue renombrado desde `ThalisAI/solstice-80m-pixel-art`; las versiones antiguas r80-1202 y s80-1201 son mas grandes (73,1M y 76,6M) y conservan sus propios archivos.
- El tamano del repositorio es de 19,2 GB, lo que puede suponer un coste de descarga y almacenamiento considerable para equipos con recursos limitados.
- No se especifica la longitud de contexto ni la arquitectura del codificador de texto en detalle, lo que limita la evaluacion de prompts muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice Tileset LoRA: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Solstice Portrait LoRA: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todos los LoRAs de Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
