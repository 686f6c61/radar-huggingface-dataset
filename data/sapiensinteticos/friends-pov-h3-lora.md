# Sapiensinteticos/Friends-POV-H3-LoRA

## Resumen

Friends-POV-H3-LoRA es un adaptador LoRA de estilo para el modelo de generacion de video MiniMax H3, desarrollado por Sapiensinteticos (Sint.fyi). Su proposito es reproducir la estetica de un video grabado por un amigo con el movil: encuadre descuidado, luz plana de telefono, sujeto desplazado hacia el borde del plano y camara temblorosa que reacciona al movimiento de quien graba. No es un modelo independiente, sino un adaptador de 591 MB que se aplica sobre los pesos de MiniMaxAI/MiniMax-H3.

El adaptador se activa con la palabra clave `celsint` y esta orientado a la generacion text-to-video de escenas cotidianas con personas: fiestas en casa, pasillos de supermercado, calles de noche. La ficha del autor recomienda pesos entre 0,65 y 0,8 segun la distancia de los rostros al plano.

Es relevante porque demuestra el ecosistema de LoRAs de concepto sobre modelos de video abiertos: un adaptador pequeno (0,6 GB de repositorio) permite especializar un modelo base grande en un lenguaje visual muy concreto sin reentrenar. El modelo acumula 869 descargas y 2 likes en Hugging Face, con publicacion original en Civitai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax H3, modelo base de generacion de video |
| Parametros totales | no disponible (el adaptador pesa 591 MB en safetensors) |
| Parametros activos | no aplica (no es MoE; no disponible para el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el LoRA; probado con el modelo base MiniMax H3 FL2VA pruned int8 ConvRot |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles) |
| Licencia | MiniMax H3 Community License Agreement (licencia "other" con terminos de territorio y uso aceptable) |
| Formato de pesos | safetensors (`friends-pov-h3_h3-v1.safetensors`, 591 MB) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base MiniMaxAI/MiniMax-H3 para modificar su comportamiento generativo sin alterar los pesos originales. El autor indica que fue entrenado sobre la variante FL2VA pruned del modelo base y que la version del adaptador es H3 V1. No se publican detalles sobre el numero de pasos de entrenamiento, el dataset utilizado, el rango del LoRA ni si hubo tecnicas de refinamiento adicionales.

La configuracion de inferencia recomendada por el autor es: 20 pasos, sampler `res_multistep`, scheduler `simple`, resolucion 768x1344 y clips de 5 segundos, en ComfyUI con el modelo base FL2VA pruned int8 ConvRot. El prompt debe seguir el formato de MiniMax H3 con `integrated_multimodal_description`, `overall_soundscape` y `non_diegetic_music`, y la palabra clave de estilo debe colocarse en la primera frase del prompt. El autor recomienda no describir explicitamente la captura (telefono, camara en mano, temblor, exposicion, grano), ya que el trigger `celsint` se encarga de ello, y centrar el prompt en la escena y en las acciones que provocan el movimiento de camara.

## Capacidades

- Generacion de video text-to-video con estetica de grabacion amateur con movil (encuadre descentrado, luz plana, temblor de camara).
- Estilo de camara en primera persona de un amigo que graba y participa en la escena.
- Generacion de audio integrada en el prompt mediante los campos `overall_soundscape` y `non_diegetic_music` del formato de MiniMax H3.
- Control de plano unico continuo sin cortes ("one continuous shot, no cuts" en los ejemplos).
- Coherencia de personajes en planos medios y cerrados con rostros reconocibles, segun las notas de uso del autor.
- Ajuste de intensidad del estilo mediante el peso del LoRA (0,65 con rostros cercanos; hasta 0,8 en planos lejanos o sin rostro).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de video.
- Capacidades multilingues: no disponibles; los prompts de ejemplo y la documentacion estan en ingles.

## Casos de uso

