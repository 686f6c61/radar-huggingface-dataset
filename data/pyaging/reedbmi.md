# pyaging/reedbmi

## Resumen

reedbmi es un biomarcador epigenético que estima un score de metilación asociado al índice de masa corporal (IMC), no una predicción calibrada en kilogramos. Lo desarrolla el ecosistema pyaging a partir de los coeficientes publicados en el estudio de Reed et al. (2020) sobre asociación entre metilación del ADN y BMI, y se distribuye como un objeto utilizable directamente con la librería pyaging.

Técnicamente no es una red neuronal ni un transformer: es una agregación ponderada de valores de metilación en sitios CpG concretos, derivada de un EWAS (estudio de asociación de epigenoma completo) publicado. Se aplica sobre datos de metilación de sangre completa y sangre de cordón en Homo sapiens, y su interés actual reside en la reproducibilidad de los relojes epigenéticos y en la disponibilidad de implementaciones estandarizadas dentro de pipelines de análisis de envejecimiento y rasgos metabólicos.

El modelo es relevante para investigadores que necesitan replicar un score publicado sin reimplementar los coeficientes, y para quienes comparan múltiples relojes epigenéticos dentro de un mismo framework. No debe confundirse con un modelo predictivo clínico: la propia model card advierte que mide asociación con el IMC concurrente, no predicción calibrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agregación ponderada de metilación (weighted methylation aggregation) |
| Parámetros totales | no disponible (no es un modelo neuronal; los pesos son coeficientes por CpG) |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantización | no aplica |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (software pyaging); los pesos retienen los términos de los autores originales |
| Formato de pesos | no disponible (objeto consumible por la librería pyaging) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de aprendizaje profundo. Consiste en una suma ponderada de niveles de metilación en sitios CpG, donde los pesos provienen de las estimaciones de efecto publicadas en el EWAS de Reed et al. (2020) sobre asociación entre metilación de ADN en sangre y BMI. La construcción del score sigue el paradigma clásico de los relojes epigenéticos: selección de CpGs informativos, estimación de coeficientes en una cohorte de descubrimiento y agregación lineal para producir un valor escalar por muestra.

La evaluación reportada se realizó a lo largo del ciclo vital en la cohorte ARIES. No hay información disponible sobre número de tokens de entrenamiento (no aplica), composición del dataset ni uso de RLHF/DPO, al no tratarse de un modelo generativo. La innovación técnica es la estandarización del score dentro de pyaging, lo que permite aplicarlo de forma reproducible junto a otros relojes del catálogo.

## Capacidades

- Cálculo de un score de metilación asociado al IMC a partir de datos de metilación de ADN.
- Aplicable a sangre completa y sangre de cordón en Homo sapiens.
- Integración directa con la librería pyaging mediante `pya.pred.predict_age(adata, ["reedbmi"])`.
- Compatible con flujos de trabajo sobre objetos AnnData, habituales en análisis de datos ómicos en Python.
- Permite comparación con otros relojes epigenéticos del catálogo de pyaging dentro del mismo pipeline.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Replicación de estudios de asociación epigenética: investigadores que quieran reproducir el score de Reed et al. (2020) sin reimplementar los coeficientes pueden cargarlo desde pyaging y aplicarlo a sus matrices de metilación.
- Análisis de envejecimiento y rasgos metabólicos: el score puede incluirse como covariable en modelos que estudien la relación entre metilación, edad biológica e IMC en cohortes de sangre completa.
- Comparación de relojes epigenéticos: al estar integrado en el catálogo de pyaging, permite ejecutar reedbmi junto a otros scores y analizar correlaciones o discrepancias entre ellos.
- Estudios de ciclo vital: la evaluación en la cohorte ARIES lo hace adecuado para análisis longitudinales que cubran distintas etapas de la vida.
- Control de calidad en pipelines ómicos: sirve como score de referencia para detectar anomalías en matrices de metilación antes de análisis downstream.
- Docencia y formación en epigenética computacional: su simplicidad (agregación lineal ponderada) lo convierte en un ejemplo didáctico de construcción de un score epigenético a partir de un EWAS publicado.
- Análisis de sangre de cordón: es uno de los pocos scores del catálogo aplicable a muestras de cordón, útil en estudios de programación fetal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No requiere GPU: es una agregación lineal sobre matrices de metilación, ejecutable en CPU.
- El cuello de botella es la memoria para cargar la matriz de metilación (típicamente cientos de miles de CpGs por muestra), no el modelo en sí.
- Cabe en cualquier equipo de consumo; no se necesita A100, H100 ni RTX 4090.
- Despliegue mediante Python con la librería pyaging sobre objetos AnnData; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; dependen del tamaño de la matriz de entrada y del hardware, no del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Tejido | Año | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reedbmi | Agregación ponderada de metilación (BMI) | Sangre completa, cordón | 2020 | MIT (software); pesos con términos de los autores | pyaging |
| Otros relojes de pyaging | Agregación ponderada de metilación (edad) | Variable según reloj | Variable | Variable | pyaging |
| Relojes epigenéticos clásicos (p. ej. Horvath, Hannum) | Agregación ponderada de metilación (edad) | Múltiples tejidos | 2013 | Sujeta a términos originales | Implementaciones diversas |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un predictor calibrado de IMC en kilogramos: mide asociación con el IMC concurrente, según advierte la propia model card.
- Solo validado en sangre completa y sangre de cordón; su aplicación a otros tejidos no está respaldada por la documentación.
- Específico de Homo sapiens; no aplicable a otras especies.
- Requiere datos de metilación de ADN procesados de forma compatible con pyaging; no acepta texto ni otras modalidades.
- Los pesos retienen los términos de los autores originales; la licencia MIT de pyaging no relicencia los coeficientes, por lo que el uso comercial debe revisarse con la publicación original.
- Riesgo de malinterpretación clínica: un score elevado no implica diagnóstico de obesidad ni sustituye a medidas antropométricas.
- Sin datos publicados de benchmarks en la información disponible, por lo que no es posible cuantificar su rendimiento frente a alternativas.
- Sesgos poblacionales no documentados en la información proporcionada; la composición de la cohorte ARIES condiciona la generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/reedbmi
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicación de referencia: https://doi.org/10.1186/s13148-020-00841-5
