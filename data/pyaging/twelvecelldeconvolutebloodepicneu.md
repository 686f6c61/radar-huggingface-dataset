# pyaging/twelvecelldeconvolutebloodepicneu

## Resumen

twelvecelldeconvolutebloodepicneu es un modelo de deconvolucion celular basada en referencias, distribuido a traves de la libreria pyaging. No es un modelo de lenguaje ni una red neuronal generativa: estima la proporcion de neutrofilos en muestras de sangre a partir de datos de metilacion de ADN obtenidos con arrays EPIC. El modelo procede del trabajo de Salas, Zhang, Koestler y colaboradores publicado en Nature Communications en 2022, centrado en la deconvolucion inmunitaria de alta resolucion en sangre periferica.

La implementacion de pyaging no reproduce exactamente la libreria original EPIC IDOL-Ext, que empleaba 1200 CpGs optimizados para recuperar proporciones conocidas en mezclas artificiales. En su lugar, hereda la sustitucion de 240 CpGs de Biolearn, cuyas filas se componen de forma reproducible por 10 contrastes positivos y 10 negativos de metilacion maxima celula frente a resto por subtipo, y que no constituyen un subconjunto de los 1200 sondas publicados. Esta diferencia es relevante para quien pretenda replicar resultados del articulo original.

El modelo resulta de interes para investigadores en envejecimiento, inmunologia y epigenetica que trabajen con datos de metilacion sanguinea y necesiten estimar composicion leucocitaria como variable de ajuste o como fenotipo intermedio. Su integracion en pyaging permite invocarlo junto al resto de relojes epigeneticos del catalogo con una unica llamada de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deconvolucion restringida basada en referencias (regresion sobre CpGs de referencia) |
| Parametros totales | no disponible (no es una red neuronal; coeficientes de referencia) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no aplica (entrada: datos de metilacion de ADN) |
| Licencia | MIT (software pyaging); los pesos retienen los terminos de los autores originales |
| Formato de pesos | no disponible (repositorio de 0.0 GB, integrado en pyaging) |

## Arquitectura y entrenamiento

El metodo subyacente es una deconvolucion celular restringida basada en referencias. A partir de un conjunto de CpGs con perfiles de metilacion diferencial entre tipos celulares, se resuelve un sistema de estimacion que devuelve la proporcion de neutrofilos en la muestra. La version publicada por Salas et al. utilizo 1200 CpGs seleccionados mediante la libreria IDOL-Ext para optimizar la recuperacion de proporciones conocidas en mezclas artificiales de leucocitos purificados.

La variante empaquetada en pyaging incorpora la sustitucion de 240 CpGs procedente de Biolearn, documentada de forma incompleta por el autor original. Segun la model card, esas 240 filas corresponden a 10 contrastes positivos y 10 negativos de metilacion maxima celula frente a resto por subtipo, y no son un subconjunto de las 1200 sondas publicadas. No se dispone de informacion sobre el proceso de entrenamiento, el numero de muestras ni la composicion exacta del dataset en la informacion proporcionada.

## Capacidades

- Estimacion de la proporcion de neutrofilos en sangre periferica a partir de metilacion de ADN con array EPIC.
- Especifico para Homo sapiens y tejido de leucocitos sanguineos purificados.
- Integracion con el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["twelvecelldeconvolutebloodepicneu"])`.
- Uso como covariable en modelos de envejecimiento epigenetico y en estudios de inmunologia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No procesa texto, imagen ni audio.

## Casos de uso

- Ajuste de relojes epigeneticos: estimar la proporcion de neutrofilos para incluirla como covariable en modelos de edad epigenetica, ya que la composicion leucocitaria confunde las estimaciones de edad biologica.
- Estudios de inmunosenescencia: cuantificar neutrofilos en cohortes longitudinales de metilacion sanguinea para correlacionar su variacion con fenotipos de envejecimiento.
- Control de calidad en biobancos: detectar desviaciones en la composicion celular de muestras de sangre que puedan indicar problemas de procesamiento o estratificacion de cohortes.
- Analisis de asociacion epigenetica: usar la proporcion estimada como variable de ajuste en estudios EWAS para reducir falsos positivos derivados de la heterogeneidad celular.
- Reproduccion de pipelines pyaging: ejecutar el modelo junto al resto de relojes del catalogo en flujos ya existentes basados en AnnData.
- Investigacion traslacional en enfermedades inflamatorias: relacionar la fraccion de neutrofilos estimada por metilacion con marcadores clinicos en estudios de caso-control.
- Docencia y prototipado: ilustrar tecnicas de deconvolucion restringida con datos publicos de metilacion sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo resuelve un sistema de regresion sobre 240 CpGs, por lo que no requiere GPU.
- VRAM estimada: no aplica; consumo de memoria despreciable (orden de kilobytes para los coeficientes).
- GPU recomendadas: ninguna necesaria; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y entornos en la nube con recursos minimos.
- Opciones de despliegue: pyaging sobre Python con AnnData; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma publicada; por la naturaleza del calculo, la latencia por muestra es del orden de milisegundos.

## Comparativa con modelos similares

| Modelo | CpGs | Enfoque | Prediccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twelvecelldeconvolutebloodepicneu (pyaging) | 240 (sustitucion Biolearn) | Deconvolucion restringida basada en referencias | Proporcion de neutrofilos | MIT (software); pesos con terminos originales | Hugging Face via pyaging |
| EPIC IDOL-Ext (Salas et al., 2022) | 1200 | Deconvolucion restringida basada en referencias | Proporciones de multiples tipos leucocitarios | Terminos de los autores originales | Libreria publicada por los autores |
| Biolearn (variante de referencia) | 240 | Deconvolucion restringida basada en referencias | Proporcion de neutrofilos | no disponible | Paquete Biolearn |

La diferencia principal frente a la libreria original es el numero de CpGs y la seleccion de sondas, lo que puede afectar a la concordancia con las proporciones de referencia en mezclas artificiales. No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La seleccion de 240 CpGs de Biolearn no esta documentada por el autor original y no es un subconjunto de las 1200 sondas publicadas, lo que compromete la replicabilidad exacta del articulo de 2022.
- El modelo solo predice la proporcion de neutrofilos; no devuelve el resto de tipos leucocitarios que si cubre la libreria IDOL-Ext completa.
- Entrenado exclusivamente para Homo sapiens y tejido de leucocitos sanguineos purificados; no es aplicable a otros tejidos ni especies.
- Requiere datos de metilacion en formato de array EPIC; no admite otras plataformas sin validacion previa.
- Los pesos retienen los terminos de los autores originales; la licencia MIT de pyaging no relicencia los pesos, por lo que el uso comercial debe revisarse con la licencia del trabajo original.
- Riesgo de sesgo derivado de la composicion de las cohortes de referencia utilizadas para construir los perfiles de metilacion celular.
- No debe interpretarse la salida como un recuento celular absoluto, sino como una proporcion relativa estimada.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepicneu
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
- Articulo de referencia (Salas et al., 2022): https://doi.org/10.1038/s41467-021-27864-7
