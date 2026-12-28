# oteam/oinvfold-rna

## Resumen

OInvFold es la familia de modelos de *inverse folding* (diseño de secuencias a partir de coordenadas fijas) desarrollada por Valhalla Technology y publicada por el equipo `oteam` en Hugging Face. La variante `oinvfold-rna` predice la secuencia de ARN correspondiente a una estructura tridimensional de esqueleto dada, invirtiendo el problema clásico de predicción de estructura: aquí la geometría es la entrada y la identidad de los residuos es la salida. Forma parte del marco ODesign, descrito en el artículo "ODesign: A World Model for Biomolecular Interaction Design" (arXiv:2510.22304).

Técnicamente es un modelo de grafos geométricos con *message passing* SE(3)-equivariante, que además utiliza marcos coordenados locales derivados de PCA y 32 átomos virtuales por bloque. La variante de polímero (compartida entre las versiones de proteína, ADN y ARN, diferenciadas por los pesos) tiene 8,374 M de parámetros, tamaño oculto 128, 12 bloques de encoder y 4 cabezas de atención, con una ventana de salida de 25 clases de residuos.

Su relevancia práctica es acotada pero clara: es un componente especializado dentro de un pipeline de diseño biomolecular, con licencia AGPL-3.0 y bajo número de descargas (21 en el momento de la consulta), lo que sugiere un lanzamiento reciente y todavía poco adoptado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos geométricos SE(3)-equivariante, con marcos locales derivados de PCA y 32 átomos virtuales |
| Parámetros totales | 8.390.209 (≈8,39 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estructural, no secuencial de ventana de tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `ofoldx`) |

Detalles de arquitectura del encoder: tamaño oculto 128, 12 bloques, 4 cabezas de atención, 32 átomos virtuales, 25 clases de salida para la variante de polímero. Los metadatos de la model card indican 8,374 M de parámetros para la variante de polímero y 6,429 M para la de ligando, con 0,201 G de FLOPs y 0,100 G de MACs en una única pasada sobre la entrada sintética pequeña del ejemplo de la API.

## Arquitectura y entrenamiento

OInvFold convierte coordenadas cartesianas globales en marcos de coordenadas locales específicos de cada modalidad y los procesa mediante una GNN SE(3)-equivariante compartida, complementada con marcos globales virtuales derivados de PCA. Para proteínas, ADN y ARN el modelo decodifica la secuencia de manera autoregresiva; para ligandos, en cambio, realiza predicción paralela no autoregresiva de elementos y propiedades químicas. El *sampling* puede hacerse voraz o con búsqueda por haces (*beam search*, `num_beams` configurable), devolviendo log-probabilidades totales y medias por candidato.

En cuanto a los datos de entrenamiento, el informe técnico de ODesign describe un corpus formado por estructuras cristalinas del PDB y estructuras destiladas de AlphaFold2/OpenFold, pero no detalla de forma separada qué subconjunto se usó para entrenar OInvFold (Apéndice A.2.5). No se reporta en la información disponible si hubo fases de ajuste fino con RLHF o DPO, ni el número exacto de tokens o estructuras de entrenamiento. Tampoco se describe el procedimiento de entrenamiento con suficiente detalle como para citar hiperparámetros concretos.

## Capacidades

- Predicción de secuencia de ARN (identidad de nucleótidos) a partir de coordenadas tridimensionales de esqueleto fijas.
- Diseño inverso para el resto de variantes de la familia: proteína (`oinvfold-protein`), ADN (`oinvfold-dna`) y asignación provisional de elementos atómicos de ligandos (`oinvfold-ligand`).
- Decodificación voraz y decodificación con *beam search* (`use_beam`, `num_beams`), con ranking de candidatos por log-probabilidad.
- Devuelve, por candidato, el objetivo molecular, el registro de diseño y la puntuación de log-probabilidad total y media.
- Modelo puramente estructural: no es un modelo de lenguaje, no genera texto libre ni tiene *tool calling*, agentes o razonamiento multi-paso.
- La variante de ligando admite coordenadas provisionales con `slot_ids` definidos por el usuario, manteniendo identificadores y conectividad sin resolver.

## Casos de uso

- Rediseño de secuencia de ARN sobre esqueletos de estructuras experimentales o predichas: dado un archivo CIF con el esqueleto, el pipeline devuelve secuencias candidatas ordenadas por log-probabilidad para su posterior validación computacional o experimental.
- Generación de librerías de candidatos para cribado in vitro: con *beam search* configurable (por ejemplo `num_beams=4`) se obtienen varias secuencias alternativas por esqueleto, útiles como punto de partida para experimentos de ARN funcional.
- Integración en pipelines de diseño de ácidos nucleicos dentro del marco ODesign, donde el módulo de *inverse folding* se encadena con módulos de generación estructural y evaluación de interacciones.
- Anotación de estructuras huérfanas: para estructuras resueltas sin asignación fiable de secuencia, el modelo puede proponer identidades de residuo consistentes con la geometría observada.
- Diseño de ARN compatibles con un motivo estructural fijo, por ejemplo en el diseño de ribozimas o aptámeros donde el esqueleto debe mantenerse constante y solo se optimiza la secuencia.
- Investigación en métodos de *inverse folding*: el modelo sirve como referencia base y como componente reutilizable en otras arquitecturas del mismo repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas comparativas de métricas (recuperación de secuencia, *perplexity*, precisión por residuo, etc.) para esta variante ni para el resto de la familia OInvFold.

