# pyaging/weidner

## Resumen

weidner es un reloj epigenetico de edad biologica publicado en 2014 por Weidner, Lin, Koch y colaboradores en *Genome Biology*. No es un modelo de lenguaje ni una red neuronal: es una ecuacion de regresion lineal multiple de tres sitios CpG que estima la edad cronologica a partir de perfiles de metilacion de ADN en sangre completa. Los tres sitios se seleccionaron a partir de perfiles de sangre de Illumina 27K y la ecuacion final se ajusto sobre valores beta de pirosecuenciacion de bisulfito dirigida en 82 muestras de sangre, con validacion en 69 muestras independientes.

Su relevancia actual es historica y metodologica: fue uno de los primeros relojes epigeneticos en demostrar que con muy pocos CpG se puede predecir la edad con una precision razonable, abriendo la linea que luego popularizarian Horvath (2013) y Hannum (2013) con paneles de cientos de sitios. Hoy se usa como referencia comparativa en estudios de envejecimiento y como ejemplo minimo de reloj de bajo coste, ya que su medicion requiere solo tres ensayos de pirosecuenciacion en lugar de un array completo.

El modelo se distribuye integrado en el paquete Python pyaging, que actua como orquestador de relojes epigeneticos. El repositorio de Hugging Face no contiene pesos en el sentido habitual (safetensors, GGUF): el "modelo" son coeficientes de regresion y una lista de features. El tamano del repo es de 0.0 GB, lo que refleja que se trata de metadatos y coeficientes, no de un artefacto pesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal multiple sobre 3 sitios CpG |
| Parametros totales | 4 coeficientes (intercepto + 3 sitios); no aplica el concepto de parametros neuronales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 3 valores beta) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT para el codigo de pyaging; los pesos retienen los terminos de los autores originales y la licencia del software no los relicencia |
| Formato de pesos | coeficientes integrados en el paquete pyaging; no hay safetensors ni GGUF |
| Especie | Homo sapiens |
| Tejido | sangre completa |
| Tipo de dato de entrada | metilacion de ADN (valores beta) |
| Ano de publicacion | 2014 |
| Sitios CpG | 3 (incluye PDE4C, mapeado a la sonda cg17861230) |

## Arquitectura y entrenamiento

La arquitectura es una regresion lineal multiple clasica, sin componentes neuronales ni atencion. La seleccion de los tres sitios se hizo a partir de perfiles de sangre de Illumina 27K, y la ecuacion final se ajusto sobre valores beta obtenidos por pirosecuenciacion de bisulfito dirigida en 82 muestras de sangre. La validacion se realizo en 69 muestras independientes. No hay fases de RLHF, DPO ni preentrenamiento: el ajuste es una minimizacion de error cuadratico estandar sobre un conjunto pequeno y homogeneo de muestras.

Un detalle tecnico relevante es la discrepancia de medicion del sitio PDE4C. La medicion publicada corresponde a un CpG pirosecuenciado aguas arriba de la sonda de array cg17861230. El paquete usa cg17861230 como etiqueta de feature, de modo que suministrar directamente esa sonda del array es una aproximacion y no reproduce el ensayo publicado. Esto implica que los resultados pueden desviarse respecto a los del paper original si la entrada proviene de arrays de metilacion en lugar de pirosecuenciacion dirigida.

## Capacidades

