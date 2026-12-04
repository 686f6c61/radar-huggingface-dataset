# Shokou1/Twinkling-Qwen4-35B-A3B-PLE

## Resumen

Twinkling-Qwen4-35B-A3B-PLE es un repositorio auxiliar del proyecto Twinkling, desarrollado por Yian Wang (usuario Shokou1 en Hugging Face). No contiene un modelo completo, sino la tabla de búsqueda n-gram (`per_layer_token_embd.weight`) que el backbone neuronal de Qwen4-35B-A3B consulta para obtener representaciones de pares y tripletas de tokens cercanos. El modelo base es Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros nominales y 3.000 millones activos, segun la nomenclatura del identificador.

La relevancia de esta publicacion es practica: separar la tabla de embeddings n-gram del backbone permite verificar, almacenar y reutilizar ambos artefactos de forma independiente. El tensor ocupa 20.480.458.752 parametros cuantizados en Q5_0 y pesa 14,08 GB, lo que supone la mayor parte del peso del GGUF combinado. El autor indica que los bytes del tensor son identicos a los de la tabla incluida en el modelo Q4_K_M original, de modo que esta descarga sirve como componente de un pipeline de inferencia con llama.cpp que use la opcion `--ple`.

El contexto tecnico inmediato es el ecosistema de cuantizacion GGUF y la ejecucion local mediante llama.cpp. La licencia Apache 2.0 y la ausencia de dependencias propietarias facilitan su integracion en herramientas de inferencia abiertas, aunque el modelo no incluye pesos del backbone ni documentacion de entrenamiento en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings n-gram (componente de un modelo base MoE Qwen4) |
| Parametros totales | 20.480.458.752 (solo el tensor `per_layer_token_embd.weight`) |
| Parametros activos | no disponible (el backbone Qwen4-35B-A3B declara 3B activos por el identificador, sin detalle en esta ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_0 (tensor); el GGUF combinado usa receta Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 14,1 GB |
| SHA-256 del archivo | `dd79a408fad3f3d1ec94376c855ebf0102de870446f05570b54b7e80a0a854b6` |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base ni de la tabla. Lo que si describe es la funcion del tensor: Qwen4 consulta en esta tabla una representacion de pares y tripletas de tokens cercanos, mientras que el backbone realiza el calculo neuronal. Se trata, por tanto, de un mecanismo de lookup n-gram combinado con una red transformer/MoE, un enfoque hibrido que añade memoria de secuencias locales sin aumentar el coste de atencion.

El tensor tiene 20.480.458.752 parametros y esta cuantizado en Q5_0, con un tamano de archivo de 14.080.315.552 bytes. El autor afirma que el payload es byte a byte identico al de la tabla del modelo Q4_K_M original, donde la receta global Q4_K_M aplica Q5_0 especificamente a este tensor. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de decodificacion en esta ficha.

## Capacidades

- Consulta de representaciones n-gram de pares y tripletas de tokens mediante la tabla `per_layer_token_embd.weight`.
- Integracion con el backbone Qwen4-35B-A3B a traves de llama.cpp con la opcion `--ple`.
- Verificacion criptografica independiente del tensor mediante SHA-256.
- Reutilizacion del mismo archivo en distintas builds del GGUF combinado.
- No incluye capacidades de generacion, razonamiento, codigo, vision ni tool calling por si mismo: estas dependen del backbone.
- Soporte multilingue: no disponible en esta ficha.

## Casos de uso

- Despliegue local con llama.cpp: descargar este GGUF junto al backbone en el mismo directorio y lanzar la inferencia con `--ple`, permitiendo ejecutar Qwen4-35B-A3B en hardware de consumo con la receta Q4_K_M.
- Auditoria de artefactos: comparar el SHA-256 del tensor con el del GGUF combinado para garantizar que la tabla no ha sido alterada durante la distribucion.
- Cache y reutilizacion en pipelines: almacenar la tabla una sola vez y reutilizarla entre distintas versiones del backbone que compartan el mismo espacio de embeddings n-gram.
- Investigacion sobre mecanismos n-gram: analizar como un modelo hibrido lookup + transformer mejora la modelizacion de dependencias locales sin coste adicional de atencion.
- Distribucion por partes en entornos con ancho de banda limitado: descargar los 14,08 GB del tensor por separado del resto del GGUF para reanudar transferencias interrumpidas.
- Reproducibilidad de experimentos: fijar la version exacta del tensor (hash y commit) en scripts de evaluacion para que los resultados sean comparables entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la tabla sola: aproximadamente 14,1 GB en Q5_0; el backbone añade su propio consumo, no cuantificado en esta ficha.
- GPU recomendadas para el conjunto: no disponible en la informacion proporcionada; el proyecto apunta a llama.cpp, lo que sugiere ejecucion en GPU consumer y CPU.
- Cabe en GPU consumer: previsiblemente si para la tabla en tarjetas con 16 GB o mas, pero el conjunto completo depende del backbone y no se detalla.
- Opciones de despliegue: llama.cpp con la opcion `--ple`; otras opciones (vLLM, TGI, Ollama) no estan documentadas para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Twinkling-Qwen4-35B-A3B-PLE (este) | 20,48 B (solo tabla n-gram) | no disponible | Apache 2.0 | GGUF | Componente auxiliar, no modelo autonomo |
| Qwen/Qwen4-35B-A3B | 35 B nominales / 3 B activos (MoE) | no disponible | no disponible en esta ficha | safetensors | Modelo base completo |
| Twinkling-Qwen4-35B-A3B (backbone + runtime) | 35 B nominales / 3 B activos | no disponible | Apache 2.0 | GGUF | Repositorio principal del proyecto |

## Limitaciones y advertencias

- Este repositorio no es un modelo ejecutable por si solo: sin el backbone y el runtime de Twinkling no produce inferencia.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad; deben consultarse en la model card del backbone.
- La longitud de contexto y los idiomas soportados no estan disponibles en esta ficha.
- El tensor esta fijado a Q5_0; mezclarlo con backbones que esperen otra cuantizacion puede romper la carga.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero las condiciones del modelo base Qwen4 deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El identificador "35B-A3B" sugiere 3.000 millones de parametros activos, pero esta ficha no dispone de la configuracion MoE detallada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B-PLE
- Backbone y runtime Twinkling: https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B
- GGUF combinado (commit fijado): https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B/tree/9d9de3cca801159499ab0c40c6850d39e66b1d10/ggml-org-Q4_K_M
- Checkpoint original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
