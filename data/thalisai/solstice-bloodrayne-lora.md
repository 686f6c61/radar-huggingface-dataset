# ThalisAI/solstice-bloodrayne-lora

## Resumen

Solstice BloodRayne LoRA es un adaptador LoRA de bajo rango para generacion de imagenes pixel art, desarrollado por ThalisAI y publicado bajo licencia Apache 2.0. Se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo text-to-image de 62 millones de parametros especializado en sprites y retratos de 32x32 pixeles. El adaptador introduce el personaje BloodRayne (Rayne) con cinco conjuntos de ropa distintos, tanto en proporciones de videojuego como de pelicula, y funciona con los modos Regular y Turbo del modelo base.

El adaptador se entrena con 105 sprites sinteticos de Krea 2 (incluidos 35 retratos) mas 15 de validacion, con rango y alpha 16 sobre capas de atencion y MLP, y un 50% de preservacion previa (prior preservation) para reducir el olvido catastrofico. El checkpoint publicado corresponde al paso 1.500 de 2.000, con una perdida de validacion que baja de 0,1327 a 0,0861; sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambia un +3,92% respecto al modelo base, lo que mide deriva y no parecido.

Es relevante porque demuestra un flujo completo de personalizacion de personajes sobre un modelo de difusion pequeno (62M), con pesos en fp32 y bf16, integracion con nodos de ComfyUI y atlas web para explorar pesos y embeddings. El proyecto es independiente y no esta afiliado a los titulares de derechos de BloodRayne.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA con rango 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador); el modelo base no especifica cuantizaciones |
| Idiomas soportados | No disponible (prompts en ingles en la model card) |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (`bloodrayne.safetensors` en fp32, `bloodrayne.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion text-to-image orientado a pixel art de 32x32. El entrenamiento uso 120 sprites sinteticos generados con Krea 2: 105 para entrenamiento (35 de ellos retratos) y 15 reservados para validacion. Se aplico un 50% de preservacion previa para limitar la deriva sobre prompts no relacionados con el personaje.

El checkpoint publicado es el paso 1.500 de 2.000. La perdida de validacion evoluciono de 0,1327 a 0,0861. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3,92% respecto al modelo base; el autor indica explicitamente que esta metrica mide deriva y no parecido. No se especifican datos sobre el dataset del modelo base ni sobre tecnicas como RLHF o DPO, que no aplican a este tipo de adaptador.

## Capacidades

- Generacion text-to-image de sprites y retratos pixel art de 32x32 con el personaje BloodRayne.
- Cinco conjuntos de ropa: halter de cuero negro con paneles rojos y colgante plateado; abrigo trench burdeos; chaqueta militar marfil con botones dorados; vestido halter de saten carmesi; y corset de cuero negro con cordones rojos.
- Control de proporciones mediante prefijos de prompt: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguno para retratos.
- Vistas: cuerpo completo, retrato de cabeza y hombros, vista frontal, trasera y tres cuartos.
- Compatible con los modos Regular (normal) y Turbo del modelo base.
- Fuerza de LoRA recomendada: empezar en 1.0, con `BloodRayne` al inicio del prompt.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- No se documentan capacidades de tool calling, agentes, vision ni audio; es un adaptador de generacion de imagenes.

## Casos de uso

- Creacion de sprites para videojuegos 2D: generar conjuntos coherentes de 32x32 del personaje en cinco atuendos y varias vistas para prototipar un juego o un mod, usando `game proportions` y vistas frontales, traseras y tres cuartos.
- Retratos para dialogos o fichas de personaje: usar prompts de retrato de cabeza y hombros con los cinco atuendos para ilustrar menus de dialogo o pantallas de seleccion.
- Exploracion de diseno de vestuario: comparar rapidamente variantes de ropa (cuero, trench, militar, saten, corset) manteniendo la identidad del personaje con la misma semilla y fuerza de LoRA.
- Integracion en pipelines de ComfyUI: cargar el adaptador con el nodo LoRA de Pixel Art Nodes para flujos de generacion por lotes con semillas fijas y prompts parametrizados.
- Generacion de hojas de personaje (turnarounds): producir vistas frontal, trasera y tres cuartos del mismo atuendo para documentar un personaje en una biblia de arte.
- Evaluacion de adaptadores LoRA: usar el atlas de LoRA y el atlas de embeddings del proyecto para inspeccionar pesos y prompts de ejemplo antes de integrar el adaptador en produccion.
- Prototipado rapido en modo Turbo: generar variantes con el modo Turbo del modelo base para iterar sobre prompts y semillas antes de renderizar la version final en modo Regular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de 0,1327 a 0,0861 y un cambio de perdida de +3,92% sobre 256 sprites ordinarios sin el nombre del personaje respecto al modelo base, que mide deriva y no parecido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 62M de parametros, el requisito dominante es el del modelo base, no el del adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card; el tamano del modelo base (62M) sugiere que puede ejecutarse en GPU de consumo, pero no hay datos verificados.
- Opciones de despliegue: script `generate.py` del checkout del modelo base con flag `--lora`, y nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personaje sobre modelos text-to-image de pixel art de ~62M). Como referencia interna, el propio proyecto menciona el modelo base ThalisAI/solstice-62m-pixel-art y el LoRA ThalisAI/Krea-2-Pixel-Art-LoRAs, pero no se aportan datos comparativos de parametros, contexto, rendimiento ni licencia mas alla de lo ya indicado.

## Limitaciones y advertencias

- La cola de pelo (ponytail) puede aparecer mas alta de lo esperado en el retrato con corset.
- Las poses de carrera a veces parecen estaticas.
- Las hojas de cuchilla en el antebrazo (forearm blades) son poco fiables.
- Los atuendos alternativos son variaciones creativas, no disenos canonicos.
- El checkpoint publicado es el paso 1.500 de 2.000, no el entrenamiento completo.
- La metrica de deriva (+3,92%) mide cambio de perdida, no parecido con el personaje.
- La licencia Apache 2.0 cubre los pesos del adaptador, pero no otorga derechos sobre el personaje, el nombre ni la imagen de BloodRayne; el proyecto no esta afiliado ni respaldado por los titulares de derechos.
- Para uso comercial deben revisarse las normas aplicables y las licencias de Krea 2 y del LoRA pixel-art de ThalisAI, que se aplican por separado.
- No se incluyen fotogramas de juego ni imagenes fuente; todo el entrenamiento uso imagenes sinteticas.
- No hay datos de idiomas soportados ni de sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no documentado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-bloodrayne-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA pixel-art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Atlas de LoRA de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=bloodrayne
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento: train-config.json (en el repositorio del modelo)
- Prompts de ejemplo: prompts.txt (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
