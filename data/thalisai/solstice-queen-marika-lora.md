# ThalisAI/solstice-queen-marika-lora

## Resumen

Solstice Queen Marika LoRA es un adaptador LoRA de bajo rango para generacion de imagenes en estilo pixel art, desarrollado por ThalisAI sobre el modelo base Solstice 62M Pixel Art (un modelo de difusion de 62 millones de parametros especializado en sprites de 32x32 pixeles). El adaptador anade al modelo base la capacidad de generar representaciones coherentes del personaje Queen Marika (procedente de Elden Ring) en seis conjuntos de vestuario distintos, tanto en cuerpo completo como en retratos.

El entrenamiento se realizo con sprites sinteticos generados mediante Krea 2 y adaptadores de personaje de la comunidad, con un rango y alpha de 16 aplicados a las capas de atencion y MLP, y un 50% de preservacion previa (prior preservation) para reducir el olvido catastrofico sobre prompts no relacionados. El checkpoint publicado corresponde al paso 500 de 2000, con una perdida de validacion que descendio de 0,1615 a 0,1212.

Es relevante porque demuestra un flujo de trabajo completo de personalizacion de modelos de difusion pequenos para pixel art, con pesos en fp32 y bf16, compatibilidad con los modos Regular y Turbo del modelo base, y una licencia Apache 2.0 sobre los pesos del adaptador (aunque la propiedad intelectual del personaje subyacente pertenece a FromSoftware y Bandai Namco).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto) |
| Tipos de cuantizacion | fp32 y bf16 (ficheros `queen-marika.safetensors` y `queen-marika.bf16.safetensors`) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M Pixel Art. El modelo base es un modelo de difusion de 62 millones de parametros orientado a la generacion de sprites y retratos de pixel art de 32x32 pixeles. El adaptador se entrena con un 50% de preservacion previa, tecnica que mezcla datos del dominio objetivo con datos generales para limitar la deriva sobre prompts no relacionados con el personaje.

