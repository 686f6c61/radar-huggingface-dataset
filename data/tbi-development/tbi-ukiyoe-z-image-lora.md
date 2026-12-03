# Tbi-development/tbi-ukiyoe-z-image-lora

## Resumen

TBI Ukiyo-e es un adaptador LoRA de estilo para el modelo de difusion Z-Image, desarrollado por The Brihaspati Infotech (Tbi-development). Su funcion es convertir cualquier prompt de texto a imagen en una estampa japonesa de estilo ukiyo-e, la tradicion de grabado en madera de los periodos Edo y Meiji: contornos finos de bloque clave, color plano, pigmentos naturales desvaidos sobre papel calido, degradados en cielo y mar, y lluvia, nieve y olas estilizadas.

El adaptador se entrena exclusivamente con estampas de dominio publico (CC0) procedentes de museos, lo que permite liberarlo bajo licencia Apache-2.0 y hacerlo apto para uso comercial. Es un adaptador ligero de aproximadamente 70 MB que se aplica sobre el modelo base Tongyi-MAI/Z-Image sin necesidad de reentrenar ni sustituir los pesos originales.

Su relevancia actual reside en que demuestra que un LoRA de estilo pequeno y con datos limpios puede mejorar de forma medible el ajuste estilistico (0,787 a 0,814 en similitud CLIP con estampas reales) sin degradar el seguimiento del prompt (28,74 a 29,19 de CLIP score), manteniendo ademas la capacidad de aplicar el estilo a sujetos modernos como trenes bala o calles de Tokio con neon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Z-Image |
| Parametros totales | no disponible (adaptador de ~70 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de estilo que se acopla al modelo base Z-Image (Tongyi-MAI), un modelo de difusion texto-a-imagen. El LoRA introduce matrices de bajo rango en las capas del modelo base para desplazar su distribucion de salida hacia el estilo ukiyo-e, sin modificar los pesos originales. El repositorio ocupa 0,1 GB y el adaptador pesa aproximadamente 70 MB.

El entrenamiento se realizo exclusivamente con estampas japonesas de dominio publico (CC0) de museos, fechadas entre mediados del siglo XVIII y la decada de 1890. El adaptador se entreno a 512 px y funciona a 1.024 px y en formato retrato. La model card no detalla el numero de pasos, el rango del LoRA, la tasa de aprendizaje ni la composicion exacta del dataset; esos datos figuran como no disponibles. No se menciona uso de RLHF ni DPO, algo esperable en un adaptador de estilo de difusion.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica de grabado japones ukiyo-e (periodos Edo y Meiji).
- Aplicacion del estilo a sujetos historicos (actores kabuki, samurais, puentes, grullas) y a sujetos modernos (trenes bala, calles de Tokio con neon, ingenieros de software, astronautas).
- Preservacion del seguimiento del prompt: el CLIP score se mantiene practicamente igual al del modelo base.
- Soporte de formatos cuadrado (1.024 x 1.024) y retrato (832 x 1.216).
- Generacion de variaciones nuevas a partir del estilo aprendido, no copias de las estampas de entrenamiento.
- No dispone de tool calling, capacidades de agente, vision de entrada ni audio: es un adaptador puramente generativo de imagen.

## Casos de uso

- Ilustracion editorial y portadas: aplicar el estilo ukiyo-e a articulos sobre Japon, historia o cultura pop para obtener portadas coherentes con una tematica concreta, usando la frase de activacion seguida del sujeto deseado.
- Diseno de producto y merchandising: generar estampas para camisetas, posteres o laminas con licencia Apache-2.0, lo que permite su comercializacion sin restricciones de atribucion adicionales.
- Contenido cultural y divulgativo: crear ilustraciones para museos, exposiciones o materiales educativos sobre el grabado japones, partiendo de un estilo medido contra estampas reales (0,814 de similitud CLIP).
- Prototipado rapido de conceptos visuales: explorar variaciones de una escena (por ejemplo, un samurai bajo cerezos en flor) con dos semillas y distintos prompts para elegir una direccion artistica antes de encargar una ilustracion final.
- Fusion de tradicion y modernidad: generar imagenes que mezclan elementos contemporaneos (trenes, tecnologia, vida urbana) con la estetica del grabado, utiles en campanas de marketing o contenido para redes.
- Investigacion en estilizacion con difusion: servir como referencia reproducible para estudiar como un LoRA pequeno y con datos CC0 afecta al ajuste estilistico y al seguimiento del prompt, gracias a sus metricas declaradas y a su licencia abierta.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Modelo base Z-Image | Con LoRA TBI Ukiyo-e | Referencia (estampas reales) |
|---|---|---|---|
| Similitud de estilo (CLIP ViT-L/14, coseno) | 0,787 | 0,814 | 0,895 |
| CLIP score de ajuste al prompt (ViT-L/14) | 28,74 | 29,19 | no disponible |

El conjunto de evaluacion es "TBI ukiyo-e style test" (12 prompts x 2 semillas). Segun la model card, la imagen con LoRA fue mas cercana al estilo real en 17 de 24 comparaciones lado a lado, incluidas 7 de 8 con sujetos modernos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un adaptador de ~70 MB sobre Z-Image, el requisito dominante es el del modelo base, no el del LoRA.
- GPU recomendadas: no disponible en la informacion proporcionada; depende del modelo base Z-Image.
- Cabe en GPU de consumo: no confirmado; la model card solo indica que el adaptador es ligero (70 MB) y que funciona a 1.024 px.
- Opciones de despliegue: libreria diffusers (pipeline text-to-image); existe una demo en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles. Los ejemplos se generaron con 50 pasos y guidance 4.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TBI Ukiyo-e (Z-Image LoRA) | LoRA de estilo sobre difusion | ~70 MB (adaptador) | no aplica | Similitud estilo 0,814; CLIP 29,19 | Apache-2.0 | Hugging Face |
| Z-Image (base) | Modelo de difusion texto-a-imagen | no disponible | no aplica | Similitud estilo 0,787; CLIP 28,74 | no disponible en la informacion | Hugging Face (Tongyi-MAI) |
| Otros LoRA de estilo ukiyo-e | Adaptadores de estilo | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa con otros adaptadores de estilo.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false`).
- El adaptador se entreno a 512 px; su comportamiento a resoluciones muy superiores a 1.024 px no esta documentado.
- La model card no detalla el dataset exacto, el rango del LoRA ni los hiperparametros, lo que dificulta la reproducibilidad.
- No se documentan sesgos especificos; al entrenarse solo con estampas historicas japonesas, el estilo puede arrastrar convenciones de representacion de la epoca.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o arquitectonicos incorrectos, especialmente en sujetos modernos forzados al estilo historico.
- Idiomas soportados no documentados; los ejemplos usan prompts en ingles.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar por separado la licencia del modelo base Z-Image antes de desplegar en produccion.
- El autor indica que las salidas mas cercanas a una estampa de entrenamiento comparten sujeto pero no composicion; aun asi, conviene revisar posibles similitudes en usos comerciales sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tbi-development/tbi-ukiyoe-z-image-lora
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Tbi-development/tbi-ukiyoe
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Web del autor (The Brihaspati Infotech): https://www.brihaspatitech.com/
