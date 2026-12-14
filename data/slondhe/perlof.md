# slondhe/PERLoF

## Resumen

PERLoF (Phenotypic Effect Relative to Loss-of-Function) es un modelo de predicción del efecto de variantes genómicas codificantes desarrollado por el grupo de Julien Gagneur (gagneurlab) y publicado bajo el identificador `slondhe/PERLoF`. Su objetivo es asignar a cada variante codificante un valor continuo entre 0 y 1 que representa la fracción del efecto de pérdida de función (pLoF) de su gen que la variante reproduce: cerca de 0 para variantes sin efecto y cerca de 1 para variantes que se comportan como un pLoF del gen.

A diferencia de los modelos de lenguaje de propósito general, PERLoF es un modelo estadístico especializado en genómica entrenado sobre estadísticas resumen de variantes únicas de Genebass (exomas de UK Biobank), no sobre genotipos individuales. Su entrada son 47 columnas de anotaciones (35 anotaciones de variante más 12 indicadores de valor ausente), e incluye puntuaciones de modelos de lenguaje de ADN y proteína, consecuencias VEP, LOFTEE, splicing y estructura proteica.

El repositorio contiene un ensemble portable de 4 semillas × 6 modelos (cinco folds y un modelo completo), con un total de 259 genes de entrenamiento. Es relevante porque ofrece una alternativa ligera y reproducible (licencia MIT) para priorizar variantes raras en estudios de asociación, con una estrategia de validación cruzada que evita fuga de datos entre variantes de genes de entrenamiento y el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos estadísticos (4 semillas × 6 modelos: 5 folds + full) sobre 47 características de anotación; no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de una fila por variante-gen) |
| Tipos de cuantizacion | no disponible (checkpoints `.ckpt` en formato nativo del paquete `perlof`) |
| Idiomas soportados | no aplica (modelo de genómica, no de texto) |
| Licencia | MIT (Copyright 2026, Holtkamp, Londhe, Starovoit, Back, Bechtler, Clarke, Stegle, Gagneur) |
| Formato de pesos | Checkpoints `.ckpt` por semilla y fold (`seed0/{fold0..fold4,full}.ckpt` … `seed3/`), más `manifest.yaml` y `routing.parquet` |

## Arquitectura y entrenamiento

PERLoF modela el efecto de una variante como el producto de su puntuación PERLoF por el efecto pLoF de su gen. Para cada par gen-rasgo se ajusta el modelo con una pérdida ponderada por varianza inversa (`inverse-variance weighted loss`) usando estadísticas resumen de variantes únicas de Genebass (exomas de UK Biobank), en lugar de genotipos individuales. La entrada son 35 anotaciones de variante (consecuencias VEP, LOFTEE, splicing, puntuaciones de modelos de lenguaje de ADN y proteína, estructura proteica) más los indicadores de valor ausente de 12 de ellas, sumando 47 columnas listadas en `manifest.yaml`. La puntuación es monótona respecto a las puntuaciones de efecto de variante incluidas entre las características.

El ensemble final promedia las puntuaciones de 4 semillas. Cada semilla contiene 6 modelos: `fold0` a `fold4`, cada uno entrenado excluyendo una quinta parte de los 259 genes de entrenamiento, y `full`, entrenado con todos. Cada variante se puntúa con un modelo que no la ha visto durante el entrenamiento: las variantes de genes de entrenamiento usan el fold que excluyó ese gen; las variantes de otros genes cuyo identificador aparece en datos de entrenamiento usan un fold que excluyó ese identificador; el resto usa `full`. La salida incluye columnas de trazabilidad (`model`, `is_training_row`, `in_training_gene`, `id_in_training_data`) para saber cómo se puntuó cada fila.

## Capacidades

- Predicción del efecto fenotípico relativo a pérdida de función de variantes codificantes (missense, sinónimas y pLoF), con puntuación continua entre 0 y 1.
- Entrada tabular de una fila por par (variante, gen) con identificador `chrom:pos:ref:alt` en GRCh38 y `region` como identificador de gen Ensembl.
- Manejo de valores ausentes en anotaciones: relleno con el valor de imputación del pipeline y activación de la bandera `_is_na` correspondiente.
- Filtrado opcional de filas no codificantes mediante `--coding-only` (se considera codificante si tiene consecuencia codificante o llamada LOFTEE en el transcrito anotado del gen: MANE Select o, en su defecto, el canónico).
- Trazabilidad del modelo utilizado por fila (fold o `full`) y de si la fila pertenece a genes o identificadores de entrenamiento.
- Inferencia en GPU si está disponible, con descarga automática del bundle desde Hugging Face y caché local.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo de puntuación genómica.

