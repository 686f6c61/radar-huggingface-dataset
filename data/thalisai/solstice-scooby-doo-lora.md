# ThalisAI/solstice-scooby-doo-lora

## Resumen

Solstice Scooby-Doo LoRA es un adaptador de bajo rango (LoRA) de tipo text-to-image desarrollado por ThalisAI (thalismind) sobre el modelo base Solstice 62M, un modelo de generacion de sprites pixel art de 62 millones de parametros. El adaptador anade al modelo base la capacidad de generar sprites de 32x32 de los seis personajes de Scooby-Doo (Shaggy Rogers, Velma Dinkley, Daphne Blake, Fred Jones, Scooby-Doo y la Mystery Machine) mediante disparadores de nombre en el prompt, manteniendo el rostro, el pelo y la complexion del personaje mientras el prompt controla la ropa, el encuadre y la vista.

El adaptador tiene rango 16 y 2,41 millones de parametros en fp32 (con version bf16 de la mitad de tamano), y se distribuye en formato safetensors. Fue entrenado sobre 304 sprites sinteticos de 32x32 RGBA generados localmente con Krea 2 Turbo y un LoRA de pixel art del mismo autor. Es relevante porque demuestra una tecnica poco comun: un unico adaptador que aloja seis identidades distintas y responde a nombres concretos sin mezclarlas, con soporte para ropa no vista en entrenamiento.

El modelo se publica bajo licencia Apache 2.0 para los pesos, aunque los personajes subyacentes pertenecen a sus titulares de derechos, lo que introduce un caveat legal importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusion text-to-image Solstice 62M |
| Parametros totales | 2,41 millones (adaptador); modelo base de 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (no se documentan cuantizaciones enteras) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos) |
| Licencia | Apache 2.0 (pesos); personajes sujetos a derechos de terceros |
| Formato de pesos | safetensors (`scooby-doo.safetensors` fp32, `scooby-doo.bf16.safetensors`) |
| Rango del LoRA | 16 |
| Resolucion de salida | 32x32 sprites RGBA |
| Version | d62-1211 (2026-12-14) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 acoplado a las capas del modelo base Solstice 62M, un modelo de difusion text-to-image especializado en sprites pixel art de 32x32. El LoRA solo es compatible con los pesos de la release d62-1211 del modelo base y funciona tambien sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza del adaptador.

El entrenamiento se realizo sobre 304 sprites de 32x32 RGBA generados de forma sintetica y local con Krea 2 Turbo text-to-image y un LoRA de pixel art del mismo autor, a partir unicamente de prompts de texto. La distribucion fue de 64 sprites para cada uno de los cuatro personajes humanos (cuatro conjuntos de ropa, ocho direcciones, cuerpo completo y retrato), 32 para Scooby-Doo y el resto para la Mystery Machine. Cada personaje humano incluye su atuendo clasico y tres adicionales; Scooby-Doo cubre posturas de pie, corriendo, sentado y primeros planos, y la furgoneta cubre aparcada y en marcha desde ocho direcciones.

## Capacidades

- Generacion de sprites pixel art de 32x32 de seis identidades mediante disparadores de nombre: `Shaggy Rogers`, `Velma Dinkley`, `Daphne Blake`, `Fred Jones`, `Scooby-Doo` y `the Mystery Machine`.
- Generalizacion de ropa: genera atuendos no presentes en el entrenamiento (esmoquin negro, impermeable verde, vestido de noche rojo, traje gris, capa roja) manteniendo el rostro y el pelo del personaje.
- Control de encuadre y vista: cuerpo completo, retrato de cabeza y hombros, vistas frontal, tres cuartos, lateral y trasera.
- Acciones limitadas: Scooby-Doo responde a correr y sentarse; los personajes humanos solo fueron entrenados de pie y en retrato, por lo que acciones como comer no se generan correctamente.
- Ajuste de fuerza del adaptador: a fuerza 1.0 se obtienen los resultados de referencia; a 0.5 el personaje ya es reconocible pero con menor limpieza.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas (es un modelo de generacion de imagen).

## Casos de uso

