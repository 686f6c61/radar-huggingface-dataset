# pyaging/stubbs

## Resumen

Stubbs es un predictor de edad cronologica para raton (Mus musculus) basado en metilacion de ADN, publicado originalmente por Stubbs et al. en 2017 en Genome Biology y empaquetado para su uso dentro de la libreria pyaging. No es un modelo de lenguaje ni una red neuronal: se trata de una regresion elastic net con calibracion cuadratica que opera sobre un conjunto reducido de sitios CpG medidos mediante RRBS (reduced representation bisulfite sequencing). El modelo parte de 17.992 loci de entrada comunes y los reduce a 329 sitios con coeficiente distinto de cero, que constituyen el reloj propiamente dicho.

Su relevancia actual es la de un reloj epigenetico de referencia en modelos murinos: permite estimar la edad biologica frente a la cronologica en estudios de envejecimiento, intervenciones dieteticas, farmacologicas o geneticas, y comparar el efecto de dichas intervenciones sobre el ritmo de envejecimiento epigenetico. Al estar integrado en pyaging, se puede aplicar de forma estandarizada junto a otros relojes sobre un objeto AnnData de metilacion.

La ficha se elabora a partir de la informacion disponible en Hugging Face y en la model card; los datos no publicados se indican explicitamente como no disponibles. El modelo se distribuye con licencia MIT para el empaquetado, si bien los pesos conservan los terminos de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion elastic net con calibracion cuadratica (no es una red neuronal) |
| Parametros totales | no disponible (329 coeficientes no nulos sobre 17.992 loci de entrada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de metilacion, 17.992 loci) |
| Tipos de cuantizacion | no aplica (coeficientes en coma flotante) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT para el empaquetado; los pesos conservan los terminos de los autores originales |
| Formato de pesos | no disponible (integrado en la libreria pyaging) |

## Arquitectura y entrenamiento

El modelo es un reloj epigenetico clasico: una regresion elastic net entrenada sobre valores de metilacion de ADN (beta values) procedentes de RRBS en multiples tejidos de raton. La entrada se normaliza a partir de 17.992 loci comunes y se filtra a 329 sitios con coeficiente distinto de cero, lo que reduce drasticamente la dimensionalidad y facilita la transferibilidad entre tejidos. Sobre la prediccion lineal se aplica una calibracion cuadratica para corregir la relacion entre la edad predicha y la edad cronologica.

Los datos de entrenamiento proceden de tejidos multiples (higado, pulmon, corazon, corteza cerebral, musculo esqueletico, cerebelo y bazo) de raton, segun la model card. No se especifican en la informacion disponible el numero exacto de muestras, la composicion detallada del dataset ni si hubo etapas de regularizacion adicionales mas alla de la busqueda de hiperparametros propia de la elastic net. No se emplean tecnicas de RLHF, DPO ni decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Prediccion de edad cronologica a partir de perfiles de metilacion de ADN de raton.
- Funcionamiento multi-tejido: valido para higado, pulmon, corazon, corteza cerebral, musculo esqueletico, cerebelo y bazo.
- Entrada restringida a datos RRBS normalizados sobre 17.992 loci comunes.
- Reduccion a 329 sitios informativos, lo que permite aplicar el reloj con paneles reducidos.
- Calibracion cuadratica de la prediccion para mejorar el ajuste a lo largo del rango de edad.
- Integracion directa con pyaging mediante `pya.pred.predict_age(adata, ["stubbs"])`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Estudios de envejecimiento en modelos murinos: estimar la edad epigenetica de muestras de raton y compararla con la edad cronologica para detectar aceleracion o desaceleracion del envejecimiento.
- Evaluacion de intervenciones antienvejecimiento: aplicar el reloj antes y despues de dietas, farmacos o manipulaciones geneticas para cuantificar su efecto sobre el ritmo de envejecimiento epigenetico.
- Analisis multi-tejido en un mismo experimento: al estar entrenado con varios tejidos, permite comparar higado, corazon, cerebro o musculo sin reentrenar el modelo.
- Control de calidad en biobancos de raton: detectar discrepancias entre la edad registrada y la edad epigenetica que sugieran errores de anotacion o intercambio de muestras.
- Reproducibilidad de estudios publicados: al integrarse en pyaging, facilita replicar el reloj original de Stubbs et al. (2017) con una interfaz estandarizada.
- Comparacion de relojes epigeneticos: ejecutar stubbs junto a otros relojes del catalogo de pyaging sobre el mismo AnnData para analizar consistencia entre predictores.
- Docencia y formacion en bioinformatica del envejecimiento: ejemplo compacto de reloj epigenetico con solo 329 sitios, util para ilustrar el flujo completo desde datos RRBS hasta la prediccion de edad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo no requiere GPU y se ejecuta en CPU.
- GPU recomendadas: ninguna; el calculo es una regresion lineal sobre 329 coeficientes.
- Cabe en cualquier equipo consumer: el coste computacional es despreciable frente al preprocesado de metilacion.
- Despliegue: mediante la libreria pyaging sobre objetos AnnData; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dominados por la normalizacion y el filtrado de los 17.992 loci de entrada, no por el modelo en si.
- Almacenamiento: el repositorio ocupa 0.0 GB segun Hugging Face, coherente con un conjunto de coeficientes de pequeno tamano.

## Comparativa con modelos similares

| Modelo | Especie | Tejidos | Entrada | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stubbs (pyaging) | Mus musculus | Multi-tejido (7 tejidos) | RRBS, 17.992 loci, 329 sitios | Elastic net calibrada | MIT (empaquetado) | Hugging Face / pyaging |
| Otros relojes de pyaging | no disponible | no disponible | no disponible | no disponible | no disponible | Catalogo pyaging |
| Relojes epigeneticos humanos (p. ej. Horvath, Hannum) | Homo sapiens | Multi-tejido / sangre | Arrays de metilacion | Elastic net | segun autor | no disponible en esta ficha |

No se dispone en la informacion proporcionada de resultados comparativos de rendimiento frente a otros relojes murinos, por lo que la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Uso restringido a raton (Mus musculus); no es trasladable directamente a humano ni a otras especies.
- Requiere datos de metilacion obtenidos por RRBS y normalizados sobre los 17.992 loci comunes; otras plataformas o preprocesados pueden invalidar la prediccion.
- La prediccion es de edad cronologica, no de edad biologica per se; la interpretacion como edad biologica exige analisis adicionales.
- Riesgo de extrapolacion fuera del rango de edades del entrenamiento; no se documenta en la informacion disponible el rango cubierto.
- Sensibilidad a la calidad de la metilacion: cobertura desigual, lotes experimentales o normalizacion incorrecta pueden sesgar la prediccion.
- Sesgos por composicion del dataset de entrenamiento (cepas, condiciones de cria, tejidos) no documentados en la informacion disponible.
- La licencia MIT cubre el empaquetado en pyaging, pero los pesos conservan los terminos de los autores originales; verificar condiciones antes de uso comercial.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- No se han publicado en la informacion disponible metricas de error (MAE, correlacion) que permitan acotar la incertidumbre de la prediccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/stubbs
- Articulo original: https://doi.org/10.1186/s13059-017-1203-5
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