## Casos de uso

- Priorización de variantes raras en estudios de asociación: el modelo puntúa variantes codificantes con un valor interpretable como fracción del efecto pLoF del gen, lo que permite ordenar y filtrar candidatos antes de análisis estadísticos más costosos.
- Anotación de variantes en pipelines de secuenciación: el comando `perlof-predict` acepta parquet, csv o tsv con las columnas de anotación del pipeline y devuelve puntuaciones listas para integrarse en un flujo bioinformático.
- Evaluación de variantes missense en genes de interés: al ser monótono respecto a las puntuaciones de efecto de variante (modelos de lenguaje de ADN y proteína, LOFTEE, splicing), permite combinar esas señales en una única métrica calibrada frente a pLoF.
- Búsqueda de variantes con efecto cercano a pLoF: valores próximos a 1 señalan variantes que se comportan como pérdida de función, útiles para cribar candidatos en estudios de pérdida de función.
- Comparación entre genes de entrenamiento y genes nuevos: el esquema de folds y la columna `in_training_gene` permiten comparar puntuaciones de genes vistos y no vistos en entrenamiento sin sesgo por fuga de datos.
- Reutilización de puntuaciones precalculadas: para SNV codificantes, el dataset `gagneurlab/PERLoF-scores` permite consultar puntuaciones sin ejecutar el modelo, adecuado para análisis masivos.
- Reproducción de investigación: el bundle incluye `manifest.yaml` con columnas, valores de relleno, semillas, modelos y checksums, lo que facilita reproducir resultados y auditar el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (AUC, correlación, calibración) ni comparaciones con otros predictores; la sección de cita aparece como `TODO` y no hay DOI del artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y el bundle contiene 24 checkpoints pequeños (4 semillas × 6 modelos), por lo que el modelo es ligero y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible; el paquete `perlof` usa la GPU si está presente y, en caso contrario, CPU.
- Cabe en GPU consumer: sí, por el tamaño declarado del repositorio y la naturaleza tabular del modelo; no se especifican modelos concretos.
- Opciones de despliegue: paquete `perlof` (CLI `perlof-predict` y API `perlof.release.load_bundle` / `score`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Categorías afines en el ámbito de predicción de efectos de variantes (por ejemplo, predictores basados en modelos de lenguaje genómico o en estructura proteica) no aparecen citadas ni comparadas en la model card, por lo que no se puede elaborar una tabla comparativa con datos verificables.

## Limitaciones y advertencias

- Solo variantes codificantes: el modelo está entrenado con variantes missense, sinónimas y pLoF y lee toda variante como codificante; las puntuaciones de variantes UTR, intrónicas o de transcritos no codificantes carecen de significado. Usar `--coding-only` para descartarlas.
- Solo GRCh38 y anotaciones del pipeline del repositorio GitHub (VEP 113, genes GENCODE 47); anotaciones de otras herramientas o versiones desplazan las entradas y las puntuaciones.
- Uso en investigación: las puntuaciones no están validadas para decisiones clínicas.
- Entradas de terceros: las puntuaciones de anotación que lee el modelo provienen de herramientas y recursos de terceros, cada uno con su propia licencia; el repositorio no contiene ninguna de ellas.
- Licencia MIT para los pesos y el código fuente, lo que permite uso comercial; sin embargo, las restricciones de las anotaciones de terceros deben revisarse por separado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo relevante es la extrapolación a distribuciones de variantes o anotaciones fuera de las condiciones de entrenamiento.
- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento con exomas de UK Biobank condiciona la generalización a otras poblaciones y cohortes.
- No hay métricas de rendimiento publicadas ni artículo citado (campos `TODO` en la model card), lo que dificulta evaluar su fiabilidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin versión de pipeline declarada; conviene verificar el estado del paquete `perlof` antes de integrarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/slondhe/PERLoF
- Código, pipeline de anotación y documentación: https://github.com/gagneurlab/perlof
- Puntuaciones precalculadas de todos los SNV codificantes: https://huggingface.co/datasets/gagneurlab/PERLoF-scores
- Artículo: no disponible (pendiente de cita/DOI en la model card)
