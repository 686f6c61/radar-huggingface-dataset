# ThalisAI/solstice-80m-pixel-art

## Resumen

Solstice 80M Pixel Art es un modelo de difusion de texto a imagen especializado en la generacion de sprites de pixel art, desarrollado por ThalisAI. Genera imagenes RGBA de 32x32 pixeles con transparencia binaria limpia directamente a su tamano real, sin reescalado ni eliminacion de fondo posterior. La arquitectura combina un transformer de difusion con rectified flow, y cuenta con aproximadamente 61,6 millones de parametros (el repositorio se publica como "solstice-80m-pixel-art", aunque la model card describe la version 62M 1.0 Christmas edition).

El modelo esta disenado para ser rapido y ligero: con un codificador de texto Solstice Prism se ejecuta en 1,0 a 1,4 GB de memoria GPU y funciona en el navegador mediante WebGPU. La version Turbo de 20 pasos genera un sprite en 0,49 s con ONNX en una GPU, y en lotes de 64 alcanza unas 49 imagenes por segundo en PyTorch con `--cuda-graph`. La version Turbo de 2 pasos reduce el borrador a 0,047 s por sprite.

Es relevante ahora porque ofrece una alternativa abierta (Apache 2.0) y muy ligera para pipelines de generacion de assets de videojuegos, con soporte para LoRAs, tilesets, paletas bloqueadas y multiples entornos de ejecucion (ComfyUI, Python, ONNX y navegador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow |
| Parametros totales | 61,6 M (la model card indica "62M"; el repositorio se publica como "solstice-80m-pixel-art") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo emplea un transformer de difusion con rectified flow, una variante de los modelos de difusion que aprende trayectorias aproximadamente rectas entre ruido y datos, lo que permite muestrear con menos pasos. Segun la model card, esta entrenado sobre captions detallados y tambien sobre nombres cortos ("a red potion", "corgi"), de modo que ambos tipos de prompt funcionan, y admite palabras de vista y orientacion para dirigir el sprite generado.

La model card menciona scripts de entrenamiento, destilacion y exportacion incluidos en el repositorio, y que se pueden entrenar LoRAs propios en unos dos minutos con `--compile` en una GPU rapida, o en una GPU de 4 GB. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF/DPO (poco habituales en difusion). Existe una version beta previa, con la misma arquitectura, sobre la que se midieron los datos de rendimiento del motor Flare.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles en RGBA con transparencia binaria limpia.
- Generacion a tamano real, sin reescalado ni eliminacion de fondo posterior.
- Acepta prompts cortos ("corgi", "a red potion") y captions detallados.
- Control de vistas y orientacion mediante palabras especificas del prompt.
- Generacion en lotes (`--batch`) y procesamiento masivo de prompts desde fichero (`--prompts-file`).
- Imagen o boceto a sprite mediante `--init-image`.
- Bloqueo de paleta (`--palette pico8`).
- Soporte de LoRAs (estilos, materiales, personajes, festivos, herramientas como Doodle, Portrait y Tileset, y sliders).
- Generacion de tilesets y redibujados con Sieve.
- Deteccion de funcion calling / agentes: no disponible (no es una capacidad de este modelo de imagen).

## Casos de uso

- Generacion masiva de assets para videojuegos: el modelo produce sprites de 32x32 con transparencia binaria lista para usar, y en lotes de 64 alcanza unas 49 imagenes por segundo en PyTorch con `--cuda-graph`, adecuado para poblar catalogos de objetos, enemigos o iconos.
- Prototipado rapido en el navegador: la version WebGPU del Space permite generar sprites sin instalacion, util para equipos de diseno que quieren iterar sobre conceptos antes de encargar arte final.
- Integracion en ComfyUI: con Pixel Art Nodes se dispone de todos los modelos, LoRAs y tilesets descargando los ficheros al primer uso, encajando en pipelines de arte ya existentes.
- Generacion de tilesets y entornos: la capacidad de tilesets y el redibujado Sieve permiten construir conjuntos de baldosas coherentes para escenarios 2D.
- Control fino de estilo por proyecto: el entrenamiento rapido de LoRAs (unos dos minutos con `--compile` en GPU rapida, o en GPU de 4 GB) permite ajustar el modelo a una direccion artistica concreta.
- Edicion y variacion de sprites existentes: con `--init-image` se parte de una imagen o boceto y se convierte en sprite, y con `--palette pico8` se fuerza una paleta concreta.
- Generacion en tiempo real o interactiva: la version Turbo de 2 pasos (0,047 s por sprite en borrador) y el motor Flare (unas 4900 sprites por segundo en una GPU Blackwell de centro de datos, solo muestreador) habilitan generacion casi instantanea.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks numericos estandar (MMLU, HumanEval, GSM8K u equivalentes). Si describe una evaluacion cualitativa: en una prueba ciega de 144 pares de sprites, tres de cuatro modelos de vision frontera prefieren la version 1.0, con un 58% de los veredictos que no fueron empates. Los datos de rendimiento declarados son:

| Metrica | Valor |
|---|---|
| Sprite con Turbo 20 pasos (ONNX, 1 GPU) | 0,49 s |
| Throughput en lotes de 64 (PyTorch, `--cuda-graph`) | Aproximadamente 49 sprites/s |
| Sprite con Turbo 2 pasos (borrador) | 0,047 s |
| Motor Flare en GPU Blackwell de centro de datos (beta, misma arquitectura, solo muestreador) | Aproximadamente 4900 sprites/s |
| Preferencia en prueba ciega (modelos de vision frontera) | 58% de veredictos no empatados a favor de 1.0 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU con el codificador de texto Solstice Prism 60M; unos 6 GB con T5Gemma-2b (el codificador con el que se entreno, con acceso restringido) o 2,6 GB con `t5gemma-fp8`.
- GPU recomendadas: segun la model card, funciona en GPU de consumo; el entrenamiento de LoRAs cabe en una GPU de 4 GB. Para el maximo rendimiento del motor Flare se menciona una GPU Blackwell de centro de datos.
- Cabe en GPU de consumo: si, con el codificador Prism o `t5gemma-fp8`.
- Opciones de despliegue: Python (`generate.py` con PyTorch), ONNX, navegador con WebGPU, ComfyUI mediante Pixel Art Nodes, y el motor Flare para alto rendimiento.
- Latencia y throughput: 0,49 s por sprite con Turbo 20 pasos en ONNX; 0,047 s con Turbo 2 pasos; aproximadamente 49 sprites/s en lotes de 64 en PyTorch; aproximadamente 4900 sprites/s en Flare sobre Blackwell (solo muestreador).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 80M Pixel Art | 61,6 M | No aplica | 0,49 s/sprites (Turbo 20 pasos, ONNX) | Apache 2.0 | Hugging Face, Space WebGPU, ComfyUI, ONNX |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de modelos alternativos de generacion de pixel art para realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- Salida limitada a 32x32 pixeles: no es adecuado para resoluciones mayores ni para arte que no sea pixel art.
- El codificador de texto recomendado por defecto (T5Gemma-2b) esta sujeto a acceso restringido; el codificador Prism 60M es una alternativa pequena que puede diferir del entrenamiento original.
- Los prompts de ejemplo estan en ingles; no hay informacion sobre el rendimiento con otros idiomas.
- La model card no detalla sesgos conocidos; al ser un modelo entrenado con texto e imagenes, caben sesgos de representacion heredados del dataset.
- Riesgo de alucinacion y de sprites incoherentes: no hay metricas publicadas de fidelidad al prompt mas alla de la prueba ciega mencionada.
- La discrepancia entre el nombre del repositorio ("80m") y los parametros declarados (61,6 M) debe tenerse en cuenta al planificar requisitos de memoria.
- El tamano del repositorio es de 28,9 GB, muy superior a lo que sugiere el numero de parametros, probablemente por incluir multiples variantes, ONNX y ficheros auxiliares.
- El rendimiento de aproximadamente 4900 sprites/s corresponde a la version beta y solo al muestreador; no debe extrapolarse directamente a la version 1.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
- Biblioteca de prompts: https://thalismind.github.io/solstice-prompt-library/
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de Solstice: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
