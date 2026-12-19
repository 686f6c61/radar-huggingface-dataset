# ThalisAI/solstice-ciri-lora

## Resumen

Solstice Ciri LoRA es un adaptador LoRA de bajo rango para generacion de imagenes de pixel art, desarrollado por ThalisAI sobre su modelo base Solstice 62M (un modelo de difusion de 62 millones de parametros especializado en sprites de pixel art). El adaptador ensena al modelo base a generar representaciones de Ciri, personaje de la saga The Witcher, en formato de sprite de 32x32 pixeles y retratos, con varias vestimentas, poses y angulos de camara.

El modelo resuelve un problema muy concreto: la generacion consistente de un personaje concreto a resolucion de pixel art minima (32x32), algo dificil para modelos de difusion genericos. La relevancia es limitada pero clara para desarrolladores de videojuegos indie, artistas de pixel art y creadores de assets que necesitan sprites coherentes de un personaje sin entrenar un modelo desde cero.

El adaptador se publica en formato safetensors (fp32 y bf16), con licencia Apache 2.0 sobre los pesos del adaptador, y se distribuye como un unico archivo que se carga sobre el modelo base Solstice 62M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion de 62M de parametros |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de text-to-image) |
| Tipos de cuantizacion | No disponible; se ofrecen pesos fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M. El modelo base es un modelo de difusion de 62 millones de parametros especializado en pixel art, con variantes Regular y Turbo. El LoRA se entreno con sprites sinteticos generados con Krea 2 (cuerpo completo y retratos), con un conjunto de validacion reservado, y con un 50% de preservacion previa (prior preservation) para reducir el olvido de las capacidades del modelo base.

El entrenamiento se detuvo en el paso 750 de 2000. La perdida de validacion paso de 0.1611 a 0.1164. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3.07% respecto al modelo base, una medida de deriva (drift) y no de parecido. La configuracion de entrenamiento esta disponible en el repositorio (`train-config.json`).

## Capacidades

- Generacion de sprites de pixel art a 32x32 pixeles y retratos de Ciri, personaje de The Witcher.
- Seis vestimentas predefinidas: blusa crema con correas de cuero, armadura de cuero oscuro con hombreras plateadas, capa de invierno con cuello de piel, vestido esmeralda, vestido negro con hombros descubiertos y top halter marfil.
- Control de proporciones mediante tokens de prompt: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Control de vistas y poses: cuerpo completo o retrato, vista frontal, lateral, tres cuartos, de pie.
- Funciona tanto con la variante Regular como con la variante Turbo del modelo base.
- El token disparador es `Ciri`, que debe colocarse al principio del prompt.
- No es un modelo de texto, codigo, vision ni agentes: es exclusivamente text-to-image.

## Casos de uso

- Prototipado de videojuegos indie: generar sprites de 32x32 de un personaje concreto en varias poses y vistas para iterar rapido sobre el diseno visual antes de encargar arte final.
- Creacion de hojas de personaje (character sheets): producir vistas frontal, lateral y trasera del mismo personaje con la misma semilla y prompt, utiles para animacion en 2D.
- Generacion de retratos para dialogos: crear retratos de busto con distintas expresiones y vestimentas para cajas de dialogo en juegos de rol.
- Assets para prototipos y demos: poblar escenas de prueba con sprites coherentes sin coste de arte, especialmente en game jams donde el tiempo es limitado.
- Exploracion de vestimentas: comparar rapidamente seis variantes de vestuario sobre el mismo personaje y semilla para decidir el diseno definitivo.
- Integracion en pipelines de ComfyUI: usar el nodo LoRA de Pixel Art Nodes para encadenar generacion, seleccion y exportacion de sprites dentro de un flujo automatizado de produccion de assets.
- Educacion y experimentacion con LoRA: estudiar como un adaptador de rango 16 modifica un modelo de difusion pequeno (62M) con preservacion previa del 50%, como caso practico de fine-tuning eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de 0.1611 a 0.1164 y un cambio de +3.07% en la perdida sobre 256 sprites ordinarios sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 62M de parametros, por lo que la inferencia cabe con holgura en cualquier GPU consumer moderna (el adaptador LoRA anade una fraccion minima).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el modelo base de 62M no requiere GPUs de datacenter. Una RTX 3060, RTX 4060 o superior es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos anos, e incluso en CPU con tiempos de generacion mayores.
- Opciones de despliegue: el repositorio proporciona `generate.py` en el checkout del modelo base, y un nodo LoRA para ComfyUI en el repositorio `comfyui-pixel-art-nodes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Ciri LoRA (este) | Adaptador LoRA sobre base de 62M | No aplica | Sin benchmarks publicados | Apache 2.0 (adaptador) | Hugging Face |
| Solstice 62M pixel art (base) | 62M | No aplica | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |
| Krea 2 Pixel Art LoRAs | No disponible | No aplica | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |
| Stable Diffusion + LoRA de personaje | ~860M (SD 1.5) | No aplica | Benchmarks no directamente comparables | CreativeML OpenRAIL-M | Amplia disponibilidad |

La comparativa directa con modelos de mayor tamano no es significativa: Solstice 62M esta disenado especificamente para pixel art a 32x32, mientras que los modelos de difusion generalistas generan imagenes de mayor resolucion que luego deben reducirse. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La cicatriz caracteristica de Ciri no se reproduce de forma fiable a 32x32 pixeles, segun la propia model card.
- El parecido del personaje depende de la semilla y del prompt; el cabello blanco, las correas marrones y el vestido esmeralda son los rasgos mas consistentes.
- El adaptador se entreno solo hasta el paso 750 de 2000, por lo que puede no haber convergido completamente.
- Los prompts de ejemplo estan en ingles; no hay informacion sobre soporte multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al ser un modelo de difusion de 62M entrenado con datos sinteticos, la diversidad de salidas es limitada.
- Restricciones legales importantes: Ciri es un personaje de The Witcher, propiedad de CD PROJEKT RED y del autor de las novelas. El repositorio no esta afiliado ni respaldado por CD PROJEKT RED, y la licencia Apache 2.0 sobre los pesos del adaptador no otorga derechos sobre el personaje, el nombre ni la imagen. Es necesario revisar las normas aplicables, especialmente para uso comercial.
- Los avisos de licencia de Krea 2 y del pixel-art LoRA aplican por separado a esas herramientas.
- El repositorio no incluye fotogramas de juego, stills de pelicula ni imagenes fuente; todo el entrenamiento uso imagenes sinteticas.
- Tamano del repositorio: 0.0 GB segun Hugging Face, lo que sugiere que los pesos pueden no estar subidos o son muy pequenos; conviene verificar la disponibilidad real de los archivos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-ciri-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=ciri
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
