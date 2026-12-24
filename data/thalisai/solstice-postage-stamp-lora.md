# ThalisAI/solstice-postage-stamp-lora

## Resumen

Solstice Postage Stamp LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es convertir cualquier indicacion textual en una representacion de sello postal: borde perforado, marco crema y una pequena imagen enmarcada del sujeto descrito. El adaptador se aplica sobre el modelo base ThalisAI/solstice-62m-pixel-art y esta disenado para el pipeline text-to-image en el dominio del pixel art a 32 px.

El modelo resuelve un problema muy concreto: dotar al modelo base de un estilo visual especifico (sello postal) sin necesidad de reentrenar el modelo completo, mediante un LoRA de rango 16 con 2,5 millones de parametros en fp32. Es relevante porque demuestra un flujo de trabajo reproducible de adaptacion de estilo sobre un modelo pequeno (62M de parametros), con un dial de decada (1860s a 2010s) que empuja la estetica hacia grabados sepia, y porque el adaptador ocupa un espacio minimo en disco y permite inferencia en 1,0 a 1,4 GB de VRAM.

La version publicada es d62-1211 (15 de diciembre de 2026), compatible unicamente con los pesos d62-1211 del modelo base, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 M (rango 16 sobre todas las capas lineales de atencion y MLP mas capas de pixel) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (archivo alternativo de mitad de tamano) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`postage-stamp.safetensors`, `postage-stamp.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base, Solstice 62M (release d62-1211, variante Regular), es un modelo de generacion de imagenes texto-a-imagen orientado a pixel art de 32 px. El LoRA se entreno con AdamW a tasa de aprendizaje 2e-4, batch de 16, durante 10.000 pasos, con mirroring activado. La mitad de cada batch se compuso con un conjunto previo (prior set) de 240 sprites planos con leyendas similares pero sin el trigger, para reducir el olvido del modelo base.

Los datos de entrenamiento consistieron en aproximadamente 1.000 escaneos de sellos de dominio publico, cada uno redibujado como sprite de 32 px mediante Krea 2 con el LoRA de pixel art del mismo autor, mas unos 300 sellos generados de otros sujetos, sumando 1.163 sprites de entrenamiento. Las leyendas de los sprites derivados de escaneos siguen el formato `postage stamp, <decada> stamp, <caption>`, mientras que las de los generados usan `postage stamp, <caption>`. Aunque la perdida de validacion seguia bajando hasta los 10.000 pasos, el drift sobre indicaciones ordinarias tambien aumentaba; por ello se publico el checkpoint de 2.000 pasos, cuyo loss en 256 sprites ordinarios sin trigger queda un 3,7 % por encima del modelo base (frente a 1,9 % a 1.000 pasos, 5,7 % a 3.000, 13,1 % a 5.000, 23,5 % a 7.500 y 35,1 % a 10.000).

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo pixel art de 32 px.
- Aplicacion de estilo sello postal mediante el trigger `postage stamp` al inicio de la indicacion: borde perforado, marco crema y imagen enmarcada.
- Dial de decada: anadir un termino de decada (por ejemplo `1930s stamp`) empuja la imagen hacia una estetica de grabado sepia y gris apagado; el rango entrenado abarca de 1860s a 2010s.
- Control de intensidad del LoRA (strength): 0,75 a 1,0 produce un sello completo; a 0,5 el borde y las perforaciones aparecen en la mayoria de sujetos pero algunos quedan sin enmarcar.
- Conservacion de los colores de la indicacion cuando no se especifica decada (manzana roja, pez azul, rana verde).
- Compatibilidad con el nodo LoRA de Pixel Art Nodes para ComfyUI.
- Indicaciones sin trigger permanecen cercanas al modelo base.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de sellos postales ilustrados para proyectos filatelicos o editoriales: el modelo produce directamente una imagen con borde perforado y marco crema a partir de una indicacion como `postage stamp, red apple with a green leaf, front view`, adecuada para portadas, coleccionismo digital o mockups.
- Creacion de assets de pixel art para videojuegos con tematica postal: sprites de 32 px con estilo de sello que pueden integrarse en interfaces, inventarios o mapas de juegos retro, aprovechando que el LoRA mantiene la resolucion nativa de 32 px del modelo base.
- Ilustracion de materiales educativos sobre historia postal: el dial de decada permite generar variaciones estilisticas (1880s, 1920s, 1970s) para acompanar contenidos sobre la evolucion del diseno filatelico, aunque las decadas no son un control preciso.
- Prototipado rapido de merchandising: generar series de sellos con distintos sujetos (locomotora, velero, retrato) y decadas para evaluar disenos de pegatinas, postales o camisetas antes de produccion.
- Pruebas de investigacion sobre adaptacion de estilo con LoRA: el repositorio incluye `train-config.json` y documenta el compromiso entre perdida de validacion y drift, lo que lo convierte en un caso de estudio reproducible para experimentar con rango, pasos y conjuntos previos en modelos pequenos.
- Integracion en flujos de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador puede encadenarse en grafos de generacion por lotes para producir colecciones de sellos de forma automatizada.
- Generacion de conjuntos de datos sinteticos de pixel art con tematica postal: util para aumentar datasets de entrenamiento de clasificadores o modelos de estilo, dado el bajo coste de inferencia (1,0 a 1,4 GB de VRAM).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de evaluacion es el loss en 256 sprites ordinarios sin trigger: 3,7 % por encima del modelo base para el checkpoint publicado de 2.000 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU si se usa el codificador de texto `prism-60m` (Solstice Prism 60M) en lugar del codificador por defecto, que esta restringido (gated).
- GPU recomendadas: no se especifican modelos concretos; por el consumo de VRAM, cualquier GPU consumer con 2 GB o mas (por ejemplo GTX 1650, RTX 3050, RTX 4060) deberia ser suficiente con el codificador prism-60m.
- Cabe en GPU consumer: si, con el codificador prism-60m y 1,0 a 1,4 GB de VRAM.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, con flags `--lora`, `--lora-strength`, `--prompt`, `--seed` y `--output`; integracion en ComfyUI mediante Pixel Art Nodes; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (LoRA de estilo para modelos text-to-image pequenos) en la informacion disponible.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- En la variante Turbo del modelo base se recomienda strength 0,75, ya que a 1,0 el borde perforado se desvanece.
- El dial de decada es un ajuste suave, no un control preciso: las decadas son dificiles de distinguir entre si y la diferencia mas clara es entre usar una decada y no usarla.
- Se pierde detalle fino dentro del marco pequeno: armas de un caballero o el arco de un arquero ocupan solo unos pocos pixeles.
- Los sujetos complejos (locomotora, barco) pueden convertirse en una disposicion laxa de formas, especialmente con termino de decada.
- A strength 0,5 algunos sujetos (por ejemplo una espada) quedan sin enmarcar.
- La variabilidad entre semillas es notable: la semilla 43 dibuja algunos sujetos (velero, locomotora) con menos claridad que la semilla 42; se recomienda probar varias semillas.
- El drift sobre indicaciones ordinarias sin trigger es del 3,7 % en loss respecto al modelo base, dentro del umbral del 5 % del autor pero mayor que en otros LoRA de estilo del mismo proyecto.
- El codificador de texto por defecto esta restringido (gated); para evitarlo hay que usar `--text-encoder prism-60m`.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo de generacion de imagenes, el riesgo principal es la fidelidad limitada al sujeto descrito.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base y el codificador de texto tienen sus propias condiciones que deben revisarse.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-postage-stamp-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=postage-stamp
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
