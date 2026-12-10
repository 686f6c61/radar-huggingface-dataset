# OneScience-Group/GPSite

## Resumen

GPSite es una red neuronal geométrica multitarea para la predicción de sitios de unión en proteínas a nivel de residuo. Desarrollado por OneScience-Group, el modelo predice simultáneamente sitios de unión entre residuos proteicos y ADN, ARN, péptidos, proteínas, ATP, hemo (HEM) y diversos iones metálicos. A diferencia de aproximaciones clásicas, no requiere alineamiento múltiple de secuencias (MSA) ni estructuras proteicas resueltas experimentalmente: parte únicamente de la secuencia FASTA.

El flujo de inferencia completo combina ESMFold para predecir la estructura tridimensional, ProtT5-XL-UniRef50 para extraer representaciones de secuencia, características DSSP para construir representaciones geométricas a nivel de residuo y, finalmente, la red neuronal de grafos GPSite que emite puntuaciones de unión para cada tipo de ligando. El modelo se publica bajo licencia MIT y está orientado a aplicaciones de anotación a escala de genoma en biología computacional y descubrimiento de fármacos.

La relevancia actual del modelo reside en su capacidad de anotar sitios de unión funcionales sin depender de estructuras experimentales, lo que lo hace aplicable a proteomas completos donde la cobertura estructural es limitada. El paper asociado se publicó en eLife (DOI 10.7554/eLife.93695).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) geométrica multitarea sobre representaciones de residuos; pipeline con ESMFold (estructura), ProtT5-XL-UniRef50 (secuencia) y DSSP (features estructurales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: secuencia FASTA de proteína; sin ventana de contexto de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (metadatos de la model card; la entrada real es secuencia de aminoácidos) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (.ckpt): fold0.ckpt a fold4.ckpt |

## Arquitectura y entrenamiento

GPSite es una red neuronal de grafos que opera sobre un grafo de residuos construido a partir de la estructura predicha por ESMFold y de las características secundarias calculadas con DSSP. Cada nodo del grafo representa un residuo y las aristas codifican relaciones geométricas espaciales. La red es multitarea: emite simultáneamente puntuaciones de unión para ADN, ARN, péptidos, proteínas, ATP, HEM e iones metálicos, aprovechando el aprendizaje compartido entre tareas relacionadas.

El modelo se distribuye como un ensemble de cinco checkpoints (fold0 a fold4), presumiblemente entrenados con validación cruzada de cinco particiones; en inferencia se cargan los cinco y se promedian sus predicciones. La entrada es una secuencia FASTA; el pipeline completo ejecuta ESMFold para la estructura, ProtT5-XL-UniRef50 para las representaciones de secuencia y DSSP para los rasgos estructurales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). La innovación principal es la predicción libre de MSA y de estructura experimental, apoyada en modelos de lenguaje proteico y plegado.

## Capacidades

- Predicción de sitios de unión proteína-ADN a nivel de residuo.
- Predicción de sitios de unión proteína-ARN.
- Predicción de sitios de unión proteína-péptido y proteína-proteína.
- Predicción de sitios de unión a ATP y a hemo (HEM).
- Predicción de sitios de unión a diversos iones metálicos.
- Predicción sin estructura experimental: usa ESMFold para plegar la secuencia de entrada.
- Predicción sin MSA: no requiere alineamiento múltiple de secuencias.
- Procesamiento por lotes de múltiples secuencias FASTA en un solo flujo.
- Salida multitarea simultánea para todos los tipos de ligando en una sola pasada.
- No soporta tool calling, agentes ni razonamiento multi-step conversacional (no es un modelo de lenguaje generativo).

## Casos de uso

- Anotación funcional a escala de genoma: procesar proteomas completos en formato FASTA para identificar residuos candidatos a unión sin necesidad de estructuras experimentales, aprovechando la independencia de MSA.
- Descubrimiento de fármacos y diseño de ligandos: localizar bolsas de unión a ATP o iones metálicos en dianas terapéuticas para priorizar compuestos en etapas tempranas de cribado virtual.
- Análisis de interacciones proteína-proteína: predecir interfaces de unión en complejos candidatos para guiar experimentos de mutagénesis o validación por pull-down.
- Estudio de factores de transcripción: identificar residuos de contacto con ADN en proteínas reguladoras, útil en análisis de regulación génica y epigenética.
- Anotación de proteínas de función desconocida: inferir la naturaleza del ligando (ARN, péptido, metal) a partir del patrón de puntuaciones multitarea, orientando la caracterización experimental.
- Biología estructural computacional: usar las predicciones como filtro previo antes de invertir en cristalografía o crio-microscopía electrónica, reduciendo el espacio de búsqueda de sitios relevantes.
- Análisis de unión a ARN en proteínas de unión a ARN: priorizar candidatos en estudios de procesamiento de ARN y regulación postranscripcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU o DCU recomendada: el plegado con ESMFold en el pipeline completo exige cómputo y memoria considerables.
- ESMFold v1 carga internamente ESM-2 de 3B parámetros; se requieren al menos esmfold_3B_v1.pt y esm2_t36_3B_UR50D.pt, y se recomienda además esm2_t36_3B_UR50D-contact-regression.pt.
- Soporta ejecución en CPU, pero la etapa de predicción de estructura es significativamente más lenta sin GPU/DCU.
- No se especifican cifras concretas de VRAM ni modelos de GPU recomendados (no disponible).
- Despliegue mediante el paquete `onescience[bio]` (pip) con entorno conda Python 3.11; dependencias clave: transformers 4.30.1, tokenizers 0.13.3, sentencepiece 0.1.99, fair-esm[esmfold], modelcif 0.7 y dllogger.
- Requiere el binario `mkdssp` con permisos de ejecución para la extracción de características estructurales.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Requiere MSA | Requiere estructura experimental | Licencia |
|---|---|---|---|---|---|
| GPSite | GNN geométrica multitarea | Sitios de unión multi-ligando | No | No (usa ESMFold) | MIT |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La calidad de la predicción depende del plegado de ESMFold; secuencias con plegados poco fiables pueden degradar las puntuaciones de unión.
- Al ser un modelo predictivo de sitios de unión, sus salidas son probabilísticas y requieren validación experimental; no deben interpretarse como evidencia definitiva.
- No es un modelo generativo ni conversacional: no soporta tool calling, agentes ni diálogo multi-turno.
- Los metadatos declaran idiomas en y zh, pero la entrada real es secuencia de aminoácidos; no aplica soporte multilingüe en el sentido habitual.
- El pipeline completo depende de múltiples pesos externos (ProtT5-XL-UniRef50, ESMFold, ESM-2, OpenFold) y del binario DSSP, lo que añade complejidad de despliegue y posibles fallos por versiones incompatibles.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los modelos auxiliares (ProtT5, ESMFold, ESM-2) antes de desplegar en producción.
- No se han publicado métricas de benchmarks en la información disponible, por lo que no es posible cuantificar su precisión frente a alternativas.
- El repositorio tiene un tamaño de 0.0 GB declarado y solo 19 descargas, lo que sugiere baja adopción y escasa validación comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/GPSite
- Paper (eLife): https://doi.org/10.7554/eLife.93695
- ProtT5-XL-UniRef50 (Zenodo): https://zenodo.org/record/4644188
- Entorno OneCode (demo): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
