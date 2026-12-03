# Stuubs/Stubelius_Remix_H3

## Resumen

Stubelius Remix H3 es un modelo derivado de MiniMax H3 orientado a la generacion de video, publicado por el usuario Stuubs en Hugging Face. No se trata de un modelo de lenguaje ni de un transformer de texto, sino de un modelo de difusion para video que se integra en ComfyUI y que incorpora, ya fusionadas en un unico archivo de pesos, tres recetas LoRA: una destilacion de 8 pasos (DMAD), un potenciador de movimiento FL2V y un LoRA de estilo 2.5D del propio autor. El resultado es un checkpoint listo para cargar y renderizar sin necesidad de apilar LoRAs en tiempo de inferencia.

El modelo parte de 10Eros Max v1.0 (a su vez derivado del ecosistema MiniMax H3 y Sulphur 3) y esta afinado hacia un estilo anime y 2.5D, con capacidad NSFW y tambien SFW. Se distribuye en dos variantes de cuantizacion: un archivo int8 de 22,9 GB para ComfyUI y un build NVFP4 de 15,3 GB pensado para GPUs de la serie RTX 50. El repositorio completo ocupa 38,2 GB.

Su relevancia practica es acotada pero clara: simplifica el flujo de trabajo de creadores que ya usan H3 en ComfyUI, eliminando la gestion manual de LoRAs y reduciendo la deriva visual (especialmente en los ojos) que aparece cuando esas LoRAs se aplican en tiempo de render. La licencia es la MiniMax H3 Community License, con restricciones territoriales y comerciales relevantes que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video basado en MiniMax H3 (familia H3), con soporte First/Last Frame hybrid; no se especifica el detalle interno de la red |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | int8 (22,9 GB) y NVFP4 (15,3 GB); el merge se realizo en fp32 sobre pesos int8 y se requantizo con redondeo estocastico |
| Idiomas soportados | no disponible (el modelo genera video y audio/dialogo, no se documentan idiomas) |
| Licencia | minimax-h3-community (MiniMax H3 Community License Agreement) |
| Formato de pesos | safetensors (archivos `h3-Stubelius_remix_anime_v1_int8.safetensors` y `h3-Stubelius_remix_anime_v1_nvfp4.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un derivado por fusion (merge) de LoRAs sobre 10Eros Max v1.0, que a su vez se apoya en MiniMax H3 y Sulphur 3. La receta fusionada incluye tres componentes: DMAD en 8 pasos a fuerza 1.0 (una destilacion de 8 pasos del profesor H3, de Zhengming Yu et al., ByteDance y Texas A&M), el FL2V 8-step Motion Enhancer de Fnaneu77 a fuerza 0.7 (a 1.0 el movimiento se desborda) y el LoRA de estilo 2.5D v4 del propio autor a fuerza 0.7.

El proceso de fusion se aplico sobre los pesos int8 en fp32 y se requantizo a int8 con redondeo estocastico, replicando el modo en que ComfyUI aplica LoRAs en tiempo de ejecucion; el autor senala que un redondeo al mas cercano habria descartado la mayor parte de los cambios pequenos de cada LoRA. Se verificaron las 208 capas tras el merge. Para el build NVFP4, las 180 capas int8 de los bloques 2 a 46 se requantizaron a NVFP4 desde el merge en precision completa, dejando el resto de capas sin cambios respecto al archivo int8. No se documentan datos sobre el numero de tokens, composicion del dataset ni etapas de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Generacion de video a partir de texto y de imagenes de referencia (First/Last Frame), con modo hibrido First/Last Frame.
- Generacion de audio y dialogo sincronizado con el video (el autor menciona "the same dialogue" entre builds int8 y NVFP4).
- Estilizado 2.5D integrado: escribir "2.5D" en el prompt activa el look; escribir "anime" produce movimiento entrecortado segun el autor.
- Capacidad NSFW y SFW; en prompts SFW conviene nombrar explicitamente la ropa para evitar desnudez no deseada.
- Inferencia destilada en 8 pasos (DMAD ya fusionado), sin necesidad de LoRA de aceleracion adicional.
- Integracion nativa con ComfyUI mediante el nodo Load Diffusion Model o el nodo Stubelius Ultimate H3.
- Acepta LoRAs adicionales de bajo rango o solo MLP; no tolera bien LoRAs de atencion de alto rango.

## Casos de uso

- Render de clips anime/2.5D en ComfyUI: cargar el archivo int8 en `ComfyUI/models/diffusion_models`, seleccionarlo como modelo First/Last en la tarjeta Hybrid y renderizar en 8 pasos con shift 12 (video) y 2 (audio). Adecuado porque elimina la pila de LoRAs y la afinacion de fuerzas.
- Produccion de video corto con dialogo: el modelo genera audio y dialogo junto al video, lo que permite obtener clips con voz sin un pipeline de TTS separado.
- Iteracion rapida de seeds: el autor recomienda buscar seeds a 0.5 MP y renderizar despues el elegido a mayor resolucion, un flujo util para exploracion de conceptos antes del render final.
- Creacion de contenido para adultos con consentimiento: el modelo esta declarado como adult-capable y pensado para trabajo creativo entre adultos; su uso debe respetar la Acceptable Use Policy de la licencia.
- Prototipado de estilo 2.5D: el LoRA de estilo v4 fusionado permite mantener una linea visual coherente entre clips sin reconfigurar LoRAs en cada proyecto.
- Despliegue en RTX 50 con NVFP4: en una RTX 5090 el build NVFP4 rinde las mismas tomas que el int8 con aproximadamente un 9% menos de tiempo por paso, util para iterar mas rapido en hardware de la serie 50.
- Integracion en flujos de postproduccion: al ser un unico safetensors, facilita la versionada y el intercambio de checkpoints entre equipos que ya trabajan con H3 en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es cualitativo y comparativo interno: en una RTX 5090, el build NVFP4 renderizo las mismas tomas que el int8 con aproximadamente un 9% menos de tiempo por paso, con imagenes casi identicas y el mismo dialogo. El autor tambien reporta, en pruebas ciegas, que DMAD a 1.0 ofrecio el mejor movimiento y el audio mas fiable, y que el merge reduce la deriva en los ojos frente a cargar las mismas LoRAs en tiempo de render.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo int8 pesa 22,9 GB y el NVFP4 15,3 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas el text encoder y los VAE estandar de MiniMax H3.
- GPU recomendadas: RTX 5090 para el build NVFP4 (aceleracion hardware de NVFP4); en tarjetas anteriores a la serie RTX 50 el NVFP4 no esta acelerado por hardware y debe usarse el archivo int8.
- Cabe en GPU consumer: si, en GPUs con memoria suficiente para el checkpoint mas el text encoder y VAE; el autor cita explicitamente la RTX 5090 para el build NVFP4.
- Opciones de despliegue: ComfyUI (nodo Load Diffusion Model o Stubelius Ultimate H3, modo First/Last Frame en la tarjeta Hybrid). Se requiere una version reciente de ComfyUI con soporte nativo de NVFP4 para el build NVFP4.
- Latencia y throughput: no disponibles salvo el dato relativo del 9% menos de tiempo por paso en RTX 5090 con NVFP4 frente a int8.
- Configuracion de inferencia: 8 pasos, sampler lcm / simple, shift 12 para video y 2 para audio; no anadir LoRA de velocidad (fuerza turbo/speed-up a 0).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stubelius Remix H3 | Derivado de video H3 con LoRAs fusionadas | no disponible | no disponible | minimax-h3-community | Hugging Face, 334 descargas |
| MiniMax H3 | Modelo base de video | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (MiniMaxAI) |
| 10Eros Max v1.0 | Modelo base del derivado, NSFW-capable | no disponible | no disponible | no disponible | Hugging Face (TenStrip) |
| Sulphur 3 | Modelo del ecosistema H3 | no disponible | no disponible | no disponible | Hugging Face (SulphurAI) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a la relacion de dependencia y a la licencia.

## Limitaciones y advertencias

- Restriccion territorial de licencia: la MiniMax H3 Community License no cubre la Union Europea, el Reino Unido, la Republica de Corea ni Estados Unidos. Esto afecta directamente a su uso desde Espana.
- Restriccion comercial: los productos y servicios comerciales deben mostrar "MiniMax H3", y las empresas con mas de 20 millones de USD de ingresos anuales necesitan autorizacion escrita de MiniMax.
- Contenido para adultos: el modelo es NSFW-capable; su uso debe limitarse a trabajo creativo entre adultos con consentimiento y respetar la Acceptable Use Policy.
- Riesgo de desnudez no deseada en prompts SFW: el autor advierte que hay que nombrar la ropa explicitamente para evitarlo.
- Sensibilidad al prompt de estilo: escribir "anime" produce movimiento entrecortado; el estilo se activa con "2.5D". La linea de estilo debe ser corta ("Realistic motion, high fidelity").
- Incompatibilidad con LoRAs de atencion de alto rango; solo se recomiendan LoRAs de bajo rango o solo MLP.
- No se deben anadir LoRAs de aceleracion: DMAD ya esta fusionado y anadir turbo degrada el resultado.
- Deriva visual posible si se fija el look con un ultimo fotograma o un fotograma intermedio; el autor recomienda dejar que el primer fotograma y las referencias lo definan.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de texto; en video se traduce en artefactos visuales o incoherencias de movimiento no documentadas cuantitativamente.
- Idiomas soportados: no disponibles; no se especifica que idiomas cubre el audio/dialogo generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stuubs/Stubelius_Remix_H3
- MiniMax H3 (modelo base original): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3 Community: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Sulphur 3: https://huggingface.co/SulphurAI/Sulphur-3
- 10Eros Max: https://huggingface.co/TenStrip/10Eros-Max
- DMAD (Zhengming Yu et al., ByteDance / Texas A&M): https://huggingface.co/ZhengmingYu/DMAD
- FL2V 8-step Motion Enhancer (Fnaneu77, Apache-2.0): https://huggingface.co/Fnaneu77/minimax-h3_fl2v_8Step_motion_enhancer
