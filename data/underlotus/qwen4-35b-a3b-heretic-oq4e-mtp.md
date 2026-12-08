# underlotus/Qwen4-35B-A3B-Heretic-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Heretic-oQ4e-mtp es una cuantizacion mixta de un modelo de la familia Qwen4 con arquitectura MoE (Mixture of Experts), publicada por el usuario underlotus en Hugging Face. El checkpoint parte de un modelo base de aproximadamente 35.038B parametros en el language model, con un total de 56.823B parametros almacenados tras incorporar una tabla de embeddings N-gram de 20.480B parametros, una cabeza MTP (multi-token prediction) de 0.859B y un modulo de vision de 0.447B. El resultado se distribuye en 35.2 GB de pesos cuantizados en formato MLX, pensado para inferencia en hardware Apple Silicon.

La cuantizacion se ha realizado con oQ (oMLX v0.8.6rc1), un esquema de precision mixta que asigna distintos niveles de bits por tensor segun su sensibilidad. El promedio efectivo es de 4.958 bits por peso para el checkpoint completo (4.934 excluyendo la tabla de embeddings N-gram), lo que permite reducir el espacio de almacenamiento manteniendo una fidelidad razonable respecto al modelo original en BF16.

El modelo es relevante para quienes trabajan con inferencia local en Mac: combina una arquitectura MoE con decodificacion especulativa mediante cabeza MTP, soporte de vision y una ventana de contexto presumiblemente amplia (no confirmada en la informacion disponible). El sufijo "Heretic" sugiere un ajuste orientado a eliminar comportamientos de rechazo excesivo, aunque no se detalla en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y modulo de vision |
| Parametros totales | 56.823.261.843 (56.823B) |
| Parametros activos | no disponible (A3B sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 4-bit (group 64), 6-bit (group 64), 8-bit (group 64 y 128), BF16, N-gram affine 4-bit (group 32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer con mezcla de expertos (MoE), identificada en los tags como `qwen4_moe`. La nomenclatura "A3B" en el nombre sugiere aproximadamente 3.000 millones de parametros activos por token, aunque este dato no se confirma explicitamente en la informacion disponible. El checkpoint incorpora tres componentes adicionales al language model principal: una tabla de embeddings N-gram de 20.480B parametros (36.042% del total), una cabeza MTP de 0.859B parametros para decodificacion especulativa o multi-token prediction, y un modulo de vision de 0.447B parametros que habilita capacidades multimodales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. El sufijo "Heretic" en el nombre es habitual en la comunidad para modelos con ajustes que reducen los rechazos excesivos del modelo original, pero la model card no describe el proceso. La cuantizacion oQ aplica precision mixta: el 58.1% de los pesos (33.018B) se almacena en 4-bit group 64, mientras que capas sensibles reciben 6-bit u 8-bit, y un 0.827% permanece en BF16. La tabla N-gram usa 4-bit group 32 con 5.00 bits efectivos por peso.

## Capacidades

- Generacion de texto y razonamiento: el language model de 35.038B parametros (con ~3B activos por token segun la nomenclatura) soporta tareas de generacion, comprension y razonamiento multi-paso.
- Procesamiento de vision: el modulo de vision de 0.447B parametros permite entrada de imagenes, habilitando tareas de descripcion visual, VQA y comprension de documentos.
- Decodificacion especulativa: la cabeza MTP de 0.859B parametros permite multi-token prediction, lo que puede acelerar la generacion al predecir varios tokens por paso.
- Memoria extendida via N-gram embeddings: la tabla de 20.480B parametros actua como memoria asociativa N-gram, potencialmente mejorando la recuperacion de patrones y la coherencia en contexto largo.
- Capacidades multilingues: no confirmadas en la informacion disponible, aunque la familia Qwen suele ser multilingue.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y los 35.2 GB de pesos permiten ejecutar el modelo en Macs con memoria unificada de 48 GB o superior, ideal para desarrolladores que necesitan un modelo grande sin GPU dedicada.
- Asistente multimodal en escritorio: con el modulo de vision integrado, se puede usar para analizar capturas de pantalla, documentos escaneados o fotografias en flujos de trabajo locales, manteniendo los datos en el dispositivo.
- Generacion de codigo asistida: el language model de 35B parametros (MoE) puede integrarse en editores o terminales para autocompletado y refactorizacion, aprovechando la decodificacion especulativa MTP para reducir latencia.
- Investigacion sobre cuantizacion: el checkpoint sirve como caso de estudio de precision mixta oQ, permitiendo comparar la calidad de distintos niveles de bits por capa frente al modelo original en BF16.
- Procesamiento de documentos largos: la tabla N-gram de memoria asociativa puede aprovecharse para tareas de recuperacion y resumen sobre corpus extensos, aunque la ventana de contexto no esta confirmada.
- Prototipado de agentes multimodales: combinando vision, generacion de texto y posible tool calling, se puede construir un agente local que interprete imagenes y ejecute acciones, todo sin conexion a la nube.
- Experimentacion con decodificacion especulativa: la cabeza MTP permite investigar tecnicas de aceleracion de inferencia y medir su impacto en throughput y calidad en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35.2 GB de pesos en disco; en inferencia se necesita espacio adicional para KV cache y activaciones, por lo que se recomienda un minimo de 48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). El formato MLX no es compatible con GPUs NVIDIA de forma nativa.
- Cabe en consumer GPU: si, en Macs de gama alta con 48 GB o mas de memoria unificada. No es viable en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm, y herramientas compatibles con MLX como LM Studio en macOS. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponibles. La cabeza MTP puede mejorar el throughput mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-oQ4e-mtp | 56.823B totales (~35B LM) | no disponible | no disponible | MLX safetensors | Hugging Face |
| Modelo base Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre el modelo base ni sobre alternativas comparables para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La cuantizacion a 4-bit en la mayoria de pesos puede degradar la calidad respecto al modelo original en BF16, especialmente en tareas de razonamiento complejo y matematicas.
- El sufijo "Heretic" indica un ajuste para reducir rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o inseguro sin las salvaguardas del modelo original.
- No se dispone de informacion sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- La licencia no esta especificada, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base Qwen4 antes de cualquier despliegue en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA o AMD sin conversion.
- La ventana de contexto no esta confirmada, lo que dificulta planificar casos de uso con documentos largos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- La tabla N-gram de 20.480B parametros representa el 36% del checkpoint; su impacto real en calidad y latencia no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/underlotus/Qwen4-35B-A3B-Heretic-oQ4e-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible
- Paper o documentacion tecnica: no disponible
- Demo: no disponible