Los únicos números de coste computacional publicados son estimaciones de una sola pasada sobre la entrada sintética pequeña del ejemplo de la API, medidas con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`: 0,201 GFLOPs y 0,100 GMACs para la variante de ligando. Para la variante de polímero esos valores aparecen como no disponibles en la tabla de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 8,39 M de parámetros, el peso en fp32 sería de aproximadamente 33,6 MB y en fp16 de unos 16,8 MB, pero el consumo real depende del tamaño del grafo de entrada y del modo de decodificación (*beam search* multiplica el coste).
- GPU recomendadas: no disponible. Por tamaño de parámetros, cualquier GPU con unos pocos GB de VRAM debería ser suficiente, pero no hay datos publicados de latencia o throughput que permitan confirmarlo.
- Cabida en GPU de consumo: previsiblemente sí, dado el reducido número de parámetros, aunque la información disponible no lo confirma de forma explícita.
- Opciones de despliegue: la librería oficial es `ofoldx` (instalable con `pip install ofoldx`) y se usa a través de `ofoldx.pipeline("design", model="oteam/oinvfold-rna")`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni tendrían sentido para un modelo de grafos estructural.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tipo | Ganancia de interés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OInvFold (variante ARN) | 8,39 M | Modelo de grafos, sin ventana de tokens | Predicción de secuencia de ARN desde esqueleto | AGPL-3.0 | Hugging Face (`oteam/oinvfold-rna`) |
| OInvFold (proteína) | 8,374 M | Modelo de grafos | Predicción de secuencia de proteína | AGPL-3.0 | Hugging Face (`oteam/oinvfold-protein`) |
| OInvFold (ADN) | No disponible en la información | Modelo de grafos | Predicción de secuencia de ADN | AGPL-3.0 | Hugging Face (`oteam/oinvfold-dna`) |
| OInvFold (ligando) | 6,429 M | Modelo de grafos | Asignación provisional de elementos atómicos | AGPL-3.0 | Hugging Face (`oteam/oinvfold-ligand`) |

No se dispone de datos de rendimiento comparado frente a otros modelos de *inverse folding* (por ejemplo, ProteinMPNN o equivalentes para ácidos nucleicos) en la información proporcionada, por lo que la comparativa se limita a las variantes de la propia familia OInvFold.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte. Cualquier uso comercial o despliegue como servicio en red debe evaluarse jurídicamente antes de integrarlo en producción, ya que puede obligar a liberar el código derivado.
- Salida no canónica en la variante de ligando: la topología de enlaces, la carga formal y la identidad canónica del componente quedan sin resolver; el resultado es una asignación provisional, no una molécula validada.
- Sesgos: no disponible. No se documentan sesgos específicos ni sesgos derivados del corpus de entrenamiento (PDB y estructuras destiladas de AlphaFold2/OpenFold).
- Riesgo de alucinación estructural: el modelo puede proponer secuencias plausibles según la geometría pero sin viabilidad biológica o termodinámica real; requiere validación posterior.
- Limitaciones de alcance: la model card no detalla qué tipos de ARN (monocadena, doble hélice, modificaciones) están cubiertos ni el rango de longitudes soportado.
- Idiomas: no aplica, no es un modelo lingüístico; los campos de idiomas aparecen como no disponibles en los metadatos.
- Madurez del ecosistema: la librería `ofoldx` es específica del proyecto y no cuenta con integraciones estándar de despliegue; el número de descargas (21) y de *likes* (0) indica una adopción muy incipiente.
- Trazabilidad del entrenamiento: el informe técnico no desglosa los datos de entrenamiento de OInvFold, lo que dificulta evaluar posibles fugas o solapamientos con conjuntos de test.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/oinvfold-rna
- Variante de proteína: https://huggingface.co/oteam/oinvfold-protein
- Variante de ADN: https://huggingface.co/oteam/oinvfold-dna
- Variante de ligando: https://huggingface.co/oteam/oinvfold-ligand
- Artículo (arXiv): https://arxiv.org/abs/2510.22304
- Código del modelo: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/oinvfold
- Repositorio original (ODesign): https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Librería `ofoldx`: https://ofoldx.valtech.ai/
