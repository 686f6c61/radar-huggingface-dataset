# StatsGary/sdxl-lora-ukiyo-e-woodblock

## Resumen

sdxl-lora-ukiyo-e-woodblock es un adaptador LoRA para Stable Diffusion XL (SDXL 1.0) que ensena al modelo base a generar imagenes con el estilo de grabado ukiyo-e japones. Lo desarrolla StatsGary como parte de la serie de tutoriales hug-and-tune (cuaderno 31), y se entrena sobre 994 grabados de dominio publico procedentes del conjunto de datos jaddai/openbrush-ukiyo-e (licencia CC0). El LoRA tiene rango 16 sobre las proyecciones de atencion del UNet y se activa anteponiendo al prompt las palabras clave `ukwb style, ukiyo-e woodblock print`.

El modelo resuelve un problema concreto de generacion de imagen: conseguir una adhesion fiel a un estilo historico sin necesidad de reentrenar SDXL completo. Con un repositorio de apenas 0,1 GB, el adaptador se carga sobre cualquier instancia de SDXL 1.0 en diffusers y ofrece, segun la evaluacion del autor sobre 64 grabados reservados, un KID x1000 de 21,60 frente a 76,86 del mejor LoRA alternativo probado y 88,70 de SDXL base con prompt de estilo. Es relevante ahora como ejemplo reproducible de ajuste fino ligero de modelos de difusion y como recurso listo para usar en pipelines de text-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre proyecciones de atencion query, key, value y output del UNet de Stable Diffusion XL 1.0 |
| Parametros totales | No disponible (repositorio de 0,1 GB; el LoRA se aplica sobre SDXL 1.0, cuyos parametros no se detallan en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion text-to-image; resolucion de inferencia 1024x1024 en la evaluacion) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en el formato nativo de diffusers; la inferencia del ejemplo usa float16) |
| Idiomas soportados | No disponible (los prompts de la model card estan en ingles) |
| Licencia | CreativeML Open RAIL++-M (openrail++), con las restricciones de uso heredadas de SDXL 1.0 |
| Formato de pesos | Pesos LoRA para la libreria diffusers (safetensors no confirmado de forma explicita) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 insertado en las proyecciones de atencion query, key, value y output del UNet de SDXL 1.0. El entrenamiento empleo AdamW con tasa de aprendizaje 0,0001, tamano de lote 2 y 1500 pasos, en precision bf16 con gradient checkpointing, durante 49 minutos en una NVIDIA L4. El paso 1500 se selecciono mediante KID de validacion sobre 24 grabados. Las leyendas de entrenamiento combinan las palabras clave de activacion con una descripcion de sujeto, accion y escenario; se eliminaron los grabados marcados como desnudos por el conjunto de datos y se descartaron las imagenes de validacion con una copia casi identica en entrenamiento (similitud CLIP >= 0,95).

Los datos proceden de jaddai/openbrush-ukiyo-e: 994 grabados de dominio publico (CC0). La evaluacion se realizo sobre 64 grabados reservados con las mismas leyendas de contenido, semillas, 25 pasos de DPM-Solver, guidance 6,0 y resolucion 1024x1024. El autor reporta ausencia de copias casi identicas (0 % con similitud CLIP de imagen >= 0,95) y una similitud maxima con el grabado de entrenamiento mas cercano de 0,934, frente a 0,943 entre grabados reales reservados.

## Capacidades

- Generacion de imagenes text-to-image en estilo ukiyo-e y grabado japones mediante las palabras clave `ukwb style, ukiyo-e woodblock print`.
- Composicion de escenas complejas a partir de leyendas detalladas de sujeto, accion y escenario (el ejemplo de la model card describe viajeros, un perro, una tormenta de nieve y un paisaje montanoso).
- Control de estilo sin reentrenar el modelo base: basta con cargar los pesos LoRA sobre SDXL 1.0.
- Salida a 1024x1024 (resolucion usada en la evaluacion), con control de pasos de muestreo y guidance scale.
- Integracion con la libreria diffusers mediante `load_lora_weights` y con el ecosistema de SDXL (ComfyUI y otras herramientas compatibles con LoRA, si bien la model card no las menciona de forma explicita).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Ilustracion editorial con estetica historica: el LoRA permite generar escenas ukiyo-e para portadas, articulos o libros con prompts descriptivos en ingles, manteniendo coherencia de estilo gracias al entrenamiento sobre 994 grabados reales.
- Prototipado de productos impresos: tarjetas, posters y laminas decorativas a 1024x1024 con un coste de adaptacion minimo, ya que el adaptador ocupa 0,1 GB y se carga sobre cualquier instancia de SDXL 1.0.
- Investigacion en ajuste fino ligero: el repositorio sirve como referencia reproducible (cuaderno 31 de hug-and-tune) para estudiar LoRA de rango 16 en UNet con un protocolo de evaluacion detallado (KID, CLIP score, similitud de estilo y deteccion de copias casi identicas).
- Generacion de fondos y ambientacion para videojuegos o animacion: escenas de paisajes, tormentas y figuras historicas en estilo grabado, utiles como arte conceptual antes de una produccion final.
- Educacion y divulgacion cultural: crear ilustraciones didacticas del Japon historico con prompts que describen sujeto, accion y escenario, siempre etiquetadas como imitaciones generadas por maquina.
- Comparativa y evaluacion de modelos de difusion: el conjunto de metricas publicado (KID x1000 de 21,60, CLIP score de 29,85 y similitud de estilo de 0,876) permite usarlo como linea base en estudios de adaptacion de estilo.

