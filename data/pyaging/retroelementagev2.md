# pyaging/retroelementagev2

## Resumen

RetroelementAge V2 es un reloj epigenético de edad cronológica desarrollado por el equipo de Lishomwa C. Ndhlovu (Weill Cornell Medicine) y empaquetado para su uso dentro de la librería pyaging. El modelo predice la edad cronológica de un individuo a partir de estados de metilación de ADN en regiones de retroelementos, un enfoque que se diferencia de los relojes epigenéticos clásicos basados en islas CpG asociadas a genes. La versión V2 amplía la anotación de retroelementos a CpGs compatibles simultáneamente con las plataformas Illumina EPIC v1.0 y v2.0, lo que facilita su aplicación sobre cohortes genotipadas con cualquiera de los dos arrays.

Técnicamente no es un modelo de lenguaje ni una red neuronal: se trata de una regresión elastic net entrenada mediante validación cruzada de 10 pliegues sobre datos de metilación de sangre completa en Homo sapiens. Su relevancia actual radica en la creciente demanda de biomarcadores de envejecimiento reproducibles y portables entre plataformas de metilación, y en su integración directa en el ecosistema pyaging, que centraliza decenas de relojes epigenéticos bajo una API común.

El modelo se publicó en 2024 en *Aging Cell* junto con el artículo original de Retro-age, y su peso es muy reducido (repositorio de 0,0 GB), lo que refleja la naturaleza compacta de un modelo lineal disperso. La licencia declarada es MIT, aunque la model card advierte que los pesos conservan los términos de los autores originales y que la licencia del software pyaging no los relicencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion elastic net (modelo lineal regularizado) |
| Parametros totales | no disponible (coeficientes dispersos sobre CpGs; numero exacto no publicado en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de metilacion, no secuencial) |
| Tipos de cuantizacion | no aplica (coeficientes en coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT (pesos sujetos a los terminos de los autores originales) |
| Formato de pesos | no disponible (empaquetado para la libreria pyaging) |

## Arquitectura y entrenamiento

El modelo es una regresión elastic net, es decir, una regresión lineal con penalización combinada L1/L2, entrenada con validación cruzada de 10 pliegues. La entrada es un vector de valores de metilación (beta values) en CpGs situadas en regiones de retroelementos, y la salida es una predicción escalar de edad cronológica. La innovación respecto a la versión previa es la extensión de la anotación de retroelementos a CpGs que están presentes y son compatibles tanto en EPIC v1.0 como en EPIC v2.0, lo que mejora la portabilidad del reloj entre plataformas y reduce el problema habitual de CpGs ausentes al cambiar de array.

El entrenamiento se realizó sobre datos de metilación de sangre completa en humanos, según la model card. No se documentan en la información disponible el número exacto de muestras, la composición del dataset de entrenamiento, ni si se aplicaron pasos adicionales de selección de características más allá de la regularización elastic net. Tampoco se especifican hiperparámetros como la ratio L1/L2 ni el valor de alpha seleccionado.

## Capacidades

- Predicción de edad cronológica a partir de datos de metilación de ADN de sangre completa en humanos.
- Compatibilidad con CpGs anotadas en las plataformas Illumina EPIC v1.0 y EPIC v2.0.
- Integración nativa con pyaging mediante una única llamada: `pya.pred.predict_age(adata, ["retroelementagev2"])`.
- Funcionamiento sobre objetos AnnData, lo que permite su uso en pipelines de análisis single-cell y bulk existentes en el ecosistema Scanpy.
- Modelo determinista y ligero: inferencia prácticamente instantánea sin GPU.
- No soporta tool calling, agentes, razonamiento multi-step, visión, audio ni generación de texto.

## Casos de uso

- Estudios de envejecimiento poblacional: aplicar el reloj sobre cohortes con metilación de sangre completa para estimar edad biológica y calcular aceleración de edad (edad predicha menos edad cronológica) en análisis epidemiológicos.
- Investigación en retroelementos y epigenética: cuantificar cómo los estados de metilación de retroelementos se asocian con fenotipos de envejecimiento, aprovechando que el reloj se construye específicamente sobre esas regiones.
- Armonización entre plataformas: al ser compatible con EPIC v1.0 y v2.0, permite aplicar un mismo reloj a cohorts antiguas y nuevas sin reentrenar, reduciendo el sesgo por cambio de array.
- Análisis de intervenciones antienvejecimiento: usar la aceleración de edad como endpoint secundario en ensayos con ejercicio, dieta o fármacos, dado el bajo coste computacional de la inferencia.
- Integración en pipelines multi-reloj: combinar retroelementagev2 con otros relojes de pyaging para construir un panel de biomarcadores epigenéticos y estudiar su concordancia.
- Docencia y prototipado: ejemplo mínimo de reloj epigenético para enseñar regresión regularizada aplicada a datos ómicos, gracias a su simplicidad y a su API de una línea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de error (MAE, correlación de Pearson, R²) ni comparaciones cuantitativas con otros relojes epigenéticos. El artículo citado (Aging Cell, 2024) es la fuente donde deben consultarse las métricas de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo es una regresión lineal y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier consumer GPU (y en cualquier portátil) sin requisitos relevantes de memoria.
- Opciones de despliegue: librería pyaging sobre Python, con entrada en AnnData; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no documentados en la información disponible; por la naturaleza del modelo, la latencia por muestra es del orden de milisegundos y el cuello de botella real es la carga y el preprocesado de la matriz de metilación.

## Comparativa con modelos similares

| Modelo | Tipo | Especie / tejido | Compatibilidad de plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| retroelementagev2 | Elastic net sobre CpGs de retroelementos | Homo sapiens / sangre completa | EPIC v1.0 y v2.0 | MIT (pesos con terminos de los autores) | Hugging Face, via pyaging |
| Relojes epigeneticos clasicos (p. ej. Horvath, Hannum) | Regresion penalizada sobre CpGs | Homo sapiens / multi-tejido o sangre | Principalmente 450K y EPIC v1.0 | Variable segun autor | Implementaciones en paquetes de R y Python |
| Otros relojes de pyaging | Regresion elastic net sobre CpGs | Segun reloj | Segun reloj | Segun reloj | pyaging Clock Catalogue |

No se dispone en la información proporcionada de datos cuantitativos de rendimiento que permitan una comparación numérica con estos relojes.

## Limitaciones y advertencias

- Solo válido para Homo sapiens y sangre completa; no debe aplicarse a otros tejidos ni especies sin validación previa.
- Requiere datos de metilación procesados con CpGs compatibles con EPIC v1.0 o v2.0; muestras con otros arrays o con CpGs faltantes pueden degradar la predicción.
- Es un modelo lineal: no captura interacciones no lineales entre CpGs, lo que puede limitar su precisión frente a relojes basados en aprendizaje profundo.
- Riesgo de sobreajuste a la cohorte de entrenamiento; la validación externa en poblaciones diversas es imprescindible antes de uso clínico.
- No es un dispositivo médico ni un biomarcador validado para diagnóstico; la edad predicha no debe interpretarse como edad biológica individual en contextos clínicos.
- La licencia MIT del repositorio no relicencia los pesos: los términos de los autores originales prevalecen, por lo que debe revisarse la licencia del artículo y del modelo original antes de uso comercial.
- No se documentan sesgos por ancestría, sexo o edad en la información disponible; la ausencia de esta documentación es en sí misma un caveat para producción.
- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts; cualquier uso fuera de la predicción tabular de edad es inadecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/retroelementagev2
- Catalogo de relojes de pyaging: https://pyaging.readthedocs.io
- Articulo de referencia: Ndhlovu, L. C., et al. "Retro-age: A unique epigenetic biomarker of aging captured by DNA methylation states of retroelements." Aging Cell 23 (2024): e14288. https://doi.org/10.1111/acel.14288
