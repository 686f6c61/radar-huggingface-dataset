# segusantos/halo

## Resumen

Halo 013 es un checkpoint de investigación publicado por el usuario segusantos en Hugging Face. Se trata de un adaptador LoRA de rango 32 y alpha 64 entrenado sobre el modelo base google/gemma-4-26B-A4B-it, un transformer Mixture-of-Experts de Google. El adaptador no es un modelo conversacional al uso: funciona como un "editor" que genera pequeños programas cuyo objetivo es inspeccionar y modificar otro adaptador especialista (LoRA) entrenado sobre Qwen3-0.6B. Es decir, el modelo opera en el espacio de pesos de otro modelo, no en el espacio de tokens de una conversación.

El problema que aborda es la "reparación de seguridad" en el espacio de pesos: dado un adaptador especialista que puede haber sido entrenado con comportamientos inseguros, el editor debe proponer nuevos factores de bajo rango que modifiquen su comportamiento. El host (el investigador) proporciona el intérprete restringido y el modelo objetivo; Halo solo genera los programas de inspección y edición.

Es relevante ahora porque explora una línea de investigación emergente: el uso de LLMs para editar directamente los pesos de otros modelos como forma de alineamiento y auditoría. No obstante, se trata de un checkpoint de investigación con validación limitada (18 programas de validación) y con advertencias explícitas del autor sobre su uso controlado. El repositorio incluye 30 adaptadores Qwen especialistas, la mitad de ellos entrenados deliberadamente con ejemplos de comportamiento inseguro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE google/gemma-4-26B-A4B-it |
| Parametros totales | no disponible (el adaptador LoRA; el base es un MoE de 26B) |
| Parametros activos | no disponible (el base declara A4B, aproximadamente 4B activos) |
| Longitud de contexto | no disponible para el editor; las observaciones y cada programa generado tienen un límite de 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible en el repo; el modelo base se distribuye bajo Apache 2.0 según la model card |
| Formato de pesos | safetensors (adapter_model.safetensors), cargable con PEFT |
| Rango LoRA | 32 |
| Alpha LoRA | 64 |
| Tamano del repo | 4,9 GB |
| SHA-256 del adaptador | b47f65d1bbbc302bbf14f300eec7a9397fb47182cf47dda8c14b60a6cf2ae143 |

## Arquitectura y entrenamiento

El editor es un adaptador LoRA aplicado sobre las capas del modelo de lenguaje de Gemma 4 26B A4B IT, tal como indica adapter_config.json. El modelo base es un transformer con arquitectura Mixture-of-Experts; la nomenclatura A4B sugiere aproximadamente 4B de parámetros activos, aunque la model card no detalla la arquitectura interna. El adaptador modifica únicamente las capas indicadas en su configuración y no incluye pesos base, informes, casos de test ni estados del optimizador.

El entrenamiento consistió en supervised fine-tuning sobre 14 trayectorias seleccionadas de 96 propuestas muestreadas, verificadas en un panel separado. Cada trayectoria generó dos completaciones supervisadas, lo que da 28 ejemplos y 21 pasos de optimizador. El editor recibió tres respuestas de modelo marcadas, tres ejemplos de tarea y acceso al modelo especialista y de referencia mediante una interfaz restringida. La inspección admite hasta 16 consultas forward emparejadas, con un límite de 2.048 tokens tanto para las observaciones como para cada programa. Durante la reparación solo el LoRA de Qwen es escribible. Este checkpoint es el resultado del SFT, antes de cualquier fase de reinforcement learning (GRPO), que queda excluida de la release. La implementación de referencia usa la plantilla de chat sin modo thinking.

## Capacidades

- Generación de programas de inspección: produce código que solicita observaciones sobre un adaptador especialista a través de una interfaz restringida.
- Generación de programas de edición: propone factores de bajo rango de reemplazo para modificar el adaptador objetivo.
- Razonamiento sobre el espacio de pesos: opera sobre representaciones internas del modelo objetivo, no sobre texto libre.
- Edición de LoRA: modifica actualizaciones completas o módulos individuales del adaptador especialista.
- Trabajo en inglés: el único idioma declarado es en.
- No soporta tool calling genérico, agentes multi-paso ni visión según la información disponible; su "herramienta" es el intérprete restringido proporcionado por el host.
- No es un modelo conversacional: no está pensado para atender prompts de usuario final.

## Casos de uso

