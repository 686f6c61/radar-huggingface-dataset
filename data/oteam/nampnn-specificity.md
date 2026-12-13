# oteam/nampnn-specificity

## Resumen

NA-MPNN (Nucleic Acid Message-Passing Neural Network) es un modelo de inverse folding para diseno de secuencias con backbone fijo en ensamblajes de proteinas, ADN, ARN y polimeros mixtos. Lo desarrolla el grupo de David Baker (Baker Laboratory, Universidad de Washington) y esta publicado en bioRxiv en 2025. El checkpoint que nos ocupa, `oteam/nampnn-specificity`, es la variante especializada en prediccion de especificidad proteina-ADN, distribuida por el equipo OFoldX como implementacion no oficial.

A diferencia de un transformer generativo de lenguaje, NA-MPNN es una red neuronal de paso de mensajes sobre grafos geometricos: representa cada residuo polimerico como un nodo con hasta 16 slots atomicos y 32 vecinos, y genera identidades de residuo de forma autorregresiva restringiendo el vocabulario (72 clases) al tipo de polimero del residuo. Con solo 2,3 millones de parametros, es un modelo extremadamente compacto orientado a bioingenieria computacional, no a NLP.

Su relevancia actual radica en que unifica en un unico marco el diseno y la evaluacion de secuencias de proteinas y acidos nucleicos, y en que la variante de especificidad permite estimar, para cada posicion de ADN de un complejo, la probabilidad de cada base, lo que resulta directamente util en diseno de factores de transcripcion, edicion genomica y prediccion de off-targets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (MPNN) geometrica con encoder y decoder autorregresivos |
| Parametros totales | 2.303.480 (2,303 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del tamano del backbone de entrada, sin limite fijo documentado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Vocabulario | 72 clases de residuo |
| Tamano oculto | 128 |
| Bloques encoder / decoder | 3 / 3 |
| Vecinos por nodo | 32 |
| Slots atomicos por residuo | 16 |
| Libreria | ofoldx |

## Arquitectura y entrenamiento

NA-MPNN emplea un esquema de message passing sobre un grafo geometrico en el que cada residuo del polimero es un nodo con coordenadas atomicas asociadas (hasta 16 slots por residuo) y aristas hacia sus 32 vecinos mas cercanos. El encoder procesa el contexto estructural en 3 bloques y el decoder genera la secuencia de forma autorregresiva en otros 3 bloques, restringiendo en cada paso las identidades posibles al tipo de polimero del residuo (proteina, ADN o ARN). El vocabulario de 72 clases y el tamano oculto de 128 configuran un modelo muy compacto.

El entrenamiento se basa en recuperacion de secuencia condicionada por estructura (structure-conditioned sequence recovery) sobre estructuras del PDB que contienen acidos nucleicos, con ruido aplicado a las coordenadas y una opcion de decodificacion protein-first. La variante de especificidad incorpora ademas complejos proteina-ADN predichos y perfiles de union experimentales. La implementacion de OFoldX expone `smoothed_loss` para entrenamiento y ajuste fino. Los splits de entrenamiento y evaluacion estan publicados en el repositorio original de Baker Lab.

## Capacidades

- Diseno de secuencia con backbone fijo (inverse folding) para proteinas, ADN, ARN y ensamblajes de polimeros mixtos.
- Puntuacion de secuencias: calculo de log-verosimilitud negativa (NLL) por residuo, en nats, sobre un backbone dado.
- Prediccion de especificidad proteina-ADN: perfil de probabilidad por base de ADN en cada posicion seleccionada, mediante muestreo multiple (`num_samples`).
- Decodificacion autorregresiva con orden configurable y semilla reproducible.
- Opcion de tokens nucleicos compartidos: las bases de ARN usan clases de salida de ADN durante la prediccion y se reconstruyen como residuos de ARN.
- Exposicion de `global_omit_tokens` para excluir identidades concretas durante el diseno.
- No soporta tool calling, agentes, vision ni procesamiento de lenguaje natural: es un modelo biologico especializado.

## Casos de uso

- Diseno de factores de transcripcion: dado el backbone de un complejo proteina-ADN, la variante de especificidad estima la probabilidad de cada base en las posiciones de contacto, permitiendo redisenar la interfaz para reconocer una secuencia diana concreta.
- Prediccion de off-targets en edicion genomica: el perfil de especificidad por base permite puntuar sitios alternativos de union y priorizar candidatos con menor riesgo de union no deseada.
- Diseno de proteinas de union a ADN de novo: combinando el checkpoint de diseno (`oteam/nampnn`) y el de especificidad, se puede generar una secuencia proteica y evaluar su preferencia de base en un flujo iterativo.
- Diseno de aptameros y ARN funcionales: el modelo genera secuencias de ARN condicionadas por la estructura del backbone, util para disenar regiones de reconocimiento en riboswitches o aptameros.
- Puntuacion de variantes y mutantes: el calculo de NLL por residuo permite comparar la compatibilidad estructural de secuencias mutantes frente a la nativa y filtrar candidatos en librerias de diseno.
- Ingenieria de interfaces proteina-acido nucleico en complejos CRISPR o polimerasas: la puntuacion de especificidad ayuda a evaluar el impacto de mutaciones en la fidelidad de reconocimiento.
- Filtrado en pipelines de diseno computacional: dado su tamano (2,3 M de parametros), puede integrarse como etapa de scoring rapida en bucles de generacion masiva de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (recuperacion de secuencia, AUROC de especificidad, etc.) ni comparaciones numericas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en FP32 (2,3 M de parametros, aproximadamente 9 MB de pesos); el consumo real vendra dominado por el grafo de estructura de entrada y el muestreo multiple.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada pueden ejecutarlo.
- Cabe en cualquier GPU consumer e incluso en CPU para estructuras de tamano moderado.
- Opciones de despliegue: la libreria `ofoldx` (via `pip install ofoldx`), con pipelines `design`, `score` y `specificity_profile`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. El coste depende del numero de residuos del complejo y del numero de muestras (`num_samples`, `num_decoding_orders`).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NA-MPNN (esta ficha, variante specificity) | 2,3 M | MPNN geometrica autorregresiva | Especificidad proteina-ADN y diseno de secuencia | AGPL-3.0 | Hugging Face (OFoldX) |
| NA-MPNN (variante design, `oteam/nampnn`) | 2,3 M (misma spec) | MPNN geometrica autorregresiva | Diseno conjunto proteina/ADN/ARN | AGPL-3.0 | Hugging Face (OFoldX) |
| ProteinMPNN | no disponible en la informacion | MPNN | Inverse folding de proteinas | MIT (segun conocimiento general, no verificado aqui) | GitHub / pesos publicos |
| LigandMPNN | no disponible en la informacion | MPNN | Inverse folding con ligando | no disponible | GitHub |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Implementacion no oficial: la model card la firma el equipo OFoldX, no los autores originales de NA-MPNN; pueden existir discrepancias con el repositorio de Baker Lab.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos o servicios en red puede requerir liberar el codigo derivado. Revisar antes de uso comercial.
- Dependencia de la libreria `ofoldx`: los pesos no son utilizables sin esa libreria, lo que limita la portabilidad.
- Modelo biologico, no linguistico: no procesa texto, no soporta tool calling ni agentes; su evaluacion debe hacerse con metricas estructurales y bioquimicas.
- Riesgo de predicciones poco fiables fuera de la distribucion de entrenamiento (estructuras del PDB con acidos nucleicos); no hay validacion experimental documentada en la model card.
- En modo de tokens nucleicos compartidos, `global_omit_tokens` usa nombres de clase de ADN para ADN y ARN (`DNA_T` excluye T y U); los nombres `RNA_` se rechazan, lo que puede inducir a error.
- Sin datos de benchmarks publicados: no es posible cuantificar su rendimiento frente a alternativas sin consultar el paper original.
- Idiomas no aplicables; no hay soporte multilingue porque el modelo no opera sobre lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/nampnn-specificity
- Variante de diseno: https://huggingface.co/oteam/nampnn
- Paper (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.10.03.679414v2
- Repositorio oficial (Baker Lab): https://github.com/baker-laboratory/NA-MPNN
- Splits de entrenamiento y evaluacion: https://github.com/baker-laboratory/NA-MPNN/tree/main/splits
- Codigo de la implementacion (OFoldX): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/nampnn
- Documentacion de OFoldX: https://ofoldx.valtech.ai/
- Issues de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- PDB: https://www.rcsb.org/
