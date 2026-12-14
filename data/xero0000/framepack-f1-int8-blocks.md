# xero0000/framepack-f1-int8-blocks

## Resumen

FramePack-F1 int8 block pack es una cuantizacion del transformer de video imagen-a-video FramePack-F1, un finetune de HunyuanVideo desarrollado por Tencent y adaptado por lllyasviel. El autor de esta ficha tecnica, xero0000, ha aplicado cuantizacion simetrica int8 con grupos de 32 a las matrices del transformer, manteniendo sesgos y normalizaciones en bf16, sin reentrenar ningun componente. El objetivo es reducir el peso del transformer para permitir su ejecucion en GPUs de consumo mediante streaming de bloques.

El artefacto publicado contiene unicamente el transformer cuantizado, empaquetado como 67 bloques contiguos en un fichero `experts.bin` de 12,7 GiB. El resto de componentes del pipeline original (encoder de texto Llama, CLIP, SigLIP y VAE de Hunyuan) se mantienen en sus checkpoints originales. El runtime necesario para hacer streaming de estos bloques es un proyecto separado del mismo autor.

La relevancia de esta publicacion es practica: demuestra que un modelo de generacion de video de gran tamano puede ejecutarse en una GPU de 10 GB como la RTX 3080, con un coste medido de 7,3 s por paso completo a 640x608 y 81 s por seccion de 25 pasos usando TeaCache a 0,15. La licencia heredada de Hunyuan impone restricciones geograficas severas que condicionan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (FramePack, finetune de HunyuanVideo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 simetrico, grupo 32 (matrices); bf16 en sesgos y normas |
| Idiomas soportados | no disponible |
| Licencia | other (Tencent Hunyuan Community License) |
| Formato de pesos | binario propietario (`experts.bin`, 67 bloques contiguos) para runtime de streaming |

## Arquitectura y entrenamiento

El modelo base es FramePack_F1_I2V_HY_20250503, un finetune de Tencent HunyuanVideo realizado por lllyasviel. HunyuanVideo es un transformer de difusion para generacion de video con arquitectura de atencion completa sobre tokens espacio-temporales. FramePack introduce una formulacion de empaquetado de frames que permite generar clips largos con contexto comprimido, orientada a generacion imagen-a-video. Esta publicacion no entrena ni ajusta el modelo: solo cuantiza las matrices del transformer a int8 simetrico con tamano de grupo 32, dejando sesgos y capas de normalizacion en bf16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO. El autor indica explicitamente que "nothing was retrained". La innovacion tecnica de este artefacto es el empaquetado por bloques: cada uno de los 67 bloques del transformer ocupa una region contigua de `experts.bin`, lo que permite al runtime cargar y descargar bloques bajo demanda desde disco o memoria, habilitando inferencia en GPUs con VRAM insuficiente para el modelo completo. El uso de TeaCache con umbral 0,15 permite saltar pasos de denoising con impacto controlado en calidad.

## Capacidades

- Generacion de video imagen-a-video: produce clips a partir de una imagen inicial y una descripcion textual.
- Generacion de clips de 5 segundos: el autor indica que un clip de 5 s equivale a 4 secciones de 25 pasos.
- Resolucion de trabajo verificada: 640x608 en RTX 3080 10 GB.
- Aceleracion mediante TeaCache: con umbral 0,15, una seccion de 25 pasos se reduce a 11 pasos completos y 14 saltos.
- Streaming de bloques del transformer: permite ejecucion con VRAM limitada cargando bloques bajo demanda.
- No soporta tool calling ni function calling: es un modelo de difusion de video, no un LLM.
- No soporta agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de modo thinking, vision general ni audio; su unica modalidad de salida es video.

## Casos de uso

- Prototipado de video generativo en hardware de consumo: un desarrollador con una RTX 3080 de 10 GB puede generar clips de 5 segundos a 640x608 usando el runtime de streaming, sin necesidad de alquilar GPUs de datacenter. El coste medido de 81 s por seccion hace viable la iteracion sobre prompts e imagenes semilla.
- Animacion de imagenes fijas para previsualizacion: dado que es un modelo imagen-a-video, se puede usar para animar storyboards o ilustraciones y evaluar el movimiento antes de producir con modelos de mayor calidad.
- Generacion de clips cortos para redes sociales: clips de 5 segundos a resolucion moderada encajan con formatos de video corto; el pipeline completo se ejecutaria en una estacion de trabajo con una sola GPU.
- Investigacion sobre cuantizacion de modelos de difusion: el empaquetado por bloques y la cuantizacion int8 grupo 32 sirven como caso de estudio reproducible para medir la perdida de calidad frente al modelo en bf16.
- Desarrollo de runtimes de streaming de pesos: el fichero `experts.bin` y el runtime asociado permiten experimentar con estrategias de carga por bloques, prefetching y gestion de memoria en inferencia de difusion.
- Educacion y demostraciones: al caber en una GPU de consumo, permite montar demos locales de generacion de video sin depender de servicios en la nube, util para talleres y docencia.
- Evaluacion comparativa de aceleradores: TeaCache a 0,15 con 11 pasos completos y 14 saltos ofrece un punto de partida medido para comparar tecnicas de aceleracion de sampling en difusion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FVD, VBench, CLIP score, etc.) en la informacion disponible. El autor solo proporciona metricas de latencia en hardware concreto:

