# pyaging/stocz

## Resumen

stocz es un reloj epigenetico estocastico de edad cronologica desarrollado en el contexto del trabajo de Tong et al. publicado en Nature Aging en 2024. No es un modelo de lenguaje ni una red neuronal profunda: se trata de una regresion elastic net entrenada sobre datos de metilacion de ADN en monocitos ordenados de Homo sapiens, con el objetivo de predecir la edad cronologica de un individuo a partir de su perfil de metilacion.

La peculiaridad del modelo es que se construye a partir de trayectorias de metilacion simuladas en los CpGs del reloj de Zhang, de modo que actua como contrapartida estocastica de dicho reloj y no como una reimplementacion del mismo. Esta orientacion permite cuantificar el componente estocastico del envejecimiento epigenetico, es decir, la variabilidad que no queda explicada por la edad cronologica ni por factores deterministas.

El modelo se distribuye a traves de la libreria pyaging, que actua como catalogo unificado de relojes epigeneticos, y su licencia declarada en el repositorio es MIT, si bien la model card advierte que los pesos conservan los terminos de los autores originales. Es relevante para investigadores en biologia del envejecimiento que necesiten separar senal determinista y ruido estocastico en estudios de metilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion elastic net |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de valores de metilacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (los pesos conservan los terminos de los autores originales) |
| Formato de pesos | no disponible (integrado en la libreria pyaging) |

## Arquitectura y entrenamiento

El modelo es una regresion elastic net, una combinacion lineal regularizada con penalizacion L1 y L2, aplicada sobre valores de metilacion de ADN en los CpGs definidos por el reloj de Zhang. La entrada es un vector de niveles de metilacion beta por sitio CpG y la salida es una prediccion de edad cronologica. No hay atencion, ni capas ocultas, ni mecanismo de contexto: la complejidad reside en la seleccion de caracteristicas y en la regularizacion.

El entrenamiento no se realiza sobre cohortes reales convencionales, sino sobre trayectorias de metilacion simuladas generadas en los CpGs del reloj de Zhang. Esta decision de diseno es el nucleo del trabajo: permite modelar explicitamente el componente estocastico del envejecimiento epigenetico y separarlo de la componente determinista. El modelo se declara para tejido de monocitos ordenados y especie Homo sapiens. La informacion disponible no detalla el numero de muestras simuladas, la composicion exacta del dataset ni si hubo ajuste posterior.

## Capacidades

- Prediccion de edad cronologica a partir de perfiles de metilacion de ADN en monocitos ordenados de Homo sapiens.
- Modelado del componente estocastico del envejecimiento epigenetico, diferenciandolo de la senal determinista.
- Integracion con el ecosistema pyaging mediante una unica llamada a `pya.pred.predict_age`.
- Uso como contrapartida estocastica del reloj de Zhang, lo que permite comparaciones directas entre ambos enfoques.
- Aplicable en pipelines de analisis de datos de metilacion tipo AnnData.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Investigacion en biologia del envejecimiento: comparar la prediccion de stocz con la del reloj de Zhang sobre la misma cohorte de monocitos para cuantificar cuanto de la senal de edad es atribuible a ruido estocastico.
- Control de calidad en estudios de metilacion: usar la discrepancia entre edad predicha y edad cronologica como indicador de variabilidad biologica o tecnica en muestras de monocitos.
- Analisis de intervenciones: evaluar si una intervencion (farmacologica, dietetica o de estilo de vida) altera el componente estocastico del reloj epigenetico en lugar de la trayectoria determinista.
- Reproducibilidad metodologica: al estar integrado en pyaging, permite replicar el analisis del paper original con una interfaz estandarizada sobre objetos AnnData.
- Docencia y formacion: servir como ejemplo didactico de reloj epigenetico basado en metodos lineales regularizados, frente a alternativas de deep learning.
- Estudios de envejecimiento en poblaciones celulares especificas: su restriccion a monocitos ordenados lo hace adecuado para disenos experimentales con sorting celular y no para tejido mixto.
- Benchmarking de relojes: incluirlo como linea base estocastica en comparativas de relojes epigeneticos dentro del catalogo de pyaging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; una regresion elastic net sobre un conjunto reducido de CpGs se ejecuta en CPU.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer, aunque no aporta ventaja usarla.
- Opciones de despliegue: la libreria pyaging sobre Python, con el modelo invocado mediante `pya.pred.predict_age(adata, ["stocz"])`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del metodo se espera un coste despreciable frente al preprocesado de los datos de metilacion.
- Requisito practico principal: disponer de matrices de metilacion preprocesadas y normalizadas en los CpGs requeridos por el reloj.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Tejido | Especie | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stocz | Elastic net sobre trayectorias simuladas | Edad cronologica | Monocitos ordenados | Homo sapiens | MIT (pesos con terminos de los autores) | Hugging Face via pyaging |
| Reloj de Zhang | Reloj epigenetico de referencia (CpGs base) | Edad cronologica | No disponible en la informacion | Homo sapiens | No disponible | Referenciado en la literatura |
| Otros relojes del catalogo pyaging | Diversos metodos | Edad cronologica o biologica | Variable | Variable | Variable | pyaging Clock Catalogue |

La informacion disponible no permite comparar metricas de rendimiento entre stocz y el reloj de Zhang, ni con otros relojes del catalogo. La comparativa se limita a la naturaleza metodologica y a la disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts; cualquier uso fuera de la prediccion de edad sobre metilacion es inadecuado.
- Restringido a Homo sapiens y a monocitos ordenados; su aplicacion a otros tejidos o especies no esta validada en la informacion disponible.
- Entrenado sobre trayectorias simuladas, no sobre cohortes reales, lo que puede introducir un desajuste respecto a la distribucion de datos experimentales reales.
- No es el reloj de Zhang original: la model card lo describe explicitamente como contrapartida estocastica, por lo que no debe citarse ni usarse como sustituto.
- Riesgo de interpretacion erronea: la prediccion de edad cronologica no equivale a edad biologica ni a riesgo clinico.
- Licencia: el repositorio declara MIT, pero los pesos conservan los terminos de los autores originales; conviene revisar dichos terminos antes de un uso comercial.
- Ausencia de datos publicos de rendimiento (MAE, correlacion, validacion externa) en la informacion disponible, lo que impide evaluar su calidad predictiva sin acudir al paper original.
- Comunidad muy reducida (58 descargas, 0 likes en el momento de la consulta), lo que limita el soporte y la validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/stocz
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
- Paper de referencia: Tong, Huige, et al. "Quantifying the stochastic component of epigenetic aging." Nature Aging 4 (2024): 886-901. https://doi.org/10.1038/s43587-024-00600-8
