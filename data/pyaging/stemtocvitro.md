# pyaging/stemtocvitro

## Resumen

`pyaging/stemtocvitro` no es un modelo de lenguaje, sino un reloj epigenético (aging clock) empaquetado para la librería pyaging. Predice la edad mitótica de células humanas cultivadas in vitro a partir de datos de metilación de ADN, agregando la señal de 629 CpGs asociados a duplicaciones poblacionales mediante el percentil 95 de metilación. Lo desarrolla el equipo de pyaging a partir del trabajo publicado por Zhu, Tianlei et al. en Nature Communications (2024), y su función es servir como precursor in vitro del reloj stemTOC.

El modelo es relevante para investigadores que trabajan con reprogramación celular, senescencia y envejecimiento en cultivo: permite estimar el número de divisiones acumuladas de una línea celular sin depender de marcadores de transcripción. Su formato es una agregación estadística de metilación, no una red neuronal, por lo que su coste computacional es mínimo y su interpretabilidad alta.

La ficha describe un artefacto biológico-computacional, no un LLM: no genera texto, no razona y no soporta tool calling. Los apartados de capacidades, benchmarks y hardware se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregación del percentil 95 de metilación sobre 629 CpGs asociados a duplicaciones poblacionales |
| Parametros totales | no disponible (no es una red neuronal; el artefacto son 629 coeficientes/CpGs) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada: matriz de metilación por muestra) |
| Tipos de cuantizacion | no aplica (coeficientes en precisión nativa) |
| Idiomas soportados | no aplica (entrada biológica, no textual) |
| Licencia | MIT para el software pyaging; los pesos conservan los términos de los autores originales |
| Formato de pesos | artefacto pyaging (no safetensors ni GGUF); repositorio de 0.0 GB |

## Arquitectura y entrenamiento

El reloj no emplea transformer, MoE ni SSM. Se trata de un estimador basado en una agregación no paramétrica: para cada muestra se toma el percentil 95 de los valores de metilación de los 629 CpGs incluidos, definidos por su asociación con el número de duplicaciones poblacionales en células humanas cultivadas. Esta agregación produce una puntuación que se interpreta como edad mitótica.

La model card indica el año 2024 y remite al artículo de Zhu et al. en Nature Communications, que describe un contador epigenético mejorado para rastrear la edad mitótica. No se detalla en la información disponible el número exacto de muestras de entrenamiento, la composición del dataset, ni si hubo ajuste supervisado adicional más allá de la selección de CpGs y la calibración del percentil. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Predicción de edad mitótica en células humanas cultivadas in vitro a partir de metilación de ADN.
- Agregación robusta mediante percentil 95, que reduce la sensibilidad a CpGs individuales ruidosos.
- Aplicable a multi-tejido dentro del contexto de células humanas en cultivo.
- Integración directa con pyaging mediante `pya.pred.predict_age(adata, ["stemtocvitro"])`.
- Entrada esperada: objeto AnnData con matriz de metilación y metadatos compatibles con pyaging.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni generación de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Seguimiento de senescencia en cultivo: estimar la edad mitótica acumulada de líneas celulares a lo largo de pases sucesivos para detectar deriva o agotamiento replicativo.
- Validación de reprogramación celular: comparar la edad mitótica antes y después de reprogramar a iPSCs, como lectura complementaria a los relojes de edad cronológica.
- Control de calidad de biobancos: puntuar lotes de células humanas cultivadas y descartar aquellos con edad mitótica anómala respecto a su historial de pases.
- Estudios de intervención: medir el efecto de fármacos senolíticos o de cambios en el medio sobre la tasa de duplicación estimada por metilación.
- Reproducibilidad de experimentos: usar un reloj determinista y de bajo coste para estandarizar la caracterización de líneas celulares entre laboratorios.
- Análisis secundario de datos públicos: aplicar el reloj a matrices de metilación ya depositadas en repositorios para reclasificar muestras según edad mitótica sin coste de secuenciación adicional.
- Docencia y prototipado: demostrar flujos de análisis epigenético en pyaging con un modelo de dependencias mínimas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de correlación, error absoluto medio ni comparaciones cuantitativas con otros relojes mitóticos; solo remite al artículo de Zhu et al. (2024) para la validación original.

## Requisitos de hardware

- VRAM estimada: no aplica; no requiere GPU para inferencia.
- GPU recomendadas: ninguna imprescindible; una CPU estándar es suficiente.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.0 GB y el cálculo es una agregación sobre 629 valores por muestra.
- Opciones de despliegue: Python con pyaging y AnnData; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del cálculo, el coste dominante será la carga y el preprocesado de la matriz de metilación, no el modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Especie/tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyaging/stemtocvitro | Agregación percentil 95 | Edad mitótica | Homo sapiens, multi-tejido en cultivo | MIT (software); pesos con términos de los autores | Hugging Face (pyaging) |
| stemTOC (reloj original) | Reloj epigenético de edad mitótica | Edad mitótica | Homo sapiens | no disponible en la información | Referenciado en Zhu et al. 2024 |
| Otros relojes pyaging (p. ej. Horvath, Hannum) | Relojes epigenéticos de edad cronológica | Edad cronológica | Homo sapiens, multi-tejido | MIT (software) | Hugging Face (pyaging) |

La comparación cuantitativa de rendimiento entre stemtocvitro y stemTOC no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo válido para Homo sapiens; no se documenta transferibilidad a otras especies.
- Diseñado para células humanas cultivadas in vitro; su aplicación a tejido primario no está validada en la información disponible.
- Requiere datos de metilación de ADN con cobertura de los 629 CpGs; matrices incompletas o plataformas distintas pueden degradar la estimación.
- No es un modelo generativo: no debe usarse para texto, código ni tareas de razonamiento.
- Riesgo de interpretación errónea: la edad mitótica estimada no equivale a edad cronológica ni a edad biológica del organismo.
- La licencia MIT cubre el software pyaging, pero los pesos conservan los términos de los autores originales; conviene revisarlos antes de uso comercial.
- No se documentan sesgos de población ni composición del dataset de calibración, lo que limita evaluar su robustez en linajes celulares diversos.
- El repositorio tiene 34 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/pyaging/stemtocvitro
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Artículo: Zhu, Tianlei, et al. "An improved epigenetic counter to track mitotic age in cells." Nature Communications 15 (2024): 4211. https://doi.org/10.1038/s41467-024-48649-8
