# ThalisAI/solstice-gemma-lora

## Resumen

Solstice Gemma LoRA es un adaptador LoRA de bajo rango para generacion de imagenes pixel art, desarrollado por ThalisAI sobre el modelo base Solstice 62M Pixel Art (ThalisAI/solstice-62m-pixel-art). Su proposito es incorporar el personaje Gemma (procedente de *Monster Hunter Wilds*) al modelo base, permitiendo generar sprites y retratos de 32×32 pixeles con varias vistas, poses y seis conjuntos de ropa distintos.

El adaptador se distribuye en formato safetensors (fp32 y bf16) y funciona tanto con el sampler Regular como con Turbo del modelo base, recomendandose una fuerza de 0.75 y colocar el token `Gemma` al inicio del prompt. El entrenamiento se realizo con sprites sinteticos generados con Krea 2, un rank y alpha de 16, cubriendo capas de atencion y MLP (incluidos los dos bloques de pixeles de 32×32) con un 50% de preservacion previa.

Es relevante porque demuestra un flujo de trabajo completo de personalizacion de personajes en pixel art sobre un modelo pequeno (62M de parametros), con documentacion detallada de prompts, outfits y controles, aunque el adaptador se encuentra en un paso intermedio de entrenamiento (3.750 de 10.000 pasos) y no hay datos publicados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion text-to-image Solstice 62M |
| Parametros totales | no disponible (modelo base: 62M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | fp32 y bf16 (archivos `gemma.safetensors` y `gemma.bf16.safetensors`) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre el modelo base Solstice 62M Pixel Art. Cubre las capas de atencion y MLP, incluyendo los dos bloques de pixeles de 32×32 (configuracion `all+pix`), con un 50% de preservacion previa para reducir el olvido de las capacidades originales del modelo base. El entrenamiento se realizo con sprites sinteticos generados mediante Krea 2, junto con el LoRA de pixel art de ThalisAI y adaptadores de personajes de la comunidad para Krea 2, manteniendo un conjunto de validacion aparte.

El adaptador se encuentra en el paso 3.750 de 10.000. A fuerza 0.75, la perdida sobre 256 sprites ordinarios sin el nombre del personaje aumento un +4,06% respecto al modelo base; segun el autor, esta metrica mide deriva (drift) y no parecido (likeness). No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni RLHF/DPO, ya que se trata de un adaptador de generacion de imagenes y no de un modelo de lenguaje.

## Capacidades

- Generacion de sprites pixel art de 32×32 pixeles del personaje Gemma.
- Generacion de retratos (incluyendo planos de busto y hombros) y cuerpos completos.
- Control de proporciones mediante tokens de prompt: `game proportions` (cabeza mas grande y cuerpo mas corto) y `film proportions` (figura mas alta).
- Control de vistas y poses: front view, side view, facing the viewer, facing left, standing, entre otras.
- Seis conjuntos de ropa predefinidos: chaqueta amarilla de herrero y pantalones de trabajo, camiseta blanca y peto de cuero, abrigo acolchado rojo, tunica verde, armadura de placas de bronce y mono de natacion naranja.
- Compatibilidad con los samplers Regular (normal) y Turbo del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingueismo, al tratarse de un adaptador text-to-image.

## Casos de uso

- Generacion de sprites para videojuegos indie: el adaptador produce sprites de 32×32 con vistas frontal y lateral y proporciones de juego (`game proportions`), listas para integrarse en hojas de sprites de un RPG o juego de accion 2D.
- Creacion de retratos de personaje para dialogos: con prompts de tipo `portrait, front view, facing the viewer` se obtienen retratos consistentes del personaje para cuadros de dialogo o fichas de personaje.
- Prototipado rapido de variantes de vestuario: los seis outfits documentados permiten generar al mismo personaje con distintas apariencias sin reentrenar, util para explorar direccion de arte antes de producir assets definitivos.
- Generacion de assets para mods o fan art de *Monster Hunter Wilds*: el adaptador reproduce el personaje Gemma con su martillo y equipamiento, adecuado para proyectos no comerciales o con licencia compatible (ver advertencias).
- Pruebas de concepto de personalizacion de personajes sobre modelos pequenos: al estar construido sobre un modelo base de 62M, sirve como referencia para validar pipelines de LoRA de bajo coste en entornos con recursos limitados.
- Exploracion de prompts y embeddings: los enlaces a los atlas de LoRA y de embeddings de Solstice permiten inspeccionar pesos y representaciones del adaptador para investigar el efecto de la fuerza del LoRA y de los tokens de control.
- Generacion de material para prototipos de UI o documentacion: los sprites y retratos pueden usarse como placeholders en interfaces de juego o documentacion tecnica mientras se producen los assets finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la deriva de perdida: a fuerza 0.75, la perdida sobre 256 sprites ordinarios sin el nombre del personaje aumento un +4,06% respecto al modelo base, metrica que el autor aclara que mide deriva y no parecido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 62M de parametros, la huella es muy reducida y cabe con holgura en GPU de consumo.
- GPU recomendadas: no disponible; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente para un modelo base de 62M, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del modelo base (62M), aunque no se especifican minimos.
- Opciones de despliegue: el flujo documentado usa `generate.py` del repositorio del modelo base con los flags `--lora` y `--lora-strength`, o el nodo LoRA de Pixel Art Nodes para ComfyUI (github.com/thalismind/comfyui-pixel-art-nodes). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo text-to-image.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a otros adaptadores de personaje para pixel art. Como referencia estructural, el propio modelo base Solstice 62M Pixel Art (sin adaptador) es la alternativa directa: misma arquitectura y mismo pipeline, pero sin el personaje Gemma ni los outfits documentados. El LoRA de pixel art de Krea 2 (ThalisAI/Krea-2-Pixel-Art-LoRAs) es la otra referencia citada, aunque opera sobre un modelo base distinto (Krea 2) y no sobre Solstice 62M. No hay informacion suficiente para comparar parametros, contexto, rendimiento ni licencia con alternativas adicionales.

## Limitaciones y advertencias

- El adaptador esta en el paso 3.750 de 10.000 de entrenamiento, por lo que su calidad final puede no estar consolidada.
- La metrica de deriva (+4,06% de perdida en sprites sin el nombre) indica cierto impacto sobre prompts no relacionados; el autor recomienda comparar con el modelo base en prompts ajenos al personaje.
- El token `Gemma` debe colocarse primero en el prompt y la fuerza recomendada es 0.75; no se documenta el comportamiento fuera de ese rango.
- Los prompts de ejemplo estan en ingles; no hay informacion sobre soporte de otros idiomas.
- Riesgo de alucinacion y sesgos: no disponible; al ser un modelo de generacion de imagenes, los riesgos tipicos son de fidelidad visual y consistencia del personaje, no documentados en la model card.
- Restricciones de licencia: la licencia Apache 2.0 cubre unicamente los pesos del adaptador. Gemma es un personaje de *Monster Hunter Wilds* y el repositorio no esta afiliado ni respaldado por Capcom; la licencia Apache no otorga derechos sobre el personaje, su nombre ni su semejanza. Debe revisarse el uso comercial con cuidado.
- Las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas, que no se incluyen en este repositorio.
- No se incluyen frames de juego, fotogramas de pelicula ni imagenes fuente en el repositorio; todo el entrenamiento uso imagenes sinteticas.
- El repositorio tiene un tamano de 0.0 GB y 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un lanzamiento muy reciente o sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-gemma-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=gemma
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento: train-config.json (referenciado en la model card del repositorio)
- Prompts de ejemplo: prompts.txt (referenciado en la model card del repositorio)
- Licencia: LICENSE (Apache 2.0, en el repositorio)
