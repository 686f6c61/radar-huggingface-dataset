# oracomputing/Qwen4-35B-A3B-Ora-GGUF

## Resumen

Qwen4-35B-A3B-Ora-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B desarrollada por Ora Computing. El modelo base, de arquitectura Mixture of Experts (MoE) con 56.376.690.560 parametros totales segun los pesos en safetensors, esta disenado para tareas de razonamiento, uso de herramientas y comprension de imagen y texto (pipeline image-text-to-text). Esta cuantizacion busca reducir el peso del modelo hasta 6 veces manteniendo casi intacta la precision del original.

La relevancia de esta ficha radica en que Ora Computing publica dos variantes cuantizadas (3.5bpw y 2.6bpw) con metricas de retencion de precision medidas sobre cinco benchmarks, lo que permite desplegar un modelo de gran tamano en hardware mas modesto sin renunciar practicamente a capacidad. El modelo base se distribuye bajo licencia Apache 2.0 y esta pensado para entornos de inferencia con llama.cpp.

El repositorio incluye, ademas de los pesos cuantizados, un segundo fichero de tabla de embeddings n-gram de 11.5 GB que el modelo consulta una vez por token, por lo que la descarga efectiva es de 27.0 GB para la variante 3.5bpw y 23.4 GB para la 2.6bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); 35.9B en pesos del primer GGUF |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 3.5bpw (15.49 GB) y 2.6bpw (11.87 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts, segun indican las etiquetas del repositorio (moe) y la propia model card. Los pesos originales en BF16 ocupan 71.79 GB. La cuantizacion de Ora Computing se ha realizado con tecnicas de imatrix (etiqueta imatrix en el repositorio) y produce ficheros GGUF optimizados para llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta cuantizacion se centra en el proceso de cuantizacion y en las metricas de retencion, no en los detalles de entrenamiento del modelo original. La innovacion tecnica destacable de esta publicacion es la preservacion de la precision: la variante 3.5bpw retiene el 99.7% de la precision media del original y la 2.6bpw el 97.9%, medidas sobre IFEval, AIME25, MBPP+, BFCL single-turn y BFCL multi-turn.

## Capacidades

- Generacion de texto y razonamiento, con especial rendimiento en tareas de matematicas (AIME25) y codigo (MBPP+).
- Uso de herramientas y function calling, evaluado con BFCL en modo single-turn y multi-turn.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think), segun las etiquetas reasoning del repositorio.
- Comprension de imagen y texto (pipeline image-text-to-text), lo que indica capacidades multimodales de entrada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene 92.9 en AIME25 en la variante 3.5bpw, por lo que es adecuado para resolver problemas de competicion y explicar el razonamiento paso a paso en entornos educativos o de investigacion.
- Generacion de codigo en produccion: con 86.2 en MBPP+ (pass@1) en la variante 3.5bpw, puede integrarse en pipelines de CI/CD para autocompletar funciones y generar tests unitarios.
- Agentes con tool calling multi-turno: la variante 3.5bpw mantiene el 99% de la puntuacion BFCL multi-turn del original (56.1 frente a 56.5), lo que la hace apta para asistentes que encadenan llamadas a APIs y mantienen estado entre turnos.
- Despliegue en hardware de consumo: la variante 2.6bpw ocupa 11.87 GB en su primer fichero, lo que permite ejecutarla en GPUs consumer con 16 GB o mas de VRAM mediante llama.cpp.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede usarse para extraer y razonar sobre informacion contenida en capturas, formularios o diagramas combinados con texto.
- Servicio de atencion al cliente con contexto largo: el modelo base admite entradas multimodales y razonamiento, lo que permite gestionar conversaciones con historial extenso y adjuntos visuales.
- Evaluacion y prototipado rapido: gracias a la retencion del 97.9% en la variante 2.6bpw, sirve para iterar sobre prompts y flujos de agente en local antes de pasar a la version completa en BF16.

