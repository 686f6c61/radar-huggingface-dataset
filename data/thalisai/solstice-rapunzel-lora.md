# ThalisAI/solstice-rapunzel-lora

## Resumen

Solstice Rapunzel LoRA es un adaptador LoRA para generacion de imagenes de pixel art que se aplica sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusion de 62 millones de parametros orientado a sprites y retratos de 32x32 pixeles. Lo desarrolla ThalisAI y se publica bajo licencia Apache 2.0 para los pesos del adaptador.

El adaptador ensena al modelo base a representar al personaje Rapunzel con seis conjuntos de ropa distintos, en cuerpo completo y en retrato, con proporciones de videojuego o de pelicula. Su relevancia practica es que permite generar sprites consistentes de un personaje concreto en un modelo muy pequeno (62M de parametros), lo que facilita la generacion local en hardware modesto y la integracion en pipelines de videojuegos indie o prototipado rapido.

El adaptador se entreno hasta el paso 500 de 2000 con rango y alpha 16 en capas de atencion y MLP, con un 50% de preservacion previa. El modelo base es de tipo text-to-image y el adaptador se distribuye en formato safetensors (fp32 y bf16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base text-to-image de difusion (ThalisAI/solstice-62m-pixel-art) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica contexto textual) |
| Tipos de cuantizacion | fp32 y bf16 (variantes del adaptador); cuantizaciones del base no disponibles |
| Idiomas soportados | No disponible (prompts en ingles segun ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (rapunzel.safetensors en fp32 y rapunzel.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion text-to-image especializado en pixel art de 32x32. El entrenamiento uso sprites sinteticos generados con Krea 2, incluyendo cuerpo completo y retratos, con un conjunto de validacion reservado. Se aplico un 50% de preservacion previa (prior preservation) para reducir el olvido de las capacidades originales del modelo base.

El adaptador se entreno hasta el paso 500 de 2000. La perdida de validacion bajo de 0.1378 a 0.1001. En 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +2.10% respecto al modelo base, una medida de deriva (drift) y no de parecido (likeness). La model card indica que el adaptador funciona tanto con el modo Regular como con Turbo del modelo base, y recomienda fuerza 1.0 poniendo "Rapunzel" al inicio del prompt. El adaptador se carga en nodos como el LoRA node de Pixel Art Nodes para ComfyUI o mediante el script generate.py del modelo base con el parametro --lora.

## Capacidades

- Generacion de sprites pixel art de 32x32 de un personaje concreto (Rapunzel) en cuerpo completo y en retrato.
- Seis conjuntos de ropa predefinidos: vestido lavanda con mangas abullonadas, blusa blanca con corpiño negro y falda morada, corpiño violeta con falda ciruela y botas marrones, jersey verde con vaqueros, vestido de coctel violeta con tacones dorados, y top rosa con pantalon corto y botas altas.
- Control de proporciones mediante prompts: "game proportions" (cabeza mas grande y cuerpo mas corto), "film proportions" (figura mas alta) o ninguna para retratos.
- Vistas: frontal, lateral (izquierda/derecha), trasera y tres cuartos.
- Funciona con los modos Regular y Turbo del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de imagen).
- No tiene modo thinking, vision ni audio.

## Casos de uso

- Generacion de sprites para videojuegos indie: el adaptador produce sprites de 32x32 consistentes del personaje en distintas poses y vistas, listos para hojas de sprites en un juego 2D, gracias a la coherencia que aporta el LoRA sobre el modelo base de 62M.
- Prototipado rapido de personajes: con prompts como "Rapunzel, game proportions, lavender gown with puff sleeves, full body, standing, front view", se obtienen bocetos de personaje en segundos en hardware consumer, utiles para validar direccion de arte antes de contratar pixel artists.
- Variacion de vestuario: los seis conjuntos de ropa permiten generar el mismo personaje en distintas skins o estados de progresion sin reentrenar, usando los prompts de la tabla de outfits de la model card.
- Retratos para dialogos o interfaces: los prompts de tipo "head-and-shoulders portrait, three-quarter view" generan retratos coherentes con el sprite de cuerpo completo, utiles para cajas de dialogo o menus de seleccion de personaje.
- Generacion local en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se integra en flujos de trabajo por lotes para producir variantes con distintas semillas (seed 0, seed 1, etc.) y comparar resultados.
- Educacion y experimentacion con LoRA: al ser un adaptador pequeno sobre un modelo de 62M, sirve para estudiar el efecto de un LoRA (rango 16, alpha 16, prior preservation al 50%) en un caso controlado y reproducible con el script generate.py.
- Generacion de assets para mods o fan art no comercial: siempre que se respeten las restricciones de derechos sobre el personaje (ver limitaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de 0.1378 a 0.1001 en el paso 500 de 2000, y un cambio de perdida de +2.10% en 256 sprites ordinarios sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M de parametros, por lo que la inferencia cabe holgadamente en GPUs consumer (el adaptador LoRA anade una fraccion minima de memoria).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo base (62M), cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente.
- Cabe en GPU consumer: si, por el tamano reducido del modelo base (62M de parametros).
- Opciones de despliegue: script generate.py del modelo base con --lora; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros adaptadores LoRA de pixel art o modelos text-to-image de tamano similar.

## Limitaciones y advertencias

- Derechos del personaje: Rapunzel es un personaje de Disney (Tangled). El repositorio no esta afiliado ni respaldado por Disney, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, el nombre ni la imagen. Revisar las normas aplicables, especialmente para uso comercial.
- Licencias de terceros: las licencias de Krea 2 y del pixel-art LoRA aplican por separado a esas herramientas; no se han fusionado pesos de adaptadores de terceros en este LoRA.
- Deriva sobre prompts no relacionados: en 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +2.10% respecto al base; conviene comparar filas base y adaptador en prompts no relacionados.
- Consistencia limitada: la model card advierte que el pelo puede acortarse en conjuntos casuales, que las vistas traseras a veces giran parcialmente de lado y que una mano levantada no es una pose fiable.
- Entrenamiento parcial: el adaptador se detuvo en el paso 500 de 2000, por lo que puede no haber convergido completamente.
- Idiomas: los ejemplos de prompt estan en ingles; no hay informacion sobre soporte de otros idiomas.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si en la fidelidad del personaje y la coherencia de poses y vestuario.
- Sin datos de benchmarks ni de latencia/throughput publicados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-rapunzel-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=rapunzel
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Pixel-art LoRA de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
