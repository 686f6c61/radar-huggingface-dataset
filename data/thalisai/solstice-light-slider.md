# ThalisAI/solstice-light-slider

## Resumen

Solstice Light Slider es un adaptador LoRA de doble direccion para el modelo de generacion de imagenes pixel art Solstice 62M (desarrollado por ThalisAI / thalimind). Con una unica LoRA se controla la luminosidad de un sprite: las fuerzas negativas oscurecen y las positivas aclaran, manteniendo el sujeto, la pose y los colores basicos. No requiere palabra de activacion: la fuerza de la LoRA es el control.

El adaptador se entrena sobre pares de sprites generados por el propio modelo base (239 sujetos) y editados dos veces mediante una transformacion exacta de color en espacio perceptivo, lo que produce un desplazamiento suave y equilibrado entre ambos extremos. Es relevante porque demuestra un caso de uso poco habitual: LoRA de control geometrico-escalar (slider) sobre un modelo de difusion pequeno (62M parametros), con licencia Apache 2.0 y despliegue local en GPU de consumo.

La version publicada es d62-1224 (2026-12-27), compatible con Solstice 62M 1.0; existe una version beta separada para d62-1211. El adaptador tiene rango 16 y 2,5M parametros en fp32, con variante bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5M (adaptador LoRA, rango 16); modelo base: 62M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | fp32 (archivo principal), bf16 (variante) |
| Idiomas soportados | no disponible (prompts en ingles segun ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`light-slider.safetensors`, `light-slider.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 16 (2,5M parametros) aplicada sobre el modelo base Solstice 62M, un modelo de difusion text-to-image especializado en pixel art de 32px. El control de luminosidad se ejerce mediante la fuerza de la LoRA en un rango de -1,5 a +1,5, donde 0 reproduce exactamente el modelo base y -1/+1 corresponden a los extremos entrenados (oscuro/claro). Valores de ±1,5 redibujan mas elementos del sprite.

El entrenamiento utilizo los propios sprites del modelo base para 239 sujetos (regenerados con la version 1.0 d62-1224 a partir de los mismos prompts y semillas), cada uno editado dos veces mediante una transformacion exacta de color: cada color del sprite se mapea a un nuevo color con luminosidad reducida o aumentada en un espacio de color perceptivo, manteniendo el tono y fijando negro y blanco. El dataset de pares esta publicado en `ThalisAI/solstice-light-slider-dataset`. No se reporta uso de RLHF ni DPO; el ajuste es supervisado por pares.

## Capacidades

- Control escalar de luminosidad en sprites pixel art: fuerzas negativas oscurecen (hasta tonos casi negros en -1,5), positivas aclaran (hasta pasteles en +1,5).
- Preservacion de sujeto, pose y colores basicos dentro del rango -1 a +1, con cambios menores en detalles pequenos.
- Funcionamiento sin palabra de activacion: cualquier fuerza distinta de cero afecta a todos los prompts.
- Compatibilidad con dos modos del modelo base: Regular (docente) y Turbo 20-step, con el codificador de texto Prism 60M.
- Integracion en ComfyUI via nodo LoRA de Pixel Art Nodes (rango de fuerza -8 a 8).
- Generacion text-to-image (pipeline del modelo base) con prefijo automatico `pixel art, 32px, ` en `generate.py`.
- Capacidades multilingues: no disponible (ejemplos de prompt en ingles).

## Casos de uso

- Variantes dia/noche de assets pixel art: con la misma semilla y prompt, generar la version base (fuerza 0), la nocturna (fuerza -1) y la diurna (fuerza +1) manteniendo el mismo dibujo, util para tilesets y sprites con iluminacion dinamica en videojuegos.
- Pipelines de generacion masiva de assets para juegos indie: aplicar el slider a un lote de 239 sujetos o prompts nuevos para producir familias de sprites con coherencia visual, usando `generate.py` con `--lora-strength` fijo.
- Ajuste fino de contraste artistico en ComfyUI: insertar el nodo LoRA de Pixel Art Nodes entre model loader y sampler para previsualizar rapidamente variaciones de luminosidad sobre un prompt sin cambiar semilla.
- Prototipado de paletas pastel: usar fuerza +1,5 para explorar variantes coral/pastel en conceptos de personajes u objetos antes de fijar la paleta definitiva.
- Efectos de sombra y profundidad en escenas 32px: aplicar fuerzas entre -0,5 y -1 a sprites secundarios para separarlos del fondo en composiciones de escena sin alterar su silueta.
- Investigacion sobre control escalar en modelos pequenos: el adaptador sirve como caso reproducible (dataset de pares, transformacion de color exacta, rango -1,5 a +1,5) para estudiar LoRA sliders en modelos de difusion de 62M.
- Pruebas A/B de estilos iluminados con la misma semilla: la model card reporta hojas de 16 captions y dos semillas para validar suavidad y simetria de cada medio paso, replicable como test automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta evaluaciones cualitativas: suavidad y equilibrio de cada medio paso en -1,5, -1, -0,5, 0,5, 1 y 1,5 sobre hojas de 16 captions y dos semillas; las zonas blancas cambian menos; en -1,5 rojos y verdes se acercan al negro; en +1,5 el resultado vira a pastel; en Turbo 20-step con Prism 60M ambos extremos funcionan, aunque a +1,5 puede perderse mas detalle (con semilla 42 el arbol se vuelve marron claro y la cara del gato se desvanece).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M parametros y el adaptador 2,5M, por lo que la inferencia cabe con holgura en GPU de consumo; se requiere ademas el codificador de texto (Prism 60M o el codificador por defecto, que es gated).
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer reciente (p. ej. RTX 3060 o superior) deberia ser suficiente, aunque no hay datos publicados.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del modelo base y del adaptador; sin cifras oficiales.
- Opciones de despliegue: `generate.py` del repositorio Solstice 62M con `--lora` y `--lora-strength`; ComfyUI con Pixel Art Nodes (nodo LoRA, rango -8 a 8); compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible (no son pipelines de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Light Slider (LoRA) | 2,5M adaptador; base 62M | no aplica (difusion) | evaluacion cualitativa del slider; sin benchmarks | Apache 2.0 | Hugging Face, ComfyUI (Pixel Art Nodes) |
| Solstice 62M pixel art (base) | 62M | no aplica | no disponible | Apache 2.0 (segun licencia del repo base) | Hugging Face |
| Otras LoRA de Solstice 62M (p. ej. Atlas) | no disponible | no aplica | no disponible | Apache 2.0 (previsible) | Hugging Face (listado `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) |
| Modelos text-to-image de difusion generalistas (p. ej. SD/SDXL) | cientos de millones a varios miles de millones | no aplica | benchmarks publicos, no aplicables a pixel art 32px | mixtas | amplia; no comparables en control escalar de luminosidad |

