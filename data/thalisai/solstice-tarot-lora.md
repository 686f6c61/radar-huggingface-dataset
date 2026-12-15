# ThalisAI/solstice-tarot-lora

## Resumen

Solstice Tarot LoRA es un adaptador de estilo (LoRA) de tipo text-to-image desarrollado por ThalisAI (thalismind) para el modelo base Solstice 62M en su variante de pixel art. Su funcion es transformar cualquier descripcion textual en una ilustracion con formato de carta de tarot: una carta de fondo crema con borde dorado en la que el sujeto se redibuja a menor tamano conservando sus colores. Se activa anteponiendo el prefijo "tarot card" al prompt, y su efecto escala con la fuerza del LoRA (de 0.25 a 1.0).

El adaptador tiene rango 16, 2,5 millones de parametros en fp32 y se distribuye en formato safetensors, compatible con el flujo de generacion del modelo base (script `generate.py` o el nodo LoRA de Pixel Art Nodes en ComfyUI). Es relevante porque demuestra un caso de uso muy concreto de personalizacion estilistica sobre un modelo de difusion pequeno (62M de parametros), entrenado con datos sinteticos generados por el propio modelo base y con un coste de inferencia muy bajo (1,0 a 1,4 GB de VRAM con el codificador de texto alternativo).

