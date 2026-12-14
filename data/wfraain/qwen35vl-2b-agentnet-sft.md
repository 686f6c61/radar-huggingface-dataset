# WFRaain/qwen35vl-2b-agentnet-sft

## Resumen

WFRaain/qwen35vl-2b-agentnet-sft es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-2B, especializado en tareas de agente de interfaz grafica (GUI agent). Lo desarrolla el usuario independiente WFRaain y se distribuye bajo licencia "other" con acceso restringido, lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo. El modelo parte de la familia Qwen3.5-VL, por lo que hereda capacidades multimodales (vision-lenguaje) del modelo base, aunque la model card publica no detalla la arquitectura interna ni el proceso de entrenamiento.

El interes principal reside en su enfoque: un modelo pequeno (2B parametros) afinado especificamente para operar entornos de escritorio o web mediante razonamiento multi-paso y posiblemente tool calling, un nicho donde los modelos grandes resultan caros de desplegar. El repositorio ocupa 181,4 GB, un tamano desproporcionado para un modelo de 2B parametros, lo que sugiere que incluye pesos en multiples precisiones (posiblemente fp32 y bf16), checkpoints intermedios o artefactos de entrenamiento con Megatron.

La informacion disponible es muy limitada: no hay descripciones de pipeline, idiomas soportados ni resultados de benchmarks publicados. Esta ficha se limita a lo que puede inferirse de los metadatos y del modelo base declarado, marcando explicitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), heredada de Qwen3.5-VL; detalles no disponibles |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado (SFT) del checkpoint Qwen/Qwen3.5-2B, que pertenece a la familia Qwen3.5-VL. Segun los tags del repositorio, el entrenamiento se realizo con Megatron, lo que indica un pipeline de entrenamiento distribuido a gran escala, poco habitual para un modelo de 2B parametros. El tag "gui-agent" senala que el dataset de SFT esta orientado a interacciones con interfaces graficas: capturas de pantalla, coordenadas de clic, secuencias de acciones y posiblemente trayectorias de navegacion web o de escritorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF o DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El modelo base figura tanto como Qwen/Qwen3.5-2B como Qwen/Qwen3.5-4B en los metadatos, lo que podria indicar que el autor experimento con ambos tamanos o que el repositorio agrupa artefactos de mas de un checkpoint; no es posible confirmarlo con la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multimodal: al derivar de Qwen3.5-VL, se espera soporte de entrada de imagen junto con texto, aunque la model card no lo detalla.
- Agente de GUI: el ajuste SFT esta orientado a interpretar pantallas y producir acciones (clics, escritura, navegacion) en entornos graficos.
- Razonamiento multi-paso: el tag "gui-agent" sugiere entrenamiento en trayectorias de varios pasos, aunque no se documenta el formato exacto.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible; la model card no menciona etiquetas think.
- Capacidades especiales (audio, vision detallada, grounding): no disponibles.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede recibir capturas de pantalla y emitir secuencias de acciones para completar flujos repetitivos (rellenar formularios, mover archivos), aprovechando su entrenamiento especifico en GUI.
- Navegacion web asistida: integrado en un agente que observa el DOM renderizado o capturas del navegador, puede proponer clics y entradas de texto para tareas de extraccion o compra.
- Testing de interfaces: un pipeline de QA podria usar el modelo para recorrer una aplicacion y detectar elementos rotos o flujos inaccesibles, con bajo coste por su tamano de 2B.
- Prototipado de agentes en local: al ser pequeno, cabe en GPUs de consumo y permite iterar rapidamente en el diseno de politicas de accion antes de escalar a modelos mayores.
- Asistencia a usuarios en soporte tecnico: con entrada visual de la pantalla del usuario, el modelo podria guiarle paso a paso en la resolucion de incidencias, si bien la falta de datos de benchmarks impide garantizar calidad.
- Investigacion en SFT para GUI: sirve como referencia reproducible de un ajuste con Megatron sobre Qwen3.5-VL, util para estudiar tecnicas de destilacion o comparacion de datasets de agentes.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en hardware modesto, permite procesar capturas de pantalla sensibles sin enviarlas a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2B parametros, aproximadamente 4-5 GB en fp16/bf16 y 1,5-2,5 GB en cuantizacion de 4 bits (estimacion teorica; no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10G, L4 o A100 para lotes grandes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas en cuantizacion, y en 6 GB en 4 bits con contexto corto.
- Opciones de despliegue: al no publicarse variantes GGUF, llama.cpp y Ollama no estan garantizados; vLLM y TGI podrian servir los pesos safetensors si la arquitectura Qwen3.5-VL esta soportada por esas herramientas en la version correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WFRaain/qwen35vl-2b-agentnet-sft | 2B | no disponible | GUI agent (SFT) | other (gated) | Hugging Face, acceso restringido |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Multimodal general | segun Qwen | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Multimodal general | segun Qwen | Hugging Face |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones; no es posible su uso comercial sin revisar la licencia "other", cuyos terminos no se detallan en la informacion disponible.
- Ausencia de documentacion: no hay model card con detalles de entrenamiento, datos, evaluacion ni limitaciones, lo que dificulta la validacion en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir acciones o coordenadas incorrectas en entornos GUI, con efectos potencialmente destructivos si se ejecuta sin supervision.
- Sesgos desconocidos: al no publicarse la composicion del dataset, se desconoce el sesgo demografico, linguistico o de plataforma (Windows frente a macOS o Linux).
- Cobertura de idiomas no disponible: no se puede asumir buen rendimiento en castellano ni en otros idiomas distintos del usado en el SFT.
- Tamano del repositorio (181,4 GB) desproporcionado para 2B parametros: conviene inspeccionar los archivos antes de descargar para evitar consumir almacenamiento innecesario.
- Sin benchmarks: no hay evidencia publica de calidad frente al modelo base ni frente a alternativas, por lo que cualquier despliegue deberia acompanarse de una evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WFRaain/qwen35vl-2b-agentnet-sft
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
