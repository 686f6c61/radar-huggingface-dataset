# oteam/rosettafold3

## Resumen

RoseTTAFold3 es un modelo de prediccion de estructura biomolecular atomica completa (proteinas, acidos nucleicos, moleculas pequenas y sus complejos) desarrollado por el equipo de David Baker y Frank DiMaio, publicado en el preprint "Accelerating Biomolecular Modeling with AtomWorks and RF3" (bioRxiv, 2025). Esta ficha corresponde a `oteam/rosettafold3`, una implementacion NO oficial distribuida por el equipo OFoldX, no por los autores originales del modelo.

El modelo combina embeddings de atomos y tokens con un tronco Pairformer con reciclado condicionado por MSA, condicionamiento por distogramas ruidosos de ground truth, difusion con atom attention al estilo AlphaFold3 y cabezas de distograma y confianza. Predice coordenadas atomicas, distancias por pares, pLDDT, PAE, PDE, pTM e ipTM. Cuenta con 366,5 millones de parametros y un checkpoint de enero de 2024.

Su relevancia radica en que reproduce el paradigma de AlphaFold3 para modelado de complejos biomoleculares, incluyendo ligandos y acidos nucleicos, dentro del ecosistema open source mediante la libreria `ofoldx`, con licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con reciclado condicionado por MSA + difusion con atom attention (estilo AF3) |
| Parametros totales | 366.549.000 (366,549 M segun model card; 366.591.943 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de estructura, no de texto; entrada por tokens de residuos/atomos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biomolecular, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (checkpoint original `.ckpt` remapeado a safetensors) |

Detalles arquitectonicos adicionales segun la model card: 48 bloques Pairformer, 4 etapas MSA, 2 bloques de template, 24 bloques de denoiser, Single Size 384, Pair Size 128, 10 pases de tronco y 50 niveles de ruido. FLOPs estimados: 1.075 G; MACs: 0.535 G (estimacion de forward unico sobre una entrada sintetica pequena).

## Arquitectura y entrenamiento

RoseTTAFold3 utiliza una arquitectura basada en Pairformer con un tronco que procesa representaciones de pares y MSA con reciclado iterativo (10 pases), condicionado por distogramas ruidosos derivados del ground truth. La generacion de coordenadas se realiza mediante difusion con atom attention al estilo AlphaFold3, con 50 niveles de ruido, y se complementa con cabezas de distograma y de confianza que producen pLDDT, PAE, PDE, pTM e ipTM. Incluye caracteristicas implicitas de quiralidad y condicionamiento conformacional a nivel de atomo.

El entrenamiento parte de estructuras del PDB con corte de enero de 2024, mezcladas con destilacion de monomeros (46%), destilacion de complejos con acidos nucleicos (2%) y destilacion de desorden (2%), aplicando aumentos de inversion de quiralidad y atomizacion. Se optimiza con Adam (beta1 = 0,9, beta2 = 0,95, epsilon = 1e-8, learning rate 1,8e-3) y una funcion de perdida combinada: difusion (peso 4,0, ponderacion EDM, smooth LDDT), distograma (peso 0,03) y confianza (pLDDT, PAE, PDE, experimentalmente resuelto), todo en precision mixta bf16. No se documentan explicitamente fases de RLHF ni DPO (no aplican a este tipo de modelo).

## Capacidades

- Prediccion de estructura atomica completa de proteinas.
- Prediccion de estructura de acidos nucleicos (RNA y DNA).
- Modelado de moleculas pequenas y ligandos.
- Prediccion de complejos biomoleculares (proteina-ligando, proteina-acido nucleico, etc.).
- Salida de metricas de confianza: pLDDT, PAE, PDE, pTM e ipTM.
- Prediccion de distogramas y distancias por pares.
- Acepta pools de MSA mediante el parametro `msa=` y embeddings conformacionales opcionales via `atom_level_embedding=`.
- Generacion de multiples muestras mediante `seed`, devolviendo estructuras en orden de muestreo con sus valores de confianza.
- No es un modelo de lenguaje: no tiene capacidades de tool calling, agentes, vision ni generacion de texto.

## Casos de uso

- Prediccion de estructura de proteinas individuales: a partir de una secuencia con MSA se obtiene el modelo atomico completo con metricas de confianza (pLDDT por residuo) para priorizar candidatos en diseno de proteinas.
- Modelado de complejos proteina-ligando: permite predecir la posicion de moleculas pequenas en bolsillos de union, util en descubrimiento de farmacos y cribado virtual estructural.
- Prediccion de estructuras RNA y DNA: aplicable al estudio de ribozimas, aptameros y complejos nucleoproteicos donde herramientas clasicas rinden peor.
- Complejos proteina-acido nucleico: modelado de factores de transcripcion unidos a DNA o complejos ribonucleoproteicos, relevante en biologia molecular y regulacion genica.
- Validacion de estructuras experimentales: comparar predicciones con estructuras crio-EM o cristalografia y usar PAE/PDE para detectar dominios flexibles o desordenados.
- Diseno computacional de proteinas: integracion con pipelines de diseno (por ejemplo, RFdiffusion) donde la prediccion de estructura del candidato disenado actua como filtro de calidad.
- Analisis de desorden y conformaciones alternativas: el condicionamiento conformacional atomico y las muestras multiples con distinto `seed` permiten explorar variantes conformacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 366,5 M de parametros, en bf16 los pesos ocupan aproximadamente 0,7 GB; el coste adicional de memoria (MSA, representaciones de pares y atomos, 50 niveles de ruido y 10 pases de tronco) no se documenta.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el diseno del modelo y la necesidad de precision bf16, se espera una GPU con al menos 16 GB de VRAM, aunque este dato no consta en la model card.
- Compatibilidad con GPU consumer: no confirmada. Depende de la implementacion de `ofoldx`, no documentada a este respecto.
- Opciones de despliegue: libreria `ofoldx` (pipeline `"fold"`), con `pip install ofoldx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Solo se reportan FLOPs (1.075 G) y MACs (0.535 G) para un forward unico sobre una entrada sintetica pequena, que no equivalen a latencias reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoseTTAFold3 (oteam) | 366,5 M | no disponible | Proteinas, RNA, DNA, moleculas pequenas, complejos | AGPL-3.0 | Hugging Face (no oficial) |
| AlphaFold3 | no disponible en la informacion | no disponible | Proteinas, acidos nucleicos, ligandos, iones | Codigo abierto con restricciones (no disponible en la informacion) | Repositorio de DeepMind (no en Hub) |
| RoseTTAFold (versiones previas) | no disponible en la informacion | no disponible | Proteinas | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de benchmarks ni de parametros de los modelos comparables en la informacion proporcionada, por lo que no es posible realizar una comparacion cuantitativa.

## Limitaciones y advertencias

- Implementacion NO oficial: la model card advierte explicitamente de que el equipo que libero RoseTTAFold3 (RosettaCommons/foundry) no escribio esta model card; los artefactos pertenecen al proyecto OFoldX. Para produccion o investigacion critica conviene contrastar con el repositorio oficial.
- Licencia AGPL-3.0: impone obligaciones fuertes de copyleft. El uso comercial y la distribucion de versiones modificadas pueden requerir liberar el codigo bajo la misma licencia; revisar antes de integrar en productos propietarios.
- Riesgo de alucinacion estructural: como todo modelo de prediccion estructural, puede generar conformaciones plausibles pero incorrectas; deben consultarse siempre las metricas de confianza (pLDDT, PAE, pTM, ipTM) y no interpretar predicciones de baja confianza como fiables.
- Cobertura de datos: entrenado con corte de PDB de enero de 2024, por lo que no incorpora estructuras posteriores.
- Sesgos de composicion: la mayoria del entrenamiento procede de proteinas del PDB, con destilaciones especificas (46% monomeros, 2% complejos con acidos nucleicos, 2% desorden); familias poco representadas en el PDB pueden degradar el rendimiento.
- Dependencia de software: requiere la libreria `ofoldx`, cuya madurez, soporte y compatibilidad de hardware no se documentan.
- Sin capacidades de texto ni multilingues: no es aplicable usarlo en tareas de NLP ni de atencion al cliente.
- Repositorio recien creado (28/12/2026) con 0 descargas y 0 likes: ecosistema minimo, sin validacion comunitaria ni issues publicas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/rosettafold3
- Variante preprint: https://huggingface.co/oteam/rosettafold3-preprint
- Paper: https://doi.org/10.1101/2025.08.14.670328 (Corley, Mathis, Krishna et al., "Accelerating Biomolecular Modeling with AtomWorks and RF3", bioRxiv, 2025)
- Paper de referencia AlphaFold3: https://doi.org/10.1038/s41586-024-07487-w
- Repositorio oficial de RoseTTAFold3: https://github.com/RosettaCommons/foundry
- Codigo OFoldX (modelo): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rosettafold3
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Issues OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Documentacion de la libreria: https://ofoldx.valtech.ai/
