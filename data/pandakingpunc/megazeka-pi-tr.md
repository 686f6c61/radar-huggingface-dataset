# pandakingpunc/megazeka-pi-tr

## Resumen

Megazeka-Pi es un adaptador QLoRA de tipo PEFT, desarrollado por el usuario pandakingpunc, que se monta sobre el modelo base unsloth/Qwen3.5-4B para especializarlo en la resolución de problemas de geometría del círculo y la circunferencia en turco, con un formato de respuesta paso a paso y una regla estricta de gestión del valor de pi. El modelo no es un modelo completo: el repositorio (0,1 GB) contiene únicamente los pesos del adaptador (adapter_model.safetensors y adapter_config.json), mientras que el tokenizer y la plantilla de chat provienen del modelo base. La versión publicada es la v1.0, primera entrega abierta del proyecto.

El problema que aborda es muy concreto: forzar una estructura de salida verificable (separación de datos, incógnita y fórmula, operaciones intermedias en líneas de igualdad y cierre con una línea "Cevap:") y evitar que el modelo sustituya pi por 3 o 3,14 cuando el enunciado no lo especifica, dejando el resultado en forma de múltiplo de pi. Es relevante para quien necesite un corrector o tutor automático de ejercicios de geometría en turco con salida parseable y auditable, más que para generación de texto general.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face; no se dispone de información sobre el proceso de entrenamiento más allá de que se usó QLoRA sobre el modelo base y un dataset propio de pasos (pandakingpunc/megazeka-pi-tr-steps).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (QLoRA) sobre transformer denso Qwen3.5-4B; el adaptador no define arquitectura propia |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B (según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el entrenamiento fue QLoRA (cuantización del base durante el entrenamiento). No se documentan cuantizaciones publicadas del adaptador |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; requiere el modelo base para inferencia |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con QLoRA sobre unsloth/Qwen3.5-4B, un transformer denso de la familia Qwen. No se especifican en la información disponible el rango del adaptador, los módulos objetivo, el número de tokens de entrenamiento ni la composición exacta del dataset, salvo que existe un conjunto de datos propio orientado a pasos intermedios (pandakingpunc/megazeka-pi-tr-steps). No se documenta el uso de RLHF ni DPO; el ajuste parece ser supervisado sobre pares pregunta-respuesta con trazas de razonamiento paso a paso.

La innovación técnica declarada no está en la arquitectura sino en el formato y en la regla de negocio: el modelo aprende a no elegir por su cuenta un valor numérico de pi cuando el enunciado no lo proporciona, y a expresar el resultado como múltiplo simbólico (por ejemplo, 36π cm²). La model card reporta además que la evaluación mide simultáneamente legibilidad de la línea "Cevap:", equivalencia matemática exacta, corrección de cada igualdad intermedia y cumplimiento de la regla de pi.

## Capacidades

- Generación de texto en turco con formato estructurado de resolución de problemas (Verilenler, İstenen, Formül, sustitución, operaciones y línea "Cevap:").
- Razonamiento aritmético paso a paso sobre áreas y perímetros de círculo, semicírculo, sectores circulares, coronas y trayectorias de agujas de reloj.
- Gestión explícita del valor de pi: con pi = 3, pi = 3,14, pi = 22/7 o sin valor indicado (resultado en forma de múltiplo de pi).
- Interpretación de enunciados verbales de geometría en turco (monedas, piscinas, relojes, jardines).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del dominio geométrico.
- Capacidad multilingüe limitada al turco según los metadatos del modelo.
- No se documenta modo thinking, visión ni audio; la model card menciona que Qwen3.5-4B es un modelo visual-textual, pero el adaptador no declara capacidades de visión.

## Casos de uso

- Corrección automática de ejercicios de geometría: el modelo produce una línea "Cevap:" parseable, lo que permite extraer la respuesta con una expresión regular y compararla con la solución esperada en una plataforma de ejercicios.
- Tutor educativo en turco: la estructura fija de pasos intermedios hace que la salida sea apta para mostrarse al alumno como solución razonada, no solo como resultado final.
- Generación de soluciones verificables en pipelines de evaluación: cada igualdad intermedia puede validarse por separado, lo que facilita detectar errores aritméticos concretos en lugar de descartar la respuesta completa.
- Enseñanza de la convención de pi: útil en contextos donde el currículo exige dejar el resultado en forma de múltiplo de pi cuando no se da un valor numérico, un comportamiento que el modelo base no respeta de forma consistente.
- Construcción de bancos de problemas resueltos: el modelo puede generar trazas de solución en el formato canónico para alimentar datasets de entrenamiento o de evaluación de otros modelos.
- Asistente de resolución en aplicaciones de mensajería o chatbots educativos en turco, con respuestas cortas y de estructura predecible.
- Prototipado rápido de especialización de dominio: al ser un adaptador PEFT de 0,1 GB sobre un base de 4B, sirve como ejemplo de cómo ajustar un modelo pequeño para una tarea muy acotada con un coste de almacenamiento bajo.

## Benchmarks y rendimiento

Los datos proceden de la evaluación del propio autor con una métrica de "puntuación estricta" que combina legibilidad, equivalencia matemática, corrección de las igualdades intermedias y cumplimiento de la regla de pi.

| Conjunto | Base (estricto) | Base (flexible, cota inferior) | v1 | v1 con igualdad intermedia errónea | v1 con violación de pi |
|---|---:|---:|---:|---:|---:|
| Test sintético, primeros 200 | 0/200 | 112/200 | 198/200 | 2 | 0 |
| Test sintético, 1.000 | — | — | 995/1000 | 5 | 0 |
| Test ciego gercek1, 120 | 1/120 | 86/120 | 118/120 | 0 | 0 |
| Test ciego, 56 sin estructura operativa común con el entrenamiento | — | — | 56/56 | 0 | 0 |

Desglose de pi en el test ciego: pi = 3, 39/41; pi = 3,14, 32/32; sin valor indicado, 29/29; pi = 22/7, 18/18. El autor señala que el modelo base ya resuelve correctamente la mayor parte de la matemática (al menos 86/120 en lectura flexible) y que la ganancia principal del adaptador es de formato, regla de pi y consistencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero la inferencia requiere cargar el modelo base unsloth/Qwen3.5-4B, por lo que el requisito real de VRAM lo determina el base.
- VRAM estimada para el base en precisión de 16 bits: en torno a 8-9 GB solo para pesos, más overhead de activaciones y caché KV; con cuantización de 4 bits podría situarse aproximadamente en 3-4 GB, aunque no se documentan cifras oficiales para este modelo.
- GPU recomendadas: una RTX 4090 (24 GB) o superior permite cargar el base en 16 bits con holgura; una RTX 3090 o 4080 también es viable. Para despliegue en servidor, A100 o H100 si se requiere concurrencia alta.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8 GB o más con cuantización de 4 bits, y en 12-16 GB en 16 bits; no hay cifras publicadas específicas.
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la librería peft sobre el base, y servir con vLLM o TGI si estos soportan la combinación de base y adaptador; llama.cpp y Ollama requerirían fusionar el adaptador con el base y convertir a GGUF, un procedimiento no documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Megazeka-Pi v1.0 | Adaptador sobre base de 4B | No disponible | Geometría del círculo en turco, formato paso a paso | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista | Según el modelo base (no indicada en la información) | Hugging Face |
| Modelos generalistas de 3-8B ajustados para matemáticas | 3-8B | Variable | Razonamiento matemático general | Variable | Hugging Face |

No se dispone de información sobre modelos comparables específicos de geometría en turco con formato paso a paso, por lo que la comparativa se limita al modelo base y a la categoría general.

## Limitaciones y advertencias

- Cobertura muy restringida: solo geometría del círculo y la circunferencia; no se entrenaron áreas sombreadas, conversión de unidades (cm a m) ni problemas de aguja horaria (akrep).
- Errores documentados en el test ciego (2/120), ambos por mala lectura de enunciados fuera de plantilla: un problema de valla alrededor de un semicírculo resuelto como circunferencia completa (90 m en lugar de 75 m) y una duración leída como 20 minutos en lugar de 40.
- Errores aritméticos en el test sintético (5/1000), concentrados en multiplicaciones de números grandes y restas de fracciones con 22/7.
- Riesgo de alucinación en enunciados verbales atípicos o con datos ambiguos; el modelo puede forzar la plantilla aunque la interpretación sea incorrecta.
- Idioma limitado al turco; no se garantiza un comportamiento correcto en otros idiomas.
- Licencia Apache-2.0 para el adaptador, pero el uso comercial debe verificar también la licencia del modelo base unsloth/Qwen3.5-4B, no indicada en la información disponible.
- Dependencia obligatoria del modelo base: el adaptador no es autónomo y no puede desplegarse sin cargar Qwen3.5-4B.
- Sin descargas ni valoraciones en el momento de la consulta, y versión v1.0 sin historial de mantenimiento; no hay garantías de soporte.
- La evaluación es del propio autor y no ha sido replicada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-pi-tr
- Dataset de pasos: https://huggingface.co/datasets/pandakingpunc/megazeka-pi-tr-steps
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio GitHub (v1.0): https://github.com/pandakingpunc/megazeka-pi/tree/v1.0
- Preguntas del test ciego: https://github.com/pandakingpunc/megazeka-pi/blob/v1.0/data/gercek1.jsonl
- Salidas del test ciego: https://github.com/pandakingpunc/megazeka-pi/blob/v1.0/reports/v1/tahminler/v1-q35-4b-gercek1.jsonl
- Salidas del test sintético: https://github.com/pandakingpunc/megazeka-pi/blob/v1.0/reports/v1/tahminler/v1-q35-4b-test.jsonl
- Informe de evaluación: https://github.com/pandakingpunc/megazeka-pi/blob/v1.0/reports/v1/degerlendirme.md