Los datos de entrenamiento son sprites sinteticos de cuerpo completo y retratos generados con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores de personaje de la comunidad para Krea 2, con un conjunto reservado para validacion. El checkpoint publicado es el paso 500 de 2000. La perdida de validacion paso de 0,1615 a 0,1212. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +2,00% respecto al modelo base, lo que el autor describe como una medida de deriva y no de fidelidad al personaje. No se especifica el numero total de imagenes de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles del personaje Queen Marika en cuerpo completo y en formato retrato.
- Seis conjuntos de vestuario predefinidos: vestido negro con ribete dorado, ropas azul marino con manto dorado, vestido blanco con faja dorada, armadura de placas dorada con capa oscura, vestido dorado con abertura y brazaletes, y vestido negro con corsé y botas doradas.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Control de vistas y poses: vista frontal, trasera, lateral izquierda/derecha, vista de tres cuartos, cuerpo completo, retrato de cabeza y hombros.
- Compatible con los modos Regular (normal) y Turbo del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo text-to-image).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de sprites para videojuegos indie: el adaptador produce sprites de 32x32 con vistas frontales, traseras y laterales del personaje, adecuados para hojas de sprites de juegos 2D con estetica retro.
- Creacion de retratos de personaje para interfaces de dialogo: los prompts de retrato de cabeza y hombros permiten generar avatares coherentes en distintas orientaciones (frontal, tres cuartos) para menus de conversacion o fichas de personaje.
- Prototipado rapido de vestuario: los seis conjuntos de vestuario predefinidos permiten generar variantes visuales del personaje sin reentrenar, utiles para explorar direccion de arte antes de producir assets finales.
- Ilustracion editorial y fan art: la combinacion de proporciones `film proportions` y vistas concretas sirve para ilustraciones estilizadas de pixel art con una identidad visual consistente.
- Generacion de assets para merchandising o redes sociales: los formatos de retrato y cuerpo completo con fondo transparente o solido (segun el pipeline del modelo base) permiten producir stickers y avatares.
- Experimentacion con personalizacion de modelos de difusion pequenos: el repositorio documenta configuracion de entrenamiento, perdidas y comparativas con el modelo base, lo que lo convierte en una referencia practica para investigadores que quieran replicar el flujo LoRA sobre modelos de 62M.
- Evaluacion de deriva en adaptadores LoRA: el autor publica comparativas de prompts sin el nombre del personaje para medir el impacto del adaptador sobre prompts no relacionados, util como caso de estudio de preservacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval, etc.) en la informacion disponible. Los unicos datos cuantitativos son los de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Paso del checkpoint publicado | 500 de 2000 |
| Perdida de validacion (inicio) | 0,1615 |
| Perdida de validacion (paso 500) | 0,1212 |
| Cambio de perdida en 256 sprites sin el nombre | +2,00% respecto al modelo base |
| Rango / alpha del LoRA | 16 / 16 |
| Preservacion previa | 50% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M de parametros y el adaptador LoRA es de bajo rango, por lo que la huella es muy reducida (del orden de cientos de MB en fp32 y la mitad en bf16 para el adaptador, mas el modelo base).
- GPU recomendadas: no disponible. Por el tamano del modelo base (62M) es previsible que funcione en GPU consumer de gama baja, pero la informacion proporcionada no especifica modelos concretos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se detallan modelos concretos.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI (repositorio `thalismind/comfyui-pixel-art-nodes`) y el script `generate.py` del checkout del modelo base con el flag `--lora`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Queen Marika LoRA (este) | Adaptador LoRA sobre base de 62M | No aplica | Sin benchmarks publicados; perdida de validacion 0,1212 en paso 500 | Apache 2.0 (adaptador) | Hugging Face, repo de 0,0 GB |
| Solstice 62M Pixel Art (modelo base) | 62M | No aplica | Sin benchmarks publicados en la informacion disponible | no disponible | Hugging Face (`ThalisAI/solstice-62m-pixel-art`) |
| Krea 2 + LoRA de pixel art de ThalisAI | no disponible | No aplica | no disponible | no disponible | Hugging Face (`ThalisAI/Krea-2-Pixel-Art-LoRAs`) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al tratarse de un personaje ficticio concreto, el adaptador puede reproducir sesgos esteticos de los datos sinteticos de entrenamiento.
- Riesgo de alucinacion: como modelo de difusion, puede generar detalles anatomicos o de vestuario incorrectos; el autor advierte que las poses sentadas no siempre se mantienen y que el aro fino (circlet) es mas pequeno que la corona del modelo base.
- Limitaciones de contexto o idioma: los prompts de ejemplo estan en ingles; no se documenta soporte multilingue. El modelo trabaja a 32x32 pixeles, por lo que el nivel de detalle es limitado.
- Restricciones de licencia: la licencia Apache 2.0 cubre unicamente los pesos del adaptador. Queen Marika es un personaje de Elden Ring propiedad de FromSoftware y Bandai Namco Entertainment; el repositorio no esta afiliado ni respaldado por dichas empresas, y la licencia Apache no otorga derechos sobre el personaje, su nombre ni su imagen. Debe revisarse la normativa aplicable, especialmente para uso comercial. Las licencias de Krea 2 y del LoRA de pixel art aplican por separado.
- Caveats para produccion: el checkpoint publicado es el paso 500 de 2000, por lo que puede no representar el estado final del entrenamiento. La metrica de deriva (+2,00%) mide cambios en la perdida, no la fidelidad al personaje. El repositorio tiene un tamano de 0,0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar subidos o el repo es muy reciente.
- El adaptador no incluye ni fusiona pesos de Krea 2 ni del LoRA de pixel art; esos modelos deben obtenerse y licenciarse por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-queen-marika-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=queen-marika
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento: `train-config.json` en el repositorio del adaptador
- Prompts de ejemplo: `prompts.txt` en el repositorio del adaptador
- Licencia: `LICENSE` en el repositorio del adaptador
