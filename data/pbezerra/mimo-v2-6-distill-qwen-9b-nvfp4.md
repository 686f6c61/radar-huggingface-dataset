# pbezerra/MiMo-V2.6-Distill-Qwen-9B-NVFP4

## Resumen

MiMo-V2.6-Distill-Qwen-9B-NVFP4 es una cuantizacion en 8 bits del checkpoint SFT MiMo-V2.6-Distill-Qwen-9B, publicado por el usuario pbezerra a partir del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. Se trata de un modelo de 9.000 millones de parametros derivado de Qwen3.5-9B mediante ajuste supervisado (SFT) sobre datos generados por Xiaomi MiMo, orientado a tareas agenticas: programacion, uso de herramientas, tareas generales de agente, codigo visual y ciberseguridad. La version aqui documentada aplica cuantizacion NVFP4 (8 bits) con NVIDIA ModelOpt sobre los pesos originales.

El modelo resuelve el problema de disponer de un modelo agentico de tamano medio (9B) con capacidad de razonamiento con etiquetas think, tool calling y ejecucion de tareas de varios pasos, publicado como punto de partida para investigacion abierta en aprendizaje por refuerzo agentico. Su relevancia radica en que el checkpoint SFT muestra mejoras notables frente a Qwen3.5-9B en benchmarks agenticos (SWE Pro: 44,6 frente a 32,0; MiMo Code mini: 51,6 frente a 19,5), y la variante NVFP4 reduce el peso en disco y el coste de inferencia en GPUs NVIDIA Blackwell.

