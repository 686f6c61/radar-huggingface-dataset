# zjh3417/aivc-eval-wave3-totalvi-multi

## Resumen

El repositorio `zjh3417/aivc-eval-wave3-totalvi-multi` no contiene un modelo de lenguaje, sino un conjunto de artefactos de evaluación del proyecto AIVC-Eval: en concreto, modelos totalVI entrenados con scvi-tools sobre cohortes de citometría de masas (BMMC_adt, COVID19_adt y WBC_adt) junto con clasificadores asociados. Los ficheros son serializaciones de PyTorch (`model.pt`, `classifier.pt`) que representan un modelo generativo de datos de proteómica de célula única, no un transformer de texto.

El propósito es servir como material de referencia reproducible para recetas de evaluación del catálogo AIVC-Eval, con revisión y hash SHA-256 fijados para cada artefacto. Los datos subyacentes provienen de la colección SCMMIB v2, y la contribución del proyecto se distribuye bajo CC-BY-NC-4.0, es decir, solo para uso académico y no comercial.

Dado que se trata de artefactos de benchmark y no de un modelo fundacional, muchas de las especificaciones habituales (contexto, cuantización, idiomas, formato GGUF) no aplican y se indican como no disponibles. El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | totalVI (modelo generativo de datos de célula única para ARN y proteínas, implementado con scvi-tools) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other (contribución del proyecto bajo CC-BY-NC-4.0; derechos de materiales upstream no reasignados) |
| Formato de pesos | PyTorch (`model.pt`, `classifier.pt`), serialización scvi-tools con `save_anndata=False` |

## Arquitectura y entrenamiento

Los artefactos son modelos totalVI, una arquitectura de autoencoder variacional condicional diseñada para integrar datos de expresión génica y proteómica de célula única (CITE-seq y similares). totalVI modela conjuntamente el ARN y las proteínas de superficie, permitiendo imputación, integración por lotes y extracción de representaciones latentes. Cada `model.pt` se ha entrenado sobre una cohorte concreta: BMMC_adt, COVID19_adt y WBC_adt, según la tabla de ficheros del repositorio.

No se documentan en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento ni si hubo etapas de ajuste fino adicionales. Los clasificadores `classifier.pt` asociados parecen ser clasificadores de tarea entrenados sobre las representaciones del modelo totalVI correspondiente (representación PCA numérica ajustada al proyecto o clasificador de tarea identificado por separado, según la model card). La serialización usa `save_anndata=False`, de modo que los ficheros no contienen los datos crudos de ARN ni los inmunofenotipos, solo los pesos del modelo.

## Capacidades

- Modelado generativo de datos de célula única que combinan ARN y proteínas (totalVI).
- Integración por lotes y extracción de representaciones latentes de cohortes BMMC_adt, COVID19_adt y WBC_adt.
- Clasificación de tareas mediante los clasificadores `classifier.pt` asociados a cada cohorte.
- Reproducibilidad de recetas de evaluación del catálogo AIVC-Eval mediante revisión y SHA-256 fijados.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingües: no aplica.

## Casos de uso

- Reproducción de benchmarks AIVC-Eval: cargar los artefactos con la revisión y el SHA-256 indicados para replicar exactamente las evaluaciones del catálogo sobre las cohortes BMMC_adt, COVID19_adt y WBC_adt.
- Integración de datos de citometría de masas en estudios académicos: usar los modelos totalVI para obtener representaciones latentes de las cohortes y comparar lotes o condiciones experimentales.
- Evaluación de clasificadores de tarea: emplear los `classifier.pt` para medir el rendimiento de clasificación sobre las representaciones del modelo totalVI correspondiente.
- Auditoría de metodología: verificar la trazabilidad de los artefactos (hashes, fuentes upstream, licencias) en un pipeline de revisión de resultados científicos.
- Docencia e investigación no comercial: utilizar los modelos como ejemplo de serialización scvi-tools con `save_anndata=False` para estudiar cómo se separan pesos y datos.
- Comparación de adaptadores: contrastar el modelo totalVI del proyecto frente a la representación PCA numérica ajustada al proyecto en las mismas cohortes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los ficheros individuales van de 22 KB a 86 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer, pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: sí, por el tamaño de los artefactos (el mayor `model.pt` es de unos 86 MB), aunque no se especifica el framework de ejecución.
- Opciones de despliegue: carga mediante scvi-tools y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Cohorte | Licencia | Disponibilidad |
|---|---|---|---|---|
| aivc-eval-wave3-totalvi-multi | totalVI + clasificador | BMMC_adt, COVID19_adt, WBC_adt | CC-BY-NC-4.0 (contribución) | Hugging Face (0 descargas) |
| Modelos totalVI de scvi-tools | totalVI | según dataset del usuario | BSD-3-Clause (scvi-tools) | PyPI / GitHub |
| Representación PCA ajustada al proyecto (AIVC-Eval) | PCA numérica | mismas cohortes | CC-BY-NC-4.0 (contribución) | Referenciada en la model card |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso en ese sentido es inadecuado.
- Licencia CC-BY-NC-4.0 solo para la contribución del proyecto: prohibido el uso comercial de los artefactos derivados.
- Los derechos de los materiales upstream (SCMMIB v2) no se reasignan; es obligatorio conservar los avisos originales.
- Los ficheros no contienen datos crudos de ARN ni inmunofenotipos (`save_anndata=False`), por lo que no sirven para reconstruir el dataset original.
- Riesgo de sesgo y alucinación: no aplica en el sentido de LLM, pero los modelos totalVI pueden reflejar sesgos de las cohortes de entrenamiento (BMMC, COVID19, WBC) y generalizar mal fuera de ellas.
- Sin descargas ni likes registrados: no hay evidencia de validación por parte de la comunidad.
- La fecha de creación (2026-12-01) es posterior a la fecha actual en muchos entornos; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjh3417/aivc-eval-wave3-totalvi-multi
- Fuente upstream SCMMIB v2: https://doi.org/10.6084/m9.figshare.27161451.v2
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
