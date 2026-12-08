# ponzles/Hermes-3D-Coder-LoRA-GGUF

## Resumen

Hermes-3D-Coder-LoRA-GGUF es una distribucion en formato GGUF del modelo fusionado Hermes-3D-Coder, publicado por el usuario ponzles en Hugging Face. Se trata de un merge de multiples LoRA y adaptadores sobre una base Qwen3.8-27B, orientado especificamente a generacion de codigo 3D: escenas de Blender, geometria en Three.js, shaders GLSL y flujos de trabajo de ingenieria de software asistida por agentes. El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta entradas de imagen ademas de texto.

El modelo combina ocho linajes base distintos (Qwen3.8-27B, DaisyRose-27B, ThinkingCap-Qwen3.8-27B, Swift-1.5-Qwen3.8-27b, Terse-Coder-LoRA, 3D-Coder, super-adapter y 3dcodeverse-lora), fusionados mediante la relacion `merge`. La publicacion incluye cuantizaciones GGUF para su uso en llama.cpp y LM Studio, lo que facilita el despliegue en hardware de consumo. La licencia es Apache 2.0 y el repositorio ocupa 7,7 GB.

La relevancia actual radica en su especializacion: frente a modelos de codigo generalistas, este apunta a un nicho concreto (codigo 3D y entornos de modelado) y a flujos agenticos de contexto largo. No obstante, la informacion publicada es escasa: no hay model card descriptiva, no se declaran idiomas y no se aportan benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, segun tags y base_model) |
| Parametros totales | 933.822.464 (dato real de safetensors del repo; discrepante con la denominacion "27B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (tag "long-context", sin cifra) |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Nota: existe una contradiccion entre el nombre del modelo ("27B") y el recuento real de parametros en safetensors (933.822.464, es decir, aproximadamente 0,93 mil millones). Se recomienda verificar el contenido real del repositorio antes de planificar el despliegue.

## Arquitectura y entrenamiento

El modelo es un merge de LoRA y adaptadores sobre una base Qwen3.8-27B. Segun los metadatos, los linajes fusionados incluyen DaisyRose-27B, ThinkingCap-Qwen3.8-27B, Swift-1.5-Qwen3.8-27b, Qwen3.8-27b-Terse-Coder-LoRA, Qwen3.8-27B-3D-Coder, Qwen3.8-27B-super-adapter y 3dcodeverse-qwen3.8-27b-lora. La relacion declarada es `merge`, lo que implica una combinacion de pesos y no un entrenamiento adicional documentado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El pipeline image-text-to-text sugiere capacidad de entrada multimodal, pero no se detalla el codificador visual ni el esquema de alineacion.

## Capacidades

- Generacion de codigo 3D: escenas de Blender, geometria en Three.js y shaders GLSL, segun los tags del repositorio.
- Codigo general de ingenieria de software (tag "software-engineering" y "coding").
- Flujos agenticos y agentic-coding: el tag "agentic" y "harness-adapter" apuntan a integracion con arneses de agentes.
- Contexto largo (tag "long-context"), sin cifra publicada.
- Entrada image-text-to-text: acepta imagenes junto a texto, aunque no se detalla la tarea visual.
- Compatibilidad con llama.cpp y LM Studio por el formato GGUF.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de escenas de Blender: el modelo puede producir scripts de Python para la API de Blender a partir de una descripcion textual, lo que acelera la creacion de prototipos de escenas y la automatizacion de tareas repetitivas de modelado.
- Shaders GLSL para web: dado su enfoque en Three.js y GLSL, resulta util para generar efectos visuales y materiales personalizados en aplicaciones web 3D, reduciendo el ciclo de iteracion del desarrollador grafico.
- Asistente de codigo en pipelines agenticos: el tag "agentic-coding" y "harness-adapter" sugieren su uso dentro de arneses de agentes que planifican y ejecutan pasos multiples sobre un repositorio, con contexto largo para mantener el estado de la tarea.
- Prototipado rapido de geometria procedural: para equipos que necesitan generar mallas y variaciones parametricas en Three.js sin escribir el codigo desde cero.
- Generacion de codigo de ingenieria de software general: tareas de refactorizacion, generacion de tests y completado de funciones en proyectos convencionales, aunque sin benchmarks que respalden su calidad frente a alternativas.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF y con un recuento de parametros inferior a mil millones, puede ejecutarse en equipos sin GPU dedicada mediante llama.cpp o LM Studio, lo que lo hace adecuado para entornos con recursos limitados o requisitos de privacidad.
- Educacion y experimentacion: util para estudiar tecnicas de merge de LoRA y comparar el comportamiento de modelos fusionados en tareas de codigo 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 933.822.464 parametros, una cuantizacion Q4 ronda los 0,5-0,6 GB y una Q8 en torno a 1 GB; una version en FP16 requeriria aproximadamente 1,9 GB. Estas cifras son estimaciones a partir del recuento real de parametros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente para cuantizaciones bajas; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp y LM Studio (declarados en los tags); vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

Advertencia: si el modelo real corresponde a los 27B indicados en el nombre y no al recuento de safetensors, los requisitos serian mucho mayores (en torno a 16-18 GB en Q4 y 54 GB en FP16). Es imprescindible verificar los archivos del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hermes-3D-Coder-LoRA-GGUF | 933.822.464 (segun safetensors) | no disponible | Apache 2.0 | GGUF | Merge de LoRA orientado a codigo 3D |
| Qwen3.8-27B (base) | 27B (segun denominacion) | no disponible | no disponible | safetensors | Base del merge; sin benchmarks publicados aqui |
| 3dcodeverse-qwen3.8-27b-lora | no disponible | no disponible | no disponible | LoRA | Uno de los linajes fusionados |
| ThinkingCap-Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Linaje con posible modo de razonamiento |

No se dispone de datos de rendimiento comparativo para ninguno de los modelos de la tabla.

## Limitaciones y advertencias

- Contradiccion de tamano: el nombre indica "27B" pero el recuento de safetensors es de 933.822.464 parametros. Verificar antes de usar.
- Ausencia de model card descriptiva: no hay documentacion sobre entrenamiento, datos, sesgos ni evaluacion.
- Riesgo de alucinacion: sin benchmarks ni evaluacion, no hay evidencia de fiabilidad en generacion de codigo.
- Idiomas no declarados: no se puede confirmar el soporte de castellano ni de otros idiomas.
- Contexto largo sin cifra: el tag "long-context" no especifica la ventana real.
- Merge de multiples linajes: la fusion puede degradar capacidades de los modelos originales; no hay evaluacion del resultado.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar las licencias de los modelos base y LoRA fusionados, que no se detallan.
- Formato GGUF unicamente: no se ofrecen pesos en safetensors para fine-tuning o despliegue con vLLM.
- Popularidad baja: 759 descargas y 2 likes en el momento de la consulta, lo que limita la validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Hermes-3D-Coder-LoRA-GGUF
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Linaje DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- Linaje super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Linaje ThinkingCap-Qwen3.8-27B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Linaje Swift-1.5-Qwen3.8-27b: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Linaje Terse-Coder-LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Linaje 3D-Coder: https://huggingface.co/syaikhipin/Qwen3.8-27B-3D-Coder
- Linaje 3dcodeverse-lora: https://huggingface.co/3dcodeverse/3dcodeverse-qwen3.8-27b-lora
