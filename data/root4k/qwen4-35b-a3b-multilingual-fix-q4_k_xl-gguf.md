# root4k/Qwen4-35B-A3B-Multilingual-Fix-Q4_K_XL-GGUF

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-Q4_K_XL-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B, un transformer multimodal de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta build concreta, publicada por el usuario root4k, combina los pesos cuantizados en Q4_K_XL de Unsloth con el adaptador Multilingual-Fix v3.2 de LPFchan, cuyo objetivo es reducir el cambio de idioma no deseado en las respuestas del modelo. El resultado es un unico fichero GGUF que integra los 40 bloques principales del transformer y el adaptador ya fusionado.

La relevancia de esta ficha radica en que empaqueta en un solo artefacto de 36,5 GB un modelo de aproximadamente 55.500 millones de parametros totales con capacidades de vision (pipeline image-text-to-text), pensado para ejecutarse en runtimes GGUF que soporten esta arquitectura, como Splash. La cuantizacion Q4_K_XL de Unsloth esta disenada para preservar precision en capas criticas mediante cuantizacion mixta, lo que permite desplegar un modelo de este tamano en hardware mas modesto que el requerido por los pesos en BF16.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, aunque el recuento real de safetensors reportado asciende a 55.518.065.792 parametros totales. Esta build incluye el proyector de vision en BF16 (mmproj-BF16.gguf) y omite el bloque opcional de prediccion multi-token (MTP), por lo que la decodificacion especulativa requiere un draft model separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, 40 bloques principales |
| Parametros totales | 55.518.065.792 (segun safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (cuantizacion mixta, capas afectadas por el adaptador en Q6_K), proyector de vision en BF16 |
| Idiomas soportados | no disponible (etiqueta multilingual, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico Q4_K_XL + mmproj-BF16.gguf) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture of Experts con 40 bloques principales, disenado para activar solo una fraccion de sus parametros por token (aproximadamente 3.000 millones activos de un total nominal de 35.000 millones, con 55.518.065.792 parametros reales segun safetensors). La variante aqui distribuida incorpora un adaptador LoRA de correccion multilingue (Multilingual-Fix v3.2) que actua exclusivamente sobre la proyeccion de salida (`lm_head`, almacenada como `output.weight` en GGUF). El rango y el alpha del adaptador son ambos 37, lo que da una escala de merge de 1; el delta se sumo a las filas BF16 del modelo fuente en FP32 y las filas afectadas se recuantizaron a Q6_K. El merge toca unicamente la proyeccion de salida.

La cuantizacion Q4_K_XL proviene de Unsloth y emplea precision mixta sobre los shards UD-Q4_K_XL originales, que se repackaron en un unico fichero conservando la cuantizacion de tensores original. Esta build omite el bloque opcional de prediccion multi-token (MTP) y no incluye cabecera MTP separada; para decodificacion especulativa en Splash es necesario descargar por separado el draft model Qwen4 DFlash2 y pasarlo con `--draft-model`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con proyector de vision BF16 incluido.
- Capacidades multilingues reforzadas mediante el adaptador Multilingual-Fix, orientado a reducir el cambio de idioma no deseado.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- Soporte de decodificacion especulativa mediante draft model externo (Qwen4 DFlash2) en el runtime Splash.
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multilingue: el adaptador Multilingual-Fix reduce el cambio de idioma no deseado, lo que lo hace adecuado para conversaciones multi-turno en las que el usuario espera respuestas consistentes en un idioma concreto, aunque la ventana de contexto no este documentada.
- Procesamiento de documentos con imagenes: al incluir el proyector de vision BF16, puede utilizarse para extraer y describir contenido de capturas, formularios o diagramas combinados con texto en un mismo flujo.
- Despliegue en hardware de gama alta consumer: con cuantizacion Q4_K_XL y 36,5 GB de repo, es viable en configuraciones con suficiente VRAM o en CPU con llama.cpp, lo que permite prototipado local sin infraestructura de centro de datos.
- Integracion en servicios compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere su uso en backends de inferencia estandarizados para exponer el modelo como API.
- Traduccion y asistencia de redaccion multilingue: el ajuste sobre `lm_head` busca estabilizar el idioma de salida, util en tareas de traduccion o generacion controlada por idioma.
- Aceleracion de inferencia con decodificacion especulativa: combinado con el draft model Qwen4 DFlash2 en Splash, puede reducir la latencia en generacion de texto largo, aunque no se dispone de cifras de throughput.
- Experimentacion e investigacion sobre cuantizacion: al ser una build que repacka shards y fusiona un LoRA en un unico GGUF, sirve como referencia para estudiar el impacto de la cuantizacion mixta y del merge de adaptadores en la proyeccion de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF principal ocupa aproximadamente 36,5 GB en disco; con overhead de contexto y proyector de vision, se recomienda al menos 40-48 GB de VRAM para carga completa en GPU.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU consumer; una RTX 4090 de 24 GB no puede alojar el modelo completo en VRAM.
- Cabe en consumer GPU: no de forma completa en una unica GPU de 24 GB; es posible con offloading parcial a CPU o en configuraciones con 48 GB o mas (por ejemplo, RTX 6000 Ada o A6000).
- Opciones de despliegue: runtime Splash (soporte explicito de la arquitectura segun la model card), llama.cpp y derivados compatibles con GGUF; no se confirma soporte en vLLM, TGI u Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Multilingual-Fix Q4_K_XL (esta ficha) | 55.518.065.792 | ~3.000 millones | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base, Qwen) | 55.518.065.792 | ~3.000 millones | no disponible | Apache 2.0 | safetensors / GGUF |
| Qwen4-35B-A3B-GGUF (Unsloth, UD-Q4_K_XL) | 55.518.065.792 | ~3.000 millones | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA (LPFchan) | adaptador sobre base | ~3.000 millones (base) | no disponible | Apache 2.0 | LoRA |

La diferencia principal frente a las alternativas es la fusion del adaptador multilingue en la proyeccion de salida y el repack en un unico GGUF, ademas de la omision del bloque MTP. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Alucinacion: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede producir contenido incorrecto con aparente seguridad.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion proporcionada.
- Cobertura de idiomas: la etiqueta es `multilingual` pero no se lista que idiomas estan soportados ni su calidad relativa.
- Contexto: la longitud de contexto no esta documentada en esta build; debe verificarse en el modelo base antes de usarla en produccion con entradas largas.
- Decodificacion especulativa: el bloque MTP se omite, por lo que la aceleracion requiere un draft model externo y un runtime concreto (Splash).
- Vision: requiere cargar el proyector mmproj-BF16.gguf ademas del fichero principal; no todos los runtimes GGUF lo soportan.
- Runtime: la model card solo menciona Splash de forma explicita; el soporte en otros motores no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen y del adaptador en sus repositorios originales.
- Procedencia: build de comunidad con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la calidad del merge ni de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/root4k/Qwen4-35B-A3B-Multilingual-Fix-Q4_K_XL-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Cuantizacion Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-Q4_K_XL
- Adaptador Multilingual-Fix v3.2: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/b34eb577a3a488f593a992c8f7a2f82cbf940a67
- Model card del adaptador: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/blob/b34eb577a3a488f593a992c8f7a2f82cbf940a67/README.md
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Draft model para decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
