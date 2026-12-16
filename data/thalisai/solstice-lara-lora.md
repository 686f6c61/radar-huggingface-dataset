# ThalisAI/solstice-lara-lora

## Resumen

Solstice Lara LoRA es un adaptador LoRA de rango 16 para el modelo de generacion de imagenes Solstice 62M (variante pixel-art), desarrollado por ThalisAI (thalismind). Su funcion es incorporar al modelo base la capacidad de generar sprites pixel-art de 32x32 del personaje Lara Croft de la saga Tomb Raider, con su trenza larga, dos pistolas y mochila, en la indumentaria, pose y vista que se describan en el prompt.

El adaptador se entreno sobre 224 sprites sinteticos y se distribuye en formato safetensors (fp32 y bf16). Es relevante porque demuestra un flujo de personalizacion ligero sobre un modelo de difusion pequeno (62M de parametros) que puede ejecutarse en 1,0-1,4 GB de VRAM con el codificador de texto Prism 60M, lo que lo hace viable en GPU de consumo.

La ficha cubre tanto el adaptador como las caracteristicas del modelo base que condicionan su uso (arquitectura, requisitos y limitaciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible (LoRA de rango 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos); derechos del personaje sujetos a la seccion "Sources and rights" |
| Formato de pesos | safetensors (`lara.safetensors` fp32, `lara.bf16.safetensors` bf16) |
| Version | d62-1211 (2026-12-16) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211, Regular; compatible con Turbo) |
| Pipeline | text-to-image |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se acopla a los pesos del modelo base Solstice 62M en su release d62-1211. El modelo base es un generador text-to-image de 62M de parametros especializado en pixel-art de 32x32; la model card no detalla la arquitectura interna (tipo de difusion, UNet o transformer) ni el numero de pasos de entrenamiento del modelo base.

El LoRA se entreno sobre 224 sprites sinteticos de Lara Croft con captions que describen indumentaria, proporciones, encuadre y vista. La model card documenta dos palabras clave de control: `game proportions` (cabeza grande y cuerpo corto, estilo sprite clasico) y `film proportions` (figura esbelta y cabeza pequena). Se recomienda fuerza 1.0; en los modelos Turbo el efecto puede ser mas intenso y conviene reducir la fuerza. El adaptador solo encaja con los pesos d62-1211.

## Capacidades

- Generacion de sprites pixel-art de 32x32 del personaje Lara Croft a partir de prompts en texto.
- Control de proporciones mediante las palabras clave `game proportions` y `film proportions`.
- Soporte de cinco indumentarias documentadas en las captions de entrenamiento: Classic, Cold weather, Wetsuit, Explorer y Modern; la model card indica que indumentarias no incluidas en la tabla tambien funcionan.
- Vistas y encuadres: frontal, tres cuartos, lateral y trasera; sprites de cuerpo completo y retratos de cabeza y hombros.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking (no aplica a un modelo text-to-image).
- Capacidades multilingues: no disponibles; los ejemplos de prompt estan en ingles.

## Casos de uso

- Generacion de assets para videojuegos retro: producir sprites de 32x32 de un personaje concreto en varias poses y vistas para prototipos o juegos indie, aprovechando que el modelo base cabe en GPU de consumo.
- Creacion de hojas de personaje (character sheets): combinar prompts con vistas frontal, tres cuartos, lateral y trasera para obtener un conjunto coherente de sprites del mismo personaje.
- Iteracion rapida de indumentaria: cambiar las palabras de vestuario (bomber jacket, wetsuit, cargo trousers, etc.) para explorar variantes sin reentrenar el adaptador.
- Prototipado de arte pixel-art en pipelines de diseno: integrar el LoRA en ComfyUI mediante Pixel Art Nodes para generar variantes dentro de un flujo de trabajo visual.
- Educacion y demostracion de LoRA: servir como ejemplo reproducible de adaptacion de bajo rango sobre un modelo de difusion pequeno, con codigo de generacion incluido en el repo base.
- Generacion de retratos pixel-art para avatares o iconos: usar los prompts de retrato de cabeza y hombros documentados en la model card.
- Experimentacion con control de proporciones: comparar `game proportions` frente a `film proportions` para estudiar el efecto de palabras clave en el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,0-1,4 GB de GPU con el codificador de texto Prism 60M (`--text-encoder prism-60m`); el codificador de texto por defecto es gated y su requisito de memoria no se detalla.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM, cabe en GPU de consumo (cualquier GPU con al menos 2 GB de VRAM, aunque no se confirma oficialmente).
- Despliegue: script `generate.py` del repo base Solstice 62M; integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput: no disponibles.
- El LoRA se distribuye en fp32 y bf16; la version bf16 ocupa la mitad.
- El adaptador solo es compatible con los pesos d62-1211 del modelo base.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personaje para modelos text-to-image pixel-art).

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos d62-1211 de Solstice 62M; no es portable a otras versiones.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado y requiere bajar la fuerza del adaptador.
- La direccion y la pose varian segun la semilla, incluso con el mismo prompt.
- En prompts sin la palabra clave `Lara Croft` pueden aparecer pixeles sueltos o artefactos (la model card muestra un ejemplo con una manzana).
- Los retratos se entrenaron sin palabra clave de proporciones; incluirla en retratos no esta recomendado.
- La licencia Apache 2.0 cubre los pesos, pero los derechos sobre el personaje Lara Croft quedan sujetos a la seccion "Sources and rights" de la model card, no incluida en la informacion disponible; para uso comercial conviene revisarla.
- Riesgo de sesgos y alucinacion: no documentado en la informacion disponible.
- Idiomas: solo se documentan prompts en ingles.
- El modelo base tiene 62M de parametros, por lo que la fidelidad y el detalle estan limitados a sprites de 32x32.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-lara-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
