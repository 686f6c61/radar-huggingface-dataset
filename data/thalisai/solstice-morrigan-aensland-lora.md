# ThalisAI/solstice-morrigan-aensland-lora

## Resumen

Solstice Morrigan Aensland LoRA es un adaptador LoRA de bajo rango para generacion de imagenes en estilo pixel art, desarrollado por ThalisAI sobre su modelo base ThalisAI/solstice-62m-pixel-art (62 millones de parametros). El adaptador incorpora el personaje Morrigan Aensland (de la saga Darkstalkers de Capcom) al modelo base, permitiendo generar sprites y retratos de 32x32 pixeles con cinco conjuntos de ropa distintos y dos proporciones corporales (game y film).

El LoRA se entrena con 105 sprites sinteticos (incluidos 35 retratos) generados con Krea 2, con rango y alpha de 16 en capas de atencion y MLP, y un 50% de preservacion previa. Funciona tanto con el modo Regular como con Turbo del modelo base, y se distribuye en formato safetensors (fp32 y bf16). Su relevancia radica en que demuestra un flujo completo de personalizacion de personajes sobre un modelo generativo pequeno (62M) orientado a pixel art, con pesos abiertos bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un modelo text-to-image de 62 millones de parametros especializado en pixel art. El entrenamiento se realizo sobre 120 sprites sinteticos generados con Krea 2: 105 usados para entrenamiento (35 de ellos retratos) y 15 reservados para validacion. Se aplico un 50% de preservacion previa (prior preservation) para reducir el olvido del modelo base.

El entrenamiento se detuvo en el paso 1.500 de 2.000. La perdida de validacion descendio de 0,2298 a 0,1196. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3,77% respecto al modelo base, metrica que el autor presenta como medida de deriva y no de parecido. No se especifica el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, algo esperable en un adaptador de generacion de imagenes.

## Capacidades

- Generacion de imagenes text-to-image en estilo pixel art a resolucion de 32x32 pixeles.
- Generacion de sprites de cuerpo completo y retratos de busto del personaje Morrigan Aensland.
- Cinco conjuntos de ropa predefinidos: bodysuit negro con ribete de plumas, vestido de noche morado oscuro, blazer marfil, chaqueta de moto roja y conjunto azul medianoche.
- Dos proporciones corporales: "game proportions" (cabeza mas grande, cuerpo mas corto) y "film proportions" (figura mas alta).
- Control de vistas: frontal, tres cuartos, trasera y poses de pie o sentado (aunque las poses de caminar y sentado a veces se confunden con estar de pie).
- Compatible con los modos Regular y Turbo del modelo base.
- Soporte de prompts descriptivos en ingles con el nombre del personaje al inicio.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, vision, audio ni modo thinking, por ser un modelo text-to-image.

## Casos de uso

- Generacion de sprites para videojuegos retro: el modelo produce sprites de 32x32 con vistas frontales y traseras, adecuado para prototipado rapido de personajes en juegos 2D con estetica pixel art.
- Creacion de retratos de personaje para fichas o dialogos: los 35 retratos del conjunto de entrenamiento permiten generar bustos coherentes con el estilo del personaje para interfaces de juego o narrativa visual.
- Variaciones de vestuario para un mismo personaje: los cinco conjuntos de ropa permiten generar al personaje en contextos distintos (formal, casual, accion) manteniendo coherencia visual entre escenas.
- Pruebas de concepto de direccion artistica: un estudio puede evaluar rapidamente como luce un personaje en pixel art antes de encargar arte final, gracias a la baja huella computacional del modelo base de 62M.
- Generacion de assets para prototipos de moda o cosplay digital: los prompts de ropa detallados permiten explorar combinaciones de prendas sobre el personaje sin necesidad de modelado 3D.
- Educacion y demostracion de LoRA: el adaptador sirve como ejemplo didactico de entrenamiento de LoRA con preservacion previa y evaluacion de deriva, con configuracion de entrenamiento publicada.
- Generacion de material para fan art no comercial: siempre que se respeten los derechos del personaje, el adaptador permite crear ilustraciones de aficionado en estilo pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. El autor reporta unicamente metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion inicial | 0,2298 |
| Perdida de validacion final (paso 1.500/2.000) | 0,1196 |
| Deriva sobre 256 sprites sin nombre | +3,77% vs. modelo base |
| Sprites de entrenamiento | 105 (35 retratos) |
| Sprites de validacion | 15 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 62M de parametros, la huella es muy reducida (del orden de cientos de MB en fp32 y menos en bf16), aunque el autor no publica cifras.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna deberia ser suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se especifica.
- Opciones de despliegue: el autor proporciona un script `generate.py` en el repositorio del modelo base y un nodo LoRA para ComfyUI mediante el repositorio `comfyui-pixel-art-nodes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables directos en la informacion proporcionada. Como referencia estructural:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Morrigan Aensland LoRA | LoRA text-to-image sobre Solstice 62M | Adaptador sobre base de 62M | No aplica | Apache 2.0 (adaptador) | Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Derechos de personaje: Morrigan Aensland es un personaje de Darkstalkers propiedad de Capcom. La licencia Apache 2.0 cubre los pesos del adaptador, pero no otorga derechos sobre el personaje, su nombre ni su semejanza. El uso comercial requiere verificar las reglas aplicables.
- Proyecto independiente: no esta afiliado ni respaldado por los titulares de los derechos.
- Deriva del modelo base: el autor reporta un +3,77% de cambio de perdida en sprites sin el nombre del personaje, lo que indica cierta interferencia sobre prompts no relacionados.
- Poses limitadas: las poses de caminar y sentado a veces se renderizan como poses de pie.
- Resolucion fija: los sprites son de 32x32 pixeles; no se indica soporte para resoluciones mayores.
- Idiomas: no se especifican idiomas soportados; los ejemplos de prompt estan en ingles.
- Sin benchmarks publicados: no hay metricas objetivas de calidad (FID, CLIP) que permitan comparar con alternativas.
- Dependencias externas: el uso requiere el modelo base Solstice 62M y, para ComfyUI, el repositorio de nodos de pixel art; las licencias de Krea 2 y del LoRA de pixel art aplican por separado.
- Datos sinteticos: todo el entrenamiento se realizo con imagenes sinteticas generadas por Krea 2, sin frames de juego ni material original.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-morrigan-aensland-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=morrigan-aensland
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI de pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
