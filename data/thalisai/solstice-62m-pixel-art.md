# ThalisAI/solstice-62m-pixel-art

## Resumen

Solstice 62M es un modelo de generacion de imagenes texto-a-imagen especializado en sprites de pixel art a 32x32 píxeles con canal alfa. Lo desarrolla ThalisAI (identificada en la model card como Thalis AI) y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema muy concreto: generar sprites RGBA a su tamano real con transparencia binaria limpia, sin reescalado ni eliminacion de fondo posterior.

La version publicada corresponde a Solstice 62M 1.0, edicion navidena, con 61.8 millones de parametros en los modelos Turbo y Guidance (61.6 millones en el modelo teacher). Utiliza una arquitectura de difusion basada en rectified flow con bloques transformer, y se apoya en un codificador de texto externo (Solstice Prism) para condicionar la generacion. La model card no indica longitud de contexto en tokens; el limitante real es la longitud de la descripcion textual del prompt.

Su relevancia practica esta en el rendimiento: el modelo Turbo de 20 pasos dibuja un sprite en 0.49 segundos con ONNX en una GPU y alcanza unas 49 imagenes por segundo en lotes de 64 en PyTorch con `--cuda-graph`. Con el motor Flare y una GPU Blackwell de centro de datos llega a unas 4.900 imagenes por segundo solo en el muestreador (medido en la beta de misma arquitectura). Ademas, cabe en 1.0 a 1.4 GB de memoria de GPU con el codificador Prism, lo que permite ejecutarlo en el navegador con WebGPU y en GPU de 4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion rectified flow con transformer (text-to-image) |
| Parametros totales | 61.8 M (Turbo y Guidance); 61.6 M (teacher) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionada por el prompt de texto; el encoder es T5Gemma-2b o Solstice Prism 60M) |
| Tipos de cuantizacion | No disponible de forma explicita; se menciona una copia t5gemma-fp8 (2.6 GB) para el encoder. El modelo se distribuye en safetensors y ONNX |
| Idiomas soportados | No disponible oficialmente; los prompts de ejemplo estan en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento

Solstice 62M emplea difusion con formulacion rectified flow sobre un backbone transformer. Se entrena junto a un codificador de texto: por defecto T5Gemma-2b (gated, unos 6 GB de GPU) o la version ligera Solstice Prism 60M (1.0 a 1.4 GB de VRAM). El modelo se descompone en variantes Turbo (20 pasos), Turbo 2-step (borrador rapido) y un modelo teacher de 61.6 M de parametros, lo que indica una pipeline de destilacion para reducir pasos de muestreo. La model card menciona scripts de entrenamiento, destilacion y exportacion, y que un LoRA propio se puede entrenar en unos dos minutos con `--compile` en una GPU rapida, o en una GPU de 4 GB.

No se especifica en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. Tampoco hay datos sobre tecnicas como decodificacion especulativa o atencion lineal. Si se documenta que el modelo se entrena tanto con captions detallados como con nombres cortos ("a red potion", "corgi"), y que palabras de vista y orientacion (por ejemplo "front view, facing the viewer") guian el sprite. La salida se produce directamente a 32x32 píxeles con transparencia binaria, sin postprocesado de reescalado.

## Capacidades

- Generacion texto-a-imagen de sprites de pixel art a 32x32 con canal alfa RGBA.
- Transparencia binaria nativa: no requiere eliminacion de fondo ni reescalado.
- Respuesta a prompts cortos (nombres de objeto o personaje) y a descripciones largas y detalladas.
- Control de orientacion y vista mediante palabras clave del prompt ("front view", "facing the viewer", etc.).
- Generacion por lotes (`--batch 8`) y desde fichero de prompts (`--prompts-file`).
- Imagen y boceto a sprite mediante `--init-image` (control de imagen inicial).
- Bloqueo de paleta (`--palette pico8`) para restringir los colores de salida.
- Soporte de LoRA para estilos, materiales, personajes, tematica navidena, herramientas (Doodle, Portrait, Tileset) y sliders.
- Generacion de tilesets y redibujado con Sieve.
- Encoder alternativo Solstice Prism 60M para ejecucion con poca memoria; opcion t5gemma-fp8.
- Ejecucion en navegador con WebGPU, en ComfyUI mediante Pixel Art Nodes, en Python y como ONNX.
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling, agentes, vision de entrada ni audio.

## Casos de uso

