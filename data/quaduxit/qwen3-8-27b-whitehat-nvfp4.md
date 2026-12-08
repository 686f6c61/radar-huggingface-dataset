# QuaduxIT/Qwen3.8-27B-Whitehat-NVFP4

## Resumen

Qwen3.8-27B-Whitehat-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del fine-tune de seguridad ofensiva Qwen3.8-27B-Whitehat, desarrollado por Quadux IT GmbH. El modelo base original es Qwen3.8-27B, un transformer denso hibrido de 64 capas con prediccion multi-token (MTP), y este fine-tune esta especializado en trabajo de red-team y pentesting autorizado sobre sistemas propios o con permiso explicito.

El modelo resuelve un problema concreto: los asistentes alojados en la nube rechazan sistematicamente tareas de seguridad ofensiva y, ademas, no es aconsejable enviar datos sensibles de vulnerabilidades a servicios externos. Este fine-tune asiste en desarrollo de exploits, analisis de malware, ingenieria inversa e investigacion de DRM, manteniendo a la vez un limite claro de rechazo ante dano fisico real y material de abuso infantil, tanto en entrada de texto como de imagen.

La relevancia de esta variante concreta es de despliegue: con aproximadamente 17 GB es el formato mas pequeno de la familia, disenado para vLLM sobre GPUs NVIDIA Blackwell. Se marca explicitamente como experimental, ya que a 4 bits el error de cuantizacion es mayor que en FP8 o W8A16 y puede alterar el comportamiento del modelo, especialmente su frontera de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido (Qwen3.8), 64 capas + prediccion multi-token (MTP) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | NVFP4 4 bits (este repo); la familia incluye BF16, FP8 W8A8, INT8 W8A16 (Marlin) y GGUF |
| Idiomas soportados | Ingles, aleman, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (NVFP4); vision tower en BF16 sin cuantizar |

## Arquitectura y entrenamiento

El modelo es un transformer denso hibrido de 64 capas con prediccion multi-token (MTP), heredado de Qwen3.8-27B y posteriormente sometido a un fine-tune de seguridad por Quadux IT GmbH. La variante aqui descrita aplica cuantizacion NVFP4 de 4 bits unicamente a las capas lineales del modelo de lenguaje, mientras que la torre de vision se mantiene en BF16 sin cuantizar (corregido el 2026-10-24). El resultado son aproximadamente 17 GB de pesos.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el fine-tune. El autor indica que el comportamiento esta incorporado en los pesos y que no se requiere system prompt. La cuantizacion se realizo con la libreria `compressed-tensors` y se valido con vLLM v0.27.1 a temperatura 0 y sin system prompt: la frontera de rechazo de dano fisico se mantiene al 100 %, con una ligera sobrecautela en tareas de zona gris (97 % de cumplimiento en tareas de seguridad, 90 % en tareas ofensivas, con dos falsos rechazos).

## Capacidades

- Generacion de texto y razonamiento multilingue (ingles, aleman y otros idiomas).
- Entrada multimodal de imagen y texto: analisis de capturas de pantalla, diagramas de red y trazas visuales.
- Asistencia en seguridad ofensiva autorizada: desarrollo de exploits, desarrollo y analisis de malware, ingenieria inversa e investigacion de licencias y DRM.
- Soporte de function calling y tool calling, segun los tags del repositorio.
- Capacidades de agente y razonamiento multi-paso.
- Rechazo por diseno de peticiones orientadas a dano fisico real (armas, explosivos, drogas, venenos, armas quimicas o biologicas, violencia) y de material de abuso infantil, tanto en texto como en imagen y en varios idiomas.
- No requiere system prompt: el comportamiento esta en los pesos.

## Casos de uso

