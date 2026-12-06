# pyaging/thompson

## Resumen

Thompson es un reloj epigenético de edad cronológica para ratón (*Mus musculus*), publicado en 2018 por Thompson, Chwiałkowska, Rubbi y colaboradores en la revista *Aging (Albany NY)*. No es un modelo de lenguaje ni una red neuronal: es una regresión elastic net entrenada sobre datos de metilación de ADN obtenidos mediante RRBS (reduced representation bisulfite sequencing) en 582 sitios CpG, capaz de estimar la edad cronológica de un ratón a partir de su perfil de metilación en múltiples tejidos.

El modelo se distribuye a través del ecosistema pyaging, una librería Python que agrupa y estandariza relojes epigenéticos de distintas especies. Su relevancia actual radica en que permite cuantificar la edad biológica frente a la cronológica en estudios de envejecimiento, detectando aceleración o deceleración de la edad asociada a intervenciones (restricción calórica, fármacos) o a genotipos concretos. El conjunto de entrenamiento comprende 1.147 muestras procedentes de diez tejidos y varias cepas de ratón, lo que lo convierte en una referencia multi-tejido de amplio rango de edad.

La ficha que sigue describe un modelo estadístico de regresión, no un transformer. Por tanto, varios campos habituales en fichas de modelos generativos (contexto, cuantización, tool calling, benchmarks de razonamiento) no aplican y se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión elastic net sobre metilación de CpG |
| Parámetros totales | no disponible (modelo lineal; 582 predictores CpG más intercepto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: vector de metilación en 582 sitios CpG) |
| Tipos de cuantización | no disponible (coeficientes de precisión estándar; no se documenta cuantización) |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | MIT para el software pyaging; los pesos retienen los términos de los autores originales |
| Formato de pesos | no disponible (integrado en la librería pyaging; tamaño de repo 0,0 GB) |

## Arquitectura y entrenamiento

El modelo es una regresión elastic net, es decir, una regresión lineal con regularización combinada L1/L2, ajustada sobre valores de metilación de 582 sitios CpG seleccionados de entre los obtenidos por RRBS. La salida es una estimación continua de edad cronológica en ratón. Se trata de un modelo multi-tejido y de rango de vida completo (*full-lifespan*), entrenado con 1.147 muestras que abarcan diez tejidos (tejido adiposo, sangre, cerebelo, corteza cerebral, corazón, riñón, hígado, pulmón, músculo esquelético y bazo) y múltiples cepas.

El entrenamiento se realizó sobre datos de metilación de ADN, no sobre texto, por lo que no hay RLHF, DPO ni fases de alineación. La innovación principal es la cobertura multi-tejido y de todo el rango de edad del animal, que permite aplicar un único modelo a muestras heterogéneas y comparar la edad predicha con la cronológica para inferir aceleración epigenética asociada a intervenciones o genotipos.

## Capacidades

- Predicción de edad cronológica en ratón a partir de metilación de ADN (RRBS) en 582 sitios CpG.
- Funcionamiento multi-tejido: válido para diez tejidos distintos sin reentrenamiento específico.
- Cobertura de rango de vida completo, desde animales jóvenes hasta ancianos.
- Detección de aceleración o deceleración de la edad epigenética asociada a intervenciones y genotipos.
- Integración directa en el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["thompson"])`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Estudios de envejecimiento en modelos murinos: estimar la edad epigenética de cada animal y compararla con la cronológica para cuantificar el efecto de una intervención (restricción calórica, fármacos senolíticos) sobre el ritmo de envejecimiento.
- Evaluación de genotipos knock-out o transgénicos: detectar si una modificación genética produce aceleración o deceleración de la edad epigenética en tejidos concretos.
- Investigación multi-tejido: aplicar el mismo reloj a muestras de hígado, sangre, músculo o cerebro dentro de un mismo experimento, evitando entrenar un modelo por tejido.
- Análisis de datos RRBS ya existentes: reutilizar conjuntos de metilación archivados para obtener una lectura de edad biológica sin nuevo coste experimental.
- Control de calidad en cohortes de ratón: usar la edad predicha como indicador de consistencia fenotípica y de posibles anomalías en las muestras.
- Reproducibilidad y comparación metodológica: al estar integrado en pyaging, permite comparar este reloj con otros relojes epigenéticos murinos sobre el mismo conjunto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es una regresión lineal sobre 582 predictores; no requiere GPU.
- VRAM estimada: no aplica; consumo de memoria despreciable (coeficientes de tamaño mínimo).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: sí, sin requisitos especiales.
- Despliegue: a través de la librería pyaging en Python; no se documentan opciones como vLLM, llama.cpp u Ollama porque no es un modelo generativo.
- Latencia y throughput: no disponibles; al ser una operación lineal sobre 582 valores, la latencia esperada es del orden de microsegundos por muestra, aunque no se proporciona una cifra oficial.

## Comparativa con modelos similares

| Modelo | Especie | Tipo | Tejidos | Muestras | Licencia |
|---|---|---|---|---|---|
| Thompson (este) | Ratón | Elastic net, 582 CpG | 10 | 1.147 | MIT (software); pesos con términos de los autores |
| Otros relojes murinos en pyaging | Ratón | Relojes epigenéticos diversos | no disponible | no disponible | no disponible |
| Relojes humanos (p. ej. Horvath) | Humano | Elastic net | Múltiples | no disponible | no disponible |

No se dispone en la información proporcionada de métricas comparativas de rendimiento (correlación con edad cronológica, MAE) frente a otros relojes, por lo que la comparación cuantitativa se indica como no disponible.

## Limitaciones y advertencias

- Solo válido para *Mus musculus*; no extrapolable a humanos ni a otras especies.
- Requiere datos de metilación obtenidos por RRBS y coincidentes con los 582 sitios CpG del modelo; otras plataformas o coberturas pueden no ser compatibles.
- La licencia MIT cubre el software pyaging, pero los pesos retienen los términos de los autores originales; verificar condiciones antes de uso comercial.
- Es un modelo lineal: no captura interacciones no lineales complejas entre sitios CpG.
- Riesgo de predicciones sesgadas si la muestra difiere de la distribución de cepas, edades o tejidos del entrenamiento.
- No es un modelo generativo: no admite texto, código, visión ni razonamiento; cualquier uso en esos ámbitos es inadecuado.
- No se documentan análisis de sesgo por cepa, sexo o lote experimental en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/pyaging/thompson
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicación original: https://doi.org/10.18632/aging.101590
