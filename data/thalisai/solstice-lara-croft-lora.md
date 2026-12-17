# ThalisAI/solstice-lara-croft-lora

## Resumen

Solstice Lara Croft LoRA es un adaptador de bajo rango (LoRA, rank 16) para el modelo de generacion de imagenes pixel art Solstice 62M (version d62-1211), desarrollado por ThalisAI (thalismind). Su proposito es especializar el modelo base en la generacion de sprites pixel art de 32x32 del personaje Lara Croft, con control sobre proporciones (estilo videojuego o estilo pelicula), indumentaria, pose y encuadre.

El adaptador se distribuye en formato safetensors (fp32 y bf16) y se integra mediante el script `generate.py` del modelo base o a traves de un nodo LoRA para ComfyUI (Pixel Art Nodes). El modelo base es un generador text-to-image de 62 millones de parametros, lo que permite inferencia en GPU de consumo (aproximadamente 1,0 a 1,4 GB de VRAM con el codificador de texto Prism 60M).

Es relevante porque demuestra un flujo de trabajo de fine-tuning ligero sobre modelos generativos pequenos y de licencia permisiva (Apache 2.0), orientado a un nicho concreto: la generacion de assets pixel art coherentes para videojuegos, con control fino mediante palabras clave de proporciones y descripciones de vestuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image Solstice 62M |
| Parametros totales | No disponible (rank 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos) |
| Licencia | Apache 2.0 (pesos); ver restricciones sobre el personaje |
| Formato de pesos | safetensors (`lara.safetensors` fp32, `lara.bf16.safetensors` bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 entrenado sobre el modelo base Solstice 62M en su version d62-1211, con el mismo formato que los LoRA propios del lanzamiento. El modelo base es un generador text-to-image de 62 millones de parametros que produce imagenes pixel art de 32x32 pixeles; el LoRA anade un prefijo automatico `pixel art, 32px, ` durante la generacion mediante `generate.py`.

El entrenamiento se realizo sobre captions que describen indumentarias concretas (clasica, clima frio, neopreno, exploradora), proporciones (`game proportions` para cabeza grande y cuerpo corto, `film proportions` para figura esbelta) y encuadres (cuerpo completo, retrato de cabeza y hombros, vistas frontal, tres cuartos, lateral y trasera). No se dispone de datos sobre numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El adaptador es compatible tanto con la variante Regular (normal) como con Turbo del modelo base; se recomienda fuerza 1.0 en Regular y reducirla en Turbo si el efecto se exagera.

## Capacidades

- Generacion de imagenes pixel art de 32x32 de un personaje concreto (Lara Croft) a partir de prompts en texto.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta, cabeza pequena); sin palabra clave para retratos.
- Control de indumentaria mediante descripciones textuales (traje clasico, chaqueta de aviador, neopreno, camisa de exploradora, vestido rojo de noche no visto en entrenamiento).
- Control de encuadre y vista: cuerpo completo, retrato de cabeza y hombros, vistas frontal, tres cuartos, lateral y trasera.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatible con las variantes Regular y Turbo del modelo base.
- No dispone de capacidades de vision, audio, tool calling ni razonamiento multi-paso (es un adaptador text-to-image).

## Casos de uso

- Generacion de sprites para videojuegos retro: el adaptador produce sprites de 32x32 coherentes de Lara Croft en distintas poses y vistas, adecuados para prototipado rapido de assets en proyectos de pixel art.
- Creacion de hojas de personaje (character sheets): combinando `game proportions` y `film proportions` con vistas frontal, lateral y trasera se pueden generar hojas de referencia consistentes para artistas o equipos de diseno.
- Prototipado de variantes de vestuario: el modelo acepta descripciones de ropa no vistas en entrenamiento (por ejemplo, un vestido rojo de noche), lo que permite explorar disenos alternativos antes de producirlos manualmente.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se puede encadenar con otros nodos de postprocesado o upscaling para flujos de trabajo automatizados.
- Generacion de retratos para dialogos o avatares: los prompts de retrato de cabeza y hombros permiten crear avatares de personaje para interfaces o narrativas de juego.
- Experimentacion educativa con LoRA: al ser un adaptador pequeno (rank 16) sobre un modelo de 62M, sirve como caso practico para aprender fine-tuning ligero y despliegue en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 a 1,4 GB de GPU con el codificador de texto Prism 60M (`--text-encoder prism-60m`); el codificador por defecto es gated y no se especifica su consumo.
- GPU recomendadas: no se indican modelos concretos; por el rango de VRAM, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, segun el rango de 1,0 a 1,4 GB indicado en la model card.
- Opciones de despliegue: script `generate.py` del modelo base, nodo LoRA para ComfyUI (Pixel Art Nodes). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (LoRA de pixel art para personajes sobre modelos text-to-image pequenos).

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- La direccion y la pose varian segun la semilla, por lo que no hay control determinista de la orientacion exacta.
- En la variante Turbo el efecto del LoRA puede exagerarse; se recomienda reducir la fuerza.
- Los prompts de ejemplo estan en ingles; no se especifica soporte multilingue.
- Riesgo de alucinacion visual: al ser un modelo pequeno (62M) y pixel art de 32x32, los detalles finos son limitados y pueden aparecer artefactos.
- Restricciones de licencia: los pesos del adaptador son Apache 2.0, pero el personaje Lara Croft esta sujeto a derechos de propiedad intelectual de terceros; la model card remite a la seccion "Sources and rights" para las condiciones de uso del personaje.
- El codificador de texto por defecto es gated, lo que requiere aceptar condiciones adicionales para su descarga.
- No se dispone de informacion sobre sesgos del modelo ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-lara-croft-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lara
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.bf16.safetensors
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
