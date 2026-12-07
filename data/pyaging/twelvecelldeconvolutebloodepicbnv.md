# pyaging/twelvecelldeconvolutebloodepicbnv

## Resumen

twelvecelldeconvolutebloodepicbnv es un modelo de deconvolucion celular basada en referencias que estima la proporcion de celulas B naive en muestras de sangre a partir de datos de metilacion de ADN obtenidos con arrays EPIC. Lo desarrolla el equipo de Salas, Zhang, Koestler y colaboradores, publicado en Nature Communications en 2022 dentro del marco del reloj epigenetico IDOL-Ext (Incremental Diferential Output Library Extended). El modelo se distribuye empaquetado para la libreria pyaging, que actua como catalogo unificado de relojes epigeneticos y modelos de deconvolucion.

El modelo resuelve un problema concreto de inmunologia de alta resolucion: descomponer la senal de metilacion de una muestra de sangre completa en las proporciones de sus subtipos leucocitarios. En lugar de predecir una edad biologica, devuelve una proporcion celular (la fraccion de celulas B naive) mediante deconvolucion restringida, un enfoque que impone la restriccion de que las proporciones sumen uno y sean no negativas.

La relevancia actual es doble. Por un lado, la deconvolucion celular es un paso de normalizacion imprescindible antes de aplicar relojes epigeneticos, ya que la composicion leucocitaria confunde las estimaciones de edad. Por otro, este modelo concreto ilustra un problema de reproducibilidad: pyaging hereda una libreria de 240 CpGs no documentada de Biolearn, en lugar de los 1.200 CpGs publicados originalmente, lo que puede alterar los resultados respecto a la implementacion de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deconvolucion restringida basada en referencias (constrained projection / quadratic programming sobre matriz de referencias) |
| Parametros totales | no disponible (el modelo es una matriz de coeficientes de referencia, no una red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada numerica de metilacion, no texto) |
| Licencia | MIT (software pyaging); los pesos retienen los terminos de los autores originales |
| Formato de pesos | no disponible (empaquetado como objeto pyaging; repositorio de 0,0 GB) |

## Arquitectura y entrenamiento

El modelo no es una red neuronal sino un estimador de deconvolucion celular. La deconvolucion basada en referencias parte de una matriz de perfiles de metilacion de referencia por subtipo celular y resuelve, para cada muestra, un problema de minimos cuadrados restringido (proyeccion sobre el simplex) para obtener las proporciones. La variante "constrained" impone no negatividad y suma unitaria, lo que evita proporciones fisicamente imposibles.

La libreria de referencia publicada en el trabajo original (IDOL-Ext) emplea 1.200 CpGs seleccionados para optimizar la recuperacion de proporciones conocidas en mezclas artificiales. Sin embargo, la implementacion de pyaging hereda una sustitucion de 240 CpGs procedente de Biolearn, sin documentar. Segun la propia model card, esas 240 filas se componen de forma reproducible por 10 contrastes positivos y 10 negativos de maxima diferencia de metilacion celula-frente-al-resto por subtipo, y no son un subconjunto de los 1.200 sondas publicados. Este detalle es critico para la validez de la implementacion.

No se dispone de informacion sobre el numero de muestras de entrenamiento, la composicion exacta del dataset ni si hubo etapas de ajuste o calibracion adicionales mas alla de la seleccion de CpGs.

## Capacidades

- Prediccion de la proporcion de celulas B naive en sangre periferica a partir de metilacion de ADN con array EPIC.
- Salida de una proporcion escalar acotada al rango fisicamente plausible (0 a 1) por la restriccion de simplex.
- Integracion directa en el ecosistema pyaging mediante la funcion `predict_age`, que acepta el identificador del modelo.
- Compatibilidad con objetos AnnData, lo que permite encadenar la deconvolucion con otros relojes epigeneticos del catalogo.
- Uso restringido a Homo sapiens y a tejido de leucocitos de sangre purificados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un estimador estadistico, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Normalizacion previa a relojes epigeneticos: estimar la fraccion de celulas B naive para incluirla como covariable en modelos de edad biologica y corregir el sesgo introducido por la heterogeneidad leucocitaria.
- Inmunofenotipado de alto rendimiento en cohortes: procesar cientos de muestras de metilacion de sangre en un pipeline bioinformatico sin necesidad de citometria de flujo, gracias a la integracion nativa con AnnData y pyaging.
- Estudios de envejecimiento inmunitario: comparar la proporcion de celulas B naive entre grupos de edad o condiciones patologicas, ya que el agotamiento del compartimento naive es un marcador conocido de inmunosenescencia.
- Control de calidad de datasets publicos: detectar muestras con composicion celular atipica (por ejemplo, fracciones fuera del rango esperado) antes de incluirlas en analisis aguas abajo.
- Investigacion en enfermedades autoinmunes y hematologicas: cuantificar desplazamientos en el compartimento de celulas B naive asociados a patologia, usando datos de metilacion ya disponibles en biobancos.
- Reproducibilidad metodologica: servir como caso de estudio para auditar diferencias entre implementaciones (1.200 CpGs publicados frente a 240 CpGs heredados de Biolearn) y evaluar el impacto en las proporciones estimadas.
- Docencia y formacion en epigenetica computacional: ejemplo minimalista de deconvolucion restringida ejecutable en un cuaderno con datos EPIC de acceso publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de correlacion, error absoluto medio ni comparaciones con otras implementaciones de deconvolucion.

