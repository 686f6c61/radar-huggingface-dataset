# ThalisAI/solstice-ciri-lora

## Resumen

Solstice Ciri LoRA es un adaptador de bajo rango (LoRA) desarrollado por ThalisAI para el modelo de generacion de imagenes Solstice 62M en su variante de pixel art. Su funcion es incorporar a un personaje concreto, Ciri (procedente de la saga *The Witcher*), en sprites de 32x32 pixeles y retratos, con varias combinaciones de vestuario, vistas y proporciones. El adaptador se publica como un unico fichero de pesos en formato safetensors, sin fusionar con el modelo base.

El modelo resuelve el problema de fijar la identidad visual de un personaje (cabello blanco, cicatriz, atuendos caracteristicos) en un generador de pixel art muy pequeno, de 62 millones de parametros, sin necesidad de reentrenar el modelo base. Es relevante porque demuestra que una tecnica de ajuste parametrizado eficiente (LoRA con reduccion posterior de rango) puede aplicarse a modelos de generacion de imagen de escala reducida y con licencia Apache 2.0, lo que facilita su despliegue en entornos con recursos limitados.

El adaptador se entrena a partir de sprites sinteticos generados con Krea 2 y adaptadores de personaje de la comunidad, y funciona tanto con el modo Regular como con el modo Turbo del modelo base. La version publicada como 1.0 corresponde al checkpoint d62-1224, entrenado a rango y alpha 16 y reducido despues a rango 6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image de 62M de parametros |
| Parametros totales | No disponible (el adaptador se reduce a rango 6; no se indica el numero de parametros del adaptador) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagen; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible; se ofrecen pesos en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo para los pesos del adaptador) |
| Formato de pesos | safetensors (ciri.safetensors en fp32 y ciri.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M de pixel art. Se entrena con rango y alpha 16, con un 50% de preservacion previa (sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y despues constante), tamano de lote 16 y aumento por espejo. Tras el entrenamiento se reduce el rango a 6 mediante el comando `reduce` del entrenador de la release.

Los datos de entrenamiento son sprites sinteticos de Krea 2 (cuerpo completo y retratos), con aproximadamente un octavo reservado para validacion. El entrenamiento alcanza el paso 5.000 de 5.000; la perdida de validacion pasa de 0.1536 a 0.1073 (minimo de 0.0991 en el paso 1.500). Sobre 156 sprites ordinarios retenidos generados por el modelo base 1.0, la perdida cambia un +0.6% respecto al base, una medida de deriva y no de parecido facial. Existe tambien una version beta (d62-1211) en el paso 750 de 2.000.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles en cuerpo completo y retratos del personaje Ciri.
- Control de vestuario mediante prompts: seis conjuntos definidos (blusa crema con correas de cuero, armadura oscura con hombreras plateadas, capa de invierno con ribete de piel, vestido esmeralda, vestido negro con hombros descubiertos y top marfil).
- Control de proporciones mediante las etiquetas `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna de las dos para retratos.
- Control de vista y pose: vista frontal, vista lateral, vista de tres cuartos, cuerpo completo en pie, retrato de cabeza y hombros.
- Compatibilidad con los modos Regular y Turbo del modelo base con la misma LoRA y fuerza recomendada de 1.0.
- Consistencia del cabello blanco, las correas marrones y el vestido esmeralda entre semillas; la cicatriz se aprecia en retratos pero no en sprites de cuerpo completo.
- No dispone de tool calling, agentes, razonamiento multiturno ni capacidades de audio.

## Casos de uso

- Prototipado de sprites para videojuegos indie: generar hojas de personaje en 32x32 con distintas vistas y poses para iterar rapidamente el diseno antes de encargar arte final.
- Creacion de retratos de personaje para fichas de juego de rol o interfaces de dialogo, usando el modo retrato con vista de tres cuartos.
- Generacion de variantes de vestuario de un mismo personaje manteniendo la identidad (cabello blanco) entre semillas, util para sistemas de equipo o skins.
- Pruebas de concept art de bajo coste en un modelo de 62M de parametros que puede ejecutarse en hardware modesto.
- Composicion de escenas comparativas para evaluar la deriva del adaptador sobre prompts ajenos al personaje (el propio autor publica comparativas con y sin el nombre).
- Integracion en flujos de ComfyUI mediante el nodo LoRA de Pixel Art Nodes para generar lotes de sprites con semillas fijas.
- Uso educativo para estudiar tecnicas LoRA de rango reducido y preservacion previa en modelos de difusion pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, etc.) en la informacion disponible. Los unicos datos cuantitativos son de entrenamiento: perdida de validacion 0.1536 → 0.1073, minimo 0.0991 en el paso 1.500, y un cambio de perdida de +0.6% sobre 156 sprites retenidos del modelo base, que mide deriva y no parecido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 62M de parametros y el adaptador se ofrece en fp32 y bf16 (bf16 ocupa la mitad), por lo que la huella es muy reducida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del modelo base (62M de parametros), aunque no se especifican modelos concretos.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base con el flag `--lora`; nodo LoRA de Pixel Art Nodes en ComfyUI; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Ciri LoRA (este adaptador) | Adaptador LoRA sobre base de 62M; rango 6 | No aplica | Sin benchmarks publicados | Apache 2.0 (solo pesos del adaptador) | Hugging Face, repo ThalisAI/solstice-ciri-lora |
| Solstice 62M pixel art (modelo base) | 62M | No aplica | Sin benchmarks publicados | No disponible en esta ficha | Hugging Face, repo ThalisAI/solstice-62m-pixel-art |
| Krea 2 Pixel Art LoRAs (ThalisAI) | No disponible | No aplica | Sin benchmarks publicados | No disponible en esta ficha | Hugging Face |
| Krea 2 (herramienta de generacion usada para los datos) | No disponible | No aplica | Sin benchmarks publicados | Licencia propia de Krea 2 (no detallada) | No disponible en esta ficha |

No se dispone de datos de rendimiento ni de parametros detallados de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a disponibilidad y licencia conocidas.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre unicamente los pesos del adaptador; no otorga derechos sobre el personaje Ciri, su nombre ni su semejanza, propiedad de CD PROJEKT RED y del autor de las novelas de *The Witcher*. El repositorio no esta afiliado ni respaldado por CD PROJEKT RED.
- El uso comercial requiere revisar las normas aplicables al personaje y las licencias separadas de Krea 2 y del pixel-art LoRA.
- Los pesos del adaptador no incluyen ni fusionan los adaptadores de Krea 2 ni el pixel-art LoRA; sus avisos de licencia se aplican por separado.
- Dependencia del modelo base exacto: el adaptador esta entrenado sobre ThalisAI/solstice-62m-pixel-art (version 1.0, d62-1224) y su comportamiento con otras versiones no esta documentado.
- Deriva sobre prompts ajenos al personaje: el autor documenta cambios en prompts no relacionados (un luchador pierde el escudo y un caballero gana armadura mas completa).
- La cicatriz del personaje no es legible en sprites de cuerpo completo por la resolucion de 32x32.
- La perdida de validacion publicada mide deriva respecto al modelo base, no parecido con el personaje.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la model card.
- El repositorio no incluye fotogramas de juego, stills de pelicula ni imagenes fuente; los datos de entrenamiento son sinteticos.
- Existe una version beta (d62-1211) con menos pasos de entrenamiento; no debe confundirse con la version estable 1.0.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-ciri-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=ciri
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
