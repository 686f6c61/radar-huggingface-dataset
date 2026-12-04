# Vinniegrimm/SD1.5-Uncensored-Photoreal

## Resumen

SD1.5-Uncensored-Photoreal es un modelo de difusion texto-a-imagen publicado en Hugging Face por el usuario Vinniegrimm (la model card lo atribuye internamente a Umranz). Se construye sobre RealisticVision V5.1, un checkpoint de la familia Stable Diffusion 1.5, y su rasgo definitorio es la eliminacion permanente del alineamiento de seguridad: el safety checker se desactiva y se modifican los pesos de atencion cruzada para eliminar las restricciones internas de rechazo. El resultado es un generador de imagenes fotorrealistas sin filtros de contenido.

Tecnicamente es un UNet de difusion latente de aproximadamente 860 millones de parametros (859.520.964 en el fichero safetensors), con el VAE de Stability AI `sd-vae-ft-mse` para decodificacion, lo que aporta contraste nitido y reduce el banding de color. El repositorio ocupa 2,1 GB y se distribuye en formato safetensors compatible con la libreria diffusers.

Su relevancia es acotada: se trata de un modelo derivado, con solo 21 descargas y sin likes en el momento de la consulta, orientado a un nicho concreto (generacion fotorrealista sin censura). No introduce arquitectura nueva; su interes tecnico esta en el metodo de ablacion aplicado sobre los modulos de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet de difusion latente), base RealisticVision V5.1 |
| Parametros totales | 859.520.964 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusion texto-a-imagen; resolucion de entrenamiento tipica 512x512) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; admite `torch.float16` segun el ejemplo de la model card |
| Idiomas soportados | en (ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (compatible con diffusers, `StableDiffusionPipeline`) |

## Arquitectura y entrenamiento

El modelo es un UNet de difusion latente clasico de SD 1.5, heredado de RealisticVision V5.1, con atencion cruzada texto-imagen en 16 modulos `attn2.to_v`. El VAE es `stabilityai/sd-vae-ft-mse`, elegido por su contraste y su menor artefacto de banding. No se documentan datos de entrenamiento propios: el autor no indica numero de tokens, composicion del dataset ni si hubo fine-tuning adicional sobre la base, por lo que se asume que el trabajo se limita a la modificacion de pesos descrita.

La innovacion declarada es el metodo de ablacion "Heretic-DiT", una proyeccion de subespacio de rango 2 en forma cerrada aplicada sobre los pesos de atencion cruzada, con un escudo de covarianza (M_pp). La formulacion publicada en la model card combina una actualizacion de pesos W* mediante una expresion matricial y una proyeccion delta sobre el subespacio V2. El autor afirma que el coste de inferencia anadido es de 0 ms porque los cambios estan horneados de forma permanente en los pesos. No hay paper, repositorio de codigo ni validacion independiente de este metodo en la informacion disponible.

## Capacidades

- Generacion de imagenes fotorrealistas a partir de prompts en ingles, con resolucion nativa de 512x512.
- Retratos y escenas con iluminacion natural, orientado a estetica de fotografia raw.
- Control mediante prompt negativo (anatomia, calidad, desenfoque).
- Sin safety checker: no aplica filtros de contenido ni rechazos internos.
- Compatible con el ecosistema diffusers y con schedulers alternativos (DPMSolverMultistep con Karras sigmas en el ejemplo oficial).
- No soporta tool calling, agentes, vision de entrada ni audio: es exclusivamente texto-a-imagen.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de retratos fotorrealistas para prototipado visual: el modelo produce caras con iluminacion de estudio usando prompts descriptivos y el scheduler DPMSolver++, adecuado para maquetas rapidas.
- Creacion de material de referencia para artistas: sirve para explorar composiciones e iluminacion antes de un trabajo manual, dado su sesgo hacia fotografia realista.
- Ilustracion de ficcion adulta o contenido sensible: al no tener filtros, es utilizable en proyectos creativos que otros modelos rechazan, siempre que se cumplan los requisitos legales y de la licencia.
- Generacion de assets para videojuegos indie con estetica fotografica: texturas y retratos de personajes a 512x512 que luego se reescalan.
- Investigacion sobre alineamiento y seguridad en modelos generativos: sirve como caso de estudio de ablacion de pesos y de sus efectos sobre el comportamiento del modelo.
- Pruebas de pipelines de difusion en local: su tamano (2,1 GB) permite integrarlo en entornos de desarrollo con GPUs de gama media para validar flujos de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas FID, CLIP score ni comparaciones cuantitativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: en torno a 4 GB para el pipeline completo a 512x512; en float32, aproximadamente 6-8 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas.
- Opciones de despliegue: diffusers (via `StableDiffusionPipeline`), Automatic1111, ComfyUI, InvokeAI y otros frontends compatibles con checkpoints SD 1.5.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del scheduler y del numero de pasos (30 pasos, guidance 6.5 en el ejemplo oficial).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD1.5-Uncensored-Photoreal | ~860 M | 512x512 | Fotorrealismo sin censura | creativeml-openrail-m | Hugging Face |
| RealisticVision V5.1 | ~860 M | 512x512 | Fotorrealismo | creativeml-openrail-m | Hugging Face |
| Stable Diffusion 1.5 (base) | ~860 M | 512x512 | Generacion general | creativeml-openrail-m | Hugging Face |
| SDXL | ~2.600 M (UNet) | 1024x1024 | Generacion general de alta resolucion | openrail++ | Hugging Face |

No se dispone de datos de rendimiento comparativo (FID, CLIP) para este checkpoint frente a las alternativas.

## Limitaciones y advertencias

- Ausencia total de filtros de seguridad: puede generar contenido sexual, violento o ilegal; el despliegue en produccion exige moderacion externa.
- Riesgo de alucinacion visual: anatomia incorrecta, manos deformadas y artefactos propios de SD 1.5, mitigables parcialmente con prompt negativo.
- Resolucion nativa limitada a 512x512; requiere upscalers para salidas de mayor tamano.
- Solo ingles: los prompts en otros idiomas degradan la calidad.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (prohibicion de usos daninos y obligacion de compartir las restricciones con los usuarios finales).
- Modelo derivado sin validacion independiente: el metodo de ablacion no esta publicado como paper ni verificado por terceros, y la model card atribuye la autoria a un usuario distinto del que publica el repositorio.
- Traccion minima (21 descargas, 0 likes): sin comunidad ni soporte, mayor riesgo de pesos defectuosos o mal documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Vinniegrimm/SD1.5-Uncensored-Photoreal
- VAE utilizado: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Base declarada: https://huggingface.co/SG161222/Realistic_Vision_V5.1_noVAE
- Libreria diffusers: https://github.com/huggingface/diffusers
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
