# pyaging/stoch

## Resumen

`stoch` es un reloj epigenetico de edad cronologica desarrollado por el equipo de Huige Tong y publicado en *Nature Aging* en 2024, distribuido a traves de la libreria `pyaging` bajo el identificador `pyaging/stoch`. No es un modelo de lenguaje: es un modelo de regresion elastic net entrenado sobre datos de metilacion de ADN en los CpGs del reloj de Horvath, con el objetivo de cuantificar la componente estocastica del envejecimiento epigenetico. La model card lo describe explicitamente como una contrapartida estocastica construida a partir de trayectorias de metilacion simuladas, y advierte que no debe confundirse con el reloj de Horvath original.

Su relevancia actual reside en que separa la senal estocastica (deriva aleatoria de la metilacion) de la senal determinista del envejecimiento, algo que los relojes epigeneticos clasicos no distinguen. Esto permite estudiar la variabilidad interindividual del envejecimiento biologico y su relacion con exposiciones y enfermedades. El modelo esta disenado para tejido concreto (monocitos ordenados, *sorted monocytes*) de *Homo sapiens*, y se invoca desde Python mediante `pya.pred.predict_age(adata, ["stoch"])` sobre un objeto AnnData.

El repositorio es de tamano practicamente nulo (0.0 GB) y acumula 58 descargas y 0 likes en el momento de la consulta. La licencia del codigo es MIT, aunque la model card aclara que los pesos retienen los terminos de los autores originales y que la licencia del software `pyaging` no los relicencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion elastic net (modelo lineal regularizado, no red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de valores de metilacion por CpG) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT (pesos sujetos a los terminos de los autores originales) |
| Formato de pesos | no disponible (integrado en el ecosistema `pyaging`) |

## Arquitectura y entrenamiento

El modelo es una regresion elastic net, es decir, una regresion lineal con penalizacion combinada L1/L2, aplicada sobre los valores de metilacion (beta values) de los CpGs que definen el reloj de Horvath. La innovacion metodologica no esta en la arquitectura, sino en los datos de entrenamiento: las trayectorias de metilacion utilizadas se simulan para capturar la componente estocastica del envejecimiento, de modo que el reloj resultante modela la deriva aleatoria y no solo la tendencia determinista de la edad cronologica.

La model card no detalla el numero de CpGs finales, el tamano de la cohorte de simulacion ni los hiperparametros concretos del elastic net (alpha, l1_ratio). Tampoco se documenta si hubo validacion en cohortes independientes ni el esquema de particion train/test. El tejido de referencia es monocitos ordenados, lo que restringe la aplicabilidad a ese tipo celular.

## Capacidades

- Prediccion de edad cronologica a partir de perfiles de metilacion de ADN en monocitos ordenados de *Homo sapiens*.
- Cuantificacion de la componente estocastica del envejecimiento epigenetico, diferenciandola de la senal determinista.
- Integracion nativa con el ecosistema `pyaging` sobre objetos AnnData, lo que permite encadenarlo con otros relojes del catalogo.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo.
- No tiene capacidades multilingues, de vision, audio ni modo de razonamiento extendido.
- No genera texto: su salida es un valor numerico de edad estimada.

## Casos de uso

- Estudios de envejecimiento biologico: estimar la edad epigenetica estocastica en cohortes de monocitos y compararla con la edad cronologica para cuantificar la desviacion individual.
- Investigacion de exposiciones ambientales: analizar si factores externos (tabaco, contaminacion, estres psicosocial) alteran la componente estocastica frente a la determinista.
- Analisis de variabilidad interindividual: usar la prediccion como covariable en modelos que expliquen por que individuos de la misma edad cronologica envejecen a ritmos distintos.
- Comparacion de relojes: ejecutar `stoch` junto a otros relojes del catalogo `pyaging` sobre el mismo AnnData para contrastar senales estocasticas y deterministas.
- Reproducibilidad metodologica: replicar el analisis del paper de Tong et al. (2024) sobre nuevos conjuntos de metilacion de monocitos.
- Filtrado y control de calidad en pipelines de epigenetica: detectar muestras con perfiles atipicos respecto a la trayectoria estocastica esperada.
- Docencia y formacion: ilustrar en cursos de bioinformatica como se construye y aplica un reloj epigenetico basado en simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de correlacion con la edad cronologica, MAE, RMSE ni comparaciones cuantitativas con el reloj de Horvath original u otros relojes epigeneticos.

## Requisitos de hardware

- Inferencia en CPU: al ser una regresion elastic net, no requiere GPU; se ejecuta en cualquier maquina con Python y `pyaging` instalado.
- VRAM estimada: no aplica (0 GB de GPU necesaria).
- GPU recomendadas: ninguna; no se beneficia de aceleracion por GPU.
- Cabe en cualquier equipo de consumo, incluidos portatiles de gama baja y entornos en la nube sin GPU.
- Despliegue: mediante la libreria `pyaging` en Python, invocando `pya.pred.predict_age` sobre un AnnData con los CpGs requeridos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (regresion lineal dispersa) se espera un coste despreciable frente al preprocesado de los datos de metilacion.

## Comparativa con modelos similares

| Modelo | Tipo | Tejido | Predictor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stoch` (pyaging) | Elastic net sobre trayectorias simuladas | Monocitos ordenados | Edad cronologica con componente estocastica | MIT (pesos con terminos de autores) | Hugging Face via `pyaging` |
| Reloj de Horvath original | Elastic net sobre CpGs | Multiples tejidos | Edad cronologica | Terminos de los autores originales | Publicacion original, no en este repo |
| Otros relojes del catalogo `pyaging` | Regresion o modelos epigeneticos diversos | Variable segun reloj | Edad cronologica o biologico | Variable | Catalogo `pyaging` |

No se dispone de datos cuantitativos de rendimiento comparado entre `stoch` y el reloj de Horvath original en la informacion proporcionada.

## Limitaciones y advertencias

- No es el reloj de Horvath original: la model card insiste en que es una contrapartida estocastica construida con datos simulados, por lo que sus predicciones no son directamente intercambiables con las del reloj clasico.
- Especifico de tejido: entrenado para monocitos ordenados; su aplicacion a otros tejidos o a muestras de sangre total no esta validada en la informacion disponible.
- Especifico de especie: solo *Homo sapiens*.
- Requiere datos de metilacion de ADN en los CpGs del reloj de Horvath; no acepta otras modalidades.
- Riesgo de sobreajuste a las trayectorias simuladas: al entrenarse sobre datos simulados, la generalizacion a cohortes reales depende de la fidelidad de la simulacion, extremo no documentado en la model card.
- Ambiguedad de licencia: el codigo es MIT, pero los pesos conservan los terminos de los autores originales; para uso comercial conviene revisar la publicacion y contactar con los autores.
- Sin benchmarks publicados en la informacion disponible, por lo que no es posible evaluar su precision frente a alternativas.
- Sin soporte de GPU ni de inferencia a gran escala documentada; el cuello de botella sera el preprocesado de los datos de metilacion, no el modelo.
- Documentacion escasa: no se detallan hiperparametros, numero de CpGs ni cohortes de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/stoch
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
- Paper de referencia: Tong, Huige, et al. "Quantifying the stochastic component of epigenetic aging." *Nature Aging* 4 (2024): 886-901. https://doi.org/10.1038/s43587-024-00600-8
