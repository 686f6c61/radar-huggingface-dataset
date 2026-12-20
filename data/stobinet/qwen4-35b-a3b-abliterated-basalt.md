# stobinet/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es un ajuste fino (finetune) del modelo jesdga/Qwen4-35B-A3B-Basalt, publicado por el usuario stobinet en Hugging Face. Se trata de una variante "abliterated" (uncensored) de un modelo de arquitectura Mixture-of-Experts (MoE) de la familia Qwen4, con 35 000 millones de parametros totales y 3 000 millones de parametros activos por token, orientada a tareas de razonamiento, red-teaming y generacion multimodal imagen-texto.

El modelo se distribuye en formato NVFP4 (cuantizacion de 4 bits para GPUs Blackwell) dentro de la libreria `basalt`, con un tamano de repositorio de 108,2 GB. Su licencia es Apache-2.0 y los idiomas declarados son ingles y chino. La relevancia de esta ficha radica en que documenta una variante sin censura de un modelo MoE grande, destinada a evaluaciones de seguridad y red-teaming, con soporte para decodificacion especulativa dflash2 y multi-token prediction (MTP).

No se dispone de informacion publicada sobre la longitud de contexto, el numero de tokens de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, con MTP y dflash2 |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (3 000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (activa); MXFP8 (pendiente segun la model card) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | NVFP4 (libreria `basalt`); no se indica safetensors ni GGUF en esta ficha |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos por token, lo que permite un coste computacional de inferencia cercano al de un modelo de 3B pese a almacenar 35B de pesos. La model card menciona tecnicas de "tensor-transplant" y "delta-patch" aplicadas sobre el modelo base jesdga/Qwen4-35B-A3B-Basalt, asi como soporte de multi-token prediction (MTP) y decodificacion especulativa dflash2, orientadas a reducir la latencia de generacion. El formato NVFP4 esta disenado para GPUs Blackwell de NVIDIA.

El proceso de "abliteration" elimina o atenua las direcciones de rechazo en el espacio de activaciones, dando lugar a una variante sin censura (uncensored). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste.

## Capacidades

- Generacion de texto y razonamiento multi-paso (etiquetas think segun los tags `reasoning`).
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Capacidades de codigo y matematicas (inferidas de la familia Qwen4; no verificadas en la informacion disponible).
- Soporte multilingue limitado a ingles y chino.
- Variante "abliterated" sin censura, pensada para red-teaming y evaluacion de seguridad.
- Multi-token prediction (MTP) y decodificacion especulativa dflash2 para acelerar la inferencia.
- Compatibilidad con GPUs Blackwell mediante cuantizacion NVFP4.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo, al estar abliterated, permite generar respuestas sin filtros de rechazo, lo que facilita probar la robustez de sistemas de moderacion y detectar vulnerabilidades en pipelines de IA.
- Generacion de codigo en produccion: con 3B parametros activos y soporte MoE, puede integrarse en pipelines de CI/CD para autocompletado y revision de codigo con un coste de inferencia reducido.
- Asistencia multimodal: el pipeline `image-text-to-text` permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas tecnicos.
- Investigacion en mecanismos de rechazo: la variante abliterated sirve para estudiar como se codifican las direcciones de seguridad en modelos MoE y comparar con la version base.
- Despliegue en infraestructura Blackwell: la cuantizacion NVFP4 permite ejecutar el modelo en GPUs de ultima generacion con menor huella de memoria.
- Generacion de datos sinteticos para entrenamiento: el modelo puede producir conversaciones y ejemplos en ingles y chino para aumentar datasets de ajuste.
- Razonamiento multi-paso en entornos controlados: las etiquetas think y MTP permiten tareas de planificacion y resolucion de problemas con trazabilidad del razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 35B parametros en NVFP4 (4 bits) el peso aproximado seria de unos 17,5 GB, mas overhead de activaciones y KV cache.
- GPUs recomendadas: NVIDIA Blackwell (por el formato NVFP4); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Encaje en GPU de consumo: no disponible; el formato NVFP4 depende de soporte Blackwell.
- Opciones de despliegue: libreria `basalt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles; se menciona MTP y dflash2 como mecanismos de aceleracion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| stobinet/Qwen4-35B-A3B-abliterated-Basalt | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| jesdga/Qwen4-35B-A3B-Basalt (modelo base) | 35B / 3B activos | no disponible | no disponible | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-Basalt | 35B / 3B activos | no disponible | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo, por lo que puede generar contenido danino, sesgado o inapropiado; no es apta para despliegue en produccion orientado al publico sin moderacion adicional.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Soporte linguistico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto desconocida, lo que impide planificar tareas de contexto largo.
- La licencia Apache-2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad legal y etica.
- El formato NVFP4 requiere hardware Blackwell; no hay pesos GGUF ni safetensors estandar en esta ficha, lo que limita el despliegue en GPUs no Blackwell.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificados.
- El modelo base es un finetune de jesdga/Qwen4-35B-A3B-Basalt; la cadena de linaje y los datos de entrenamiento no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/stobinet/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Variante referenciada en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt/blob/main/README.zh-CN.md
- GGUF UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- GGUF GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Swift GGUF: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