- Generacion de sprites para prototipado de videojuegos: un desarrollador puede producir lotes de 32 sprites por pasada con `--prompts-file` para poblar un catalogo inicial de assets sin trabajo de arte manual, gracias a la salida directa a 32x32 RGBA con transparencia binaria.
- Loops de arte infinitos en el LiveOps de juegos 2D: con 0.49 s por sprite en ONNX (Turbo 20 pasos) y unas 49 imagenes/s en lotes de 64 en PyTorch, un generador procedural de objetos y personajes puede crear variantes para eventos navidenos o tematicos en tiempo casi real.
- Herramientas integradas en el editor: los Pixel Art Nodes para ComfyUI permiten insertar la generacion en un pipeline visual existente y encadenar LoRAs, paleta y tilesets sin escribir codigo.
- Prototipado dentro del navegador con WebGPU: el Space de Hugging Face permite probar prompts e iterar sobre direcciones artisticas sin instalar nada, util para disenadores que no trabajan con Python.
- Conversacion de bocetos a sprites: con `--init-image` se puede partir de un boceto o imagen de referencia y obtener el sprite final a bajo coste, adecuado para flujos donde el disenador dibuja y el modelo vectoriza a pixel art.
- Tilesets y entornos reutilizables: los LoRA y herramientas de Tileset permiten generar piezas coherentes en paleta y estilo para mapas 2D, con `--palette pico8` para forzar una paleta de 16 colores consistente.
- Entrenamiento de LoRA propios en equipo pequeno: la documentacion indica unos dos minutos con `--compile` en GPU rapida, o ejecucion en GPU de 4 GB, lo que permite adaptar el modelo a un estilo de juego concreto sin grandes inversiones.
- Procesos automatizados de catalogacion: con 4.900 imagenes/s solo en muestreador en GPU Blackwell (medido en la beta), es viable generar datasets masivos de sprites sinteticos para entrenamiento de clasificadores o sistemas de deteccion de pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (tipo MMLU, HumanEval, GSM8K o FID) en la informacion disponible. Los datos de evaluacion que aporta la model card son:

| Medida | Resultado |
|---|---|
| Preferencia en test ciego con 144 pares de sprites | 3 de 4 modelos de vision frontera prefieren 1.0; 58% de los veredictos no empatados |
| Latencia Turbo 20 pasos con ONNX (1 GPU) | 0.49 s por sprite |
| Rendimiento Turbo 20 pasos en PyTorch con `--cuda-graph`, lotes de 64 | ~49 sprites/s |
| Latencia Turbo 2-step (borrador) | 0.047 s por sprite |
| Rendimiento con motor Flare en GPU Blackwell de centro de datos | ~4.900 sprites/s (solo muestreador, medido en la beta de misma arquitectura) |
| Memoria de GPU con Solstice Prism | 1.0 a 1.4 GB |
| Tiempo de entrenamiento de LoRA | ~2 minutos con `--compile` en GPU rapida; ejecutable en GPU de 4 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 1.0 a 1.4 GB de GPU con el encoder Solstice Prism 60M; aproximadamente 6 GB si se usa el encoder de entrenamiento T5Gemma-2b (gated); 2.6 GB para la copia t5gemma-fp8.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el encoder elegido; la model card cita una GPU Blackwell de centro de datos para el maximo rendimiento con Flare (solo muestreador). No se especifican modelos concretos como A100 o H100 para el modelo base.
- Cabe en GPU de consumo y en entornos reducidos: la documentacion menciona ejecucion en GPU de 4 GB para entrenamiento de LoRA y en navegador con WebGPU.
- Opciones de despliegue: ONNX, PyTorch, Python (`generate.py`), ComfyUI mediante Pixel Art Nodes, Space WebGPU y motor Flare (beta, misma arquitectura).
- Latencia y rendimiento: 0.49 s por sprite con Turbo 20 pasos + ONNX; 0.047 s con Turbo 2-step; ~49 sprites/s en lotes de 64 con `--cuda-graph`; ~4.900 sprites/s solo en muestreador con Flare en Blackwell (medido en beta).
- Tamano del repositorio: 28.9 GB en Hugging Face, por lo que conviene descargar solo los ficheros necesarios mediante `allow_patterns`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones con modelos de la misma categoria y tamano (generadores de pixel art o sprites de ~60 M de parametros). Por tanto:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M 1.0 | 61.8 M | No disponible | Ver benchmarks (preferencia 58% frente a beta; 0.49 s/sprite) | Apache 2.0 | Hugging Face, ONNX, ComfyUI, WebGPU |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Resolucion fija de 32x32; no esta pensado para otros tamanos ni para imagenes complejas.
- No hay datos publicados sobre sesgos del modelo ni sobre composicion del dataset de entrenamiento.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir sprites poco coherentes con el prompt; la calidad se mide por evaluacion visual y test ciego, no por metricas cuantitativas.
- Idiomas: la informacion oficial no certifica soporte multilingue; los ejemplos y prompts documentados estan en ingles, por lo que conviene redactar prompts en ingles.
- Codificador por defecto (T5Gemma-2b) es gated y requiere aproximadamente 6 GB de GPU; el encoder ligero Prism puede sacrificar algo de fidelidad respecto al entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del codificador de texto (T5Gemma-2b es gated) y de los LoRAs de terceros.
- Cifras de rendimiento extremas (~4.900 sprites/s) corresponden a mediciones solo del muestreador en la beta, no del modelo 1.0 completo, y sobre hardware especifico (Blackwell).
- La comparativa de rendimiento frente a versiones previas, la evaluacion con modelos de vision frontera y la calidad "mejor que la beta" son afirmaciones del propio autor.
- El repositorio pesa 28.9 GB; descargar el snapshot completo puede ser costoso en espacio y ancho de banda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- ComfyUI Pixel Art Nodes (GitHub): https://github.com/thalismind/comfyui-pixel-art-nodes
- Motor Flare (GitHub): https://github.com/thalismind/solstice-62m-flare
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Todos los LoRA de Solstice en Hugging Face: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Discord de Thalis AI: https://discord.gg/jnnJCNwfhY
