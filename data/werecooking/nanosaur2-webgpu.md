# WeReCooking/Nanosaur2-WebGPU

## Resumen

Nanosaur2-WebGPU es un repositorio de distribucion que empaqueta todos los ficheros necesarios para ejecutar el modelo de generacion de imagenes Nanosaur2-670M directamente en el navegador mediante WebGPU. El modelo original, desarrollado por well9472 bajo licencia MIT, es un transformer de difusion (DiT) de 670 millones de parametros que emplea un codificador de texto Gemma3-270M como condicionamiento. El repositorio lo mantiene WeReCooking y su funcion principal es desacoplar la demo web de cualquier repositorio upstream que pueda desaparecer, algo especialmente relevante dado que el repositorio original de well9472 fue retirado.

La propuesta tecnica se apoya en dos variantes del DiT: una version estandar y una version destilada de 4 pasos (DMAD) que reduce drasticamente el coste de inferencia, ambas en bf16 y en una cuantizacion int8 de las capas lineales de atencion y MLP. A esto se suman dos decodificadores VAE: el original y el de un fine-tune GAN (levzalt/Nanosaur2-GAN-VAE). El conjunto ocupa 4,8 GB en el repositorio y esta pensado para ejecutarse sin GPU dedicada, aprovechando la aceleracion WebGPU del navegador.

Su relevancia actual reside en dos frentes: por un lado, demuestra que la generacion de imagenes con difusion puede ejecutarse en el cliente sin backend, lo que habilita aplicaciones de privacidad por diseno; por otro, la cuantizacion int8 con la tecnica ConvRot y la destilacion a 4 pasos muestran una ruta viable para reducir el coste computacional de modelos de difusion de tamano medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con codificador de texto Gemma3-270M y VAE |
| Parametros totales | 670M (DiT) + 270M (codificador de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8 (lineales de atencion y MLP, tecnica ConvRot) |
| Idiomas soportados | no disponible (condicionamiento via Gemma3-270M) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16 e int8) |

## Arquitectura y entrenamiento

El modelo base Nanosaur2-670M es un diffusion transformer (DiT) de 670 millones de parametros condicionado por texto. El codificador de texto es Gemma3-270M, un modelo de la familia Gemma 3 de Google, lo que sugiere un pipeline de generacion texto-a-imagen con embeddings de texto inyectados en el DiT. El decodificador de imagenes es un VAE, del que este repositorio incluye unicamente la mitad decodificadora (claves `decoder.*`, `latent_mean`, `latent_std`), suficiente para la inferencia.

La innovacion principal del repositorio es la variante destilada de 4 pasos (DMAD), que reduce el numero de evaluaciones del DiT necesarias para generar una imagen frente al muestreo estandar. Ademas, se ofrece una version int8 en la que las capas lineales de atencion y MLP se cuantizan con la tecnica ConvRot, mientras que 139 tensores del DiT permanecen en bf16 y son identicos bit a bit a los ficheros bf16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Inferencia en navegador mediante WebGPU, sin backend ni GPU dedicada.
- Dos modos de muestreo: DiT estandar (mayor calidad, mas pasos) y DiT destilado de 4 pasos (menor latencia).
- Dos decodificadores VAE alternativos: el original y un fine-tune GAN, que puede ofrecer distinta fidelidad o nitidez.
- Cuantizacion int8 de lineales para reducir el uso de memoria y ancho de banda en el cliente.
- Condicionamiento de texto multilingue potencial a traves de Gemma3-270M (no confirmado en la model card).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo es exclusivamente generativo de imagenes.

## Casos de uso

- Generacion de imagenes en el navegador sin backend: la demo WebGPU descarga los pesos y ejecuta el DiT en el cliente, lo que permite ofrecer generacion de imagenes en sitios estaticos o aplicaciones de escritorio Electron sin infraestructura de servidor.
- Aplicaciones con privacidad por diseno: al no enviar el prompt a un servidor, el modelo es adecuado para herramientas creativas donde el texto del usuario no debe salir del dispositivo.
- Prototipado rapido de interfaces creativas: la variante destilada de 4 pasos permite iterar sobre prompts con latencia baja, util para demos interactivas y talleres.
- Educacion y divulgacion: el repositorio autocontenido con pesos y sumas SHA256 facilita reproducir el pipeline completo en cursos sobre difusion y WebGPU.
- Investigacion sobre cuantizacion: la comparacion entre bf16 e int8 con ConvRot, manteniendo 139 tensores en bf16, sirve como caso de estudio de cuantizacion mixta en modelos de difusion.
- Evaluacion de decodificadores VAE: la inclusion del VAE original y del fine-tune GAN permite comparar calidad visual y fidelidad de reconstruccion en el mismo pipeline.
- Archivado y preservacion: al ser copias byte-identicas de los espejos publicos, el repositorio actua como archivo de un modelo cuyo upstream original fue retirado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio esta disenado para ejecucion en navegador via WebGPU, por lo que el limite practico es la memoria de la GPU del cliente.
- El DiT de 670M en bf16 ocupa aproximadamente 1,3 GB solo en pesos; la variante int8 reduce las lineales de atencion y MLP a la mitad, aunque 139 tensores permanecen en bf16. El codificador de texto Gemma3-270M anade aproximadamente 0,5 GB en bf16.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable (por ejemplo, integradas recientes de Intel/AMD y dedicadas NVIDIA/AMD). No se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo con soporte WebGPU; el modo int8 y la destilacion a 4 pasos estan pensados precisamente para ese escenario.
- Opciones de despliegue: navegador con WebGPU (demo oficial), y potencialmente llama.cpp/Ollama no aplican por ser un modelo de difusion; vLLM y TGI no estan orientados a difusion. El motor web es el de sm079/nanosaur2-web.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio original del modelo (well9472/Nanosaur2-670M) fue retirado; este repositorio depende de espejos y copias, lo que puede afectar a la trazabilidad y al soporte a largo plazo.
- No se documentan sesgos conocidos, pero al ser un modelo de difusion condicionado por texto, hereda los sesgos del dataset de entrenamiento y del codificador Gemma3-270M, no disponibles en la informacion.
- Riesgo de alucinacion visual: como todo modelo generativo de imagenes, puede producir contenido incoherente, artefactos o representaciones inexactas, especialmente en la variante de 4 pasos.
- La cuantizacion int8 puede degradar la calidad de imagen frente a bf16; no se aportan metricas comparativas.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento del codificador de texto en castellano.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda verificar las licencias de los componentes derivados (Gemma3-270M y el VAE GAN) antes de un despliegue en produccion.
- El modelo esta pensado para inferencia en navegador; no se documentan requisitos de servidor ni soporte para pipelines de difusion en backend.
- No se dispone de informacion sobre el proceso de entrenamiento, datos ni evaluaciones, lo que limita la evaluacion rigurosa de su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WeReCooking/Nanosaur2-WebGPU
- Demo WebGPU: https://huggingface.co/spaces/WeReCooking/Nanosaur2-WebGPU
- Modelo base: https://huggingface.co/well9472/Nanosaur2-670M (retirado)
- Espejo: https://huggingface.co/huangdffs/Nanosaur2-670M
- Construcciones int8 y motor web: https://huggingface.co/sm079/nanosaur2-web
- VAE GAN: https://huggingface.co/levzalt/Nanosaur2-GAN-VAE
- Autor del modelo: https://huggingface.co/well9472
