# pyaging/neusin

## Resumen

Neu-Sin es un reloj epigenético de edad cronológica específico de neuronas, desarrollado por el grupo de Huige Tong y publicado en 2024 en la revista *Aging*. No es un modelo de lenguaje ni una red neuronal profunda: se trata de una regresión elastic net entrenada sobre valores de metilación de ADN para predecir la edad cronológica de un individuo a partir de tejido de corteza cerebral humana. El nombre responde a "neuron semi-intrinsic": la firma de metilación se restringe a DMCT (differentially methylated cytosines and regions) asociados a la edad en neuronas, pero el ajuste se realiza sobre valores de metilación sin corregir por fracciones celulares del cerebro.

El modelo se distribuye a través del ecosistema pyaging, una librería de Python que agrupa relojes de envejecimiento y facilita su aplicación sobre matrices de metilación tipo Illumina (450K y EPIC). Su relevancia radica en la resolución celular: al aislar la señal de neuronas, evita la dilución que introducen otras poblaciones celulares del cerebro en los relojes epigenéticos convencionales de tejido completo, lo que permite estudiar el envejecimiento neuronal de forma más precisa en cohortes post mortem.

El repositorio es de tamaño mínimo (0,0 GB), con 41 descargas y sin likes en el momento de la consulta, lo que refleja un uso de nicho dentro de la biología computacional del envejecimiento más que una adopción amplia. La licencia declarada es MIT, aunque la model card advierte que los pesos conservan los términos de los autores originales y que la licencia del software pyaging no los relicencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion elastic net (modelo lineal regularizado, no red neuronal) |
| Parametros totales | no disponible (coeficientes de regresion; numero exacto de predictores no indicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: vector de valores de metilacion de ADN) |
| Tipos de cuantizacion | no aplica (coeficientes en coma flotante; sin cuantizacion publicada) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT (pesos sujetos a los terminos de los autores originales) |
| Formato de pesos | no disponible (integrado en el ecosistema pyaging, libreria `pyaging`) |

## Arquitectura y entrenamiento

Neu-Sin es un modelo de regresion elastic net, es decir, una regresion lineal con penalizacion combinada L1 y L2. La particularidad metodologica es la asimetria entre seleccion de variables y ajuste: la firma de CpGs se restringio a sitios de metilacion diferencialmente asociados a la edad en neuronas (age-DMCTs), mientras que los coeficientes se ajustaron sobre valores de metilacion sin corregir por fracciones celulares. Esto lo distingue de los relojes "intrinsecos" puros y justifica la etiqueta de semi-intrinseco.

El ajuste de coeficientes se realizo en la cohorte de corteza de Jaffe (plataforma Illumina 450K) y la seleccion del hiperparametro de regularizacion (la penalizacion) se llevo a cabo en la cohorte EPIC de Pihlstrom. El modelo predice edad cronologica en *Homo sapiens*, tejido de corteza cerebral, a partir de datos de metilacion de ADN, y se publico en 2024. No se dispone de informacion sobre el numero exacto de CpGs retenidos, el valor final del parametro de regularizacion ni el tamano muestral de cada cohorte en la informacion proporcionada.

## Capacidades

- Prediccion de edad cronologica a partir de perfiles de metilacion de ADN de corteza cerebral humana.
- Resolucion celular: la firma se restringe a sitios de metilacion asociados a la edad en neuronas, lo que reduce la contaminacion de senal procedente de otras poblaciones celulares.
- Aplicable a datos de plataformas Illumina 450K y EPIC, segun las cohortes empleadas en el desarrollo.
- Integracion directa con pyaging mediante `pya.pred.predict_age(adata, ["neusin"])` sobre objetos AnnData.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo generativo.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Estudios de envejecimiento cerebral post mortem: aplicar el reloj a muestras de corteza para estimar la edad cronologica y calcular la desviacion entre edad predicha y real como proxy de edad biologica acelerada o decelerada.
- Investigacion en neurodegeneracion: comparar la aceleracion del reloj neuronal entre controles y casos de Alzheimer u otras patologias, aislando la senal neuronal de la glial.
- Analisis de datos publicos de metilacion: reprocesar cohortes 450K y EPIC disponibles en repositorios como GEO aplicando Neu-Sin mediante pyaging para generar una nueva variable de edad epigenetica neuronal.
- Control de calidad en pipelines epigenomicos: usar la prediccion como comprobacion de coherencia entre la edad declarada y el perfil de metilacion de una muestra de cortex.
- Estudios de intervencion y estilo de vida: evaluar si una exposicion o tratamiento modifica la edad epigenetica especifica de neuronas frente a la de tejido completo.
- Comparacion de relojes: incluir Neu-Sin junto a otros relojes del catalogo de pyaging para analizar el grado de acuerdo entre relojes de tejido completo y relojes de resolucion celular.
- Docencia y formacion en bioinformatica del envejecimiento: ejemplo reproducible de aplicacion de un reloj epigenetico sobre AnnData con una unica llamada de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es una regresion lineal, por lo que la prediccion sobre cientos o miles de muestras se ejecuta en CPU en segundos o pocos minutos.
- VRAM: no requiere GPU; no aplica memoria de video para la inferencia del modelo en si.
- GPU recomendadas: no aplica. El cuello de botella real es el preprocesado de metilacion (normalizacion, imputacion, mapeo de sondas), no el modelo.
- Cabe en cualquier equipo consumer: el requisito practico es memoria RAM suficiente para cargar la matriz de metilacion y el objeto AnnData.
- Opciones de despliegue: libreria `pyaging` sobre Python con AnnData; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma publicada; por la naturaleza lineal del modelo, se espera un coste despreciable frente al preprocesado de los datos.

## Comparativa con modelos similares

| Modelo | Tipo | Tejido / resolucion | Predice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neu-Sin | Elastic net | Cortex, especifico de neuronas (semi-intrinseco) | Edad cronologica | MIT (pesos con terminos de los autores) | pyaging / Hugging Face |
| Relojes epigeneticos de tejido completo (p. ej. Horvath, Hannum) | Regresion regularizada | Multiples tejidos, sin resolucion celular | Edad cronologica | Segun publicacion original | Ampliamente implementados en pyaging |
| Relojes de tipo PhenoAge / GrimAge | Regresion regularizada | Sangre principalmente | Edad biologica / mortalidad | Segun publicacion original | Implementaciones en pyaging y otras librerias |

La comparacion cuantitativa de error absoluto medio frente a estos relojes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido a cortex cerebral humano y datos de metilacion de ADN; no es aplicable a otros tejidos ni a otras especies.
- Requiere datos en plataformas compatibles (450K y EPIC); el comportamiento fuera de estas plataformas no esta documentado.
- La seleccion del hiperparametro se hizo en una cohorte concreta (EPIC Pihlstrom), lo que puede introducir dependencia de esa distribucion de datos.
- Riesgo de sobreajuste a las cohortes de entrenamiento y validacion; no se han publicado metricas de rendimiento en la informacion disponible.
- La licencia MIT del repositorio no relicencia los pesos: es necesario revisar los terminos de los autores originales antes de un uso comercial.
- Sesgos poblacionales y de composicion de cohortes no documentados en la informacion disponible; la precision en poblaciones no europeas o en rangos de edad extremos es desconocida.
- No debe interpretarse la edad predicha como medida clinica de edad biologica sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/neusin
- Catalogo de relojes de pyaging: https://pyaging.readthedocs.io
- Publicacion: Tong, Huige, et al. "Cell-type specific epigenetic clocks to quantify biological age at cell-type resolution." Aging 16 (2024): 13452-13504. https://doi.org/10.18632/aging.206184
