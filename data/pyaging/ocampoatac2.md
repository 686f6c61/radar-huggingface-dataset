# pyaging/ocampoatac2

## Resumen

`pyaging/ocampoatac2` es un reloj de envejecimiento (aging clock) biológico implementado como un modelo de regresión elastic net que predice la edad cronológica de una persona a partir de datos de accesibilidad de la cromatina obtenidos de células mononucleares de sangre periférica (PBMC). No es un modelo de lenguaje ni una red neuronal profunda: es un modelo estadístico lineal regularizado empaquetado para su uso dentro de la librería `pyaging`, una herramienta de Python especializada en relojes de envejecimiento molecular.

El modelo deriva del trabajo ATAC-clock publicado por Morandini, Rechsteiner, Perez y colaboradores en GeroScience (2024), que demostró que los perfiles de accesibilidad de la cromatina medidos por ATAC-seq contienen señal suficiente para estimar la edad cronológica con precisión razonable. La implementación empaquetada en este repositorio se carga directamente desde el fichero `final_coefs.tsv` del repositorio GitHub de los autores originales y representa el mismo objetivo de reloj ATAC sin corregir, es decir, no es una versión desplegable del reloj con corrección de composición celular.

Su relevancia actual es acotada pero específica: cubre un nicho de investigación en biología del envejecimiento y epigenética, y ofrece una interfaz homogénea (una sola llamada a `pya.pred.predict_age`) para integrar este reloj junto con decenas de otros en pipelines de análisis de datos de edad biológica. El repositorio es de tamaño despreciable (0,0 GB), con 32 descargas y licencia MIT para el software de empaquetado, aunque los pesos conservan los términos de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion elastic net (modelo lineal regularizado, no neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de caracteristicas de accesibilidad de cromatina) |
| Tipos de cuantizacion | no disponible (coeficientes en punto flotante, sin cuantizacion publicada) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT (software de empaquetado); los pesos conservan los terminos de los autores originales |
| Formato de pesos | Coeficientes cargados desde `final_coefs.tsv` (TSV), empaquetados para `pyaging` |

## Arquitectura y entrenamiento

El modelo es una regresión elastic net, una combinación lineal de regularización L1 (lasso) y L2 (ridge) que selecciona y pondera un subconjunto de regiones de cromatina accesible para predecir la edad cronológica. La entrada es una matriz de características de accesibilidad de la cromatina derivada de ensayos ATAC-seq sobre PBMC; la salida es una estimación escalar de edad en años. No hay atención, capas ocultas ni mecanismo de decodificación: la inferencia es una multiplicación de matriz por vector seguida de una suma.

Los detalles de entrenamiento (número exacto de muestras, composición del dataset, estrategia de validación cruzada y valores de los hiperparámetros alpha y l1_ratio) no están disponibles en la información proporcionada. La model card indica explícitamente que esta implementación se carga desde el fichero `final_coefs.tsv` del repositorio GitHub de los autores y que corresponde al reloj ATAC sin corrección de composición celular, lo que implica que la señal de edad puede estar parcialmente confundida con variaciones en la proporción de subtipos celulares de la sangre.

La innovación técnica del trabajo original es el uso de accesibilidad de cromatina en lugar de metilación de ADN (base de la mayoría de relojes epigenéticos) como modalidad para construir el reloj, lo que abre la puerta a relojes multi-ómicos. El empaquetado en `pyaging` añade valor operativo al estandarizar la interfaz de predicción y permitir comparaciones directas con otros relojes del catálogo.

## Capacidades

- Predicción de edad cronológica a partir de perfiles de accesibilidad de cromatina (ATAC-seq) en PBMC humanos.
- Integración con el ecosistema `pyaging` mediante `pya.pred.predict_age(adata, ["ocampoatac2"])` sobre objetos AnnData.
- Inclusión en el catálogo de relojes de `pyaging`, lo que permite ejecutarlo junto con otros relojes y comparar predicciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje natural).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en envejecimiento biológico: estimar la edad cronológica de cohortes con datos ATAC-seq de sangre periférica y compararla con la edad real para calcular la desviación de edad (age acceleration) como fenotipo de interés.
- Estudios multi-ómicos: combinar la predicción de este reloj ATAC con relojes de metilación (por ejemplo, Horvath o Hannum) dentro de `pyaging` para evaluar la concordancia entre modalidades.
- Análisis de intervenciones: medir cambios en la edad estimada antes y después de una intervención (dieta, ejercicio, fármacos) en estudios longitudinales con muestras de PBMC.
- Reproducibilidad de publicaciones: reejecutar el reloj de Morandini et al. (2024) sobre datos públicos o propios sin reimplementar los coeficientes desde el repositorio de los autores.
- Docencia y formación en bioinformática del envejecimiento: usar la interfaz de una línea de `pyaging` como ejemplo mínimo de reloj molecular en cursos prácticos.
- Control de calidad de datos ATAC-seq: detectar lotes o muestras anómalas comparando la edad predicha con la esperada en cohortes etiquetadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es una regresión lineal cuyos coeficientes ocupan kilobytes, no requiere GPU.
- GPU recomendadas: ninguna; la inferencia es una operación matricial trivial que se ejecuta en CPU.
- Cabe en cualquier hardware consumer, incluidos portátiles de gama baja y entornos sin acelerador.
- Despliegue: mediante la librería `pyaging` en Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: dependen del tamaño de la matriz AnnData de entrada y del preprocesado de las características de accesibilidad, no del modelo en sí; no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Modalidad | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyaging/ocampoatac2 | Accesibilidad de cromatina (ATAC-seq) | Elastic net | no aplica | MIT (pesos con terminos de autores) | Hugging Face, via pyaging |
| Relojes de metilacion de ADN (Horvath, Hannum) | Metilacion de ADN | Regresion regularizada | no aplica | Variable segun implementacion | Multiples implementaciones, incluidas en pyaging |
| Relojes transcriptomicos (p. ej. RNA-age) | Expresion genica | Regresion / ML | no aplica | Variable | Catalogos academicos y pyaging |

La comparación directa con alternativas concretas del catálogo `pyaging` no está disponible en la información proporcionada; los datos de rendimiento relativo entre relojes ATAC, de metilación y transcriptómicos no se detallan en la model card.

## Limitaciones y advertencias

- No es un reloj corregido por composición celular: la model card advierte explícitamente que representa el objetivo ATAC sin corregir, por lo que la predicción puede estar confundida por cambios en la proporción de subtipos de PBMC.
- Específico de especie y tejido: solo válido para Homo sapiens y PBMC; no se ha validado en otros tejidos ni especies según la información disponible.
- Requiere datos ATAC-seq procesados de forma compatible con el pipeline original; un preprocesado distinto puede degradar la predicción.
- Riesgo de extrapolación: al ser un modelo lineal, las predicciones fuera del rango de edades del entrenamiento pueden ser poco fiables.
- Licencia: el software de empaquetado es MIT, pero los pesos conservan los términos de los autores originales; verificar las condiciones antes de uso comercial.
- Uso previsto de investigación: no es un dispositivo médico ni debe emplearse para diagnóstico o decisiones clínicas.
- Sesgos: no se documentan en la información disponible; la composición del dataset de entrenamiento (ascendencia, rango de edad, tamaño muestral) no está detallada.
- Repositorio con muy poca adopción (32 descargas, 0 likes), lo que limita la validación independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/ocampoatac2
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Paper ATAC-clock (GeroScience, 2024): https://doi.org/10.1007/s11357-023-00986-0
