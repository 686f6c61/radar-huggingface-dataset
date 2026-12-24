# optimainetwork/OptimAI-Image-Edge

## Resumen

OptimAI Image Edge es un modelo de generacion de imagenes texto-a-imagen (text-to-image) desarrollado por OptimAI, derivado mediante fine-tuning de lox9973/MiniT2I-B-16-MF-compact. Su proposito es ejecutar generacion de imagenes de 512 × 512 en cuatro pasos directamente en el navegador o en dispositivos de borde (edge), sin servidor, mediante un unico grafo ONNX de 316 MB que aprovecha WebGPU a traves de onnxruntime-web.

El modelo esta disenado para creadores y aplicaciones que requieren inferencia local u offline, priorizando el tamano reducido y la portabilidad sobre la calidad maxima. Su relevancia actual radica en que demuestra que la generacion de imagenes texto-a-imagen puede ejecutarse de forma completamente cliente-side en un navegador de escritorio, con un peso de 0,3 GB en el repositorio y sin dependencia de infraestructura de servidor.

Es un modelo solo en ingles, con salida fija de 512 × 512 y licencia MIT que permite uso comercial. Las mediciones publicadas por el autor indican una mejora en preferencia automatica (HPS v2.1) respecto a su modelo base, con un tiempo de generacion de aproximadamente 1,3 segundos de dibujo en un Apple M1 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen basado en MiniT2I (base: lox9973/MiniT2I-B-16-MF-compact), exportado como grafo ONNX unico |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto truncada a 256 tokens: input_ids de 1 × 256) |
| Tipos de cuantizacion | no disponible (los archivos ONNX se distribuyen en un unico grafo; el modelo base del que deriva tiene variantes de 8 bits en el ecosistema MiniT2I) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (minit2i.onnx con pesos externos en minit2i.onnx.data); compatible con onnxruntime-web (WebGPU) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo base lox9973/MiniT2I-B-16-MF-compact, que a su vez deriva de MiniT2I (obra de Xianbang Wang, Hanhong Zhao, Yiyang Lu, Kangyang Zhou, Linrui Ma y Kaiming He). Segun los creditos de la model card, el ecosistema base integra componentes de FLAN-T5 (Google), Z-Image-Turbo (Tongyi-MAI) y el conjunto de datos PD12M (Spawning). La inferencia se realiza en cuatro pasos de difusion, con un grafo ONNX unico que acepta tokens de texto (input_ids y attention_mask de longitud 256), un tensor de ruido de forma 1 × 3 × 512 × 512 con desviacion 2, y produce una imagen de 1 × 3 × 512 × 512 en formato float32 con valores de -1 a 1.

El autor declara un fine-tune sobre el modelo base, pero no se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que el modelo fue evaluado sobre 343 prompts no vistos en entrenamiento. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de lo indicado en el ecosistema base.

## Capacidades

- Generacion de imagenes texto-a-imagen de 512 × 512 a partir de prompts en ingles, en cuatro pasos.
- Ejecucion on-device en navegador mediante WebGPU y onnxruntime-web, sin servidor.
- Inferencia en CPU mediante onnxruntime, numpy y pillow (aproximadamente medio minuto por imagen en un portatil).
- Compatibilidad como reemplazo directo (drop-in replacement) de los archivos webgpu-int8 de MiniT2I de cfahlgren1: mismos nombres, entradas y salida.
- Estilos ilustrativos: acuarela, posters planos, renders 3D.
- Generacion de ideas iniciales para producto, comida, paisajes e interiores.
- Capacidad de operar offline o manteniendo las peticiones en el dispositivo del usuario.

## Casos de uso

- Aplicaciones web que requieren generacion de imagenes sin backend: el modelo expone un grafo ONNX unico con entradas input_ids, attention_mask y noise, y salida image, integrable en onnxruntime-web con WebGPU para dibujar imagenes de 512 × 512 en el navegador del usuario.
- Herramientas de diseno offline: aplicaciones de escritorio o portatiles sin conexion pueden generar bocetos de producto, comida, paisajes e interiores ejecutando el modelo en CPU con onnxruntime (aproximadamente medio minuto por imagen) o en GPU con WebGPU.
- Generacion de imagenes para redes sociales, presentaciones y mood boards: util para crear imagenes y texturas de forma rapida y local en aplicaciones de productividad que no pueden enviar datos a un servidor por motivos de privacidad.
- Prototipado de estilos ilustrativos: el modelo soporta estilos de acuarela, posters planos y renders 3D, adecuado para generar variaciones de concepto a partir de prompts en ingles.
- Reemplazo directo en pipelines existentes de MiniT2I webgpu-int8: al compartir nombres, entradas y salida con los archivos de cfahlgren1, puede sustituir ese modelo sin cambios en el codigo de integracion.
- Aplicaciones de privacidad estricta: al ejecutarse en el dispositivo del usuario y no requerir servidor, resulta adecuado para escenarios donde las peticiones de generacion no deben salir del cliente.
- Evaluacion de inferencia edge con WebGPU: util como referencia para desarrolladores que quieren medir latencia (aproximadamente 4 segundos la primera imagen y 1,3 segundos de dibujo en un Apple M1 Pro) y consumo de memoria (hasta 1,1 GB) en navegador de escritorio.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| HPS v2.1 (preferencia automatica) | Elegido para 86 de 100 | Frente al modelo base, 343 prompts no vistos y mismo ruido |
| SigLIP 2 (seguimiento del texto) | Elegido para 58 de 100 | Frente al modelo base, 343 prompts no vistos y mismo ruido |
| Tiempo de generacion en navegador | Aproximadamente 4 s la primera imagen; 1,3 s de dibujo | Apple M1 Pro, navegador de escritorio |
| Memoria de pagina | Hasta aproximadamente 1,1 GB | Apple M1 Pro, navegador de escritorio |
| Generacion en CPU | Aproximadamente medio minuto por imagen | Portatil, onnxruntime + numpy + pillow |

