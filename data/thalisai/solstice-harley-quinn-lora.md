# ThalisAI/solstice-harley-quinn-lora

## Resumen

Solstice Harley Quinn LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su proposito es especializar al modelo base en la generacion de sprites pixel art de 32x32 del personaje Harley Quinn de DC Comics, tanto con su traje de bufona rojo y negro como con atuendos alternativos (sudadera, chaqueta, corsé) y distintas proporciones corporales.

El adaptador se entrena sobre 181 sprites sinteticos y se distribuye en formato safetensors con rango 16. Incluye palabras clave de control como `game proportions` y `film proportions` para modificar la constitucion del personaje, y funciona tanto con la version Regular como con las versiones Turbo de Solstice 62M. Su relevancia radica en que demuestra un flujo de trabajo completo de personalizacion de personajes con licencia Apache 2.0 sobre un modelo pequeno (62M parametros) que puede ejecutarse en 1,0-1,4 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Solstice 62M, modelo text-to-image |
| Parametros totales | No disponible (rango 16 sobre modelo base de 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); ver seccion de derechos del personaje en la model card |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado sobre el modelo base Solstice 62M (release d62-1211, version Regular). Se distribuye en dos variantes: `harley-quinn.safetensors` en fp32 (mismo formato que los LoRAs propios del release) y `harley-quinn.bf16.safetensors` en bf16, con la mitad de tamano. El entrenamiento se realizo sobre 181 sprites sinteticos de Harley Quinn, con captions que describen el atuendo, las proporciones, la pose y el encuadre.

El LoRA introduce dos palabras clave de control de proporciones: `game proportions` (cabeza grande y cuerpo corto, estilo sprite clasico) y `film proportions` (figura esbelta y cabeza pequena). Los retratos de cabeza y hombros se entrenaron sin ninguna de estas palabras clave. El adaptador solo es compatible con los pesos d62-1211 del modelo base y tambien funciona sobre las versiones Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza si se sobrepasa.

## Capacidades

- Generacion de sprites pixel art de 32x32 de Harley Quinn a partir de prompts de texto.
- Control de proporciones mediante las palabras clave `game proportions` y `film proportions`.
- Soporte de cuatro atuendos entrenados: traje de bufona (rojo y negro con capucha de dos puntas), chaqueta y pantalon corto, sudadera roja y corsé rojo y negro.
- Vistas soportadas: frontal, tres cuartos, lateral y trasera, tanto en cuerpo completo como en retrato de cabeza y hombros.
- Funciona con el modelo base Regular y con las versiones Turbo (con ajuste de fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes ni capacidades multilingues (es un modelo text-to-image).

## Casos de uso

- Generacion de sprites para videojuegos: el modelo produce sprites de 32x32 con vistas frontales, laterales y traseras listas para integrar en hojas de sprites de juegos 2D, gracias a las palabras clave de proporciones que adaptan el personaje al estilo del juego.
- Creacion de assets para prototipos de juegos indie: con solo 1,0-1,4 GB de VRAM (usando el text encoder prism-60m), un desarrollador puede generar variantes de un personaje en su propia maquina sin infraestructura en la nube.
- Ilustracion de personajes para fan art y proyectos creativos: los prompts permiten describir atuendos, poses y encuadres concretos, y el LoRA mantiene la identidad del personaje en todas las variantes.
- Generacion de retratos pixel art para avatares o iconos: los retratos de cabeza y hombros llenan el encuadre y se leen con claridad segun la model card.
- Pruebas de concepto de pipelines de difusion personalizados: el LoRA sirve como ejemplo reproducible de adaptacion de un modelo text-to-image pequeno con licencia Apache 2.0.
- Integracion en flujos de ComfyUI: mediante Pixel Art Nodes se puede encadenar el LoRA con otros nodos de postprocesado o generacion por lotes para producir conjuntos de sprites con distintas semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder `prism-60m` (segun la model card); el text encoder por defecto es gated y requiere descarga adicional.
- GPU recomendadas: no se especifican modelos concretos; por el consumo de memoria, cualquier GPU consumer con al menos 2 GB de VRAM es suficiente.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna (GTX 1060 6GB, RTX 3060, RTX 4090, etc.) dado el bajo consumo de memoria.
- Opciones de despliegue: script `generate.py` del repositorio base Solstice 62M; integracion con ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Harley Quinn LoRA | LoRA rango 16 sobre base 62M | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Solstice 62M (base) | 62M | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Otros LoRAs para Solstice 62M | LoRA sobre base 62M | No disponible | No disponible | No disponible | Hugging Face (coleccion de LoRAs) |

No se dispone de datos de benchmarks ni de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Las vistas traseras del traje de bufona a menudo salen mirando al espectador; conviene probar varias semillas.
- El LoRA solo es compatible con los pesos d62-1211 del modelo base; no funciona con otras versiones.
- En las versiones Turbo el efecto puede ser mas fuerte de lo deseado; se recomienda reducir la fuerza.
- Los prompts sin la palabra clave `Harley Quinn` pueden generar el personaje igualmente si se describe el traje de bufona, lo que puede ser un efecto no deseado.
- En prompts no relacionados aparecen artefactos menores (pixeles sueltos, cambios en elementos ajenos al personaje).
- La licencia Apache 2.0 cubre los pesos, pero los derechos sobre el personaje Harley Quinn (DC Comics) deben consultarse en la seccion "Sources and rights" de la model card; el uso comercial del personaje puede estar restringido.
- El modelo base tiene solo 62M de parametros, por lo que la calidad y el detalle estan limitados a sprites de 32x32.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-harley-quinn-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Coleccion de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
