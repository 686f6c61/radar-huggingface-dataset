# RandomArx/antielite-natural_mmbert-base

## Resumen

RandomArx/antielite-natural_mmbert-base es un clasificador de texto afinado (fine-tuned) para la deteccion de anti-elitismo, una de las dimensiones del discurso populista. Lo desarrolla el usuario RandomArx y parte del modelo base jhu-clsp/mmBERT-base, un encoder multilingue derivado de la familia ModernBERT. El modelo resuelve una tarea concreta de clasificacion binaria: decidir si un texto contiene retorica anti-elite (etiqueta 1) o no (etiqueta 0).

La contribucion metodologica del autor es el denominado "matched budget": todos los conjuntos de entrenamiento tienen el mismo numero total de publicaciones, fijado por el idioma con menos ejemplos, y cada idioma conserva su proporcion natural de ejemplos positivos. El entrenamiento y la parada temprana usan solo esas muestras equilibradas, mientras que la evaluacion se hace sobre el conjunto de test completo. El repositorio contiene multiples subcarpetas, una por conjunto de entrenamiento (todos los 25 idiomas o un idioma concreto) y semilla (42 a 46).

Es relevante para investigadores en ciencias sociales computacionales y analisis de discurso politico que necesiten un clasificador multilingue reproducible de anti-elitismo con particiones controladas por presupuesto y semilla. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de investigacion reciente y poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, via jhu-clsp/mmBERT-base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 25 idiomas en entrenamiento (segun la model card); lista exacta no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato habitual de transformers; no confirmado en la informacion) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT afinado para clasificacion de secuencias con `AutoModelForSequenceClassification`. El backbone mmBERT-base es un modelo multilingue de jhu-clsp disenado para cubrir un amplio conjunto de idiomas con atencion eficiente y contexto extendido, aunque la model card del artefacto no detalla la longitud de contexto efectiva ni el numero de parametros.

El entrenamiento sigue el protocolo "matched budget" descrito en el cuaderno `08_matched_budget_natural_anti-elite.ipynb`. Cada conjunto de entrenamiento (todos los idiomas o uno solo) se recorta al mismo numero total de publicaciones, determinado por el idioma con menos ejemplos, y mantiene la proporcion natural de positivos de cada idioma. La parada temprana se aplica sobre esas muestras equilibradas y la evaluacion se realiza sobre el test completo. El repositorio incluye cinco semillas (42 a 46) por configuracion, lo que permite medir la varianza del ajuste. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un clasificador encoder).

## Capacidades

- Clasificacion binaria de texto: etiqueta 1 indica anti-elitismo y etiqueta 0 su ausencia.
- Procesamiento multilingue: entrenado sobre 25 idiomas, con subcarpetas por idioma y una configuracion "all".
- Reproducibilidad por semilla: cinco ejecuciones independientes (42-46) por configuracion de entrenamiento.
- Integracion con el ecosistema transformers mediante `AutoTokenizer` y `AutoModelForSequenceClassification` con `subfolder`.
- Compatible con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue como API de inferencia.
- No soporta generacion de texto, tool calling, agentes ni vision: es un encoder discriminativo.
- Capacidades multilingues limitadas a la tarea de clasificacion; no se documentan capacidades de traduccion ni generacion.

## Casos de uso

- Analisis de discurso politico: clasificar publicaciones de redes sociales o parlamentos para medir la prevalencia de retorica anti-elite por pais e idioma, aprovechando las subcarpetas por idioma y la configuracion multilingue "all".
- Monitorizacion de campanas electorales: procesar lotes de mensajes de candidatos y detectar el uso de marcos anti-elite a lo largo del tiempo, con la ventaja de disponer de cinco semillas para estimar la incertidumbre del clasificador.
- Investigacion comparada: usar el diseno matched-budget para comparar la presencia de anti-elitismo entre idiomas con muestras de igual tamano, reduciendo el sesgo por volumen de datos.
- Filtrado de corpus: etiquetar grandes colecciones de textos para construir subconjuntos de analisis cualitativo sobre discurso populista.
- Moderacion y analisis de comunidades: identificar mensajes con retorica anti-institucional en foros y plataformas, como senal para revision humana.
- Reproducibilidad academica: reutilizar las particiones y semillas publicadas para replicar experimentos de clasificacion de populismo sin reentrenar desde cero.
- Evaluacion de modelos de discurso: servir como linea base afinada para comparar con otros clasificadores de populismo en tareas de validacion cruzada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al ser un encoder base, es probable que quepa en GPU de consumo, pero no se confirma en la informacion.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: probablemente si, dado que se trata de un encoder de tamano base, aunque no hay datos confirmados.
- Opciones de despliegue: transformers (referencia en la model card), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan documentados para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomArx/antielite-natural_mmbert-base | no disponible | no disponible | Clasificacion de anti-elitismo | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible | no disponible | Modelo base multilingue | no disponible | Hugging Face |
| Alternativas de clasificacion de populismo | no disponible | no disponible | Clasificacion de discurso populista | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- Modelo de investigacion con 0 descargas y 0 likes: sin validacion externa ni adopcion documentada.
- Etiqueta unica de anti-elitismo: no cubre otras dimensiones del populismo (pueblo, soberania, exclusion) ni matices de intensidad.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de falsos positivos y negativos en textos ironicos, citas o discurso reportado.
- Sesgos potenciales derivados del corpus de entrenamiento y de las proporciones naturales de positivos por idioma, que el diseno matched-budget no elimina.
- Idiomas: se mencionan 25, pero no se publica la lista exacta ni el rendimiento por idioma; el rendimiento en idiomas con pocos ejemplos puede ser inferior.
- Sin datos de contexto maximo ni de parametros: dificulta planificar el despliegue y el coste de inferencia.
- Multiples subcarpetas y semillas: es necesario elegir explicitamente `subfolder` en la carga, lo que puede inducir a error si se omite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/antielite-natural_mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
