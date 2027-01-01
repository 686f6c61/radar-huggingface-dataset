# ThalisAI/solstice-lara-lora

## Resumen

Solstice Lara LoRA es un adaptador LoRA de bajo rango para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI. Especializa el modelo base en la generacion de sprites y retratos de 32x32 pixeles del personaje Lara Croft con siete atuendos distintos, en proporciones de videojuego y de adaptacion cinematografica.

El adaptador funciona tanto con la variante Regular como con Turbo del modelo base, y es compatible con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B. La fuerza recomendada es 1.0 con la etiqueta "Lara Croft" al inicio del prompt.

El modelo es relevante para desarrolladores de videojuegos y artistas pixel art que necesiten generar sprites consistentes de un personaje concreto sin reentrenar el modelo base, reduciendo el coste de inferencia al reutilizar un modelo de 62M parametros y un adaptador de bajo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image |
| Parametros totales | no disponible (el modelo base tiene 62M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion pixel art. Dado que se trata de un adaptador, el "modelo" real en produccion es una combinacion del modelo base (62M parametros) mas los pesos LoRA, lo que permite cambiar de personaje o estilo cargando un adaptador distinto sin duplicar los pesos del modelo base.

El entrenamiento se realizo con sprites sinteticos generados con Krea 2, reservando aproximadamente una octava parte del dataset para validacion. Se uso un 50% de prior (no se detalla la tecnica completa de preservacion de capacidades). El adaptador ha sido actualizado a la version v2. El modelo base tiene variantes Regular (mayor calidad, mas lento) y Turbo (20 pasos, mas rapido), y el adaptador esta disenado para funcionar con ambas.

## Capacidades

- Generacion de sprites pixel art de 32x32 pixeles del personaje Lara Croft.
- Siete atuendos predefinidos con descripciones de prompt especificas: tank top teal y pantalon corto marron, chaqueta bomber de cuero, neopreno, camisa blanca, tank top gris-verde con equipo de escalada, bikini y top deportivo.
- Proporciones configurables: "game proportions" (cabeza mas grande, cuerpo mas corto) y "film proportions" (figura mas alta).
- Multiples vistas: cuerpo completo frontal, cuerpo completo trasero, retrato y vista de tres cuartos.
- Compatibilidad con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B.
- Funciona con las variantes Regular y Turbo del modelo base.
- Sin capacidades de tool calling, agentes ni vision (es un modelo text-to-image).

## Casos de uso

- Creacion de sprites para videojuegos retro: el adaptador genera sprites consistentes de 32x32 de Lara Croft con distintos atuendos, util para prototipar personajes jugables o NPCs con un estilo pixel art coherente.
- Generacion de retratos de personaje para fichas de juego: mediante prompts de tipo retrato con vista de tres cuartos se obtienen avatares consistentes para menus o dialogos.
- Creacion de hojas de personaje (turnarounds): combinando las vistas frontales y traseras con el mismo atuendo se pueden generar referencias visuales para animadores o disenadores.
- Prototipado rapido de atuendos: al cambiar la descripcion del atuendo en el prompt se pueden explorar variaciones sin reentrenar el adaptador, util para equipos de diseno que iteran sobre conceptos de vestuario.
- Automatizacion de assets con lotes de seeds: usando el script generate.py y distintos seeds se pueden generar lotes de sprites para poblar un catalogo o una demo jugable.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion con otros nodos de postprocesado o upscaling dentro de un flujo de trabajo de produccion de arte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 62M parametros y el adaptador ocupa 0.1 GB en el repositorio; con pesos en fp32 el modelo base y el adaptador son ligeros, pero no se indica la VRAM exacta necesaria.
- GPU recomendadas: no disponible. Dado el tamano reducido (62M), deberia ejecutarse en GPUs consumer basicas, pero no hay datos oficiales en la informacion proporcionada.
- Opciones de despliegue: script propio generate.py del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no aplican a este modelo).
- Latencia y throughput: no disponibles. La model card indica que Turbo usa 20 pasos y que Regular con T5Gemma 2B es mas lento, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Lara LoRA (este) | LoRA sobre text-to-image 62M | Base 62M | no disponible | Apache 2.0 | Hugging Face |
| Solstice 62M pixel art (base) | Text-to-image | 62M | no disponible | Apache 2.0 | Hugging Face |
| Krea 2 (generador de datos sinteticos) | Text-to-image | no disponible | no disponible | no disponible | mencionado como origen del dataset |

No se dispone de modelos comparables con datos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede producir detalles inconsistentes en los sprites (la model card advierte que un abrigo de invierno puede parecer armadura y que algunas vistas frontales se giran ligeramente de lado).
- La trenza es mas facil de distinguir que la mochila pequena en las vistas traseras.
- El prompt debe incluir "Lara Croft" al inicio; sin esta etiqueta el personaje no se activa correctamente (la model card muestra que sin el nombre, el prompt de control del conjunto teal sigue generando a Lara, lo que indica que el sesgo del adaptador persiste).
- El codificador de texto T5Gemma 2B es una descarga con acceso restringido (gated), lo que impide usar la configuracion de maxima calidad sin solicitar acceso.
- Resolucion fija de 32x32 pixeles: no se indica soporte para otras resoluciones.
- Idiomas soportados no disponibles; los prompts de ejemplo estan en ingles.
- Licencia Apache 2.0 permite uso comercial, pero al ser un adaptador sobre un modelo base, hay que verificar tambien la licencia del modelo base (tambien Apache 2.0 segun la info disponible).
- Capacidades muy especificas (un solo personaje y un numero limitado de atuendos); fuera de ese dominio el adaptador solo introduce cambios menores.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-lara-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lara
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.bf16.safetensors

Nota: algunos enlaces de la model card apuntan a un repositorio con nombre solstice-lara-croft-lora, distinto del ID actual ThalisAI/solstice-lara-lora; conviene verificar su vigencia.