- Contenido de redes sociales en formato "video de amigo": generar clips de fiestas, quedadas o situaciones cotidianas con la estetica de video grabado con el movil, adecuado para marcas o creadores que buscan un tono autentico y no publicitario.
- Storyboards y prevision de escenas de ficcion: producir planos de referencia con camara en mano para comunicar a un equipo de rodaje el lenguaje visual deseado antes de grabar.
- Publicidad nativa en plataformas sociales: el autor incluye ejemplos de un supermercado y una fiesta, escenarios utiles para piezas que deben parecer contenido generado por usuarios.
- Prototipado rapido de ideas creativas: con clips de 5 segundos a 768x1344 y 20 pasos, el coste por iteracion es bajo frente a un rodaje real.
- Generacion de audio y video conjuntos: el formato de prompt de MiniMax H3 permite especificar el paisaje sonoro (ruido de carrito, musica de altavoz, risas) en la misma generacion, util para piezas sin postproduccion de sonido.
- B-roll de caracter costumbrista: planos de recurso para documentales o reportajes que necesitan imagenes de ambiente con textura de grabacion casera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una configuracion de inferencia probada (20 pasos, `res_multistep`, `simple`, 768x1344, 5 segundos, MiniMax H3 FL2VA pruned int8 ConvRot en ComfyUI) y recomendaciones cualitativas de peso del LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del modelo base MiniMax H3; el adaptador anade 591 MB de pesos. La configuracion probada usa la variante pruned int8 ConvRot, pensada para reducir huella de memoria.
- GPU recomendadas: no disponible. El autor no especifica GPU; menciona ComfyUI como entorno de ejecucion.
- Cabe en GPU de consumo: no confirmado. La combinacion de resolucion 768x1344, 5 segundos y 20 pasos con un modelo de video pruned int8 es plausible en GPUs de gama alta con VRAM elevada, pero no hay datos publicados.
- Opciones de despliegue: ComfyUI (colocando el archivo en `models/loras` y cargandolo sobre MiniMax H3) y generacion online sin instalacion en la pagina de Civitai y en AItag Connect.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Friends-POV-H3-LoRA (Sapiensinteticos) | LoRA de estilo sobre MiniMax H3 | 591 MB (adaptador) | no disponible | MiniMax H3 Community License | Hugging Face y Civitai |
| MiniMaxAI/MiniMax-H3 | Modelo base text-to-video | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| Otros LoRAs de estilo para MiniMax H3 | Adaptadores comparables | no disponible | no disponible | variable | no disponible en la informacion proporcionada |

No se dispone de datos numericos de rendimiento ni de otros adaptadores comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. El estilo imita grabaciones amateur, con encuadres descentrados y desenfoques, lo que puede producir composiciones poco controlables.
- Riesgo de alucinacion: inherente a los modelos de generacion de video; no hay evaluaciones publicadas de fidelidad a prompt.
- Deriva de rostros: el autor advierte que con pesos altos (hacia 0,8) los rostros cercanos empiezan a desviarse; recomienda 0,65 cuando las caras estan cerca.
- Interferencia con otros LoRAs: el autor recomienda ejecutarlo solo, sin otros LoRAs de anatomia o accion.
- Contexto e idioma: no hay datos de longitud de contexto ni de idiomas soportados; los ejemplos estan en ingles y el trigger es `celsint`.
- Licencia: MiniMax H3 Community License Agreement con terminos de territorio y uso aceptable; conviene revisar el archivo LICENSE y NOTICE antes de uso comercial. El autor permite uso comercial de las creaciones y pide atribucion del estilo.
- Caveat de produccion: la calidad depende fuertemente de la redaccion del prompt en el formato multimodal de MiniMax H3 y de no describir la captura de camara.
- Todos los videos de ejemplo de la model card son generados por IA.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Friends-POV-H3-LoRA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Civitai (publicacion original y generacion online): https://civitai.com/models/3040960
- AItag Connect (demo): https://www.aitag.app/connect/h3-friends-pov
- Perfil Civitai del autor: https://civitai.com/user/AriaMaiven
- Telegram del autor: https://t.me/ariamaiven
- Sint.fyi: https://www.sapiensinteticos.com/
- Contacto: https://www.sapiensinteticos.com/en/contact
- AItag: https://www.aitag.app
- Instagram: https://www.instagram.com/sapiensinteticos/
