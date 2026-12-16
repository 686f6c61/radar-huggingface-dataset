# oteam/alphafold2-multimer

## Resumen

AlphaFold 2 Multimer es la variante de prediccion de estructuras de complejos proteicos multicadena del modelo AlphaFold 2, desarrollado originalmente por DeepMind (John Jumper et al.) y publicado en Nature en 2021. Esta ficha corresponde a una implementacion no oficial mantenida por el equipo OFoldX (usuario `oteam` en Hugging Face), distribuida bajo la libreria `ofoldx` y con licencia AGPL-3.0.

El modelo resuelve el problema del plegamiento de proteinas y, en esta variante, la prediccion de la estructura tridimensional de complejos formados por varias cadenas proteicas a partir de sus secuencias de aminoacidos, alineamientos multiples de secuencias (MSA) y plantillas estructurales opcionales. La arquitectura combina un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, con un modulo estructural de atencion invariante a puntos que predice marcos de backbone, angulos de cadena lateral, coordenadas atomicas y valores de confianza.

Su relevancia actual radica en que AlphaFold 2 sigue siendo una referencia en prediccion estructural, y esta variante multimer permite modelar interacciones proteina-proteina, algo critico en biologia estructural, diseno de farmacos y biologia de sistemas. El checkpoint `model_1_multimer_v3` tiene 93.310 millones de parametros (93,310 M) y un tamano de repositorio de 0,4 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + modulo estructural de atencion invariante a puntos (8 bloques), con 4 bloques extra-MSA |
| Parametros totales | 93.310 M (93.310.091 parametros en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre MSA y representaciones de residuos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de biologia estructural, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales del checkpoint `model_1_multimer_v3`:

| Parametro | Valor |
|---|---|
| MSA Size | 256 |
| Pair Size | 128 |
| Single Size | 384 |
| Trunk Passes | 21 (incluye el pase inicial; puede terminar antes si la estructura converge) |
| Libreria | ofoldx |
| Pipeline tag | other |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

AlphaFold 2 Multimer emplea un tronco Evoformer que actualiza de forma conjunta las representaciones de alineamiento multiple de secuencias (MSA) y de pares de residuos, seguido de un modulo estructural basado en atencion invariante a puntos que emite marcos de backbone, angulos de cadena lateral, coordenadas atomicas y metricas de confianza. La variante Multimer extiende el modelo con MSA emparejados y caracteristicas relativas a cadenas para predecir complejos proteicos. El checkpoint `model_1_multimer_v3` ejecuta hasta 21 pases de tronco (incluido el inicial) y puede detenerse antes si la estructura predicha converge.

El entrenamiento se realiza con objetivos estructurales y de MSA enmascarado. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La model card indica que se trata de una implementacion no oficial de AlphaFold 2 y remite al repositorio oficial `google-deepmind/alphafold` para los detalles de entrenamiento. Como innovacion tecnica destacable, el modelo integra MSA emparejados para complejos y soporta plantillas estructurales opcionales, ademas de relajacion de Amber para monomeros lineales mediante OpenMM y PDBFixer.

## Capacidades

- Prediccion de estructura tridimensional de complejos proteicos multicadena a partir de secuencias de aminoacidos.
- Uso de alineamientos multiples de secuencias (MSA) y plantillas estructurales opcionales como condicionamiento.
- Prediccion de marcos de backbone, angulos de cadena lateral y coordenadas atomicas.
- Estimacion de confianza mediante pLDDT, PAE y pTM (segun la variante; esta variante multimer reporta valores de confianza disponibles en el resultado).
- Soporte de multiples muestras por ejecucion (`num_samples`) y seleccion de la mejor estructura.
- Relajacion estructural opcional (Amber) para monomeros lineales con OpenMM y PDBFixer.
- Evaluacion con initial guess: uso de coordenadas existentes de un complejo target-binder en el primer pase de reciclado.
- Capacidad de parada temprana cuando la estructura predicha converge.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de complejos proteina-proteina: el modelo puede modelar la estructura de un complejo multicadena a partir de las secuencias de sus componentes, usando MSA emparejados y caracteristicas relativas a cadenas. Es adecuado para estudiar interfaces de interaccion en biologia estructural.
- Diseno de farmacos dirigidos a interfaces: al predecir la conformacion de complejos, permite identificar bolsillos de union y residuos clave en la interfaz, informacion util para el diseno de moleculas que bloqueen o estabilicen interacciones.
- Diseno de protein binders: la variante initial-guess permite evaluar complejos target-binder usando coordenadas existentes como punto de partida en el primer pase de reciclado, util en flujos de diseno de proteinas de union.
- Analisis de complejos en biologia de sistemas: modelar interacciones entre subunidades de un complejo para inferir funcion y mecanismos de ensamblaje.
- Validacion de modelos experimentales: comparar estructuras predichas con estructuras obtenidas por criomicroscopia electronica o cristalografia para evaluar consistencia.
- Ranking de predicciones en ensembles: con el ensemble CASP14 de cinco modelos, ordenar predicciones por pLDDT medio y relajar la mejor estructura, util en pipelines de seleccion de candidatos.
- Investigacion academica en plegamiento de proteinas: reproducir y extender experimentos de prediccion estructural en entornos de investigacion con la libreria `ofoldx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint tiene 93.310 M de parametros y el repositorio ocupa 0,4 GB en safetensors, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no disponible. La model card menciona soporte de `platform="CPU"` en el pipeline, lo que indica que la inferencia puede ejecutarse en CPU, aunque sin datos de rendimiento.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: la libreria `ofoldx` (instalable via `pip install ofoldx`) es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo). La relajacion Amber requiere OpenMM y PDBFixer.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / MSA | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-multimer | 93.310 M | MSA 256, Pair 128, Single 384 | Complejos multicadena | AGPL-3.0 | Hugging Face (14 descargas) |
| oteam/alphafold2 | 93.315 M | MSA 256, Pair 128, Single 384 | Monomero con pLDDT | AGPL-3.0 | Hugging Face |
| oteam/alphafold2-ptm | 93.323 M | MSA 256, Pair 128, Single 384 | Monomero con PAE y pTM | AGPL-3.0 | Hugging Face |
| AlphaFold 2 oficial (google-deepmind) | No disponible | No disponible | Monomero y multimer | No disponible en la informacion | Repositorio GitHub oficial |

Las variantes monomer y multimer comparten arquitectura (48 bloques Evoformer, 4 extra-MSA, 8 de estructura) y difieren en el numero de pases de tronco (4 para monomer, 21 para multimer) y en las metricas de confianza reportadas. El modelo oficial de DeepMind no se distribuye en esta ficha y sus datos de licencia y disponibilidad no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que el equipo de DeepMind no escribio esta model card y que se trata de una implementacion no oficial de AlphaFold 2. Para produccion conviene contrastar con el repositorio oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software derivado; es necesario revisar las implicaciones para uso comercial y distribucion antes de integrarlo en productos propietarios.
- Riesgo de alucinacion estructural: como todo predictor estructural, puede generar conformaciones plausibles pero incorrectas; las metricas de confianza (pLDDT, PAE, pTM) deben interpretarse con cautela.
- Limitaciones de contexto: no es un modelo de lenguaje; no procesa texto ni mantiene contexto conversacional. Su ambito se limita a secuencias, MSA y plantillas estructurales.
- Idiomas: no aplica; el modelo no tiene capacidades linguisticas.
- Relajacion Amber: solo soporta monomeros lineales y requiere OpenMM y PDBFixer, lo que restringe su uso en complejos.
- Initial guess: el pipeline requiere que la entrada contenga la instancia de binder nombrada; no es un flujo generico.
- Datos de rendimiento ausentes: no hay benchmarks publicados en la informacion disponible, por lo que no se puede evaluar su precision frente a alternativas.
- Uso en produccion: con solo 14 descargas y 0 likes, el modelo tiene adopcion muy baja; conviene validar exhaustivamente antes de usarlo en entornos criticos.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-multimer
- Variante monomer: https://huggingface.co/oteam/alphafold2
- Variante monomer pTM: https://huggingface.co/oteam/alphafold2-ptm
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess (binder design): https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial AlphaFold 2: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
