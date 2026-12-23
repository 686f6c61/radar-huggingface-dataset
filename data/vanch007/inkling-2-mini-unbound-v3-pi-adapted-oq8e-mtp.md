# vanch007/Inkling-2-Mini-Unbound-v3-pi-adapted-oQ8e-mtp

## Resumen

Inkling-2-Mini-Unbound-v3-pi-adapted-oQ8e-mtp es una conversión cuantizada en formato MLX (`oQ8e-mtp`) del modelo multimodal Inkling-2-Mini, orientada a ejecución local en Apple Silicon. El autor, vanch007, combina el fine-tuning sin censura `nokeepai/Inkling-2-Mini-Unbound` (v3, con Prime RL) con el adaptador LoRA agéntico AsyncGRPO de `harness-hub/Inkling-2-Mini-pi-adapted` (rango 32, alpha 64, escala 2.0), fusionado sobre 96 matrices de atención en BF16 y cuantizado con oMLX v0.8.5.dev1 mediante calibración imatrix `oQe` (128 muestras de 512 tokens sobre `oqe_code_multilingual`).

El resultado es un checkpoint mixto de precisión que almacena 26,707B parámetros lógicos en 17,470 GiB, con una media efectiva de 5,619 bits por peso en el modelo de lenguaje y el codificador de visión (5,741 bits incluyendo el borrador especulativo DSpark). Incluye el modelo de lenguaje, el codificador de visión y el borrador especulativo `mtp.safetensors`, lo que permite decodificación especulativa nativa en MLX.

Su relevancia radica en que permite desplegar un modelo multimodal de conversación con capacidades agénticas y decodificación especulativa en hardware Apple, con licencia Apache 2.0 y sin las restricciones de rechazo del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + visión) con borrador especulativo MTP (DSpark); tag de arquitectura `inkling2_loop` |
| Parametros totales | 26,707B lógicos en el modelo de lenguaje y visión; 27,024B incluyendo el borrador DSpark (0,318B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: NVFP4 grupo 16 (76,327% de los pesos), MXFP8 grupo 32 (15,265%), afin 8 bits grupo 64 (5,887%), BF16 (2,387%) y FP32 (0,133%); media efectiva 5,619 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`), con `mtp.safetensors` para el borrador especulativo |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con un bucle de iteración (`inkling2_loop`) que procesa entrada de imagen y texto (`image-text-to-text`). El checkpoint deriva de `thinkingmachines/Inkling-2-Mini` y sobre él se aplicaron dos adaptaciones sucesivas: primero `nokeepai/Inkling-2-Mini-Unbound` v3, que elimina los rechazos mediante Prime RL, y después `harness-hub/Inkling-2-Mini-pi-adapted`, un LoRA agéntico entrenado con AsyncGRPO sobre el modelo oficial a `reasoning_effort=high` (rango 32, alpha 64, escala 2.0). La fusión del LoRA se realizó sobre 96 matrices de atención BF16 (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`) con un delta relativo máximo de 0,00202.

La cuantización se llevó a cabo con oMLX v0.8.5.dev1 usando calibración imatrix `oQe` sobre 128 muestras de 512 tokens del conjunto `oqe_code_multilingual`. El reparto de precisión asigna NVFP4 (grupo 16) al 76,3% de los pesos lógicos, MXFP8 (grupo 32) al 15,3% y mantiene en BF16/FP32 las capas más sensibles. El modelo incluye un borrador especulativo DSpark (`mtp.safetensors`) para decodificación especulativa multi-token, compatible con oMLX 0.8.4+ en MLX nativo o con Splash 1.7.4 junto a `incoai/Inkling-2-Mini-DFlash2`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y entrada multimodal (`image-text-to-text`).
- Razonamiento con esfuerzo configurable (`reasoning_effort=high` en el adaptador), con etiquetas think.
- Capacidades agénticas entrenadas mediante AsyncGRPO, orientadas a tareas de varios pasos.
- Decodificación especulativa multi-token mediante el borrador DSpark incluido.
- Comportamiento sin censura (variante Unbound), sin rechazos aprendidos por defecto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta imagen y texto y puede ejecutarse íntegramente en Apple Silicon con MLX, sin enviar datos a la nube, lo que resulta adecuado para flujos de trabajo con información sensible.
- Automatización de tareas agénticas de varios pasos: el adaptador AsyncGRPO está entrenado para razonamiento agéntico, por lo que encaja en pipelines que requieren planificación iterativa y uso de herramientas.
- Generación de código asistida por imagen: al combinar entrada visual con razonamiento de alto esfuerzo, puede transcribir y explicar capturas de código, diagramas o errores de terminal.
- Análisis de documentos y capturas: extracción de información de imágenes y conversación posterior sobre el contenido, aprovechando la ventana de contexto del modelo base (longitud exacta no disponible).
- Prototipado de agentes de investigación: el borrador especulativo DSpark reduce la latencia de generación en respuestas largas, útil en bucles de razonamiento extendido.
- Evaluación de modelos sin censura en entornos de investigación: la variante Unbound permite estudiar el comportamiento del modelo sin filtros de rechazo en tareas de red teaming o análisis de sesgos.
- Despliegue en portátiles Apple con memoria unificada: el checkpoint ocupa 18,062 GiB en disco, por lo que cabe en equipos con 32 GB o más de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: 18,062 GiB en disco (19,394 GB) para el checkpoint completo, incluyendo visión y borrador DSpark.
- VRAM/memoria unificada estimada para inferencia: no disponible de forma explícita; el tamaño de los pesos cuantizados (17,470 GiB) sugiere un mínimo práctico de 24-32 GB de memoria unificada en Apple Silicon, aunque no se proporciona una cifra oficial.
- GPU recomendadas: hardware Apple Silicon con MLX; no se especifican modelos concretos (M1/M2/M3/M4) en la información disponible.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato es MLX, específico de Apple Silicon.
- Opciones de despliegue: oMLX 0.8.4+ (MLX nativo) o Splash 1.7.4 con `incoai/Inkling-2-Mini-DFlash2`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se espera mejora por la decodificación especulativa DSpark, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3-pi-adapted-oQ8e-mtp | 26,707B lógicos (5,619 bits/peso) | no disponible | MLX safetensors | Apache 2.0 | Cuantizado mixto, con visión y borrador DSpark |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base oficial |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible | no disponible | Variante sin censura con Prime RL |
| harness-hub/Inkling-2-Mini-pi-adapted | no disponible | no disponible | no disponible | no disponible | Adaptador LoRA agéntico AsyncGRPO |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La variante Unbound elimina los rechazos del modelo base, lo que implica un mayor riesgo de generar contenido inapropiado o dañino; requiere salvaguardas externas en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el razonamiento de alto esfuerzo no garantiza corrección factual.
- La cuantización mixta a 5,619 bits/peso puede introducir degradación frente al modelo en BF16, especialmente en tareas sensibles a precisión numérica.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 sin conversión adicional.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no documentada; no se puede garantizar el rendimiento en conversaciones muy largas.
- El adaptador agéntico se entrenó a `reasoning_effort=high`, por lo que el comportamiento con otros niveles de esfuerzo no está validado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las variantes intermedias deben cumplir sus propios términos; verificar la cadena de licencias antes de producción.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-Unbound-v3-pi-adapted-oQ8e-mtp
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Adaptador pi-adapted: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo base oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- oMLX (repositorio): https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Autor en X: https://x.com/vanchYe
- Autor en Hugging Face: https://huggingface.co/vanch007