No se han publicado resultados de benchmarks en la informacion disponible en formato MMLU, HumanEval o GSM8K (no aplican a este tipo de modelo). Las cifras anteriores son medidas automaticas del autor y no un estudio con personas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo ocupa 316 MB de pesos y hasta aproximadamente 1,1 GB de memoria de pagina en navegador de escritorio segun la medicion del autor.
- GPU recomendadas: WebGPU en navegador de escritorio (medido en Apple M1 Pro); no se han medido otros equipos.
- Uso en GPU de consumo: no se han publicado mediciones por modelo; el autor indica que no se ha medido en telefonos. En CPU funciona en portatiles de forma lenta (aproximadamente medio minuto por imagen).
- Opciones de despliegue: onnxruntime-web con WebGPU (navegador), onnxruntime con numpy y pillow en Python; los archivos se descargan con hf download.
- Latencia y throughput estimados: aproximadamente 4 segundos la primera imagen y 1,3 segundos de dibujo en un Apple M1 Pro en navegador de escritorio; en CPU, aproximadamente medio minuto por imagen.
- Requiere pasar los pesos externos como externalData (minit2i.onnx.data) para cargar el grafo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OptimAI-Image-Edge | no disponible | Texto en ingles, input_ids de 256 tokens, salida 512 × 512 | HPS v2.1: 86 de 100 frente a su base; SigLIP 2: 58 de 100 | MIT | Hugging Face (onnx, 0,3 GB) |
| MiniT2I-B-16-MF-compact (lox9973) | no disponible | no disponible | Linea base de la comparativa realizada por el autor | no disponible en la ficha | Hugging Face |
| MiniT2I-B-16-MF-compact-webgpu-int8 (cfahlgren1) | no disponible | Mismas entradas y salida que OptimAI Image Edge | no disponible | no disponible en la ficha | Hugging Face |

No se han publicado datos detallados de otros modelos comparables en la informacion disponible. La comparativa directa con el modelo base solo reporta los dos indicadores automaticos HPS v2.1 y SigLIP 2, sin cifras de parametros.

## Limitaciones y advertencias

- No puede deletrear: las letras en carteles, etiquetas y posters aparecen inventadas.
- Fallos frecuentes en manos, rostros en la distancia, conteo y relaciones espaciales del tipo "a la izquierda de" o "detras de".
- Solo funciona en ingles; la salida es siempre de 512 × 512.
- Puede reproducir sesgos presentes en las imagenes web con las que se entreno su modelo base.
- No incorpora filtro de seguridad: el autor advierte de que hay que anadir uno propio antes de ofrecerlo a terceros.
- El autor pide no usarlo para enganar, ni para generar imagenes sexuales o degradantes de personas reales, ni para presentar sus imagenes como eventos reales.
- Las metricas de rendimiento se basan en evaluaciones automaticas sobre 343 prompts, no en estudios con personas.
- No se ha medido en telefonos.
- La arquitectura, el numero de parametros y los detalles de entrenamiento no estan disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/optimainetwork/OptimAI-Image-Edge
- Modelo base: https://huggingface.co/lox9973/MiniT2I-B-16-MF-compact
- Archivos webgpu-int8 de MiniT2I (referencia de compatibilidad): https://huggingface.co/cfahlgren1/MiniT2I-B-16-MF-compact-webgpu-int8
- Sitio del autor: https://optimai.studio
- Paquete onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Licencia MIT del modelo: https://huggingface.co/optimainetwork/OptimAI-Image-Edge/blob/main/LICENSE
- Creditos y NOTICE: https://huggingface.co/optimainetwork/OptimAI-Image-Edge/blob/main/NOTICE.txt
