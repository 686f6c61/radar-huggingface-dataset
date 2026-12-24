# ThalisAI/solstice-flatten-slider

## Resumen

Solstice Flatten Slider es un adaptador LoRA de tipo *slider* para el modelo de generacion de imagenes Solstice 62M (checkpoint d62-1211, variante Regular/teacher), desarrollado por ThalisAI. Su funcion es controlar un unico eje estetico de los sprites de pixel art: con fuerzas positivas aplana el sombreado hasta dejar un color plano por area manteniendo los contornos, y con fuerzas negativas anade sombreado y contraste. No requiere palabra de activacion: la intensidad del LoRA es el propio control.

Es relevante porque demuestra un caso limpio de control continuo y reversible sobre un modelo de difusion pequeno (62M parametros), sin reentrenar el modelo base y sin alterar la composicion del sprite. El adaptador tiene rango 16 y 2,5M parametros, se distribuye en safetensors (fp32 y bf16) bajo licencia Apache 2.0 y se integra en ComfyUI mediante los Pixel Art Nodes del mismo autor. El repo tiene 0 descargas y 0 likes en el momento de la consulta y un tamano declarado de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; rango 16 |
| Parametros totales | 2,5M parametros (del adaptador); modelo base Solstice 62M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; pesos del adaptador en fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`flatten-slider.safetensors` en fp32, `flatten-slider.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 acoplado a los pesos del checkpoint d62-1211 (modelo Regular/teacher) de Solstice 62M. Se entrena un unico adaptador para los dos extremos del eje: los sprites aplanados se asocian al signo positivo y los sombreados al negativo, con la mitad de cada batch dedicada a cada extremo y emparejados por sujeto con el mismo ruido. Solo se ha probado con el modelo Regular (teacher); los modelos Turbo no estan testeados.

Los datos de entrenamiento proceden de los propios sprites del modelo base, 239 sujetos, cada uno editado dos veces mediante una transformacion exacta de color con los pixeles en su posicion original. Para el extremo plano se fusionan los tonos de cada color dentro de un area delineada en un solo color; para el extremo sombreado se mantienen los grupos de tonos pero se amplia su rango de luminosidad (sombras mas oscuras, brillos mas claros). Ambas versiones conservan el pie de foto original. Se reservaron 24 sujetos para validacion y ninguno de los 16 sujetos de las imagenes de muestra pertenece al conjunto de entrenamiento. La receta de entrenamiento publicada aparece truncada en la informacion disponible.

## Capacidades

- Control continuo de sombreado en pixel art: aplanado de tonos con fuerza positiva (+0,5 a +1,25) y aumento de sombreado y contraste con fuerza negativa (-0,5 a -1,25).
- Conservacion de contornos y formas: a +1 cada area queda con un solo color y los contornos se mantienen; el sujeto sigue siendo el mismo sprite entre -1 y +1.
- Preservacion de color y luminosidad: la luminosidad media del sprite cambia unos 0,01 en escala 0-1 a fuerza +1, sin desviacion de color.
- Reduccion medida de paleta: unos 58 colores distintos menos de media a fuerza +1 (sobre 16 captions de test y dos semillas).
- Control sin palabra de activacion: cualquier fuerza distinta de cero afecta a todos los prompts; a fuerza 0 el resultado es exactamente el modelo base.
- Compatibilidad con el generador del modelo base (`generate.py` con `--lora` y `--lora-strength`) y con ComfyUI mediante el nodo LoRA de Pixel Art Nodes (rango de fuerza -8 a 8).
- No dispone de capacidades de vision, audio, tool calling ni agentes: es un adaptador text-to-image.

## Casos de uso

- Produccion de sprites planos para motores de pixel art: aplicar fuerza +1 sobre los sprites generados por Solstice 62M reduce la paleta de forma controlada (unos 58 colores menos de media) manteniendo contornos y formas, lo que simplifica el trabajo de limpieza en pipelines de assets 2D.
- Generacion de variantes de la misma pieza: con la misma semilla y el mismo prompt, recorrer el rango -1,25 a +1,25 produce la misma criatura con distinto nivel de sombreado, util para prototipar varias versiones de un sprite sin regenerar la composicion.
- Creacion de paletas limitadas para consolas retro: el extremo +1 entrega areas de color plano compatibles con restricciones estrictas de numero de colores por sprite.
- Mejora de legibilidad a tamano reducido: los sprites aplanados con menos tonos se leen mejor en resoluciones de 16 o 32 px donde el sombreado fino se pierde al escalar.
- Control artistartistico en flujos de ComfyUI: usar el nodo LoRA de Pixel Art Nodes para insertar el slider en un grafo y ajustar la intensidad por prompt, con la fuerza como parametro de interfaz entre -1,25 y 1,25.
- Generacion de iconos y objetos de juego con contraste ajustable: en el lado negativo (-1) se obtienen versiones con mas sombreado y contraste para objetos que deben destacar sobre fondos oscuros (acero, gemas, metales).
- Validacion de robustez de un modelo base en investigacion: el adaptador sirve como sonda para medir cuanta estrutura geometrica conserva el modelo base cuando se interviene sobre el color.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos publicados son mediciones internas del autor sobre la calidad del control:

| Medida | Resultado |
|---|---|
| Reduccion de colores distintos a fuerza +1 | unos 58 colores menos de media (16 captions, dos semillas) |
| Cambio de luminosidad media a fuerza +1 | ~0,01 en escala 0-1 |
| Desviacion de color a fuerza +1 | nula |
| Rango de fuerza probado | -1,25 a +1,25 |
| Fuerza en la que las formas se deforman | a partir de -1,5 (pruebas previas) |
| Estabilidad del sujeto | el mismo sprite entre -1 y +1; pequenos cambios a +1,25 y -1,25 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 2,5M parametros (fp32, mitad en bf16) y se anade al coste del modelo base Solstice 62M, cuyo footprint no se detalla.
- GPU recomendadas: no disponible; al tratarse de un modelo de 62M parametros y un LoRA de 2,5M, es esperable que quepa en GPU consumer, pero la informacion no especifica modelos concretos.
- Cabe en GPU consumer: no confirmado de forma explicita en la model card.
- Opciones de despliegue: script propio del modelo base (`generate.py` con los flags `--lora`, `--lora-strength`, `--prompt`, `--seed` y `--output`) y ComfyUI con Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline text-to-image de difusion.
- Latencia y throughput: no disponibles.
- Nota de descarga: el text encoder por defecto esta restringido (gated); se puede usar `--text-encoder prism-60m` (Solstice Prism 60M) para evitar la descarga restringida.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible. Los unicos puntos de referencia mencionados son el propio modelo base y los modelos Turbo del mismo proyecto:

| Modelo | Relacion | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| ThalisAI/solstice-flatten-slider | Adaptador LoRA de rango 16 | 2,5M (adaptador) | no aplica | Apache 2.0 | Publicado, 0 descargas |
| ThalisAI/solstice-62m-pixel-art (Regular/teacher) | Modelo base | 62M | no aplica | Apache 2.0 | Publicado, no disponible el detalle |
| Solstice 62M Turbo | Variante del modelo base | no disponible | no aplica | no disponible | No testada con este LoRA |
| Otros LoRAs de Solstice 62M | Adaptadores del mismo proyecto | no disponible | no aplica | Apache 2.0 | Listados en Hugging Face |

## Limitaciones y advertencias

- El lado positivo (aplanado) es el fuerte; el negativo es mas debil y solo es fiable hasta -1,25. A -1,5 las formas empiezan a deformarse (una silla perdio las patas, la copa de un arbol se fusiono).
- La fuerza recomendada para aplanar es de 0 a +1; por encima de +1,25 y por debajo de -1,25 cambian partes pequenas del dibujo.
- No tiene palabra de activacion: cualquier fuerza distinta de cero modifica todos los prompts. Debe cargarse solo mientras se desea el efecto.
- Solo se ha validado con el modelo Regular (teacher) del checkpoint d62-1211; el adaptador solo ajusta esos pesos y los modelos Turbo no estan testados.
- El adaptador depende del checkpoint exacto d62-1211; no es transferible a otras versiones de Solstice.
- El alcance es exclusivamente pixel art de 32 px: el script anade automaticamente el prefijo `pixel art, 32px, ` al prompt.
- Riesgo de alucinacion y sesgos: no se documentan sesgos ni evaluaciones de fidelidad prompt-imagen en la informacion disponible; el conjunto de entrenamiento procede de sprites sinteticos del propio modelo base, lo que puede amplificar sesgos estilisticos del modelo.
- La receta de entrenamiento publicada esta truncada, lo que limita la reproducibilidad del adaptador.
- Licencia Apache 2.0: permite uso comercial, pero el text encoder por defecto esta restringido (gated) y sus condiciones son independientes de la del LoRA.
- No hay resultados de benchmarks publicados ni latencias medidas; las cifras de color y luminosidad son mediciones del autor sobre 16 captions y dos semillas, no evaluaciones independientes.
- Tamano de repo declarado de 0,0 GB y 0 descargas: el artefacto no ha sido validado por la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-flatten-slider
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo (Solstice Prism 60M): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas del proyecto: https://thalismind.github.io/solstice-lora-atlas/#lora=flatten
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio del autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
