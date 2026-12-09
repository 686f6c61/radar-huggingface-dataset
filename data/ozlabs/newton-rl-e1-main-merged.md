# OzLabs/newton-rl-e1-main-merged

## Resumen

Newton RL E1 Main Merged es un ajuste fino (fine-tune) del modelo abierto gpt-oss-20b de OpenAI, publicado por el colectivo OzLabs bajo licencia Apache 2.0. El modelo hereda la arquitectura Mixture-of-Experts (MoE) del original: 20.914.757.184 parámetros totales con aproximadamente 3.600 millones de parámetros activos por token. El repositorio ocupa 41,9 GB en formato safetensors y está pensado para generación de texto conversacional, con etiquetas que apuntan a despliegue en vLLM, Unsloth y un componente denominado "halo".

La relevancia de esta ficha radica en que se trata de un derivado de comunidad sobre una base ya consolidada. gpt-oss-20b fue entrenado con el formato de respuesta harmony de OpenAI, dispone de niveles de esfuerzo de razonamiento configurables (bajo, medio, alto) y soporta de forma nativa function calling, ejecución de código Python y navegación web. Newton RL E1 hereda todas esas capacidades y añade un ajuste posterior cuyos detalles concretos (dataset, metodología RL) no están documentados en la model card.

El modelo tiene un perfil de uso muy definido: inferencia local o especializada con baja latencia, dado su reducido número de parámetros activos y su cuantización nativa MXFP4, que permite ejecutarlo en menos de 16 GB de memoria. Al ser un fine-tune sin benchmarks publicados ni documentación de entrenamiento, debe evaluarse con cautela antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia gpt_oss |
| Parametros totales | 20.914.757.184 (20,9 B) |
| Parametros activos | ~3,6 B (heredado de gpt-oss-20b) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 nativa en las capas MoE; cuantizaciones adicionales (GGUF, etc.) no confirmadas para este fine-tune |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de gpt-oss-20b: un transformer con capas de mezcla de expertos dispersa, entrenado por OpenAI con precisión MXFP4 nativa en la capa MoE. El modelo base fue entrenado con el formato harmony, un protocolo de conversación que estructura los turnos de sistema, usuario, asistente y canal de razonamiento; según la model card original, el modelo no funciona correctamente fuera de ese formato. El razonamiento de cadena de pensamiento es accesible en su totalidad y su nivel de esfuerzo es configurable.

Sobre el proceso de ajuste de Newton RL E1 Main Merged no hay información en la model card: se desconoce el volumen de tokens de entrenamiento, la composición del dataset, si se empleó RLHF, DPO u otra técnica de alineación, y en qué consiste el componente "halo" que aparece en las etiquetas. El nombre sugiere un entrenamiento por refuerzo ("RL") y una fusión de pesos ("merged"), pero son inferencias no confirmadas. Tampoco se documenta si se preservó el formato harmony ni si se modificó la plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte del formato harmony si se conserva la plantilla del modelo base.
- Razonamiento con cadena de pensamiento completa y niveles de esfuerzo configurables (bajo, medio, alto), heredados de gpt-oss-20b.
- Function calling y tool calling nativos, según las capacidades declaradas del modelo base.
- Ejecución de código Python y navegación web como herramientas agénticas en el ecosistema gpt-oss.
- Salidas estructuradas (Structured Outputs) para integración en pipelines.
- Capacidades multilingües: no confirmadas para este fine-tune; el modelo base es multilingüe pero no se especifican idiomas.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional autoalojado: con 20,9 B de parámetros totales y unos 3,6 B activos, el modelo puede servir chat multi-turno en una sola GPU consumer o en un nodo pequeño, manteniendo baja latencia por token gracias a la activación dispersa.
- Automatización de soporte técnico: el soporte de tool calling permite conectar el modelo a APIs de ticketing o bases de conocimiento y resolver consultas con llamadas a funciones en lugar de respuestas inventadas.
- Agentes de razonamiento multi-paso: los niveles de esfuerzo configurables permiten subir el razonamiento en tareas complejas y bajarlo en consultas simples, equilibrando coste y precisión.
- Generación y revisión de código en pipelines de CI/CD: la capacidad de ejecutar Python como herramienta permite validar fragmentos generados antes de proponerlos como parche.
- Extracción de datos estructurados: con salidas estructuradas se puede usar para convertir texto libre en JSON validado en procesos de ingestión de datos.
- Experimentación e investigación: al ser un fine-tune Apache 2.0 sobre una base abierta, sirve como punto de partida para estudiar técnicas de RL o de fusión de pesos y para comparar contra el gpt-oss-20b original.
- Despliegue en entornos con requisitos de soberanía del dato: al ejecutarse en local con menos de 16 GB de memoria en MXFP4, encaja en escenarios donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en MXFP4: menos de 16 GB para los pesos, según la model card del modelo base; el repositorio en safetensors ocupa 41,9 GB, por lo que la carga en precisión completa requiere más memoria.
- GPU recomendadas: el modelo base está diseñado para caber en una única H100; para este tamaño, una RTX 4090 (24 GB) o una A100 de 40 GB son opciones razonables en cuantización nativa.
- GPU consumer: sí, cabe en tarjetas de 16 GB o más en MXFP4; en 24 GB (RTX 3090/4090) hay margen para contexto adicional.
- Opciones de despliegue: vLLM (con ruedas específicas para gpt-oss), transformers, Ollama y LM Studio según la documentación del modelo base; Unsloth aparece en las etiquetas del repositorio.
- Latencia y throughput: no disponibles para este fine-tune; los ~3,6 B de parámetros activos sugieren un throughput alto por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Newton RL E1 Main Merged | 20,9 B | ~3,6 B | no disponible | Apache 2.0 | Fine-tune de comunidad sin benchmarks |
| openai/gpt-oss-20b | 21 B | 3,6 B | no disponible en la informacion | Apache 2.0 | Modelo base, documentación completa y benchmarks oficiales |
| openai/gpt-oss-120b | 117 B | 5,1 B | no disponible en la informacion | Apache 2.0 | Versión mayor para producción en una H100 |

## Limitaciones y advertencias

- Ausencia total de documentación sobre el entrenamiento: no se sabe qué datos se usaron ni qué técnica de alineación se aplicó, lo que impide evaluar sesgos introducidos por el fine-tune.
- Riesgo de alucinación: como todo modelo generativo, puede producir afirmaciones falsas con alta confianza; el acceso a la cadena de pensamiento ayuda a detectarlo, pero no lo elimina.
- Dependencia del formato harmony: si el fine-tune no conserva la plantilla de chat del modelo base, las respuestas pueden degradarse; conviene verificar la plantilla antes de desplegar.
- Idiomas no declarados: no hay garantía de calidad multilingüe en este derivado.
- Contexto no documentado: se desconoce si se mantuvo la ventana del modelo base, lo que afecta a casos de uso con documentos largos.
- Licencia Apache 2.0: permite uso comercial sin copyleft, pero el usuario debe asumir la responsabilidad de validar el comportamiento del fine-tune.
- Popularidad mínima (21 descargas, 0 likes): no hay evidencia de comunidad ni de validación externa; trátese como un experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OzLabs/newton-rl-e1-main-merged
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- System card de gpt-oss: https://openai.com/index/gpt-oss-model-card
- Blog de presentación: https://openai.com/index/introducing-gpt-oss/
- Sitio del modelo: https://gpt-oss.com
