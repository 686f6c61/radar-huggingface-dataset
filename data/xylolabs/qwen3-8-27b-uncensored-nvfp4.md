# Xylolabs/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Xylolabs/Qwen3.8-27B-Uncensored-NVFP4 es una cuantizacion en NVFP4 (FP4 de NVIDIA, 4 bits, empaquetada con la herramienta ModelOpt) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Xylolabs. El modelo base pertenece a la familia Qwen3.8 y esta orientado a tareas de vision-lenguaje (pipeline image-text-to-text, arquitectura Qwen3.5). Sobre esa base se ha aplicado un proceso de "abliteration" o "uncensoring", que elimina o atenua los mecanismos de rechazo aprendidos en el ajuste de alineamiento.

El modelo declara 27B de parametros en su nombre (el recuento de parametros de la plataforma figura como no verificado, por lo que no debe inferirse tamano de pesos ni VRAM a partir de el) y se distribuye en formato safetensors, con un tamano de repositorio de 20,6 GB coherente con pesos de 4-8 bits. El contexto, los datos de entrenamiento y los benchmarks no estan documentados en la informacion disponible.

Su relevancia radica en tres factores: cuantizacion de baja precision orientada a inferencia en GPUs Blackwell de NVIDIA (NVFP4), capacidad multimodal, y un desalineamiento deliberado que lo hace util como base para casos de uso en los que los filtros de rechazo son contraproducentes (investigacion de seguridad, red teaming, generacion creativa sin restricciones). El acceso esta restringido (gated) en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3.5 (familia Qwen3.8); detalles internos no disponibles |
| Parametros totales | 27B segun el nombre del modelo; recuento de parametros no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 empaquetado con NVIDIA ModelOpt); el repositorio figura como "8-bit" en los metadatos |
| Idiomas soportados | en (ingles), ko (coreano); el nombre del modelo y la etiqueta base_model remiten a la familia Qwen, que habitualmente es multilingue, pero los idiomas declarados en la ficha son solo ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados en NVFP4) |

Otros datos de la ficha: libreria transformers, pipeline image-text-to-text, tags "quantized", "abliterated", "uncensored", "fp4", "nvfp4", "endpoints_compatible", region us, 421 descargas, 0 likes, creado el 2026-12-11 y actualizado el 2027-01-01.

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de Qwen/Qwen3.8-27B, con arquitectura de la familia Qwen3.5 y pipeline image-text-to-text, es decir, es un modelo multimodal que acepta imagenes y texto y genera texto. Sobre los pesos originales se ha aplicado una cuantizacion NVFP4 (FP4 de 4 bits empaquetado, generado con NVIDIA ModelOpt), una precision pensada para acelerar la inferencia en GPUs NVIDIA con Tensor Cores FP4 (serie Blackwell). Adicionalmente, se ha aplicado la etiqueta "abliterated"/"uncensored", lo que indica una modificacion de los pesos o de la direccion de rechazo para reducir las negativas del modelo a peticiones sensibles; el metodo exacto no se documenta.

No hay informacion publicada en esta ficha sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO o procesos posteriores de cuantizacion (QAT), ni sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Procesamiento multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Cuantizacion NVFP4: inferencia de 4 bits empaquetada orientada a GPUs NVIDIA Blackwell.
- Desalineamiento ("abliterated", "uncensored"): reduccion deliberada de los rechazos del modelo a peticiones que el modelo base rechazaria.
- Idiomas declarados: ingles y coreano.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere despliegue mediante APIs gestionadas.
- No hay informacion disponible sobre razonamiento explicito, modo thinking, tool calling, function calling, uso de agentes, matematica, codigo ni capacidades de audio.

## Casos de uso

- Investigacion de seguridad y red teaming: el modelo sirve para generar intentos adversarios y evaluar filtros de otros sistemas sin que el propio modelo bloquee las peticiones, gracias a su desalineamiento.
- Generacion creativa sin restricciones: escritura de ficcion con tematicas sensibles o debates abiertos, donde los refusals del modelo base interrumpen el flujo creativo.
- Analisis de imagenes en entornos de investigacion: al ser image-text-to-text, permite describir, clasificar o extraer informacion de imagenes en pipelines internos donde la cuantizacion NVFP4 reduce el coste de inferencia.
- Evaluacion comparativa de cuantizacion: sirve para medir la degradacion de calidad al pasar el modelo base a NVFP4 frente a versiones en BF16 o INT8, util para equipos que estudian el impacto de la cuantizacion de 4 bits.
- Despliegue de bajo coste en GPUs Blackwell: para prototipos que quieren servirse con la menor huella de memoria posible a traves de endpoints compatibles o vLLM con soporte NVFP4.
- Prototipado conversacional en ingles y coreano: para equipos que trabajan con usuarios en esos idiomas y necesitan un modelo multimodal conversacional de 27B en cuantizacion ligera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 20,6 GB; con pesos NVFP4 y overhead de ejecucion, se puede estimar una huella en torno a 20-30 GB, aunque la cifra exacta no esta documentada.
- GPU recomendadas: GPUs NVIDIA con soporte de Tensor Cores FP4 (serie Blackwell) para aprovechar NVFP4; no se documentan requisitos oficiales. La cuantizacion NVFP4 puede no ser ejecutable de forma nativa en GPUs Ampere o Ada sin emulacion o conversion.
- GPU de consumo: no cabe con comodidad en GPUs consumer de 16-24 GB si se requieren ~20-30 GB; podria caber en una RTX 3090/4090 de 24 GB con margen reducido y requisitos de contexto muy limitados, y probablemente no en tarjetas de 16 GB.
- Opciones de despliegue: libreria transformers; tag "endpoints_compatible" indica compatibilidad con endpoints gestionados. No hay confirmacion en la informacion disponible de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-NVFP4 | 27B (no verificado) | no disponible | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible | Apache 2.0 (segun el modelo base) | Publico en Hugging Face, sujeto a condiciones del autor |
| Otras cuantizaciones de Qwen3.8-27B (p. ej. GGUF o INT8) | 27B | no disponible | no disponible | Apache 2.0 | No disponibles en esta informacion |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta "uncensored" implica que el modelo puede generar contenido sensible, ofensivo o inseguro; no es adecuado para aplicaciones de cara al publico sin una capa de moderacion adicional.
- Riesgo de alucinacion: no documentado, pero al ser una cuantizacion de 4 bits puede presentar degradacion de calidad frente al modelo base.
- Soporte linguistico limitado a ingles y coreano segun la ficha, a pesar de que la familia Qwen suele ser multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el desalineamiento y los contenidos generados pueden incumplir politicas de plataformas o requisitos regulatorios; revisar la responsabilidad legal del despliegue.
- Acceso restringido (gated): requiere solicitar y aceptar condiciones en Hugging Face antes de descargar; no es de acceso libre.
- La cuantizacion NVFP4 depende de hardware NVIDIA Blackwell para funcionar de forma nativa; en otras GPUs puede no ejecutarse o degradarse.
- No hay informacion sobre sesgos conocidos, longitud de contexto ni calidad de cuantizacion.
- El recuento de parametros no esta verificado por la plataforma; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
