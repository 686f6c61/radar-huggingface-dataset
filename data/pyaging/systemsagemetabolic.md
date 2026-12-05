# pyaging/systemsagemetabolic

## Resumen

systemsagemetabolic es un reloj epigenético de envejecimiento que estima la edad biológica del sistema metabólico a partir de datos de metilación de ADN en sangre completa. Forma parte de Systems Age, un marco desarrollado por Sehgal, Markov, Qin y colaboradores (publicado en Nature Aging en 2025) que descompone la edad biológica en once sistemas fisiológicos independientes mediante puntuaciones de metilación de ADN. Este componente concreto se entrena con biomarcadores del sistema metabólico y datos de mortalidad, y devuelve el resultado en una escala asimilable a años de edad.

El modelo no es una red neuronal ni un transformer: es un pipeline estadístico clásico compuesto por análisis de componentes principales (PCA) seguido de regresión elastic net. Esta elección lo hace extremadamente ligero en cómputo en inferencia, interpretable y reproducible, aunque su ámbito de aplicación es muy específico (predicción de edad biológica metabólica en humanos a partir de arrays de metilación de sangre).

Su relevancia radica en que permite cuantificar la heterogeneidad del envejecimiento a nivel de sistema fisiológico con un único test de sangre, algo que los relojes epigenéticos globales (Horvath, Hannum, PhenoAge) no ofrecen. El paquete pyaging facilita su uso integrado junto al resto de relojes del catálogo, lo que simplifica la comparación entre sistemas. El repositorio ocupa 8,1 GB y acumula 123 descargas desde su publicación en agosto de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PCA + regresion elastic net |
| Parametros totales | no disponible (modelo lineal sobre componentes principales; numero de coeficientes no publicado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: matriz de metilacion de CpGs, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (no aplica a modelos lineales; los pesos se almacenan en el formato propio de pyaging) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT para el software pyaging; los pesos conservan los terminos de los autores originales y estan restringidos a uso en investigacion |
| Formato de pesos | formato propio de pyaging (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline en dos etapas: primero reduce la dimensionalidad de la matriz de metilación (beta values de CpGs de sangre completa) mediante PCA, y después ajusta una regresión elastic net sobre las componentes principales resultantes. La variable objetivo combina información de biomarcadores del sistema metabólico y de mortalidad, y la salida se transforma a una escala tipo edad. No se dispone en la model card del número exacto de CpGs de entrada, del número de componentes principales retenidas ni de los hiperparámetros del elastic net.

El entrenamiento se realizó sobre datos de metilación de ADN de sangre completa en Homo sapiens, según la publicación de referencia en Nature Aging (2025). No hay información pública en la model card sobre el tamaño de la cohorte, la composición del dataset, el número de tokens (concepto no aplicable) ni sobre si se aplicaron técnicas de regularización adicionales o validación cruzada específica. Tampoco se documentan innovaciones técnicas más allá del propio enfoque de descomposición por sistemas fisiológicos.

## Capacidades

- Predicción de edad biológica del sistema metabólico a partir de datos de metilación de ADN en sangre completa.
- Salida en escala asimilable a años de edad, lo que facilita la interpretación clínica y comparativa.
- Integración nativa con el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["systemsagemetabolic"])`.
- Compatible con flujos de trabajo de análisis de datos de metilación en formato AnnData.
- Diseñado para compararse con otros diez relojes de sistema del marco Systems Age.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en envejecimiento: estimar la edad metabólica de cohortes con datos de metilación de sangre para estudiar la heterogeneidad del envejecimiento entre individuos. El modelo está pensado exactamente para este escenario y su licencia de investigación lo restringe a él.
- Estudios epidemiológicos longitudinales: aplicar el reloj a muestras repetidas en el tiempo para medir la aceleración o desaceleración de la edad metabólica y correlacionarla con intervenciones (dieta, ejercicio, fármacos).
- Comparación entre sistemas fisiológicos: combinar este reloj con los otros componentes de Systems Age dentro de pyaging para obtener un perfil de once sistemas por individuo y detectar qué sistema envejece de forma desviada.
- Análisis de asociación con fenotipos metabólicos: relacionar la edad metabólica predicha con marcadores como glucosa, HbA1c, índice de masa corporal o lípidos en estudios observacionales.
- Validación y replicación de biomarcadores: usar el modelo como referencia reproducible en replicaciones de estudios de relojes epigenéticos, dado que el pipeline PCA + elastic net es determinista y transparente.
- Docencia y formación en bioinformática del envejecimiento: el modelo sirve como ejemplo didáctico de reloj epigenético con pasos estadísticos interpretables, integrado en un paquete documentado.
- Farmacogenómica y ensayos clínicos: explorar la edad metabólica como variable secundaria o de estratificación en ensayos que recojan metilación de sangre, siempre en contexto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de correlación con edad cronológica, error absoluto medio, AUC de mortalidad ni comparaciones cuantitativas con otros relojes. Cualquier cifra de rendimiento debe consultarse en la publicación de referencia (Sehgal et al., 2025, Nature Aging), que no forma parte de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Al tratarse de PCA + elastic net, la inferencia es una multiplicación de matrices y no requiere GPU; puede ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente para aplicar el modelo a matrices de metilación de tamaño habitual en estudios (cientos a miles de muestras).
- ¿Cabe en GPU de consumo? Sí, pero es irrelevante: no necesita aceleración por hardware. El cuello de botella es la carga del repositorio de 8,1 GB en disco y la memoria RAM para manipular la matriz de metilación.
- Opciones de despliegue: paquete pyaging sobre Python, con datos en AnnData. No aplican vLLM, llama.cpp, Ollama ni TGI, que son servidores de modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. Por la naturaleza lineal del modelo, se espera un coste despreciable frente al preprocesado de los datos de metilación, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Contexto de aplicación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemsagemetabolic | PCA + elastic net | Edad biológica del sistema metabólico | Sangre completa, Homo sapiens | MIT (software) / investigación (pesos) | Hugging Face, pyaging |
| Otros relojes de sistema de Systems Age | PCA + elastic net | Edad de otros sistemas fisiológicos (cardiovascular, renal, etc.) | Sangre completa, Homo sapiens | Restringida a investigación | Catálogo pyaging |
| Relojes epigenéticos globales (Horvath, Hannum, PhenoAge) | Regresión regularizada sobre CpGs | Edad cronológica o de mortalidad global | Múltiples tejidos o sangre | Variable según el modelo | Ampliamente disponibles |

No se dispone en la información proporcionada de datos cuantitativos de rendimiento que permitan una comparación numérica con los relojes alternativos. La comparación se limita a la naturaleza metodológica y al ámbito de aplicación.

## Limitaciones y advertencias

- Restricción de uso: los pesos conservan los términos de los autores originales y están limitados a investigación. La licencia MIT del software pyaging no relicencia los pesos; el uso comercial requiere verificar los términos del autor.
- Ámbito biológico estrecho: solo válido para Homo sapiens y sangre completa. No debe aplicarse a otros tejidos, especies ni tipos de datos.
- Dependencia del preprocesado: al ser un pipeline PCA + elastic net, la calidad de la predicción depende críticamente de la normalización, la selección de CpGs y el pipeline de metilación empleado. Desviaciones del protocolo de entrenamiento pueden degradar los resultados.
- Riesgo de extrapolación: la regresión lineal puede producir predicciones poco fiables fuera del rango de edades y características de la cohorte de entrenamiento.
- Sesgos de cohorte: no se documenta en la model card la composición demográfica del dataset de entrenamiento, por lo que se desconoce el posible sesgo por ancestry, sexo o edad.
- Ausencia de métricas publicadas en la model card: no hay datos de error absoluto medio ni de calibración, lo que impide evaluar su precisión sin acudir a la publicación original.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generación de texto; cualquier expectativa en ese sentido es un error de uso.
- Escaso soporte comunitario: 0 likes y 123 descargas en el momento de la consulta, lo que limita la disponibilidad de ejemplos y validaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/pyaging/systemsagemetabolic
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicación de referencia: Sehgal, R., Markov, Y., Qin, C., et al. (2025). Systems Age: a single blood methylation test to quantify aging heterogeneity across 11 physiological systems. Nature Aging, 5, 1880–1896. https://doi.org/10.1038/s43587-025-00958-3