La version publicada es d62-1211 (14 de diciembre de 2026) y solo es compatible con los pesos d62-1211 del modelo base. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (adaptador); modelo base: 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp32; el modelo base admite ejecucion en 1,0-1,4 GB de VRAM) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tarot.safetensors`, rango 16, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base, Solstice 62M, es un modelo de difusion text-to-image de 62 millones de parametros orientado a pixel art de 32 px, con un codificador de texto por defecto sujeto a acceso restringido (gated) y la opcion de usar Solstice Prism 60M como alternativa.

El entrenamiento se realizo con datos sinteticos generados por el propio modelo base: 253 sujetos dibujados dos veces con la misma semilla, una desde un caption plano y otra como "<caption> on a framed tarot card". Un filtro automatico y una revision visual seleccionaron los 156 pares en los que la segunda generacion era una carta clara. El LoRA se entreno sobre el sprite en formato carta bajo el caption plano con el prefijo "tarot card", y los sprites planos bajo el mismo caption sin prefijo formaron el conjunto prior. Se reservaron 16 pares para validacion. La receta emplea AdamW con tasa 2e-4, batch 16, 750 pasos (guardado de una ejecucion de 1500 pasos) y mirroring activado; la mitad de cada batch corresponde al conjunto prior. La perdida de validacion bajo de 0,1361 (modelo base) a 0,1148 en el paso 750. Las muestras se generaron con 30 pasos Heun y guidance 4.0.

## Capacidades

- Generacion de imagenes text-to-image con estilo de carta de tarot (carta crema, borde dorado, sujeto redibujado a menor escala conservando colores).
- Activacion mediante el prefijo "tarot card" en el prompt; los prompts sin el prefijo quedan practicamente inalterados, lo que permite mantener el LoRA cargado para otros sprites.
- Control de intensidad del estilo mediante el parametro de fuerza (0.25 a 1.0): a 0.25 aproximadamente la mitad de los sujetos aparecen enmarcados, a 0.5 la mayoria y a 1.0 todos los sujetos evaluados.
- Compatibilidad con el modelo base Solstice 62M en version Regular y Turbo (en Turbo el efecto puede ser mas fuerte y conviene reducir la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, soporte de agentes, razonamiento multi-paso ni capacidades de vision o audio.

## Casos de uso

- Generacion de barajas de tarot ilustradas: anteponiendo "tarot card" a cada descripcion de arquetipo (caballero, mago, arbol, etc.) se obtienen cartas coherentes en estilo y formato, utiles para proyectos de juego o editoriales.
- Creacion de avatares y cartas personalizadas para juegos de rol o mesa: el LoRA mantiene el encuadre de carta y el borde dorado de forma consistente entre sujetos, lo que reduce el trabajo de composicion posterior.
- Prototipado rapido de assets para videojuegos indie con estetica pixel art: al ejecutarse en 1,0-1,4 GB de VRAM con el codificador Prism 60M, puede correr en equipos modestos y en portatiles con GPU consumer.
- Generacion de ilustraciones tematicas para contenido editorial o redes: el prefijo "tarot card" permite producir variaciones de un mismo sujeto con distintas semillas manteniendo el marco de carta.
- Integracion en pipelines de ComfyUI para produccion por lotes: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros nodos de postprocesado y automatizar la generacion de conjuntos de cartas.
- Experimentacion en investigacion sobre adaptadores de estilo de bajo rango: el caso documenta una receta completa (datos sinteticos, conjunto prior, validacion por perdida) replicable sobre modelos de difusion pequenos.
- Generacion de sprites sin activar el estilo: al dejar el LoRA cargado y omitir "tarot card", el modelo produce sprites normales con cambios minimos, lo que permite alternar entre ambos modos en una misma sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato cuantitativo de evaluacion es la perdida de validacion sobre los 16 pares reservados:

| Metrica | Modelo base | LoRA paso 750 |
|---|---|---|
| Perdida de validacion (pares reservados) | 0,1361 | 0,1148 |

La model card indica ademas que, con fuerza 1.0, los 16 sujetos de evaluacion aparecen enmarcados en carta en las semillas 42 y 43, y que a 0.25 aproximadamente la mitad lo estan.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU con el codificador de texto alternativo Solstice Prism 60M (`--text-encoder prism-60m`); el codificador por defecto esta sujeto a acceso restringido y no se especifica su requisito de memoria.
- GPU recomendadas: no se especifican modelos concretos; por el rango de memoria, cabe en GPU consumer de gama media y baja (por ejemplo, tarjetas con 4 GB o mas de VRAM).
- Cabe en GPU consumer: si, segun el rango de 1,0-1,4 GB indicado en la model card.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion text-to-image).
- Latencia y throughput estimados: no disponibles. La generacion de las muestras de evaluacion uso 30 pasos Heun y guidance 4.0.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria (LoRA de estilo de tarot para modelos de difusion de 62M). Como referencia del ecosistema, el propio adaptador se compara implicitamente con el modelo base sin LoRA:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Tarot LoRA (adaptador) | 2,5 M (sobre base de 62 M) | no aplica | Perdida de validacion 0,1148 | Apache 2.0 | Hugging Face (ThalisAI/solstice-tarot-lora) |
| Solstice 62M (base, sin LoRA) | 62 M | no aplica | Perdida de validacion 0,1361 | no disponible en la informacion proporcionada | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Otros LoRA de Solstice 62M | no disponible | no aplica | no disponible | no disponible | Hugging Face (listado de adaptadores del modelo base) |

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base; no funciona con otras versiones.
- En los modelos Turbo el efecto del estilo puede ser mas intenso de lo esperado y requiere reducir la fuerza del adaptador.
- El sujeto se redibuja a menor tamano para caber en la carta, por lo que se pierde detalle fino: en la model card se cita que el arquero y el mago ocupan solo unos pocos pixeles dentro de sus cartas.
- El fondo de la carta varia entre crema y tostado; el borde es siempre dorado.
- La aparicion de la carta es gradual segun la fuerza: a 0.25 solo aproximadamente la mitad de los sujetos se enmarcan, y no todos los sujetos responden igual.
- Los prompts sin el prefijo "tarot card" no activan el estilo, pero pueden sufrir cambios pequenos en algunos sprites.
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos; al ser un modelo de difusion de 62M entrenado con datos sinteticos del propio modelo base, la fidelidad a descripciones complejas es limitada y puede omitir detalles.
- Idiomas: la model card solo muestra prompts en ingles; no se documenta soporte multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el codificador de texto por defecto esta sujeto a acceso restringido, lo que puede afectar a la reproducibilidad en entornos sin credenciales.
- El repositorio figura con 0 descargas y 1 like en el momento de la consulta, y el tamano del repo se muestra como 0.0 GB, por lo que conviene verificar la integridad de los ficheros antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-tarot-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Configuracion de entrenamiento: `train-config.json` (incluido en el repositorio del adaptador)
- Licencia: `LICENSE` (Apache License 2.0, incluida en el repositorio del adaptador)
