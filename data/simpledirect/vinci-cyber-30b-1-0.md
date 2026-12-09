# simpledirect/Vinci-Cyber-30B-1.0

## Resumen

Vinci-Cyber-30B-1.0 es un ajuste fino del modelo IBM Granite 4.1 30B desarrollado por SimpleDirect, un laboratorio canadiense de IA. Se presenta como un especialista estrecho en seguridad de Infraestructura como Código (IaC): lee un fichero de Terraform o OpenTofu junto con un hallazgo de seguridad y responde con una edición aplicable, o con `NO_EDIT` cuando el fichero ya es correcto. El modelo tiene aproximadamente 28.870 millones de parámetros (28.865.728.512 según los pesos en safetensors) y se distribuye bajo licencia Apache 2.0.

La propuesta del modelo es deliberadamente limitada: no aspira a ser un asistente de ciberseguridad general, sino a demostrar disciplina de respuesta en una tarea concreta de reparación de configuraciones. Según la model card, el ajuste fino se realizó con un corpus pequeño de entrenamiento de ciberseguridad anclado a verificadores, empleando técnicas DoRA y rsLoRA sobre el modelo base. El resultado declarado es una mejora en la producción de parches aplicables y válidos, no una mejora general de razonamiento.

El modelo es relevante para equipos que trabajan con revisión automatizada de infraestructura y quieren evaluar si un ajuste fino especializado puede superar al modelo base en una tarea acotada y verificable. La model card es inusualmente honesta sobre las limitaciones metodológicas de su propia evaluación, lo que resulta útil para calibrar expectativas antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de IBM Granite 4.1 30B; detalles internos no disponibles) |
| Parametros totales | 28.865.728.512 (aproximadamente 28,87B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; la model card advierte que los resultados en BF16 no se transfieren a artefactos GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de IBM Granite 4.1 30B y se ajusta mediante un finetune supervisado con un corpus pequeño de ciberseguridad anclado a verificadores. Las etiquetas del repositorio mencionan DoRA y rsLoRA, lo que indica que el ajuste se realizó con adaptadores de bajo rango con descomposición de magnitud y dirección, en lugar de un reentrenamiento completo. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de su carácter acotado y orientado a seguridad defensiva e infraestructura como código.

La innovación declarada no está en la arquitectura, sino en el proceso de evaluación: cada reparación se considera válida solo si el parche parsea, se aplica, Terraform sigue validando, el verificador real dispara antes y se limpia después, los recursos previstos sobreviven y no se añade ningún comentario de supresión. Esta definición estricta de éxito penaliza los parches que silencian el escáner rompiendo el fichero. No se documentan innovaciones de decodificación, atención lineal ni técnicas de inferencia especulativa.

## Capacidades

- Generación de texto conversacional sobre el modelo base Granite 4.1 30B.
- Reparación de configuraciones de Terraform y OpenTofu ante hallazgos de seguridad: produce una edición aplicable o responde `NO_EDIT`.
- Restricción ante ficheros ya correctos: según la model card, dejó intactos 21 de 22 ficheros limpios en el panel de caracterización.
- Razonamiento sobre propiedades de seguridad en infraestructura, con la salvedad de que la model card reconoce un caso de propiedad de seguridad no resuelto.
- Capacidades generales heredadas del modelo base: la model card reporta resultados en ARC-Challenge, HellaSwag, PIQA, WinoGrande, MMLU y GSM8K sin regresión medible frente a Granite 4.1 30B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Revisión automatizada de pull requests de Terraform: el modelo recibe el fichero modificado y el hallazgo del escáner, y devuelve un parche aplicable que el pipeline puede validar con `terraform validate` antes de fusionar. Es adecuado porque su entrenamiento está centrado exactamente en ese formato de entrada y salida.
- Corrección de hallazgos en pipelines de CI/CD: integrado como paso posterior al escaneo de seguridad, puede proponer ediciones que reduzcan el ruido de falsos positivos sin añadir comentarios de supresión, una restricción que la evaluación del modelo penaliza explícitamente.
- Gestión de deuda de seguridad en infraestructura existente: dado un repositorio con múltiples hallazgos, el modelo puede procesar cada fichero de forma aislada y generar parches revisables por un ingeniero, reduciendo el trabajo manual de corrección repetitiva.
- Validación de que un fichero no requiere cambios: gracias a su comportamiento de `NO_EDIT`, puede usarse como filtro previo para descartar ficheros ya correctos y evitar que los revisores humanos pierdan tiempo en ellos.
- Formación y auditoría interna: sirve como herramienta de apoyo para equipos que quieren ver ejemplos de reparaciones concretas sobre configuraciones con errores reales, siempre con revisión humana del parche propuesto.
- Evaluación comparativa de ajustes finos especializados: investigadores pueden usar este modelo como caso de estudio de hasta qué punto un finetune pequeño con anclaje a verificadores mejora la disciplina de respuesta frente al modelo base, dado que la model card publica resultados por caso.
- Asistencia en migraciones de OpenTofu: al trabajar con ambos formatos, puede proponer correcciones sobre ficheros migrados que conservan malas configuraciones de seguridad.

## Benchmarks y rendimiento

Resultados del panel de caracterización de IaC (población de desarrollo, no un holdout intacto; 8 casos de reparación puntuables y 22 controles):

| Metrica | Granite 4.1 30B (padre, tal cual) | Granite 4.1 30B (formato normalizado) | Vinci-Cyber-30B-1.0 |
|---|---|---|---|
| Produjo una edicion aplicable | 0 / 13 | no disponible | 12 / 13 |
| Reparaciones validas verificadas | 0 / 8 | 2 / 8 | 5 / 8 |
| De las cuales el checker limpio pero Terraform roto | no disponible | no disponible | 2 (contadas como fallos) |
| Limpiezas brutas del checker antes de validar | no disponible | no disponible | 7 / 8 |
| Ficheros ya correctos dejados intactos | no disponible | no disponible | 21 / 22 (el fallo introdujo un hallazgo nuevo) |

Resultados de capacidad general con lm-evaluation-harness 0.4.11, 0-shot salvo GSM8K (media de seis ejecuciones a 5-shot), seed 0, bfloat16, batch size 8, sobre una H200:

| Benchmark | Metrica | Vinci-Cyber-30B-1.0 | granite-4.1-30b | n |
|---|---|---|---|---|
| ARC-Challenge | acc_norm | 0.6664 | 0.6570 | 1172 |
| HellaSwag | acc_norm | 0.8513 | 0.8507 | 10042 |
| PIQA | acc_norm | 0.8368 | 0.8341 | 1838 |
| WinoGrande | acc | 0.7593 | 0.7577 | 1267 |
| MMLU | acc | 0.7839 | 0.7824 | 14042 |

La model card advierte que las diferencias son pequeñas (0,06% a 0,94% absoluto), que la repetición de puntuaciones mide el arnés y no a los modelos, y que el resultado de GSM8K queda sin resolver. No se publican resultados de HumanEval ni de otros benchmarks de código en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 28,87B parámetros, en BF16 se requieren aproximadamente 58 GB solo para pesos; en cuantización de 8 bits, unos 29 GB; en 4 bits, unos 15-16 GB, aunque estas cifras son estimaciones por tamaño y no datos publicados por el autor.
- GPU recomendadas: la model card menciona una H200 para las evaluaciones en BF16. Para BF16 completo se necesitan GPU de 80 GB (A100, H100, H200). Para cuantizaciones de 8 bits o 4 bits podrían bastar GPU de 24-48 GB, sin confirmación del autor.
- Cabe en GPU de consumo: probablemente en configuraciones de 4 bits sobre GPU con 24 GB o más, pero no hay datos publicados que lo confirmen y la model card advierte que los resultados en BF16 no se transfieren a artefactos GGUF.
- Opciones de despliegue: transformers (librería declarada). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vinci-Cyber-30B-1.0 | 28,87B | no disponible | IaC defensiva (Terraform/OpenTofu) | Apache 2.0 | Hugging Face |
| IBM Granite 4.1 30B | aproximadamente 30B | no disponible | Modelo general base | no disponible en la informacion | Hugging Face |
| Alternativas especializadas en ciberseguridad de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con su modelo base, Granite 4.1 30B, que sirve como referencia de capacidad general y de rendimiento en la tarea de reparación. No se dispone de información sobre otros modelos especializados en IaC con los que compararlo de forma justa.

## Limitaciones y advertencias

- El panel de evaluación es de caracterización, no un holdout intacto: los ficheros se excluyeron del entrenamiento, pero el panel guió la selección de checkpoints, por lo que los números son de desarrollo.
- El panel es pequeño: 8 casos de reparación puntuables y 22 controles, lo que limita la significación estadística.
- La mejora real en reparaciones válidas es de 2 a 5 sobre 8, no de 0 a 5: la mayor parte del cero del modelo base se debe a fallos de formato, no de razonamiento.
- Nueve de las trece respuestas del modelo base alcanzaron el límite de 512 tokens, por lo que su resultado normalizado es un suelo y podría mejorar con un límite mayor.
- El scorer no está cualificado de forma independiente y hay una repuntuación pendiente según la model card.
- Persiste un caso de propiedad de seguridad no resuelto entre las reparaciones contadas.
- Dos reparaciones limpiaron el checker pero rompieron Terraform y se contabilizan como fallos, lo que refleja la exigencia del criterio pero también el riesgo de parches que silencian el escáner sin corregir el problema.
- En los 22 controles, el único fallo introdujo un hallazgo nuevo, lo que indica que el modelo no es infalible al decidir no editar.
- Los resultados en BF16 no se transfieren a artefactos GGUF, según advierte el autor.
- Riesgo de alucinación en configuraciones fuera del dominio de Terraform/OpenTofu: el modelo está entrenado para un formato estrecho y su comportamiento fuera de él no está caracterizado.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base IBM Granite 4.1 30B, cuyos términos no se detallan en la información disponible.
- Idiomas soportados no documentados, lo que impide garantizar un comportamiento correcto fuera del inglés técnico de las configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/simpledirect/Vinci-Cyber-30B-1.0
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-30b
- Repositorio de lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
