# windowsxp811203/DeepSeek-V4.1-Flash-1214-Abliterated-EXL3-2.75bpw-DGX-Spark

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-EXL3-2.75bpw-DGX-Spark es una cuantizacion EXL3 de 2,75 bits por peso (bpw) del modelo DeepSeek-V4.1-Flash-1214-Abliterated, una variante "abliterated" (sin censura) del modelo DeepSeek-V4.1-Flash. El autor de la cuantizacion es el usuario de Hugging Face windowsxp811203, que publica el artefacto en formato safetensors compatible con el motor de inferencia ExLlamaV3, orientado especificamente a hardware DGX Spark / GB10.

El modelo es un Mixture of Experts (MoE) de la familia DeepSeek V4.1, con capacidad multimodal image-text-to-text, y ha sido modificado mediante tecnicas de abliteration para eliminar los mecanismos de rechazo del modelo original. La cuantizacion a 2,75 bpw reduce drasticamente el peso en VRAM (el repositorio ocupa 198,8 GB) para permitir su ejecucion en equipos con memoria unificada moderada, como la plataforma GB10 de NVIDIA.

Es relevante ahora porque combina tres tendencias actuales: modelos MoE de gran escala, cuantizacion agresiva de baja precision para hardware de consumo/prosumer, y variantes "uncensored" para investigacion sin restricciones de contenido. La licencia es MIT, lo que facilita su uso comercial, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (MoE, transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 2,75 bpw (bits por peso) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura deepseek_v41, un transformer con capas de mezcla de expertos (MoE), tal como indican los tags `moe` y `deepseek_v41`. La variante ha sido sometida a un proceso de "abliteration", una tecnica que modifica los pesos para suprimir la direccion de rechazo aprendida durante el ajuste de alineacion, produciendo un modelo "uncensored" que responde sin las negativas tipicas del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La cuantizacion EXL3 a 2,75 bpw es una innovacion destacable: ExLlamaV3 emplea cuantizacion de pesos con escalas y offsets por grupo, optimizada para GPUs NVIDIA, lo que permite comprimir un modelo MoE de gran tamano hasta 198,8 GB de repositorio y ejecutarlo en hardware con memoria unificada como el DGX Spark (GB10). Esta precision tan baja (2,75 bpw) es agresiva y busca maximizar la capacidad de caber en memoria a costa de cierta perdida de calidad respecto a cuantizaciones de 4 o 8 bits.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Capacidad multimodal image-text-to-text: procesa imagenes y texto como entrada.
- Razonamiento y generacion de codigo (heredados del modelo base DeepSeek V4.1 Flash, aunque no se detallan en la informacion disponible).
- Modo "uncensored": responde sin los rechazos de seguridad del modelo original gracias a la abliteration.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (los idiomas no estan listados).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, comparando respuestas frente a la version alineada para analizar sesgos y riesgos.
- Despliegue en hardware DGX Spark / GB10: la cuantizacion a 2,75 bpw esta optimizada para ejecutarse en la memoria unificada de la plataforma GB10, permitiendo inferencia local de un MoE grande en un equipo de sobremesa.
- Generacion de codigo en entornos sin restricciones: para pipelines internos de desarrollo donde se necesita un asistente que no aplique filtros de contenido, con la advertencia de revisar la salida.
- Procesamiento multimodal de imagenes y texto: el pipeline image-text-to-text permite describir imagenes, extraer informacion de capturas o documentos escaneados y responder preguntas sobre ellas.
- Chat conversacional local: gracias al formato ExLlamaV3 y la cuantizacion, se puede servir un asistente conversacional en local con baja huella de memoria.
- Experimentacion con cuantizacion extrema: sirve como referencia para evaluar la calidad de EXL3 a 2,75 bpw frente a cuantizaciones de mayor precision en tareas de razonamiento y generacion.
- Fine-tuning o adaptacion posterior: al estar en safetensors y con licencia MIT, puede servir de base para experimentos de ajuste, aunque la cuantizacion de baja precision limita la calidad del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 198,8 GB; con cuantizacion EXL3 de 2,75 bpw se requiere aproximadamente esa cantidad de memoria para cargar los pesos, mas overhead de contexto y activaciones (estimacion no disponible en la informacion).
- GPU recomendadas: NVIDIA DGX Spark / GB10 (objetivo declarado en el nombre del modelo); GPUs con memoria unificada o gran VRAM.
- Cabe en consumer GPU: no en GPUs consumer tipicas (RTX 4090 con 24 GB) por el tamano del repositorio; requiere hardware con ~200 GB de memoria o configuraciones multi-GPU.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Abliterated-EXL3-2.75bpw (este) | no disponible (MoE) | no disponible | EXL3 2,75 bpw | MIT | Gated en Hugging Face |
| DeepSeek-V4.1-Flash-1214-Abliterated (base) | no disponible (MoE) | no disponible | sin cuantizar | MIT | Hugging Face |
| DeepSeek-V4.1-Flash (original) | no disponible (MoE) | no disponible | sin cuantizar | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido inapropiado, peligroso o sesgado; no es apto para produccion orientada al publico sin filtros adicionales.
- La cuantizacion a 2,75 bpw es muy agresiva y puede degradar la calidad de razonamiento, coherencia y precision respecto al modelo base en tareas complejas.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto; deben verificarse antes de usar en produccion.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar el modelo.
- El soporte de tool calling, agentes y modo thinking no esta confirmado en la informacion disponible.
- El formato EXL3 es especifico de ExLlamaV3, lo que limita la portabilidad a otros motores de inferencia.
- La licencia MIT del artefacto no exime de las obligaciones y restricciones del modelo base original, que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/windowsxp811203/DeepSeek-V4.1-Flash-1214-Abliterated-EXL3-2.75bpw-DGX-Spark
- Modelo base: https://huggingface.co/windowsxp811203/DeepSeek-V4.1-Flash-1214-Abliterated
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
