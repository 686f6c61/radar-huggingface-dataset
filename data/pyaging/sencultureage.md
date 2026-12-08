# pyaging/sencultureage

## Resumen

sencultureage es un clasificador de regresión logística con regularización elastic net que predice senescencia celular in vitro a partir de datos de metilación de ADN. Lo desarrolla el equipo de pyaging (autor Kasamoto y colaboradores) y se publica como parte del ecosistema de relojes epigenéticos pyaging. El modelo no es un modelo de lenguaje: es un predictor biológico entrenado sobre datos tabulares de metilación, por lo que su relevancia es para investigación en envejecimiento celular y biología computacional, no para generación de texto.

El modelo se entrena tras corrección de lote ComBat sobre conjuntos de datos agrupados de fibroblastos humanos y células estromales mesenquimales en cultivo, y se restringe a CpGs cuya dirección de asociación es concordante entre senescencia, edad y mortalidad. Predice la probabilidad de senescencia celular en muestras de fibroblastos y células estromales mesenquimales cultivadas de Homo sapiens.

Es relevante porque la firma de metilación de la senescencia celular no se revierte con tratamiento senolítico, según la publicación asociada (Aging Cell, 2026), lo que tiene implicaciones para la interpretación de relojes epigenéticos y para el diseño de ensayos con senolíticos. El repositorio es de tamaño prácticamente nulo (0.0 GB), coherente con un modelo lineal de pocos coeficientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística con regularización elastic net (modelo lineal, no neuronal) |
| Parámetros totales | no disponible (coeficientes por CpG; número no publicado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de valores de metilación por CpG) |
| Tipos de cuantización | no aplica (modelo lineal; no se distribuyen pesos en formatos cuantizados) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT para el software pyaging; los pesos retienen los términos de los autores originales |
| Formato de pesos | integrado en la librería pyaging (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un clasificador binomial de regresión logística con penalización elastic net, entrenado sobre matrices de metilación de ADN (valores beta por CpG) de fibroblastos y células estromales mesenquimales humanas en cultivo. Antes del entrenamiento se aplica corrección de lote ComBat para armonizar los conjuntos de datos agrupados de distintos estudios. La selección de características se restringe a CpGs con dirección de asociación concordante entre senescencia, edad y mortalidad, lo que reduce el riesgo de firmas espurias específicas de un lote o estudio.

No se dispone de información sobre el número exacto de CpGs retenidos, el tamaño muestral, la composición detallada del dataset ni si se aplicaron técnicas de validación cruzada específicas. La publicación asociada (Aging Cell 25, e70430, 2026) es la fuente primaria para esos detalles. No hay innovaciones de tipo decodificación especulativa ni atención lineal, al tratarse de un modelo lineal clásico.

## Capacidades

- Predicción de senescencia celular in vitro a partir de perfiles de metilación de ADN.
- Clasificación binaria (senescente / no senescente) con salida de probabilidad propia de la regresión logística.
- Aplicable a fibroblastos humanos cultivados y a células estromales mesenquimales cultivadas.
- Integración directa con el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["sencultureage"])`.
- Corrección de lote incorporada en el pipeline de entrenamiento (ComBat), lo que facilita su aplicación a cohortes heterogéneas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Investigación en senescencia celular: estimar la proporción de células senescentes en cultivos de fibroblastos tras distintos tratamientos, usando los valores beta de metilación como entrada al clasificador.
- Validación de senolíticos: comparar la firma de senescencia predicha antes y después del tratamiento senolítico para evaluar si la intervención revierte el fenotipo a nivel epigenético, tal como aborda la publicación asociada.
- Control de calidad en experimentos de reprogramación celular: detectar senescencia residual en células estromales mesenquimales expandidas antes de su uso en terapias celulares.
- Estudios longitudinales de envejecimiento in vitro: monitorizar la deriva hacia senescencia en líneas celulares primarias durante pases sucesivos.
- Armonización de cohortes multi-estudio: aplicar el modelo a datos de metilación procedentes de distintos laboratorios gracias a la corrección ComBat del entrenamiento.
- Análisis secundario de datos públicos: reanalizar repositorios de metilación de fibroblastos con un predictor específico de senescencia, complementando relojes de edad cronológica.
- Docencia y metodología: ejemplo reproducible de reloj epigenético fenotípico dentro del catálogo de pyaging para comparar con relojes de edad y mortalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de AUC, sensibilidad, especificidad ni comparaciones cuantitativas con otros clasificadores de senescencia. Para datos de validación debe consultarse la publicación en Aging Cell (2026).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es lineal y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: sí, en CPU convencional.
- Opciones de despliegue: librería pyaging (Python), integrada en flujos de análisis con AnnData.
- Latencia y throughput: no disponibles; al ser una regresión logística sobre un vector de CpGs, la inferencia es del orden de milisegundos por muestra en CPU, aunque no se publica una cifra oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Predice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sencultureage | Elastic net logístico | Metilación de ADN | Senescencia celular in vitro | MIT (software); pesos con términos de los autores | Hugging Face (pyaging) |
| Relojes de edad epigenética de pyaging (p. ej. Horvath, Hannum) | Elastic net / regresión | Metilación de ADN | Edad cronológica | Variable según reloj | Catálogo pyaging |
| Clasificadores de senescencia basados en expresión génica | Variable (ML supervisado) | Transcriptoma | Senescencia | Variable | No disponible en esta búsqueda |

No se dispone de comparaciones cuantitativas de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido: solo válido para fibroblastos y células estromales mesenquimales humanas en cultivo; no debe aplicarse a tejido in vivo ni a otras estirpes celulares sin validación.
- Requiere datos de metilación de ADN en el formato esperado por pyaging (AnnData con valores beta); no acepta otras modalidades.
- La licencia MIT cubre el software pyaging, pero los pesos retienen los términos de los autores originales; es necesario revisar las condiciones de uso comercial de los pesos antes de usos industriales.
- Riesgo de mala calibración fuera de la distribución de entrenamiento (otros arrays de metilación, plataformas de secuenciación o protocolos de cultivo distintos).
- No se documentan sesgos demográficos ni de origen de las muestras; la composición del dataset no está publicada en la model card.
- No es un modelo generativo: no produce texto, código ni razonamiento; cualquier expectativa de ese tipo es un error de uso.
- El número de descargas (71) y de likes (0) es bajo, lo que sugiere escasa validación independiente por la comunidad hasta la fecha.
- La fecha de creación indicada (2026) y la publicación asociada deben verificarse en la fuente primaria antes de citar el modelo en producción científica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/sencultureage
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicación: Kasamoto, K., Gibson, J., Moqri, M., Smith, R. & Higgins-Chen, A.T. DNA methylation signatures of cellular senescence are not reversed by senolytic treatment. Aging Cell 25, e70430 (2026). https://doi.org/10.1111/acel.70430
