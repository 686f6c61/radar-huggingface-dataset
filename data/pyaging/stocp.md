# pyaging/stocp

## Resumen

stocp es un reloj epigenetico (aging clock) publicado por Tong, Huige et al. en Nature Aging (2024) y distribuido a traves de la libreria pyaging. A diferencia de la mayoria de relojes de metilacion de ADN, que estiman la edad biologica o la edad fenotipica (PhenoAge), stocp estima la **edad cronologica** a partir de un conjunto de CpGs asociados a PhenoAge, pero construido sobre trayectorias de metilacion simuladas que capturan el componente estocastico del envejecimiento epigenetico.

El modelo no es una red neuronal ni un transformer: es una regresion elastic net entrenada sobre datos de metilacion de ADN de monocitos ordenados (sorted monocytes) de Homo sapiens. Su relevancia actual reside en que separa la variabilidad estocastica del envejecimiento epigenetico de la senal determinista de edad, lo que permite estudiar la deriva aleatoria de la metilacion como fenomeno biologico independiente.

El repositorio tiene un tamano de 0.0 GB, 63 descargas y ningun like en el momento de la consulta. La licencia del software pyaging es MIT, pero los pesos del modelo retienen los terminos de los autores originales; la licencia MIT no relicencia dichos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion elastic net (modelo lineal regularizado) |
| Parametros totales | no disponible (coeficientes por CpG, numero no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: vector de valores beta de metilacion por CpG) |
| Tipos de cuantizacion | no disponible (coeficientes en punto flotante; no se documenta cuantizacion) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT para el software pyaging; pesos sujetos a los terminos de los autores originales |
| Formato de pesos | no disponible (integrado en el paquete pyaging; tamano de repo 0.0 GB) |

## Arquitectura y entrenamiento

stocp es un modelo de regresion elastic net, es decir, una regresion lineal con regularizacion combinada L1 y L2. La entrada es un vector de valores beta de metilacion de ADN en los CpGs de PhenoAge; la salida es una prediccion de edad cronologica. El modelo se entrena sobre trayectorias de metilacion simuladas, no directamente sobre cohortes observacionales, lo que constituye su rasgo distintivo: se modela explicitamente el componente estocastico (deriva aleatoria) del envejecimiento epigenetico y se ajusta la regresion para recuperar la edad cronologica a partir de esas trayectorias.

El articulo de referencia es Tong, Huige, et al. "Quantifying the stochastic component of epigenetic aging", Nature Aging 4 (2024): 886-901. No se dispone en la informacion proporcionada del numero de muestras de entrenamiento, la composicion exacta del dataset simulado, ni si se aplicaron tecnicas de validacion cruzada especificas. No se documentan innovaciones como decodificacion especulativa ni atencion lineal, por tratarse de un modelo lineal.

## Capacidades

- Prediccion de edad cronologica a partir de perfiles de metilacion de ADN en monocitos ordenados de Homo sapiens.
- Cuantificacion del componente estocastico del envejecimiento epigenetico, separandolo de la senal determinista de edad.
- Integracion directa con pyaging mediante `pya.pred.predict_age(adata, ["stocp"])`.
- Uso sobre objetos AnnData con valores beta de metilacion en los CpGs requeridos.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Estudios de envejecimiento epigenetico: comparar la edad cronologica predicha por stocp con relojes de edad biologica (Horvath, Hannum, PhenoAge) para aislar la contribucion estocastica frente a la determinista en cohortes de monocitos.
- Control negativo en pipelines de relojes epigeneticos: al estimar edad cronologica y no biologica, sirve como referencia para validar que un reloj de edad biologica no esta capturando simplemente edad cronologica.
- Analisis de variabilidad interindividual: cuantificar la dispersion entre edad cronologica real y predicha como proxy de deriva estocastica de la metilacion en estudios longitudinales.
- Reproducibilidad de estudios publicados: al estar integrado en pyaging, permite replicar los resultados de Tong et al. (2024) sobre nuevos conjuntos de datos de metilacion.
- Filtrado y control de calidad de datasets: detectar muestras con perfiles de metilacion anomalos comparando la prediccion de stocp con la edad cronologica registrada.
- Investigacion en biologia del envejecimiento con presupuesto computacional minimo: al ser una regresion elastic net, la inferencia es practicamente instantanea y no requiere GPU, lo que facilita su uso en cohortes grandes o en entornos sin aceleracion hardware.
- Docencia y formacion: ejemplo didactico de reloj epigenetico lineal para explicar la diferencia entre edad cronologica y biologica en cursos de bioinformatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es una regresion lineal y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion GPU.
- Cabe en cualquier hardware consumer: si, incluidos portatiles y entornos sin GPU.
- Opciones de despliegue: paquete Python pyaging (`pya.pred.predict_age`), ejecutable sobre objetos AnnData; no aplican vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del modelo (producto escalar sobre coeficientes), la latencia esperada es del orden de milisegundos por muestra en CPU, aunque este dato no se documenta explicitamente.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Especie/tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stocp | Elastic net | Edad cronologica | Homo sapiens / monocitos ordenados | MIT (software); pesos con terminos de autores | Hugging Face (pyaging/stocp) |
| PhenoAge (Levine et al.) | Regresion lineal | Edad fenotipica | Homo sapiens / sangre | No disponible en la informacion | Implementado en pyaging |
| Horvath clock | Elastic net | Edad cronologica (pan-tejido) | Homo sapiens / multi-tejido | No disponible en la informacion | Implementado en pyaging |
| Hannum clock | Regresion lineal | Edad cronologica | Homo sapiens / sangre | No disponible en la informacion | Implementado en pyaging |

No se dispone de datos de rendimiento comparativo (MAE, correlacion) en la informacion proporcionada para establecer una comparacion cuantitativa entre stocp y los relojes anteriores.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena sobre trayectorias simuladas y CpGs de PhenoAge; puede no generalizar a tejidos distintos de monocitos ordenados.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero la prediccion puede desviarse sistematicamente en poblaciones no representadas en la simulacion de entrenamiento.
- Limitaciones de contexto o idioma: no aplica contexto textual; la entrada debe contener los CpGs requeridos con valores beta validos.
- Restricciones de licencia: la licencia MIT cubre el software pyaging, pero no relicencia los pesos del modelo, que retienen los terminos de los autores originales; verificar antes de uso comercial.
- Caveat de produccion: a pesar de construirse sobre CpGs de PhenoAge, el resultado predicho es edad cronologica, no PhenoAge; no debe interpretarse como estimacion de edad biologica.
- Advertencia de validacion: no se documentan en la informacion disponible metricas de error (MAE, RMSE) ni tamanos de cohorte de validacion, por lo que se recomienda validar localmente antes de usar en estudios criticos.
- El repositorio tiene un tamano de 0.0 GB y muy pocas descargas (63), lo que sugiere poca adopcion y escasa validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pyaging/stocp
- Articulo de referencia: https://doi.org/10.1038/s43587-024-00600-8
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicacion: Tong, Huige, et al. "Quantifying the stochastic component of epigenetic aging." Nature Aging 4 (2024): 886-901.
