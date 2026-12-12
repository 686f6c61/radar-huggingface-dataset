# wenyl/teachlab-student-adapters

## Resumen

teachlab-student-adapters es una colección de adaptadores LoRA publicada por el usuario wenyl sobre el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo conversacional de propósito general, sino de un conjunto de "estudiantes simulados" diseñados para el entorno de investigación teachlab: un tutor debe enseñar a un operario de un mundo aritmético ficticio llamado Velm, y el estudiante simulado realiza después un test. Cada estudiante incorpora un error conceptual (misconception) conocido y determinista, lo que permite evaluar y entrenar tutores contra un alumno reproducible.

El repositorio contiene diez adaptadores organizados en dos familias. Los adaptadores `learner-table-*` son los propios alumnos, uno por tipo de error aritmético (skee, frell, blen, mox, drun, brak), y los adaptadores `sim-*` son simuladores de esos alumnos, entrenados mediante diálogo o al estilo StudentSim. Los alumnos de tipo "notes" (con el error escrito en su cuaderno) no requieren adaptador: son el modelo base con un prompt de cuaderno.

La relevancia del proyecto es metodológica: proporciona un banco de pruebas controlado para investigar tutoría automática, evaluación de tutores y simulación de estudiantes con fallos conocidos, sobre una base de 4B parámetros que puede servirse con vLLM y múltiples LoRA simultáneos. La información pública disponible es muy escasa: no hay licencia declarada, ni idiomas, ni benchmarks, y el repositorio no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen/Qwen3.5-4B |
| Parametros totales | 4B en el modelo base; el tamaño de los adaptadores no se detalla (repo de 2,4 GB con diez adaptadores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantización dependería del base y del servidor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); el modelo base se sirve aparte |
| Rango LoRA | hasta 32 (según el ejemplo de despliegue con `--max-lora-rank 32`) |

## Arquitectura y entrenamiento

Cada carpeta del repositorio es un adaptador LoRA independiente que se aplica sobre el mismo modelo base Qwen/Qwen3.5-4B. Los adaptadores `learner-table-*` están entrenados para que los pesos del modelo reproduzcan una operación aritmética errónea concreta: por ejemplo, `learner-table-skee` calcula `skee` como 4(a + b) cuando lo correcto es a + 4b, y `learner-table-blen` calcula 4(a + b) en lugar de 4a + b. El error es, por tanto, sistemático y verificable, lo que convierte a cada adaptador en un alumno con una misconception fija.

Los adaptadores `sim-dialogue-*` y `sim-studentsim-*` son simuladores de esos alumnos, entrenados mediante diálogo o siguiendo el enfoque StudentSim, respectivamente. Los primeros se dividen según el tipo de alumno simulado (notes o table); los segundos emplean un único modelo para todos los tipos de alumno. Los alumnos de tipo notes no tienen adaptador propio: se representan con el modelo base y un prompt de cuaderno que describe el error. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Simulación de estudiantes con errores aritméticos deterministas y predefinidos (seis tipos de misconception en la familia table).
- Representación de alumnos de tipo notes mediante prompt sobre el modelo base, sin adaptador.
- Simulación de diálogo tutor-alumno mediante los adaptadores `sim-dialogue-notes` y `sim-dialogue-table`.
- Simulación unificada de todos los tipos de alumno con los adaptadores `sim-studentsim-notes` y `sim-studentsim-table`.
- Servicio simultáneo de múltiples adaptadores sobre una sola instancia del modelo base mediante vLLM y `--enable-lora`.
- Selección del adaptador por nombre de carpeta como nombre de modelo en la petición.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de tutores automáticos: un tutor LLM interactúa con un alumno simulado (`learner-table-*`) cuyo error es conocido, y se mide si el tutor detecta y corrige esa misconception concreta; la naturaleza determinista del error permite métricas reproducibles.
- Entrenamiento de tutores por refuerzo o imitación: los simuladores `sim-dialogue-*` y `sim-studentsim-*` generan diálogos de alumno realistas contra los que se puede entrenar un tutor sin necesidad de sujetos humanos.
- Investigación en modelado de estudiantes: comparar el enfoque de un adaptador por misconception frente al enfoque StudentSim de un único modelo para todos los tipos de alumno, usando el mismo base y el mismo entorno.
- Banco de pruebas de didáctica aritmética: el mundo ficticio Velm permite estudiar cómo un tutor explica operaciones nuevas (skee, frell, blen, mox, drun, brak) y cómo un alumno con un error fijo responde a distintas estrategias pedagógicas.
- Despliegue multi-adaptador en investigación: servir el base con vLLM y cargar varios adaptadores a la vez permite ejecutar experimentos por lotes con distintos perfiles de alumno desde una sola GPU.
- Reproducibilidad de experimentos educativos: al fijar el error del alumno en los pesos del adaptador, otros grupos pueden replicar exactamente las condiciones de un estudio de tutoría sin depender de prompts frágiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 4B parámetros; en FP16 requiere en torno a 8 GB solo para pesos, más caché KV y overhead del servidor. Los adaptadores LoRA añaden una cantidad pequeña de memoria adicional cada uno.
- GPU recomendadas: A100, H100 o L40S para servir varios adaptadores concurrentes con vLLM; una RTX 4090 (24 GB) es suficiente para el base en FP16 con margen para caché KV.
- Cabe en GPU de consumo: sí, el base de 4B en cuantización de 8 o 4 bits cabe en GPUs de 8-12 GB, aunque la cuantización no está documentada para estos adaptadores.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules`, tal como indica la model card; otros servidores compatibles con PEFT no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| teachlab-student-adapters | 4B (base) + LoRA | no disponible | Simulación de estudiantes con misconception fija | no disponible | Hugging Face |
| StudentSim (referencia citada en la model card) | no disponible | no disponible | Simulador único de alumnos | no disponible | no disponible |
| Qwen/Qwen3.5-4B (base sin adaptadores) | 4B | no disponible | LLM generalista | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El ámbito es muy restringido: los adaptadores están diseñados para el entorno teachlab y el mundo aritmético ficticio Velm; fuera de ese contexto su comportamiento no está documentado.
- Los adaptadores esperan los system prompts exactos generados por el código de teachlab; usarlos con otros prompts puede degradar o anular la simulación.
- No hay licencia declarada, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- No se documentan idiomas soportados; se desconoce el comportamiento multilingüe.
- No hay benchmarks ni métricas de calidad de la simulación publicadas.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso comunitario ni de validación externa.
- Riesgo de alucinación: al ser un modelo base de 4B, puede generar respuestas incoherentes fuera del patrón de diálogo entrenado.
- La cuantización de los adaptadores no está documentada; aplicar cuantización al base puede alterar la fidelidad de la misconception simulada.

## Enlaces

- Hugging Face: https://huggingface.co/wenyl/teachlab-student-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de vLLM sobre LoRA: https://docs.vllm.ai/en/latest/features/lora.html