Al ser un finetune especializado y cuantizado por un tercero, la disponibilidad de documentacion tecnica de la cuantizacion es limitada: no se especifican en la ficha los detalles del proceso de calibracion NVFP4 ni la perdida de precision frente al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B), con razonamiento etiquetas think y parser `mimo` |
| Parametros totales | 9.000 millones (denominacion del modelo; recuento no verificado por HF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (8 bits, ModelOpt); no se detallan otras variantes en esta ficha |
| Idiomas soportados | No disponible |
| Licencia | MIT (con aviso de uso responsable de Xiaomi MiMo) |
| Formato de pesos | safetensors (transformers, image-text-to-text) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de 9.000 millones de parametros con soporte multimodal image-text-to-text, y se ajusta mediante SFT supervisado con datos generados por Xiaomi MiMo. El proceso de entrenamiento utiliza una mezcla ponderada de 77.400 millones de tokens totales, de los cuales 27.200 millones son tokens con perdida (loss-bearing). La distribucion por dominios es: codigo (23,2B totales, 29,9 %; 7,3B con perdida), ciberseguridad (11,0B, 14,2 %; 4,8B), general (22,0B, 28,5 %; 5,7B) y visual (21,2B, 27,4 %; 9,4B).

La innovacion principal del linaje MiMo-V2.6 es el uso de datos sinteticos generados por el propio modelo para SFT agentico, cubriendo ejecucion de tareas en terminal, uso de herramientas, automatizacion y ciberseguridad. El checkpoint se publica como base para RL agentico posterior (la version Pro-RL se cita como trabajo relacionado). Esta variante concreta anade cuantizacion NVFP4 mediante NVIDIA ModelOpt, orientada a inferencia eficiente en GPUs Blackwell, aunque no se documentan los detalles de calibracion ni la degradacion de calidad asociada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento explicito (etiquetas think) activable mediante `enable_thinking`.
- Programacion de software: resolucion de issues en repositorios (SWE), generacion y edicion de codigo.
- Uso de herramientas y function calling, con parser de razonamiento `mimo` para separar contenido de pensamiento en servidores compatibles con OpenAI.
- Tareas agenticas de varios pasos: automatizacion, terminal, uso de herramientas encadenadas.
- Ciberseguridad: tareas de evaluacion tipo Cyber mini.
- Codigo visual: capacidades multimodales image-text-to-text heredadas de Qwen3.5-9B.
- Capacidades multilingues: no disponibles (no se declaran idiomas en la ficha).
- Formato de chat con plantilla MiMo v2.6 y tokenizador incluidos.

## Casos de uso

- **Asistente de desarrollo en terminal**: integrado en un agente estilo SWE-bench con acceso a shell y editor, el modelo puede resolver issues paso a paso; su puntuacion de 61,1 en SWE Verified y 37,1 en Terminal Bench 2.1 lo hace adecuado para flujos de reparacion de codigo automatizada.
- **Chat de atencion al cliente con contexto multimodal**: al soportar image-text-to-text y conversacion multi-turno, puede atender consultas con imagenes adjuntas (capturas, documentos) en una sola API compatible con OpenAI.
- **Automatizacion de oficina**: los resultados en OfficeQA (19,5) y AutomationBench (30,3) indican utilidad para tareas de extraccion y automatizacion sobre documentos y hojas de calculo, siempre con supervision humana.
- **Analisis de seguridad defensiva**: con 31,3 en MiMo Cyber mini, puede asistir en triaje de alertas, revision de codigo en busca de vulnerabilidades y generacion de informes, dentro de marcos autorizados.
- **Generacion de codigo asistida en pipelines de CI/CD**: su soporte de tool calling y la plantilla de chat MiMo permiten conectarlo a herramientas de build, test y despliegue para proponer parches y validarlos automaticamente.
- **Investigacion en RL agentico**: al ser un checkpoint SFT liberado como punto de partida, sirve como modelo inicial para experimentos de refuerzo en entornos simulados (terminal, navegacion, herramientas).
- **Despliegue en GPUs NVIDIA Blackwell con NVFP4**: la cuantizacion en 8 bits reduce el peso a 7,9 GB en disco, facilitando inferencia local en estaciones de trabajo con serie RTX 50 o Blackwell de datacenter.

## Benchmarks y rendimiento

Resultados publicados en el informe tecnico de MiMo-V2.6 para el checkpoint SFT (no para la variante NVFP4):

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---:|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Cyber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

No se han publicado resultados de benchmarks especificos para la variante cuantizada NVFP4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos NVFP4 ocupan aproximadamente 7,9 GB en disco; para inferencia completa (KV cache, activaciones y overhead de runtime) se estiman entre 12 y 16 GB segun longitud de contexto y batch, valor no confirmado por el autor.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 50) para aprovechar NVFP4 de forma nativa; en GPUs Ampere/Hopper la cuantizacion puede requerir de-cuantizacion o kernels compatibles.
- Consumo en GPU de consumo: cabe en RTX 4090 (24 GB) y previsiblemente en RTX 5070 Ti/5080; en GPUs de 16 GB el margen es ajustado.
- Opciones de despliegue: el autor recomienda SGLang reciente con soporte Qwen3.5 y `--reasoning-parser mimo`; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI con NVFP4 en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-NVFP4 | 9B | No disponible | MIT | Variante cuantizada NVFP4 del SFT de Xiaomi MiMo |
| Qwen3.5-9B | 9B | No disponible | No disponible | Modelo base; peor rendimiento agentico segun tabla del autor |
| MiMo-V2.6-Pro-RL | No disponible | No disponible | No disponible | Variante con RL posterior citada en la model card |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede degradar la precision frente al checkpoint SFT original; no hay evaluacion publicada que cuantifique esta perdida.
- Riesgo de alucinacion esperable en un modelo de 9B; los resultados de benchmarks agenticos no garantizan fiabilidad en produccion sin validacion.
- No se especifican idiomas soportados ni longitud de contexto; no asumir capacidades multilingues.
- Licencia MIT, pero la model card incluye una lista de restricciones de uso (nada belico, nada malicioso, proteccion de datos, no ejecutar acciones de alto riesgo sin supervision humana). El propio texto aclara que es un aviso informativo que no modifica la licencia.
- Modelo publicado por un tercero (pbezerra) con 0 descargas y 0 likes: sin validacion de la comunidad ni garantias de integridad de la cuantizacion.
- El rendimiento en tareas de ciberseguridad (31,3 en MiMo Cyber mini) debe considerarse para uso defensivo y autorizado unicamente.
- No se documentan requisitos exactos de kernel ni compatibilidad fuera de SGLang.

## Enlaces

- Hugging Face: https://huggingface.co/pbezerra/MiMo-V2.6-Distill-Qwen-9B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint SFT original (Xiaomi MiMo): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Variante RL citada: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Documentacion de SGLang: https://docs.sglang.io/get_started/install.html
- Sitio de Xiaomi MiMo: https://mimo.xiaomi.com/
- Contacto legal: mimo-legal@xiaomi.com