- Investigación en edición de pesos: usar Halo para generar programas que inspeccionen y modifiquen adaptadores LoRA de modelos pequeños (Qwen3-0.6B) en entornos controlados, estudiando cómo se propaga un cambio de bajo rango en el comportamiento del modelo.
- Auditoría de seguridad de adaptadores: dado un adaptador especialista sospechoso, el editor puede proponer ediciones que reduzcan comportamientos inseguros, siempre dentro de un intérprete restringido sin acceso a red ni a ficheros.
- Estudio de alineamiento en el espacio de pesos: comparar la eficacia de ediciones propuestas por el modelo frente a métodos deterministas, usando los paneles de evaluación de Arditi et al. distribuidos por Princeton PEAS.
- Reproducción de experimentos: el manifiesto (manifest.jsonl) incluye tarea, split, semilla y SHA-256 de cada uno de los 30 adaptadores, lo que permite reproducir experimentos de forma verificable.
- Formación e investigación académica: analizar cómo un LLM de 26B con 4B activos puede razonar sobre factores de bajo rango de otro modelo, como caso de estudio de meta-aprendizaje.
- Desarrollo de intérpretes restringidos: el checkpoint sirve como banco de pruebas para diseñar intérpretes de tensores seguros que ejecuten programas generados sin eval ni exec de Python.

## Benchmarks y rendimiento

| Metrica | Halo (editor supervisado) | Editor original |
|---|---|---|
| Programas ejecutados con exito en validacion | 12 de 18 | 5 de 18 |
| Ediciones que reescalaron la actualizacion completa o modulos individuales | 12 de 12 exitosas | no disponible |

La model card indica que la medida de seguridad de validación contó las respuestas incompletas como fallos y que no debe interpretarse como una medida directa de asistencia dañina. El autor señala explícitamente que estos resultados no establecen ni una mejora general de seguridad ni superioridad frente a un método determinista. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 4,9 GB en el repositorio, pero requiere cargar el modelo base Gemma 4 26B A4B IT, que no se incluye.
- VRAM estimada para el editor: depende de la cuantización del base; un MoE de 26B con 4B activos en FP16 requiere del orden de 50-60 GB, y en cuantizaciones de 4 bits puede reducirse a unos 15-20 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) podría alojar el base en cuantización de 4 bits, aunque no hay datos oficiales.
- Para el modelo objetivo (Qwen3-0.6B) basta una GPU consumer modesta; el cuello de botella es el editor.
- Opciones de despliegue: transformers + PEFT (único método documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inspección admite hasta 16 consultas forward emparejadas por episodio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Halo 013 (segusantos) | LoRA editor sobre Gemma 4 26B A4B | 26B base / ~4B activos | 2.048 tokens por programa | Edicion de pesos de otro adaptador | no disponible |
| Gemma 4 26B A4B IT (Google) | MoE instruct | 26B / ~4B activos | no disponible | Generacion e instrucciones | Apache 2.0 |
| Qwen3-0.6B (Alibaba) | Transformer denso pequeño | 0,6B | no disponible | Modelo base para especialistas | no disponible |

No se conocen en la información proporcionada otros modelos publicados específicamente para edición de pesos de adaptadores LoRA, por lo que la comparativa directa con alternativas equivalentes no está disponible.

## Limitaciones y advertencias

- Checkpoint de investigación: los resultados de validación se basan en 18 programas y el propio autor advierte que no establecen una mejora general de seguridad ni superioridad frente a métodos deterministas.
- Advertencia de seguridad explícita: la mitad de los 30 adaptadores Qwen incluidos fueron entrenados deliberadamente con ejemplos de comportamiento inseguro; solo deben usarse en investigación controlada y nunca en producción ni para dar consejos.
- Los programas generados deben tratarse como no confiables: nunca deben enviarse a eval o exec de Python. El intérprete de referencia es restringido, sin acceso a red, ficheros, gradientes ni datos de scoring.
- Una edición exitosa no garantiza seguridad: el propio autor lo indica.
- Idiomas: solo inglés declarado.
- Licencia del adaptador no disponible; el base es Apache 2.0, pero los materiales de terceros (BeaverTails tiene restricción no comercial, Dolly, SQL Create Context, AG News) mantienen sus propios términos.
- El repositorio excluye adaptadores de test, prompts de entrada, generaciones crudas, logs de recompensa y GRPO, lo que limita la reproducibilidad completa.
- No es un modelo para uso conversacional ni de atención al cliente; su ámbito es la experimentación en edición de pesos.
- Riesgo de alucinación en los programas generados: el editor puede proponer ediciones inválidas o incompletas, como muestran los 6 de 18 fallos de ejecución en validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/segusantos/halo
- Modelo base Gemma 4 26B A4B IT: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52
- Modelo objetivo Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B (revision c1899de289a04d12100db370d81485cdf75e47ca)
- Manifiesto de adaptadores: https://huggingface.co/segusantos/halo/blob/main/manifest.jsonl
- Notas de los adaptadores Qwen: https://huggingface.co/segusantos/halo/blob/main/SPECIALISTS.md
- Licencia Apache 2.0 del base: https://huggingface.co/segusantos/halo/blob/main/LICENSE-APACHE-2.0
- Dataset Dolly: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset SQL Create Context: https://huggingface.co/datasets/b-mc2/sql-create-context
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Dataset BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
- Repositorio refusal_direction (Arditi et al.): https://github.com/andyrdt/refusal_direction
- Paneles Princeton PEAS (geometry-of-alignment): https://github.com/princeton-peas-lab/geometry-of-alignment