| Metrica | Valor |
|---|---|
| GPU de referencia | RTX 3080 10 GB |
| Resolucion | 640x608 |
| Tiempo por paso completo | 7,3 s |
| Seccion de 25 pasos con TeaCache 0,15 | 81 s (11 pasos completos, 14 saltos) |
| Duracion de clip | 5 s = 4 secciones |
| Tamano del transformer cuantizado | 12,7 GiB (67 bloques) |
| Tamano del repo | 13,7 GB |

## Requisitos de hardware

- VRAM estimada: el transformer cuantizado pesa 12,7 GiB, por lo que no cabe completo en GPUs de 10 GB; el runtime de streaming carga bloques bajo demanda y permite ejecutarlo en una RTX 3080 de 10 GB.
- GPU verificada por el autor: RTX 3080 10 GB, con 7,3 s por paso completo a 640x608.
- GPUs recomendadas: RTX 3080/3090, RTX 4070/4080/4090 para uso en consumo; A100 o H100 si se quiere cargar el transformer completo sin streaming y reducir latencia.
- Cabe en GPU de consumo: si, al menos en RTX 3080 10 GB mediante streaming de bloques.
- Opciones de despliegue: el runtime propietario `xero00000/framepack-f1-block-stream`; la libreria declarada es diffusers, aunque el formato `experts.bin` no es un checkpoint estandar de diffusers y requiere el runtime especifico. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion de video).
- Latencia y throughput: 81 s por seccion de 25 pasos con TeaCache 0,15; un clip de 5 s requiere 4 secciones, lo que implica aproximadamente 5,4 minutos por clip en RTX 3080.
- Componentes adicionales: el encoder de texto Llama, CLIP, SigLIP y el VAE de Hunyuan se cargan desde los checkpoints originales y consumen VRAM adicional no cuantificada en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FramePack-F1 int8 block pack | no disponible | no disponible | int8 grupo 32 | Hunyuan Community License (excluye UE, Reino Unido y Corea del Sur) | Hugging Face, runtime separado |
| lllyasviel/FramePack_F1_I2V_HY_20250503 | no disponible | no disponible | bf16 original | Hunyuan Community License | Hugging Face |
| HunyuanVideo (Tencent) | no disponible | no disponible | bf16 y variantes de la comunidad | Hunyuan Community License | Hugging Face y repositorio oficial |

No se dispone de datos de rendimiento comparativo (calidad de video, FVD, VBench) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: la Tencent Hunyuan Community License no se aplica en la Union Europea, el Reino Unido ni Corea del Sur. Esto impide su uso legal en esos territorios, incluido Espana, lo que es un caveat critico para cualquier despliegue comercial o de investigacion en la UE.
- Restricciones adicionales de la licencia Hunyuan: se desconoce en la informacion disponible el detalle sobre umbrales de usuarios mensuales, atribucion requerida y usos prohibidos; debe revisarse el fichero `LICENSE` y `NOTICE` incluidos en el repo.
- El artefacto contiene solo el transformer: sin el encoder de texto, CLIP, SigLIP y VAE originales no es funcional.
- Dependencia de un runtime no estandar: el formato `experts.bin` requiere el proyecto `framepack-f1-block-stream`, lo que limita la portabilidad frente a checkpoints diffusers convencionales.
- Cuantizacion int8 sin evaluacion de calidad publicada: no hay datos que cuantifiquen la perdida de fidelidad visual respecto al modelo en bf16.
- Riesgo de artefactos y alucinacion visual: como todo modelo de difusion de video, puede generar movimiento incoherente, deformaciones y contenido no solicitado; no se documentan mitigaciones.
- Sesgos: no disponibles en la informacion proporcionada; el modelo base hereda los sesgos de los datos de entrenamiento de HunyuanVideo y del finetune de FramePack.
- Idiomas: no se especifica que idiomas acepta el encoder de texto Llama; no hay garantia de soporte para castellano.
- Contexto: no se documenta la longitud de contexto temporal ni el numero maximo de frames por seccion mas alla del ejemplo de 5 segundos en 4 secciones.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xero0000/framepack-f1-int8-blocks
- Modelo base: https://huggingface.co/lllyasviel/FramePack_F1_I2V_HY_20250503
- Runtime de streaming de bloques: https://github.com/xero00000/framepack-f1-block-stream
