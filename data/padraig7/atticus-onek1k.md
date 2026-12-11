# Padraig7/atticus-onek1k

## Resumen

Atticus-onek1k es un conjunto de modelos destilados, con conciencia de heterocigosidad (heterozygote-aware), entrenados por el usuario Padraig7 sobre datos del proyecto OneK1K, un estudio de expresion genica de celulas sanguineas a nivel de celula individual (scRNA-seq) en poblacion humana. El modelo se distribuye en Hugging Face bajo licencia MIT y su repositorio ocupa aproximadamente 1,15 TB, lo que sugiere pesos de gran tamano o multiples variantes por tipo celular.

La model card es extremadamente escasa: unicamente indica que se trata de modelos "ATTICUS(+V) distilled (probabilistic)" entrenados sobre tipos celulares de sangre de OneK1K. No se especifican arquitectura, numero de parametros, contexto, idiomas ni datos de entrenamiento. La nomenclatura "atticus-onek1k" y la referencia a "probabilistic" apuntan a un modelo orientado a la prediccion de expresion genica o efectos de variantes, mas que a un modelo de lenguaje generativo de proposito general.

Por su naturaleza especializada (genomica de celula unica) y la ausencia de documentacion publica, esta ficha debe interpretarse con cautela: los datos tecnicos no disponibles se marcan explicitamente como tales y no se extrapolan a partir de convenciones de modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card solo indica "distilled models (probabilistic)") |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio ocupa 1150,9 GB, tamano compatible con multiples checkpoints, pero no se detalla el formato) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo. La model card describe los artefactos como "heterozygote-aware ATTICUS(+V) distilled models (probabilistic) we trained on OneK1K blood cell-types". Esto indica dos elementos: (1) el modelo incorpora informacion de heterocigosidad, es decir, distingue genotipos heterocigotos en la prediccion, y (2) se ha obtenido mediante destilacion, presumiblemente a partir de un modelo mayor de tipo ATTICUS(+V), hacia variantes mas pequenas o especializadas por tipo celular.

El conjunto de datos de entrenamiento es OneK1K, un estudio de referencia de scRNA-seq en celulas mononucleares de sangre periferica de cientos de individuos. No se especifican el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un modelo de este dominio. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion probabilistica de expresion genica o de efectos de variantes en tipos celulares sanguineos, segun se deduce del nombre y de la referencia a "probabilistic" y "heterozygote-aware".
- Modelado consciente de heterocigosidad: distingue genotipos heterocigotos, lo que es relevante en estudios de eQTL y en la interpretacion de variantes.
- Destilacion multi-modelo: el repositorio parece contener variantes por tipo celular de OneK1K.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling, agentes ni multilingueismo.
- No se documenta un modo de razonamiento explicito (thinking mode) ni soporte de audio.

## Casos de uso

- Analisis de eQTL en sangre periferica: usar las variantes destiladas para estimar el efecto de variantes geneticas sobre la expresion genica en tipos celulares concretos de OneK1K, aprovechando el modelado de heterocigosidad.
- Priorizacion de variantes en estudios de asociacion: aplicar las predicciones probabilisticas para clasificar variantes candidatas antes de validacion experimental.
- Investigacion en genetica de poblaciones: comparar predicciones entre tipos celulares para identificar efectos especificos de linaje celular.
- Reproduccion de experimentos de scRNA-seq: emplear el modelo como referencia para contrastar resultados de nuevos datasets de celulas sanguineas.
- Docencia y formacion en genomica computacional: utilizar los checkpoints como ejemplo de destilacion aplicada a datos de celula unica.
- Integracion en pipelines de analisis bioinformatico: cargar los pesos en entornos de Python para generar predicciones por lotes sobre matrices de genotipos y expresion.
- Exploracion de tecnicas de destilacion: estudiar el repositorio como caso practico de destilacion de modelos probabilisticos en dominio cientifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1150,9 GB, por lo que el conjunto completo no cabe en una sola GPU convencional y requeriria almacenamiento en disco con carga selectiva de checkpoints.
- GPU recomendadas: no disponibles; por el volumen del repositorio, un despliegue completo exigiria infraestructura multi-GPU o almacenamiento NVMe con carga bajo demanda.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano de cada checkpoint individual, dato no publicado.
- Opciones de despliegue: no documentadas (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (prediccion de expresion genica con conciencia de heterocigosidad) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no describe arquitectura, parametros, contexto ni formato de pesos, lo que dificulta su evaluacion y reproduccion.
- Sesgos potenciales derivados del dataset OneK1K: la composicion poblacional del estudio condiciona las predicciones y puede limitar su generalizacion a otras cohortes.
- Riesgo de sobreajuste a los tipos celulares y condiciones experimentales de OneK1K.
- Riesgo de predicciones erroneas o poco calibradas fuera del dominio de entrenamiento; no debe usarse con fines clinicos sin validacion independiente.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Sin datos de benchmarks ni evaluacion externa, por lo que no se puede afirmar su calidad relativa frente a alternativas.
- El enorme tamano del repositorio (1150,9 GB) implica costes de almacenamiento y transferencia considerables.

## Enlaces

- Hugging Face: https://huggingface.co/Padraig7/atticus-onek1k
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