## Benchmarks y rendimiento

Evaluacion sobre 64 grabados reservados, con leyendas de contenido, semillas identicas, 25 pasos de DPM-Solver, guidance 6,0 y 1024x1024. KID x1000 mas bajo es mejor; los grabados reales de entrenamiento frente a los de prueba obtienen -2,28.

| Sistema | KID x1000 | CLIP score (IC 95 %) | Similitud de estilo | Copias casi identicas |
|---|---|---|---|---|
| SDXL + LoRA ukiyo-e (este modelo) | 21,60 | 29,85 (29,21 a 30,45) | 0,876 | 0 % |
| KappaNeuro/ukiyo-e-art LoRA | 76,86 | 30,00 (29,32 a 30,62) | 0,839 | 0 % |
| strkyyy/ukiyoe-woodblock LoRA | 86,56 | 30,51 (29,81 a 31,20) | 0,827 | 0 % |
| SDXL base + prompt de estilo (sin entrenamiento) | 88,70 | 30,46 (29,82 a 31,09) | 0,844 | 0 % |

El autor reporta que este LoRA supera al mejor sistema del Hub probado (KappaNeuro/ukiyo-e-art LoRA) en KID, con una diferencia de -55,26 (rango del 95 %: -75,51 a -37,92), y frente a SDXL con prompt de estilo y sin LoRA, con una diferencia de -67,09 en KID (rango del 95 %: -101,00 a -38,38) y de -0,61 en CLIP score (rango del 95 %: -1,16 a -0,05). La similitud maxima con un grabado de entrenamiento es de 0,934, frente a 0,943 entre grabados reales reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre SDXL 1.0, los requisitos son los de SDXL en precision float16 (el ejemplo de la model card usa `torch_dtype=torch.float16` y `.to("cuda")`), con un sobre minimo por el propio adaptador de 0,1 GB.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L4 (49 minutos); para inferencia se asume una GPU con soporte de CUDA y capacidad suficiente para SDXL en float16, sin que la model card detalle modelos concretos.
- GPU de consumo: no disponible; la model card no confirma que quepa en GPU de consumo concretas.
- Opciones de despliegue: diffusers (`StableDiffusionXLPipeline` + `load_lora_weights`), segun el ejemplo oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | KID x1000 | Similitud de estilo | Licencia |
|---|---|---|---|---|---|
| StatsGary/sdxl-lora-ukiyo-e-woodblock | LoRA rango 16 sobre UNet | SDXL 1.0 | 21,60 | 0,876 | OpenRAIL++-M |
| KappaNeuro/ukiyo-e-art LoRA | LoRA de estilo ukiyo-e | SDXL (no detallado) | 76,86 | 0,839 | No disponible |
| strkyyy/ukiyoe-woodblock LoRA | LoRA de estilo grabado | SDXL (no detallado) | 86,56 | 0,827 | No disponible |
| SDXL base + prompt de estilo | Modelo base sin ajuste | SDXL 1.0 | 88,70 | 0,844 | OpenRAIL++-M |

Los dos LoRA alternativos solo se ejecutaron como comparacion segun la model card; no se detallan sus parametros, contexto ni condiciones de licencia.

## Limitaciones y advertencias

- Son imitaciones generadas por maquina de un estilo historico, no grabados de los artistas originales; el autor lo advierte de forma explicita y conviene etiquetar las imagenes como generadas.
- La model card no documenta sesgos conocidos ni tasas de alucinacion; como modelo de difusion, puede producir detalles incoherentes en composiciones complejas.
- Las palabras clave de activacion son obligatorias para obtener el estilo; sin `ukwb style, ukiyo-e woodblock print` el adaptador no actua como se espera.
- Los prompts de la model card estan en ingles; no se confirma el comportamiento con otros idiomas.
- La licencia CreativeML Open RAIL++-M impone restricciones de uso heredadas de SDXL 1.0; deben revisarse antes de cualquier despliegue comercial.
- El autor elimino los grabados marcados como desnudos por el conjunto de datos, pero no se detalla el criterio de filtrado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente y no cuenta con validacion externa.
- La evaluacion se limita a 64 grabados reservados y a una unica configuracion de muestreo (25 pasos, guidance 6,0, 1024x1024); el rendimiento fuera de esa configuracion no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/sdxl-lora-ukiyo-e-woodblock
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Conjunto de datos: https://huggingface.co/datasets/jaddai/openbrush-ukiyo-e
- Serie de tutoriales hug-and-tune: https://github.com/StatsGary/hug-and-tune
