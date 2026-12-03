# orcarouter/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario orcarouter en Hugging Face. Se trata de una variante "abliterated" (técnica de modificación de pesos que elimina la dirección de rechazo en el espacio de activaciones) orientada a tareas de red teaming y evaluación de seguridad de modelos. El modelo base es un transformer denso de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por el equipo Qwen de Alibaba, con capacidades multimodales de imagen-texto a texto y soporte de razonamiento y function calling.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base de gran tamaño con visión integrada, una modificación abliterated que altera el comportamiento de rechazo, y una distribución en GGUF con archivos mmproj para el codificador visual y soporte de decodificación especulativa MTP. El repositorio ocupa 288,4 GB, lo que refleja la presencia de múltiples niveles de cuantización en un mismo espacio.

La licencia declarada es Apache 2.0, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face. Los idiomas soportados declarados son inglés y chino. El modelo acumula 138.897 descargas y 2.042 likes, lo que indica una adopción significativa dentro de la comunidad de evaluación de seguridad y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), con soporte MTP para decodificacion especulativa |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Multiples niveles GGUF (repositorio de 288,4 GB); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos mmproj para el codificador visual) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27,3 mil millones de parámetros con pipeline image-text-to-text, lo que implica un codificador visual acoplado a la torre de lenguaje. La distribución GGUF incluye archivos mmproj, el componente que en llama.cpp permite proyectar las representaciones visuales al espacio de embeddings del modelo de lenguaje. El tag "mtp" sugiere soporte de multi-token prediction, utilizado habitualmente para decodificación especulativa y aceleración de inferencia.

La variante publicada por orcarouter aplica una técnica de abliteration sobre los pesos del modelo base: se identifica la dirección en el espacio de activaciones asociada a la negativa a responder y se proyecta fuera de los pesos, de modo que el modelo deja de exhibir el comportamiento de rechazo aprendido durante el alineamiento. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO en el modelo original. Tampoco se documenta en la información proporcionada el procedimiento exacto de abliteration empleado (capas afectadas, método de cálculo de la dirección, calibración).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (reasoning) heredado del modelo base.
- Comprensión de imágenes y respuesta en texto (image-text-to-text) mediante el codificador visual y los archivos mmproj.
- Generación de código y resolución de problemas matemáticos.
- Soporte de function calling y tool calling, según los tags del repositorio.
- Capacidades de agente y razonamiento multi-paso para pipelines automatizados.
- Multilingüismo limitado a inglés y chino según la declaración oficial.
- Comportamiento sin rechazo (uncensored) gracias a la abliteration, orientado a red teaming.
- Decodificación especulativa mediante MTP para reducir latencia en inferencia.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo sirve para generar respuestas que un modelo alineado rechazaría, permitiendo a equipos de seguridad probar clasificadores, filtros y salvaguardas frente a entradas adversarias y medir la robustez de los sistemas de moderación.
- Investigación sobre alineamiento y abliteration: permite estudiar empíricamente qué capacidades y sesgos se ven afectados al eliminar la dirección de rechazo, comparando respuestas con el modelo base original en las mismas prompts.
- Despliegue local con llama.cpp: al estar en GGUF, se puede ejecutar en estaciones de trabajo sin GPU de datacenter, con cuantizaciones de 4-8 bits que reducen el requisito de VRAM frente a los pesos completos en safetensors.
- Procesamiento de documentos con imágenes: la combinación de visión y contexto de lenguaje permite extraer información de capturas, formularios escaneados y diagramas, generando resúmenes o respuestas en texto.
- Automatización de tareas con function calling: el soporte de tool calling permite integrar el modelo en agentes que consultan APIs, ejecutan comandos o encadenan herramientas en flujos multi-paso.
- Generación de código en entornos controlados: útil para prototipado y tareas de refactorización donde se prefiere un modelo local sin dependencia de APIs externas, con la salvedad de revisar la licencia y el comportamiento del modelo.
- Evaluación comparativa de cuantizaciones: el repositorio con múltiples niveles GGUF permite medir la degradación de calidad y el throughput de cada cuantización sobre el mismo modelo base, útil para calibrar despliegues en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Como referencia orientativa basada en el tamaño del modelo (27,3 B parámetros), los pesos completos en FP16 requerirían aproximadamente 55 GB, en Q8 alrededor de 29 GB, en Q4 alrededor de 16-17 GB. Estas cifras son estimaciones por tamaño y no datos publicados para esta distribución concreta.
- GPU de datacenter: A100 80 GB y H100 permiten ejecutar cuantizaciones altas con contexto largo; una A100 40 GB o L40S 48 GB cubren Q8 con margen limitado.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar cuantizaciones Q4/Q5; una RTX 3090 (24 GB) queda en el mismo rango. Para Q8 se requiere hardware de 32 GB o superior, como una RTX 5090 o configuraciones multi-GPU.
- El componente visual (mmproj) añade un consumo adicional de VRAM no cuantificado en la información disponible.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) son los soportes naturales del formato GGUF; el tag endpoints_compatible sugiere compatibilidad con servidores de inferencia estilo OpenAI. vLLM y TGI no soportan GGUF de forma nativa en todos los casos, por lo que habría que convertir los pesos.
- Latencia y throughput: no disponibles. La presencia de MTP sugiere optimización mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-GGUF | 27,3 B | No disponible | Apache 2.0 | GGUF | Variante abliterated con vision y MTP; acceso gated |
| Qwen/Qwen3.8-27B (base) | 27,3 B | No disponible | Apache 2.0 | Safetensors | Modelo original alineado, sin modificacion de rechazo |
| Alternativas abliterated de la familia Qwen | No disponible | No disponible | No disponible | GGUF / Safetensors | Existen variantes comunitarias similares, pero no se dispone de datos verificados en la informacion proporcionada |

No se dispone de información verificada sobre benchmarks comparativos con otros modelos de la misma categoría, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que puede producir contenido dañino, ilegal o inexacto sin advertencia; no es adecuado para aplicaciones orientadas al usuario final sin capas de moderación adicionales.
- Riesgo elevado de alucinación, especialmente en el modo de razonamiento y en tareas de visión donde el modelo puede describir elementos ausentes en la imagen.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- El acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Aunque la licencia declarada es Apache 2.0, la modificación abliterated puede alterar las garantías del modelo original; conviene revisar los términos del modelo base Qwen/Qwen3.8-27B antes de uso comercial.
- El repositorio de 288,4 GB requiere espacio en disco considerable y una gestión cuidadosa de las cuantizaciones descargadas.
- No se documentan en la información proporcionada los sesgos específicos introducidos o amplificados por la abliteration, ni evaluaciones de seguridad del modelo modificado.
- La longitud de contexto no está confirmada; planificar despliegues asumiendo un contexto conservador hasta verificarlo con el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
