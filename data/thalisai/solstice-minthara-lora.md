# ThalisAI/solstice-minthara-lora

## Resumen

Solstice Minthara LoRA es un adaptador LoRA de bajo rango para generacion de imagenes de pixel art, desarrollado por ThalisAI y publicado bajo licencia Apache 2.0. Se entrena sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusion de 62 millones de parametros especializado en sprites y retratos de 32x32 pixeles, y anade la capacidad de generar el personaje Minthara (incluida en prompts como "Minthara") en multiples atuendos, proporciones y vistas.

El adaptador resuelve un problema concreto: incorporar un personaje consistente a un modelo de difusion pequeno sin reentrenar el modelo base. Al ser un LoRA compatible con las variantes Regular (normal) y Turbo del modelo base, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B, permite generar sprites coherentes del personaje con un coste de computo minimo y un repositorio de apenas 0,1 GB.

Es relevante ahora porque demuestra que un modelo de difusion de 62M de parametros, lejos de los modelos de miles de millones habituales, puede especializarse en pixel art de personajes mediante LoRA de rango 16, con soporte para despliegue local en consumer GPU y un ecosistema propio de nodos para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion de pixel art; rango y alpha 16 en capas de atencion y MLP, incluyendo dos bloques de pixeles de 32x32 ("all+pix") |
| Parametros totales | No disponible (el modelo base tiene 62M; el tamano del repo del adaptador es 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto-a-imagen, sin ventana de contexto de texto) |
| Tipos de cuantizacion | Pesos publicados en fp32 (minthara.safetensors) y bf16 (minthara.bf16.safetensors) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base, incluyendo los dos bloques de pixeles de 32x32 ("all+pix"). El dataset de entrenamiento fueron sprites sinteticos de Krea 2, de cuerpo completo y retratos, con aproximadamente uno de cada trece reservado para validacion. Se aplico un 50% de preservacion previa (sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje), AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y luego constante), batch de 16 y espejo activado. Cada caption de entrenamiento fue codificada por uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para un cuarto.

El entrenamiento se completo en el paso 5.000 de 5.000, con una perdida de validacion que bajo de 0.1717 a 0.1033 (minimo de 0.1033 en el paso 5.000). La model card menciona una evaluacion complementaria sobre 156 sprites ordinarios retenidos generados por el modelo base 1.0 sin el nombre, aunque el texto disponible se trunca antes de aportar la cifra final. El adaptador se publica a su rango completo de entrenamiento, sin reducir.

## Capacidades

- Generacion de sprites pixel art de 32x32 del personaje Minthara, con cuerpo completo, busto, retrato, plano medio y varias vistas (frontal, trasera, tres cuartos).
- Consistencia de personaje: pelo blanco y armadura purpura reconocibles a traves de distintas semillas.
- Control de atuendos: seis conjuntos documentados (armadura purpura oscura con ribete plateado, tunica negra de campamento, armadura plateada con capa azul, abrigo de montar verde, vestido ciruela con cuello dorado, corset negro).
- Control de proporciones: "game proportions" (cabeza mas grande y cuerpo mas corto) y "film proportions" (figura mas alta), o sin indicacion para retratos.
- Control de encuadre mediante palabras especificas: "portrait", "bust", "waist-up" y "full body".
- Compatibilidad con las variantes Regular (normal) y Turbo del modelo base.
- Compatibilidad con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B.
- Uso mediante nodo LoRA de Pixel Art Nodes para ComfyUI o mediante el script generate.py del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades conversacionales; es exclusivamente un adaptador text-to-image.

## Casos de uso

- Prototipado rapido de personajes para videojuegos indie: el adaptador permite generar en segundos variantes de Minthara en seis atuendos y cinco vistas a partir de prompts cortos, lo que acelera la exploracion de diseno antes de pasar al pixel art final.
- Generacion de hojas de sprites coherentes: fijando la semilla y encadenando prompts de vista frontal y trasera con el mismo atuendo, se obtienen pares consistentes que sirven como base para animaciones o fichas de personaje.
- Creacion de retratos y bustos para dialogos de RPG: usando las palabras de encuadre "bust" o "portrait", el modelo produce cabezas y hombros de 32x32 adecuados para cajas de dialogo.
- Integracion en flujos de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con el modelo base y los codificadores de texto dentro de un grafo de generacion, util para artistas que ya trabajan en ComfyUI.
- Demostracion de entrenamiento de LoRA sobre modelos pequenos: con 62M de parametros y un adaptador de 0,1 GB, es un caso practico para ensenar o experimentar con ajuste fino de modelos de difusion en hardware modesto.
- Generacion de assets para mods o fan art: dado que el personaje procede de un juego de rol y la licencia es Apache 2.0, el adaptador sirve para producir ilustraciones y sprites de Minthara en estilos alternativos (proporciones de juego o de cine).
- Evaluacion comparativa de codificadores de texto: al funcionar con Prism 60M, Prism 140M y T5Gemma 2B, permite comparar el efecto de cada codificador sobre un mismo prompt y semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de entrenamiento: perdida de validacion de 0.1717 a 0.1033 (minimo en el paso 5.000) y una evaluacion sobre 156 sprites retenidos cuyo resultado final no aparece en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M de parametros y el adaptador ocupa 0,1 GB, por lo que el conjunto completo cabe con holgura en cualquier GPU consumer moderna, aunque la model card no publica cifras de VRAM.
- GPU recomendadas: no disponibles; por el tamano del modelo base y del adaptador, cualquier GPU consumer con al menos unos pocos GB de VRAM deberia ser suficiente.
- Cabe en consumer GPU: si, previsiblemente en tarjetas de gama media y baja, aunque no se especifican modelos concretos.
- Opciones de despliegue: script generate.py del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI, y ejecucion local con pesos fp32 o bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles; la model card indica que la variante Regular con T5Gemma 2B es mas lenta que la configuracion Turbo de 20 pasos con Prism 60M, pero sin cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de pixel art sobre modelos de difusion pequenos) con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion visual: sin el nombre "Minthara" en el prompt, el adaptador puede activarse parcialmente; la model card advierte de que el prompt de armadura sin nombre gana una capucha y, en una semilla, una capa, y que el control de arquero capta el pelo blanco.
- Vistas traseras: las vistas traseras simples funcionan, pero una vista trasera de tres cuartos puede girar la cara hacia el espectador.
- Consistencia dependiente de la semilla: la model card recomienda empezar con fuerza 1.0 y poner "Minthara" al inicio del prompt; el pelo blanco y la armadura purpura funcionan bien entre semillas, pero no se garantiza consistencia total.
- Idioma: los ejemplos y controles estan en ingles; no hay informacion sobre soporte multilingue de los prompts.
- Licencia: Apache 2.0 permite uso comercial, pero el personaje Minthara procede de una obra de terceros, lo que puede plantear restricciones adicionales de propiedad intelectual no cubiertas por la licencia del modelo.
- Documentacion truncada: la model card disponible se corta durante la seccion de entrenamiento, por lo que faltan datos de evaluacion final y de rendimiento.
- Modelo de nicho: es un adaptador especifico de un personaje y un estilo (pixel art 32x32); no es adecuado para generacion de imagenes fotorrealistas ni para tareas fuera de su dominio.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-minthara-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=minthara
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