## Benchmarks y rendimiento

Datos publicados en la model card de esta cuantizacion. Mayor es mejor.

| Benchmark | Original | Unsloth UD-IQ2_XXS | 2.6bpw | ISTA GSQ-RCO IQ3_XXS | 3.5bpw |
|---|---|---|---|---|---|
| Tamano primer GGUF | 71.79 GB (BF16) | 11.88 GB | 11.87 GB | 15.54 GB | 15.49 GB |
| IFEval (prompt-level strict) | 77.8 | 80.4 | 79.7 | 80.2 | 78.4 |
| AIME25 (avg@8, 64K cap) | 94.2 | 82.9 | 87.9 | 92.9 | 92.9 |
| MBPP+ (pass@1) | 87.0 | 84.4 | 84.9 | 88.9 | 86.2 |
| BFCL single-turn | 79.3 | 80.3 | 79.2 | 79.5 | 79.9 |
| BFCL multi-turn | 56.5 | 50.7 | 54.2 | 49.2 | 56.1 |
| Retencion de precision | 100% | 95.9% | 97.9% | 98.3% | 99.7% |

La retencion de precision es la media, sobre los cinco benchmarks, de la puntuacion de cada benchmark dividida por la del modelo original.

## Requisitos de hardware

- VRAM estimada: la variante 3.5bpw requiere aproximadamente 15.5 GB para los pesos del primer fichero, mas 11.5 GB de la tabla de embeddings n-gram si se carga completa, lo que eleva el requisito a unos 27 GB. La variante 2.6bpw parte de 11.87 GB y llega a unos 23.4 GB con la tabla n-gram.
- GPU recomendadas: A100 (40 GB o 80 GB), H100 y GPUs con 24 GB o mas para la variante 3.5bpw con tabla completa; la variante 2.6bpw puede caber en GPUs de 24 GB segun el reparto de la tabla n-gram.
- GPU consumer: la variante 2.6bpw (11.87 GB de pesos) es viable en RTX 4090 (24 GB) y en GPUs de 16 GB si se gestiona la tabla n-gram por separado.
- Opciones de despliegue: llama.cpp es el runtime objetivo; tambien es compatible con endpoints (etiqueta endpoints_compatible). No se confirma soporte de vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamano primer GGUF | Retencion de precision | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | BF16 | 71.79 GB | 100% | Apache 2.0 |
| Qwen4-35B-A3B-Ora 3.5bpw | GGUF | 15.49 GB | 99.7% | Apache 2.0 |
| ISTA-DASLab GSQ-RCO IQ3_XXS | GGUF | 15.54 GB | 98.3% | no disponible |
| Qwen4-35B-A3B-Ora 2.6bpw | GGUF | 11.87 GB | 97.9% | Apache 2.0 |
| Unsloth UD-IQ2_XXS | GGUF | 11.88 GB | 95.9% | no disponible |

La comparativa se limita a las cuantizaciones del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: incluso la variante 3.5bpw baja de 94.2 a 92.9 en AIME25 y de 87.0 a 86.2 en MBPP+.
- La variante 2.6bpw pierde 6.3 puntos en AIME25 respecto al original (87.9 frente a 94.2), por lo que no es recomendable para tareas matematicas de alta exigencia.
- No se dispone de informacion sobre sesgos conocidos del modelo base ni sobre su comportamiento en idiomas distintos del ingles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe validarse en produccion.
- La tabla de embeddings n-gram anade 11.5 GB de descarga y debe gestionarse con cuidado en entornos con VRAM limitada.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones del modelo original Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion Unsloth UD-IQ2_XXS: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizacion ISTA-DASLab GSQ-RCO IQ3_XXS: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Web de Ora Computing: https://www.oracomputing.com/en
- Blog de Ora Computing: https://www.oracomputing.com/en/blog
- Contacto: https://www.oracomputing.com/en/contact