- Generacion de assets para videojuegos retro: el adaptador produce sprites de 32x32 listos para usar en motores 2D, con vistas direccionales y encuadres controlados por prompt, lo que acelera la creacion de hojas de sprites de personajes conocidos.
- Prototipado rapido de personajes: permite explorar variantes de vestuario (esmoquin, impermeable, vestido) sobre una identidad fija sin reentrenar, util para iterar disenos antes de encargar arte final.
- Pruebas de investigacion sobre LoRA multi-identidad: el adaptador sirve como caso de estudio de un unico LoRA que aloja seis identidades distintas y mantiene la separacion entre ellas en pruebas con semilla fija.
- Demostraciones y material divulgativo: la comparativa base frente a LoRA con las mismas semillas y prompts facilita explicar visualmente que aporta un adaptador de bajo rango.
- Integracion en pipelines de ComfyUI: mediante Pixel Art Nodes se puede encadenar la generacion de sprites con el modelo base Solstice 62M dentro de un flujo de trabajo de pixel art.
- Evaluacion de deriva (drift) en adaptadores: el dato publicado de un aumento del 6,1% en la perdida sobre 256 sprites ordinarios sin disparador permite estudiar el impacto de LoRA multi-identidad en el comportamiento del modelo base.
- Generacion de escenas con la Mystery Machine: la furgoneta cubre aparcada y en marcha desde ocho direcciones, adecuada para fondos o elementos de escena en proyectos de pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta una metrica propia de deriva: sobre 256 sprites ordinarios mantenidos fuera del entrenamiento, el LoRA incrementa la perdida del modelo base en un 6,1% cuando no se usa ninguno de los seis nombres, frente al 4,5% de un LoRA de dos nombres del mismo autor.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de memoria GPU si se usa el codificador de texto Solstice Prism 60M en lugar del codificador por defecto (que esta restringido por acceso).
- GPU recomendadas: cualquier GPU consumer con al menos 1,5 GB de VRAM libre; no se documentan requisitos de GPU de datacenter (A100, H100) porque el modelo base es de 62 millones de parametros.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) gracias al bajo consumo de memoria.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Scooby-Doo LoRA | LoRA text-to-image sobre Solstice 62M | 2,41 M (adaptador) | no disponible | Apache 2.0 (pesos) | Hugging Face, 0 descargas, 0 likes |
| Solstice 62M (base) | Modelo de difusion pixel art | 62 M | no disponible | no disponible en la informacion | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| LoRA de dos nombres del mismo autor | LoRA text-to-image sobre Solstice 62M | no disponible | no disponible | Apache 2.0 segun el autor | Hugging Face (mencionado en la model card) |
| Krea 2 Pixel Art LoRAs | LoRA text-to-image para Krea 2 Turbo | no disponible | no disponible | no disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Deriva en prompts sin disparador: el LoRA incrementa la perdida del modelo base un 6,1% en sprites ordinarios sin nombre; conviene descargarlo cuando se quiera la salida exacta del modelo base.
- Acciones debiles en personajes humanos: solo fueron entrenados de pie y en retrato; prompts de accion como comer no producen la accion solicitada.
- Variabilidad por semilla: la direccion y el encuadre se siguen la mayoria de las veces, pero no siempre.
- Compatibilidad restringida: el LoRA solo encaja con los pesos de la release d62-1211 del modelo base; en las variantes Turbo el efecto puede ser mas fuerte y requiere bajar la fuerza.
- Codificador de texto por defecto restringido: el quickstart requiere el codificador por defecto con acceso restringido; la alternativa es usar Solstice Prism 60M con el flag `--text-encoder prism-60m`.
- Riesgo legal por derechos de personajes: aunque los pesos se publican bajo Apache 2.0, los personajes de Scooby-Doo pertenecen a sus titulares de derechos; el uso comercial de las imagenes generadas puede estar sujeto a restricciones ajenas a la licencia del modelo.
- Idiomas: no hay informacion sobre soporte multilingue; los ejemplos de prompt estan en ingles.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero si existe riesgo de que el modelo genere personajes que no se correspondan con la identidad solicitada en prompts ambiguos o con fuerza baja.
- Repositorio con 0 descargas y 0 likes: el modelo es muy reciente (creado el 2026-12-15) y no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-scooby-doo-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=scooby-doo
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
