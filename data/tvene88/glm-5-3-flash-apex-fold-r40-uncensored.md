# Tvene88/GLM-5.3-Flash-APEX-FOLD-R40-Uncensored

## Resumen

GLM-5.3-Flash-APEX-FOLD-R40-Uncensored es una compilación cuantizada y modificada del modelo GLM-5.3-Flash de Z.ai, publicada por el usuario Tvene88. Se trata de una variante "abliterated" (sin mecanismos de rechazo) derivada del checkpoint FP8 de DealignAI, sometida a un proceso de poda de expertos y codificación trellis de muy baja precisión para poder ejecutarse en una única GPU de consumo. El resultado es un modelo de arquitectura MoE con 10.174 expertos de tronco retenidos, empaquetado en 86,76 GB de pesos ejecutables.

La innovación principal es el formato APEX-FOLD, que combina una máscara de poda W16, codificación trellis de 2 bits para la mayoría de pesos enrutados y 3 bits para la proyección down completa y 128 filas de las proyecciones gate y up. Esto da un ancho efectivo de aproximadamente 2,386 bits por peso enrutado. El runtime personalizado lee un formato de slabs y transmite expertos comprimidos desde la RAM del sistema por PCIe, permitiendo inferencia en hardware modesto.

Es relevante para investigadores interesados en técnicas extremas de cuantización, poda de expertos y despliegue de modelos MoE grandes en hardware de consumo, así como para quienes necesitan un modelo sin restricciones de contenido. El modelo base GLM-5.3-Flash es de Z.ai, y esta compilación hereda el comportamiento del checkpoint modificado por DealignAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en GLM-5.3-Flash, con poda de expertos y codificacion trellis |
| Parametros totales | no disponible (pesos ejecutables: 86,76 GB decimales) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 524.288 tokens (limite conjunto probado: 524.287 de prompt + 1 generado) |
| Tipos de cuantizacion | trellis 2 bits (mayoria de pesos enrutados), 3 bits (down projection completa y 128 filas de gate/up); ancho efectivo ~2,386 bits por peso enrutado; backbone compartido en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | slabs personalizados (`layer_*_qtip_hyb_r40.slab`), manifiestos JSON, routers en bf16 (`merged_routers_bf16.pt`), backbone FP8 (`GLM53-backbone-r34h/`) |

## Arquitectura y entrenamiento

El modelo es una compilacion cuantizada y podada de GLM-5.3-Flash, un transformer MoE desarrollado por Z.ai. La variante APEX-FOLD R4.0 aplica una mascara de poda W16 que retiene 10.174 expertos de tronco, manteniendo el router y el orden de los expertos de la version R3.9. Los pesos enrutados se codifican con trellis (basado en QTIP, arXiv:2406.11235): la proyeccion down completa y 128 filas de las proyecciones gate y up se codifican a 3 bits, mientras que el resto de pesos enrutados se mantienen a 2 bits. El backbone compartido se conserva en FP8.

El runtime personalizado (Python/CUDA) lee el formato de slabs y transmite expertos comprimidos desde la RAM del sistema por PCIe hacia una pool de expertos en VRAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo original GLM-5.3-Flash. La modificacion "abliterated" (eliminacion de rechazos) proviene del checkpoint de DealignAI, no de un reentrenamiento documentado en esta ficha.

## Capacidades

- Generacion de texto en modo texto unicamente (build text-only).
- Razonamiento y continuacion de texto con contexto muy largo (hasta 524.288 tokens en pruebas).
- Generacion de codigo: obtuvo 8/8 en HumanEval en las pruebas del autor.
- Razonamiento matematico: 28/32 en GSM8K en la version R4.0.
- Soporte de tool calling / function calling (probado en smoke tests).
- Soporte de continuacion con cache (cached continuation) y reinicio en frio.
- Descubrimiento de modelo y health checks nativos del runtime.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "uncensored": sin mecanismos de rechazo heredados del checkpoint abliterated.

## Casos de uso

- Investigacion en cuantizacion extrema: el modelo sirve como banco de pruebas para estudiar la fidelidad de distribucion (KL medio de 0,08125 nats frente al profesor FP8) con codificacion trellis de 2-3 bits y poda de expertos en un MoE grande.
- Despliegue en hardware de consumo: con una RTX 5090 (32 GiB VRAM) y 128 GB de RAM, el runtime permite ejecutar un MoE de gran tamano en una sola maquina, util para laboratorios sin acceso a clusters.
- Generacion de codigo en local: con 8/8 en HumanEval y soporte de tool calling, puede integrarse en asistentes de programacion autoalojados donde la privacidad es critica.
- Procesamiento de documentos largos: la ventana de 524.288 tokens permite analizar libros completos, bases de codigo o expedientes extensos en una sola pasada, con recall verificado a ~262K tokens.
- Experimentacion con modelos sin censura: para investigadores que estudian el comportamiento de modelos abliterated y su fidelidad respecto al original.
- Pruebas de pipelines de inferencia con streaming de expertos por PCIe: util para evaluar latencia y throughput de arquitecturas que descargan pesos dinamicamente desde RAM del host.
- Evaluacion de tecnicas de poda de expertos: el mantenimiento de la mascara W16 y el router permite comparar R3.9 y R4.0 en condiciones controladas.