- Prediccion de edad biologica a partir de metilacion de ADN en sangre completa.
- Entrada minima: tres valores beta correspondientes a tres sitios CpG.
- Integracion con el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["weidner"])`.
- Compatible con objetos AnnData, el formato estandar de analisis de datos omicos en Python.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo thinking, vision ni audio.
- Aplicable a estudios de envejecimiento con presupuesto de secuenciacion muy limitado.

## Casos de uso

- Estudios de envejecimiento a gran escala con presupuesto limitado: al requerir solo tres ensayos de pirosecuenciacion en lugar de un array completo, permite procesar cohortes amplias con un coste por muestra muy inferior al de relojes de primera generacion basados en arrays.
- Validacion cruzada de relojes epigeneticos: se puede usar como referencia de baja dimensionalidad para comparar la senal de relojes mas complejos (Horvath, Hannum) y evaluar cuanto de la prediccion capturan tres sitios frente a cientos.
- Analisis retrospectivo de biobancos con datos de pirosecuenciacion: cohortes historicas que midieron PDE4C y otros sitios por pirosecuenciacion pueden reanalizarse sin necesidad de regenerar datos de array.
- Control de calidad en pipelines de metilacion: comparar la prediccion de weidner con la de relojes de alta dimension ayuda a detectar lotes o muestras problematicas cuando las predicciones divergen de forma sistematica.
- Docencia y formacion en bioinformatica: es un ejemplo minimo y reproducible de construccion y validacion de un reloj epigenetico, adecuado para practicas con pyaging.
- Investigacion en envejecimiento acelerado: la diferencia entre edad predicha y edad cronologica puede usarse como fenotipo cuantitativo en estudios de intervencion o de exposicion ambiental, siempre con las cautelas de un reloj de solo tres sitios.
- Integracion en pipelines multi-reloj: pyaging permite ejecutar weidner junto con otros relojes sobre el mismo AnnData y agregar las predicciones en un analisis comparativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de correlacion, error absoluto medio ni comparaciones cuantitativas con otros relojes. El paper original (Weidner et al., 2014) contiene las metricas de ajuste y validacion, pero no se reproducen aqui porque no forman parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM: no aplica. Es una regresion lineal de cuatro coeficientes; no requiere GPU.
- GPU recomendadas: ninguna. La inferencia se ejecuta en CPU en microsegundos.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna, incluidos entornos con menos de 1 GB de RAM disponible para el calculo.
- Opciones de despliegue: paquete Python pyaging sobre AnnData; no aplica vLLM, llama.cpp, Ollama ni TGI porque no hay pesos neuronales.
- Latencia y throughput: practicamente instantaneos por muestra; el cuello de botella real es la obtencion de los valores beta por pirosecuenciacion, no el calculo.
- Almacenamiento: el repositorio ocupa 0.0 GB; los coeficientes son un fichero de texto de tamano despreciable.

## Comparativa con modelos similares

| Modelo | Ano | Sitios | Tejido | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| weidner | 2014 | 3 | sangre completa | regresion lineal | MIT (software); pesos con terminos de los autores | Hugging Face via pyaging |
| Horvath | 2013 | 353 | multi-tejido | regresion elastica | no disponible en esta informacion | no disponible en esta informacion |
| Hannum | 2013 | 71 | sangre completa | regresion lineal | no disponible en esta informacion | no disponible en esta informacion |
| PhenoAge (Levine) | 2018 | 513 | sangre completa | regresion con penalizacion | no disponible en esta informacion | no disponible en esta informacion |

La comparacion cuantitativa de rendimiento entre estos relojes no esta disponible en la informacion proporcionada. La diferencia estructural principal es el numero de sitios: weidner minimiza el coste de medicion a costa de una senal mas fragil y de una dependencia fuerte del ensayo de pirosecuenciacion original.

## Limitaciones y advertencias

- Solo tres sitios: la prediccion es sensible al ruido de medicion y a la variabilidad tecnica de cada ensayo; un unico valor beta mal calibrado puede desplazar la estimacion de forma notable.
- Discrepancia de ensayo en PDE4C: usar la sonda de array cg17861230 en lugar del CpG pirosecuenciado original es una aproximacion que no reproduce el ensayo publicado.
- Entrenado y validado en muestras pequenas (82 de ajuste, 69 de validacion); la generalizacion a poblaciones, grupos de edad o etnias no representadas esta poco caracterizada.
- Especifico de sangre completa: no es trasladable a otros tejidos sin validacion adicional.
- No es un modelo generativo: no admite prompts, texto ni instrucciones; cualquier uso fuera de la prediccion de edad sobre valores beta es inadecuado.
- Riesgo de interpretacion excesiva: la diferencia entre edad predicha y cronologica no equivale por si sola a un fenotipo clinico de envejecimiento acelerado.
- Licencia: el codigo de pyaging es MIT, pero los pesos retienen los terminos de los autores originales; la licencia del software no relicencia los pesos. Verificar condiciones antes de uso comercial.
- Sin datos publicados de sesgo demografico en la informacion disponible; se desconoce el comportamiento diferencial por sexo, etnia o rango de edad.
- El repositorio no incluye pipeline declarado ni idiomas, lo que confirma que no es un modelo de lenguaje pese a estar alojado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/weidner
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
- Paper original (Weidner et al., 2014, Genome Biology): https://doi.org/10.1186/gb-2014-15-2-r24