## Requisitos de hardware

- Inferencia en CPU: el modelo opera sobre una matriz de coeficientes y un vector de metilacion por muestra; no requiere GPU.
- VRAM estimada: 0 GB; el calculo es algebraico y de baja dimension (240 CpGs por muestra).
- GPU recomendadas: no aplica. Cualquier GPU seria innecesaria salvo que se procesen lotes muy grandes dentro de un pipeline ya acelerado.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el coste por muestra es despreciable.
- Opciones de despliegue: instalacion de pyaging via pip, ejecucion en Python sobre AnnData; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del calculo, el coste dominante sera la carga y el preprocesado de los datos de metilacion, no la prediccion.

## Comparativa con modelos similares

| Modelo | Tipo | CpGs de referencia | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twelvecelldeconvolutebloodepicbnv (este) | deconvolucion restringida, EPIC | 240 (heredados de Biolearn) | proporcion de celulas B naive | MIT (software); pesos con terminos de los autores | Hugging Face, via pyaging |
| IDOL-Ext publicado (Salas et al., 2022) | deconvolucion restringida, EPIC | 1.200 | proporciones de multiples subtipos leucocitarios | terminos de los autores | implementacion de referencia en el paper y repositorios asociados |
| Relojes epigeneticos de Horvath y Hannum | regresion elastica sobre CpGs | variable | edad biologica estimada | terminos de los autores | multiples implementaciones, incluidas en pyaging |
| Deconvolucion Houseman | deconvolucion no restringida | 450K / 27K | proporciones de 6 tipos celulares | terminos de los autores | paquetes R y Python de la comunidad |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Divergencia respecto a la publicacion: la libreria de 240 CpGs heredada de Biolearn no es un subconjunto de los 1.200 CpGs publicados, por lo que las proporciones estimadas pueden no coincidir con las de la implementacion de referencia. Conviene documentar que variante se usa en cada analisis.
- Ambito restringido: solo predice celulas B naive; no devuelve el resto de subtipos leucocitarios, por lo que no sustituye a una deconvolucion completa.
- Especificidad de plataforma y tejido: disenado para arrays EPIC y leucocitos de sangre purificados en Homo sapiens; su aplicacion a otras plataformas (450K, RRBS) o tejidos no esta validada.
- Sensibilidad al preprocesado: la normalizacion de la metilacion (por ejemplo, BMIQ, funnorm) puede alterar las proporciones; no se documenta en la informacion disponible que normalizacion espera la implementacion.
- Riesgo de extrapolacion: en muestras con composiciones extremas o con subtipos ausentes, la restriccion de simplex puede empujar la estimacion a los limites del rango, enmascarando errores.
- Licencia: el software pyaging es MIT, pero los pesos retienen los terminos de los autores originales; para uso comercial es necesario revisar la licencia del trabajo de Salas et al. y de la libreria de referencia subyacente.
- Adopcion limitada: 58 descargas y 0 likes en el momento de la consulta, sin validacion independiente publica conocida.
- Ausencia de benchmarks: no hay metricas publicadas que permitan acotar el error esperado en produccion.
- Sin soporte de idiomas ni de texto: cualquier expectativa de uso como modelo de lenguaje es inaplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepicbnv
- Catalogo de relojes de pyaging: https://pyaging.readthedocs.io
- Paper de referencia (Salas et al., Nature Communications, 2022): https://doi.org/10.1038/s41467-021-27864-7