## Benchmarks y rendimiento

| Medicion | R3.9 W16 | R4.0 |
|---|---:|---:|
| KL medio de prompt respecto al profesor FP8 | 0,10910 nats | 0,08125 nats |
| Decodificacion natural mediana, pool de 16,25 GiB | 21,837 tok/s | 18,540 tok/s |
| Continuacion fija mediana, pool de 16,25 GiB | 21,017 tok/s | 17,933 tok/s |
| Decodificacion natural mediana, pool de 12 GiB | 19,790 tok/s | 16,775 tok/s |
| Continuacion fija mediana, pool de 12 GiB | 19,142 tok/s | 16,357 tok/s |
| HumanEval | 8/8 | 8/8 |
| GSM8K | 30/32 | 28/32 |

La prueba de holdout de 24 prompts midio una reduccion de KL media pareada de 0,02785 nats con un intervalo de confianza bootstrap del 95% de 0,01315 a 0,04343 nats. Las tasas miden decodificacion de una sola peticion con prompts cortos en condiciones locales equivalentes.

## Requisitos de hardware

- VRAM estimada: el perfil probado usa una RTX 5090 con 32 GiB de VRAM, de los cuales 16,25 GiB se destinan a la pool de expertos en GPU.
- RAM del sistema: 128 GB, con aproximadamente 71,12 GiB de pesos de expertos registrados en RAM del host.
- GPU recomendadas: RTX 5090 (probada); no se documentan pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, en RTX 5090 con 32 GiB, siempre que se disponga de RAM suficiente (128 GB en el perfil probado).
- Opciones de despliegue: runtime personalizado Python/CUDA (`serve_r40.py`) desde el repositorio de GitHub del autor; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Cache KV: 8 bits en el perfil probado; MTP deshabilitado.
- Latencia y throughput: 18,540 tok/s de decodificacion natural mediana con pool de 16,25 GiB; 16,775 tok/s con pool de 12 GiB (peticion unica, prompts cortos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-APEX-FOLD-R40 (este) | no disponible (86,76 GB ejecutables) | 524.288 | MIT | Hugging Face + runtime propio | Cuantizacion trellis 2-3 bits, poda de expertos, single-GPU |
| GLM-5.3-Flash-APEX-FOLD R3.9 | no disponible | 524.288 | MIT | Rama `r39` del mismo repo | 2 bits uniforme, mayor velocidad (21,837 tok/s), peor KL (0,10910) |
| dealignai/GLM-5.3-Flash-UNCENSORED-FP8 | no disponible | no disponible | MIT | Hugging Face | Checkpoint FP8 de origen, sin poda ni trellis |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible | Hugging Face | Modelo base original de Z.ai |

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: no incorpora mecanismos de rechazo, lo que puede generar contenido inapropiado o danino; requiere filtrado externo en produccion.
- La fidelidad al profesor FP8 es limitada (KL medio de 0,08125 nats), por lo que la calidad puede degradarse en tareas sensibles respecto al modelo original.
- GSM8K cae de 30/32 (R3.9) a 28/32 (R4.0), lo que sugiere una perdida medible en razonamiento matematico por la cuantizacion mas agresiva.
- Requiere un runtime personalizado y un formato de pesos propietario (slabs); no es compatible con herramientas estandar como transformers, vLLM o llama.cpp.
- El rendimiento depende criticamente del ancho de banda PCIe y de la RAM del host; con pools de expertos menores (12 GiB) la velocidad baja a 16,775 tok/s.
- Solo texto: no hay soporte de vision ni audio en esta build.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- Los benchmarks publicados son escasos (HumanEval y GSM8K con muestras pequenas) y provienen del propio autor; no hay evaluaciones independientes.
- El repositorio ocupa 153 GB, lo que exige espacio en disco considerable y verificacion de checksums SHA256 antes de usar.
- Licencia MIT declarada, pero el modelo base y el checkpoint intermedio tienen sus propias condiciones; conviene revisar la cadena de licencias antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Tvene88/GLM-5.3-Flash-APEX-FOLD-R40-Uncensored
- Rama R3.9: https://huggingface.co/Tvene88/GLM-5.3-Flash-APEX-FOLD-R40-Uncensored/tree/r39
- Checkpoint FP8 de origen (DealignAI): https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-FP8/tree/d5822b068da8ddb301665b48c58718e6e18a2c3a
- Modelo base Z.ai GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Runtime e instrucciones R4.0: https://github.com/Tvene88/glm53-flash-apex-fold/tree/main/runtime/r40
- Notas de release R4.0: https://github.com/Tvene88/glm53-flash-apex-fold/releases/tag/r40-889
