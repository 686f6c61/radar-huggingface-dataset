# ThalisAI/solstice-popeye-lora

## Resumen

Solstice Popeye LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes Solstice 62M, especializado en el personaje Popeye el marino representado como sprite pixel art de 32x32. Lo desarrolla ThalisAI (thalismind) y se publica bajo licencia Apache 2.0. El adaptador se activa mediante la palabra clave `popeye` en el prompt y anade al modelo base la identidad visual del personaje: antebrazos prominentes, menton pronunciado, ojos entornados y pipa.

El LoRA tiene rango 16, 2,5 millones de parametros en fp32 y se entrena sobre 18 sprites derivados de cuatro cortometrajes de dominio publico de los anos 50, redibujados como pixel art de 32x32 mediante un modelo de imagen (Krea 2 con un LoRA de pixel art, image-to-image a fuerza 0,85). Es un adaptador de personaje pequeno pensado para combinarse con el modelo base Solstice 62M, que no esta incluido en este repositorio.

Su relevancia es acotada: se trata de un adaptador de nicho para generacion de sprites de un personaje concreto, con un caso de uso muy especifico (videojuegos retro, prototipado de assets pixel art). No es un modelo generalista ni un adaptador de proposito amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Solstice 62M (modelo de difusion text-to-image) |
| Parametros totales | 2,5 millones (LoRA, rango 16, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no hay contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos) |
| Licencia | Apache 2.0 (pesos); el personaje tiene consideraciones aparte |
| Formato de pesos | safetensors (`popeye.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel (`all+pix`). El modelo base, Solstice 62M (release d62-1211, variante Regular), es un modelo de difusion text-to-image de 62 millones de parametros para pixel art de 32x32. El LoRA se entrena con AdamW a 2e-4, 100 pasos de warmup, batch 16 y 350 pasos (punto de menor perdida de validacion de una ejecucion de 800 pasos).

El conjunto de entrenamiento consta de 21 recortes de Popeye extraidos de cuatro cortometrajes de dominio publico, redibujados como pixel art de 32x32 por un modelo de imagen (Krea 2 con LoRA de pixel art, image-to-image a fuerza 0,85). Tres recortes se reservan para validacion, dejando 18 para entrenamiento. Las captions describen lo que varia: vestuario, pose, vista y orientacion. La mitad de cada batch usa preservacion previa (400 sprites ordinarios generados por el modelo base sin el trigger) para reducir el olvido. Se aplica espejado horizontal con intercambio de izquierda y derecha en la caption. La perdida de validacion en los tres sprites reservados baja de 0,2798 (modelo base) a 0,2203 con el LoRA. La ejecucion de 800 pasos tardo 6 minutos en una NVIDIA RTX PRO 5000 compartida con otras siete ejecuciones.

## Capacidades

- Generacion de sprites pixel art de 32x32 del personaje Popeye mediante el trigger `popeye`.
- Control de vestuario: uniforme de marinero blanco con gorra (por defecto), chaqueta marron con gorra blanca, camiseta blanca con pantalon oscuro, sombrero y abrigo de peregrino negro, sombrero vaquero con camisa roja, traje negro con bombin. Tambien generaliza a vestuarios nuevos (armadura, espada) manteniendo cara y antebrazos.
- Control de vista: frontal, lateral (izquierda o derecha), tres cuartos y retrato de cabeza y hombros.
- Control de pose y accion mediante descripcion textual (sosteniendo una lata de espinacas, flexionando el brazo, senalando, guinando un ojo).
- Los prompts sin `popeye` quedan mayoritariamente intactos, permitiendo mantener el LoRA cargado para otros sprites.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo text-to-image).

## Casos de uso

- Prototipado de assets para videojuegos retro: generar rapidamente sprites de 32x32 de un personaje reconocible en distintas poses y vestuarios para validar direccion de arte antes de encargar pixel art manual.
- Generacion de variantes de vestuario para un mismo personaje: el LoRA mantiene la identidad facial y los antebrazos al cambiar a armadura, traje o sombrero, util para sets de skins en un juego.
- Creacion de retratos de personaje para dialogos o fichas: la vista "head and shoulders portrait" produce bustos utiles para pantallas de dialogo o iconos de interfaz.
- Pruebas de concepto de pipelines text-to-image con LoRA: sirve como ejemplo reproducible de entrenamiento de un LoRA de personaje sobre un modelo pequeno (62M) con preservacion previa y espejado.
- Generacion de sprites para mods o homenajes de dominio publico: al provenir de cortometrajes de dominio publico, el material es adecuado para proyectos no comerciales o con verificacion legal del personaje.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes, para flujos de generacion por lotes de sprites con seeds fijas.
- Generacion de iconos y elementos decorativos pixel art con tematica marinera: el LoRA puede dejarse cargado y usarse con prompts sin trigger para otros sprites, con cierta deriva en prompts cercanos al personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. Los unicos datos cuantitativos son de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida de validacion (3 sprites reservados), modelo base | 0,2798 |
| Perdida de validacion (3 sprites reservados), con LoRA | 0,2203 |
| Incremento de perdida en 256 sprites ordinarios sin trigger | +5,0 % |
| Incremento de deriva a 1.500 pasos | hasta 8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M de parametros y el LoRA 2,5M en fp32, por lo que la huella es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el modelo base Solstice 62M; el entrenamiento se realizo en una NVIDIA RTX PRO 5000.
- Cabe en GPU consumer: si, previsiblemente en GPUs de gama baja (el modelo base es de 62M de parametros), aunque no se especifica el minimo exacto.
- Opciones de despliegue: `generate.py` incluido en el repositorio del modelo base; ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. El entrenamiento de 800 pasos tardo 6 minutos en una RTX PRO 5000 compartida con otras siete ejecuciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (LoRA de personaje para modelos text-to-image de pixel art). La unica referencia interna es que los LoRA de concepto del mismo release tienen una deriva inferior al 1 % en prompts sin trigger, frente al 5,0 % de este LoRA de personaje.

## Limitaciones y advertencias

- No genera vistas traseras: el conjunto de entrenamiento no incluye espaldas, por lo que una peticion de vista trasera sale como vista frontal.
- Espejado: el conjunto se entreno con espejado horizontal, por lo que el ojo entornado y la pipa cambian de lado entre sprites.
- Deriva en prompts sin trigger: en 256 sprites ordinarios retenidos, el LoRA aumenta la perdida del modelo base un 5,0 % sin el trigger, mas que los LoRA de concepto del release (menos del 1 %). Se manifiesta como pixeles sueltos y, en prompts cercanos al personaje ("old sailor with a pipe"), algo de su cara.
- Sobreajuste: todos los runs tuvieron su menor perdida de validacion entre 200 y 400 pasos; a 1.500 pasos los retratos se convierten en figuras completas y la deriva sube al 8 %.
- Compatibilidad: el LoRA solo encaja con los pesos d62-1211 de Solstice 62M.
- Codificador de texto: el codificador de texto por defecto del modelo base esta restringido (gated), lo que anade un paso de acceso en el quickstart.
- Derechos del personaje: los pesos son Apache 2.0, pero el personaje Popeye tiene consideraciones de derechos aparte de la licencia de los pesos; las imagenes de entrenamiento provienen de cortometrajes de dominio publico, pero el personaje en si puede estar sujeto a derechos de marca o autor.
- Idiomas: no se documenta soporte multilingue; los ejemplos de prompt estan en ingles.
- Uso comercial: la licencia Apache 2.0 cubre los pesos, pero el uso comercial del personaje Popeye requiere verificacion legal independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-popeye-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Licencia: LICENSE (incluido en el repositorio de Hugging Face)
