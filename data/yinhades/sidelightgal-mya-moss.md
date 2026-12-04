# yinhades/SidelightGAL-Mya-MOSS

## Resumen

SidelightGAL-Mya-MOSS es un LoRA de identidad de personaje para el modelo de difusion text-to-image MOSS-Image, desarrollado por el usuario yinhades bajo la marca SidelightStudio. No es un modelo de lenguaje ni un transformer generativo de texto: es un adaptador de bajo rango (rank 32) que se acopla al modelo base OpenMOSS-Team/MOSS-Image-Base para fijar la identidad visual de un personaje ficticio llamado Mya, una mujer asiatica de 22 anos generada integramente por IA.

El problema que resuelve es la consistencia de personaje en generacion de imagenes: sin un adaptador de identidad, cada generacion produce una cara distinta. Con este LoRA y una unica palabra de activacion ("Mya-2") se mantiene el mismo rostro a traves de cambios de peinado, ropa, pose y escena. Esta pensado para retratos realistas, fotografia cotidiana y sesiones de moda, y se distribuye con un workflow de ComfyUI embebido en las imagenes de portada.

El repositorio es muy pequeno (0,4 GB) y no registra descargas ni interacciones en el momento de redactar esta ficha. La relevancia es acotada: resulta util para quien ya trabaje con MOSS-Image y necesite un personaje recurrente, pero no aporta capacidades nuevas al modelo base ni compite en la categoria de modelos fundacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image (MOSS-Image) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (el LoRA se aplica en el loader del modelo base; no se documentan variantes cuantizadas) |
| Idiomas soportados | en, zh |
| Licencia | other (licencia personalizada; ver limitaciones) |
| Formato de pesos | no disponible (repo de 0,4 GB; se carga como LoRA en ComfyUI) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 32 con alpha 32, entrenado durante 600 pasos con una tasa de aprendizaje de 1,5e-4 sobre el modelo base OpenMOSS-Team/MOSS-Image-Base (la model card menciona "Moody Moss Mix V4.1" como base concreta de entrenamiento). El conjunto de entrenamiento son 44 imagenes a 1296x1728, renders autoconsistentes del mismo personaje que cubren 8 angulos (frontal, 45 y 90 grados a ambos lados, mas cuerpo completo en frontal, 45 y 90 grados), varios peinados y dos categorias de vestuario (cotidiano y de enfasis corporal).

La innovacion tecnica esta en la estrategia de anotacion: los captions describen el peinado pero omiten deliberadamente los rasgos faciales y las medidas corporales, de modo que la palabra de activacion absorbe la identidad del rostro y la figura. Esto permite que el texto controle el peinado (flequillo recto, raya al medio, coleta alta, mono bajo, moño alto, bob a la altura de los hombros) mientras la cara permanece estable. No se documenta uso de RLHF ni de tecnicas de decodificacion especulativa, por tratarse de un modelo de difusion.

## Capacidades

- Generacion text-to-image de retratos realistas de un personaje consistente mediante la palabra de activacion "Mya-2".
- Control de peinado, color de pelo, ropa, pose, escena e iluminacion mediante prompt en ingles o chino.
- Mantenimiento de identidad facial a traves de multiples angulos (frontal, 45 y 90 grados) y de cuerpo completo.
- Ajuste de la fuerza del LoRA en un rango recomendado de 0,8 a 1,0, con 1,0 como valor optimo.
- Integracion con ComfyUI: las imagenes de portada incluyen workflow y parametros embebidos que se cargan arrastrando el PNG original.
- Compatibilidad con otros LoRA adicionales, que pueden anadirse de uno en uno sobre el personaje base.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.

## Casos de uso

- Creacion de un personaje recurrente para narrativa visual: el LoRA mantiene el mismo rostro entre capitulos o escenas, lo que permite ilustrar una historia seriada sin regenerar la identidad en cada imagen.
- Sesiones de moda ficticias: cambiando solo el bloque de vestuario y el peinado en el prompt se generan catalogos de looks sobre el mismo modelo virtual, util para prototipado de estilismo.
- Avatares y perfiles consistentes: generacion de un set de retratos del mismo personaje con distintas expresiones y fondos para uso en redes o materiales de marca.
- Prototipado de personajes para videojuegos o comics: el LoRA sirve como referencia visual estable antes de modelado 3D o ilustracion definitiva.
- Pruebas de concepto de iluminacion y fotografia: con prompts que especifican luz principal, contraluz y fondo se exploran esquemas de luz sobre un sujeto fijo.
- Generacion por lotes en servicios online: al ser un LoRA ligero (0,4 GB) se puede encolar en pipelines de ComfyUI para producir variaciones controladas de un mismo personaje.
- Demostracion de la estrategia de anotacion selectiva: sirve como caso de estudio de como omitir rasgos en los captions mejora la consistencia de identidad en LoRA de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de similitud facial, FID ni comparaciones numericas; solo referencias visuales (imagenes de portada V3 frente a V4) y parametros de inferencia recomendados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base MOSS-Image y de su cuantizacion, no del LoRA, que anade una carga marginal.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; condicionada por los requisitos del modelo base, no documentados aqui.
- Opciones de despliegue: ComfyUI (flujo principal documentado, con workflow embebido en los PNG de portada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles.
- Parametros de inferencia recomendados: sampler Euler, 25-30 pasos, CFG 3,0, shift 5,0, skip layer 22, resolucion 896x1152 o 1024x1024 en multiplos de 16.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de identidad comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, este adaptador se posiciona frente a otros LoRA de personaje para modelos de difusion por su estrategia de anotacion (peinado descrito, rasgos omitidos), pero no se dispone de metricas para contrastarlo.

## Limitaciones y advertencias

- Licencia "other" personalizada: permite uso personal, creacion comercial y servicios de generacion online sujetos a la licencia del modelo base y a las reglas de la plataforma; prohibe vender el modelo, reempaquetarlo para venta o vender versiones fusionadas que lo contengan.
- Se exige atribucion a SidelightStudio al compartir imagenes o modelos derivados, y se aprecia enlace a la pagina original.
- El LoRA se entreno sin contenido NSFW; la model card expone una politica de uso creativo abierto pero no detalla restricciones adicionales.
- Riesgo de deriva hacia una "cara generica de IA" si se anaden descriptores faciales en el prompt; la propia model card advierte de ello.
- La consistencia de identidad depende de mantener la palabra de activacion "Mya-2"; omitirla elimina el efecto del LoRA.
- El personaje es ficticio y generado por IA; no representa a ninguna persona real, lo que reduce pero no elimina el riesgo de parecido con individuos reales.
- Solo documentado para prompts en ingles y chino; el rendimiento con otros idiomas no esta verificado.
- Sin descargas ni validacion de la comunidad en el momento de la ficha; la calidad reportada procede unicamente del autor.
- Dependencia estricta del modelo base MOSS-Image; no es portable a otras arquitecturas de difusion sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yinhades/SidelightGAL-Mya-MOSS
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Imagen comparativa V3 frente a V4: https://cdn-uploads.huggingface.co/production/uploads/649cf78a827440080550224c/3vJajZCSNn8YfHnlJSwfv.jpeg