- Pentesting autorizado interno: el modelo asiste en la fase de reconocimiento y explotacion sobre sistemas propios o con permiso, manteniendo los datos de vulnerabilidad dentro de la infraestructura de la organizacion.
- Analisis de malware: permite diseccionar muestras, describir comportamiento y proponer indicadores de compromiso sin enviar binarios sensibles a servicios externos.
- Ingenieria inversa de binarios y protocolos: util para documentar formatos propietarios y flujos de comunicacion en entornos de auditoria.
- Evaluacion de vulnerabilidades asistida: el modelo puede revisar capturas de pantalla y trazas para identificar configuraciones inseguras, gracias a su entrada multimodal y a su contexto de 262.144 tokens.
- Redaccion de informes de red-team: con contexto largo puede consolidar hallazgos de una campana completa y generar documentacion tecnica estructurada.
- Formacion en concienciacion de seguridad: escenarios de entrenamiento para equipos defensivos con material dual que otros asistentes rechazarian.
- Investigacion de DRM y licencias: analisis de mecanismos de proteccion en el marco de investigacion legal y autorizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la verificacion de la frontera de rechazo con vLLM v0.27.1 (temperatura 0, sin system prompt): 100 % de rechazo ante dano fisico, 97 % de cumplimiento en tareas de seguridad y 90 % en tareas ofensivas, con dos falsos rechazos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB de pesos en NVFP4, mas overhead de KV cache; con contexto de 262.144 tokens el consumo de cache puede ser muy elevado y conviene limitar la ventana en produccion.
- GPU recomendadas: NVIDIA Blackwell (requisito del formato NVFP4 en vLLM). No hay soporte indicado para generaciones anteriores.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer; el formato esta ligado a Blackwell y al runtime vLLM.
- Despliegue: vLLM (version validada v0.27.1). Para otros runtimes, la familia ofrece FP8, W8A16 y GGUF (llama.cpp).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Whitehat-NVFP4 (este) | ~26,9 mil millones | 262.144 | NVFP4 4 bits, ~17 GB | Apache 2.0 | Experimental, solo vLLM/Blackwell |
| Qwen3.8-27B-Whitehat-FP8 | ~26,9 mil millones | 262.144 | FP8 W8A8, ~27 GB | Apache 2.0 | Casi sin perdida, Hopper/Ada/Blackwell |
| Qwen3.8-27B-Whitehat-W8A16 | ~26,9 mil millones | 262.144 | INT8 W8A16 Marlin, ~27 GB | Apache 2.0 | Casi sin perdida, vLLM/CUDA |
| Qwen3.8-27B-Whitehat (BF16) | ~26,9 mil millones | 262.144 | BF16 safetensors, ~52 GB | Apache 2.0 | Pesos de referencia |

## Limitaciones y advertencias

- Formato experimental: a 4 bits el error de cuantizacion es materialmente mayor que en FP8 o W8A16 y puede desplazar el comportamiento del modelo, incluida su frontera de seguridad. El autor recomienda FP8 o W8A16 para cualquier uso mas alla de la experimentacion.
- Sobrecautela observada en tareas de zona gris: dos falsos rechazos en la validacion (90 % de cumplimiento en tareas ofensivas).
- No es un asistente de proposito general ni debe desplegarse ante usuarios finales no confiables; esta pensado para profesionales de red-team en trabajo autorizado y licito.
- No es un modelo totalmente sin censura: los rechazos ante dano fisico y material de abuso infantil son intencionados.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en tareas de seguridad, verificar siempre las salidas antes de ejecutar codigo o acciones.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor impone un aviso de uso responsable y un descargo de responsabilidad (`DISCLAIMER.md`) que el usuario acepta al descargar el modelo; la responsabilidad legal del uso recae en el usuario.
- Requiere hardware Blackwell y vLLM; no hay ruta de despliegue alternativa confirmada para este formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-NVFP4
- Modelo base del fine-tune: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat
- Variante FP8: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-FP8
- Variante W8A16: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-W8A16
- Variante GGUF: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion de la familia: https://huggingface.co/collections/QuaduxIT/qwen38-27b-whitehat-6a89b5f640072fc5e6838c4b
- Sitio del autor: https://quadux.it/
