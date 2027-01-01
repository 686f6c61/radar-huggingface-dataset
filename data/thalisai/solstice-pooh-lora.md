# ThalisAI/solstice-pooh-lora

## Resumen

Solstice Pooh LoRA es un adaptador LoRA para el modelo generativo de imagen Solstice 62M, desarrollado por ThalisAI y alojado en Hugging Face. Su funcion es introducir un personaje concreto —Winnie the Pooh, con las proporciones de las ilustraciones de E. H. Shepard de 1926— dentro de un pipeline de generacion de sprites pixel art de 32x32. El disparador es la frase `winnie the pooh` en el prompt, y el adaptador se encarga de fijar la identidad visual del personaje; la pose, la vista y la ropa se controlan con texto normal.

Tecnicamente es un LoRA de rango 16 con 2,51 millones de parametros, entrenado sobre los pesos 1.0 de Solstice 62M (release d62-1224). Funciona con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B) y esta pensado para integrarse en ComfyUI mediante el nodo LoRA de Pixel Art Nodes, asi como en el script `generate.py` del modelo base. Su relevancia ahora es practica: demuestra un flujo completo de personalizacion de un modelo de difusion pequeno (62M) con adaptadores de bajo coste, publicado bajo Apache 2.0.

La distribucion incluye dos ficheros de pesos (`pooh.safetensors` en fp32 y `pooh.bf16.safetensors` en bf16), ademas de una carpeta `d62-1211/` con la version beta compatible con la release anterior del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Solstice 62M, modelo text-to-image |
| Parametros totales | 2,51 M (LoRA, rango 16); el modelo base tiene 62 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 y bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); el personaje tiene condiciones propias segun "Sources and rights" |
| Formato de pesos | safetensors (`pooh.safetensors` fp32, `pooh.bf16.safetensors` bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 2,51 millones de parametros, aplicado sobre los pesos de Solstice 62M en su release 1.0 (d62-1224). El modelo base es un generador de imagen de 62M de parametros orientado a pixel art de 32x32, y el LoRA se entrena sobre sus pesos en el mismo formato que los LoRA propios de la release.

El entrenamiento se realizo sobre sprites convertidos a partir de las ilustraciones de dominio publico del primer libro de *Winnie-the-Pooh*, con subtitulos del tipo `winnie the pooh, standing, side view facing left` o `winnie the pooh, sitting, hugging a honey pot, three-quarter view facing right`. El dataset cubre cinco vistas traseras, poses como estar de pie, caminar, sentarse, inclinarse, a cuatro patas, estirarse y abrazar o comer de una olla de miel. El adaptador se entreno con los tres codificadores de texto soportados (Prism 60M, Prism 140M y T5Gemma 2B). No se han publicado datos sobre el numero total de tokens, composicion exacta del dataset ni el uso de RLHF o DPO. Una innovacion practica destacable es el comportamiento selectivo del disparador: los prompts sin `winnie the pooh` quedan practicamente intactos, de modo que el LoRA puede permanecer cargado mientras se generan otros sprites.

## Capacidades

- Generacion de sprites pixel art de 32x32 de Winnie the Pooh a partir de texto.
- Control de la vista mediante palabras clave: frontal, lateral (mirando a izquierda o derecha), tres cuartos y trasera; la vista trasera esta bien representada tras entrenar cinco vistas de espalda.
- Control de la pose: de pie, caminando, sentado, inclinado, a cuatro patas, estirando los brazos, abrazando o comiendo de una olla de miel.
- Control del encuadre con palabras de framing: `portrait` (solo cara), `bust` (cabeza y hombros), `waist-up` y `full body`.
- Control de la ropa: por defecto el personaje aparece sin ropa, como en los dibujos de Shepard; la ropa solicitada se anade (camiseta roja, pijama azul de rayas, impermeable amarillo, bufanda roja con gorro azul, sombrero de explorador con chaleco verde, peto vaquero azul).
- Compatible con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B.
- Comportamiento selectivo por disparador: sin `winnie the pooh` en el prompt, el modelo tiende a mantener el resultado del modelo base.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes y con el script `generate.py` del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de sprites para un videojuego 2D: el adaptador permite obtener el personaje en vistas frontal, lateral, tres cuartos y trasera con una sola etiqueta en el prompt, lo que facilita construir hojas de sprites coherentes para un juego con vista superior o lateral.
- Prototipado rapido de personajes en un pipeline indie: al ser un LoRA de 2,51M de parametros y los pesos bf16 ocupar la mitad que los fp32, se puede iterar sobre prompts y seeds en una GPU de consumo sin reentrenar el modelo base.
- Creacion de variantes de vestuario en una misma hoja de personaje: el ejemplo de la model card muestra seis atuendos en cinco vistas cada uno, util para generar skins o disfraces de un mismo personaje manteniendo la identidad.
- Integracion en ComfyUI para equipos de arte: el nodo LoRA de Pixel Art Nodes permite cargar el adaptador en un flujo de trabajo existente y combinarlo con otros sprites sin cambiar de pipeline.
- Generacion de material promocional o fan art de bajo coste: al estar entrenado sobre ilustraciones de dominio publico del libro de 1926, encaja en proyectos que necesiten representaciones del personaje clasico en estilo pixel art.
- Evaluacion comparativa de adaptadores y embeddings: el autor publica un LoRA Atlas y un Embedding Atlas que permiten explorar y comparar este adaptador con el resto de LoRA disponibles para Solstice 62M.
- Banco de pruebas de prompting: al requerir palabras de vista, pose y encuadre, sirve como caso de estudio para medir como responde un modelo text-to-image de 62M a instrucciones estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica. El modelo base tiene 62M de parametros y el LoRA solo 2,51M, por lo que la huella es muy reducida; la carga adicional del codificador de texto (Prism 60M o T5Gemma 2B) es el componente dominante.
- GPU recomendadas: no se especifican. Por el tamano del modelo base, cualquier GPU consumer reciente (por ejemplo, RTX 4090) deberia ser suficiente; la model card no detalla requisitos.
- Cabe en GPU de consumo: si, segun el tamano del modelo base (62M), aunque no se aportan mediciones concretas.
- Opciones de despliegue: script `generate.py` del modelo base; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo text-to-image).
- Latencia y throughput: no disponibles. La model card indica que el modo Turbo de 20 pasos con Prism 60M es la configuracion por defecto y que el modelo Regular con T5Gemma 2B es mas lento pero de mayor calidad; no se dan cifras de latencia.
- Ficheros: `pooh.safetensors` en fp32 y `pooh.bf16.safetensors` en bf16 (aproximadamente la mitad de tamano); el repositorio completo ocupa 0,1 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Pooh LoRA (ThalisAI) | LoRA sobre Solstice 62M | 2,51 M (LoRA) sobre 62 M base | no disponible | Apache 2.0 (pesos) | Hugging Face |
| Otros LoRA de Solstice 62M | LoRA | no disponible | no disponible | no disponible | Listado en Hugging Face con `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Solstice 62M (modelo base) | Text-to-image pixel art | 62 M | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Modelos de difusion generalistas de mayor tamano | Text-to-image | cientos de millones a miles de millones | no disponible | diversas | Hugging Face |

No se dispone de datos de rendimiento cuantitativos para establecer una comparativa de benchmarks entre estas alternativas.

## Limitaciones y advertencias

- El adaptador esta entrenado especificamente para los pesos 1.0 de Solstice 62M (d62-1224); los ficheros de `d62-1211/` solo son compatibles con la version beta. Cargar el LoRA en pesos distintos puede degradar el resultado.
- En los modelos Turbo el efecto del LoRA puede ser mas fuerte; la model card recomienda bajar la intensidad si se sobrepasa el resultado deseado.
- Los prompts sin `winnie the pooh` no estan completamente libres de efecto: segun la model card, un oso de peluche marron anade botones y el metal de los cofres vira a amarillo dorado.
- El personaje aparece sin ropa por defecto, como en los dibujos de Shepard; una camiseta roja hay que pedirla explicitamente.
- Riesgo de alucinacion y sesgos: no se documentan; al tratarse de un generador de imagen, el riesgo se traduce en sprites incoherentes o atributos no solicitados, no en texto alucinado.
- La licencia Apache 2.0 cubre los pesos, pero el personaje tiene condiciones propias recogidas en la seccion "Sources and rights" de la model card; conviene revisarlas antes de un uso comercial.
- El modelo base de 62M y la resolucion de 32x32 limitan el nivel de detalle: no es adecuado para ilustraciones de alta resolucion.
- No se especifican idiomas soportados ni datos de sesgo; el entrenamiento se basa en un unico libro de ilustraciones, lo que reduce la diversidad de estilos.
- El repositorio tiene 0 descargas en el momento de la consulta y esta en una version temprana (2026-12-30), por lo que la validacion en produccion por parte de terceros es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-pooh-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=pooh
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Prompts de ejemplo: https://huggingface.co/ThalisAI/solstice-pooh-lora/blob/main/prompts.txt
- Licencia: https://huggingface.co/ThalisAI/solstice-pooh-lora/blob/main/LICENSE