No hay datos de benchmarks ni modelos comparables equivalentes publicados para este tipo de LoRA slider en la informacion disponible.

## Limitaciones y advertencias

- Solo es compatible con los pesos d62-1224 (1.0) del modelo base; la version para d62-1211 esta en la carpeta `d62-1211/`.
- Sin palabra de activacion: cualquier fuerza distinta de cero modifica todos los prompts, por lo que debe cargarse solo cuando se desea el efecto.
- En ±1,5 mas elementos se redibujan (p. ej. la espada del caballero se mueve); para preservar el sprite exacto, mantenerse en el rango -1 a +1.
- Las partes blancas (cuerpo de la tetera, manchas de la seta) cambian menos; los contornos se suavizan en el extremo claro.
- En -1,5 los tonos rojos y verdes se acercan al negro; en +1,5 el resultado vira a pastel.
- En Turbo 20-step con Prism 60M a +1,5 puede perderse detalle en algunos sujetos y semillas.
- Riesgo de deriva del dibujo en prompts fuera de distribucion: el entrenamiento cubre 239 sujetos propios; la model card reporta pruebas con sujetos no presentes en el entrenamiento, pero no garantiza fidelidad total.
- El codificador de texto por defecto del modelo base es gated; se puede usar Prism 60M (`--text-encoder prism-60m`) para evitarlo.
- Licencia Apache 2.0: permitida la reutilizacion, modificacion y uso comercial con atribucion y avisos; el modelo base tiene su propia licencia que debe revisarse.
- No hay informacion sobre sesgos, idiomas soportados ni evaluacion cuantitativa; el pipeline es text-to-image en pixel art de 32px, no generacion de texto.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-light-slider
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset de entrenamiento: https://huggingface.co/datasets/ThalisAI/solstice-light-slider-dataset
- LoRA Atlas (explorador): https://thalismind.github.io/solstice-lora-atlas/#lora=light
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Licencia: https://huggingface.co/ThalisAI/solstice-light-slider/blob/main/LICENSE
