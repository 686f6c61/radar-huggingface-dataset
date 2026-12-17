# oteam/alphafold2-multimer-model-5

## Resumen

AlphaFold 2 Multimer (modelo 5) es una reimplementación no oficial del modelo AlphaFold-Multimer v3 de DeepMind, publicada por el equipo OFoldX bajo el identificador `oteam/alphafold2-multimer-model-5`. Resuelve el problema de predicción de estructura tridimensional de complejos proteicos multi-cadena a partir de secuencias de aminoácidos, alineamientos múltiples (MSA) y, opcionalmente, plantillas estructurales. No es un modelo de lenguaje: es un predictor biológico especializado que combina un tronco Evoformer con un módulo estructural de atención invariante a puntos.

El modelo tiene 93.310.091 parámetros (unos 93,31 M), un tamaño de repositorio de 0,4 GB y se distribuye en formato safetensors a través de la librería `ofoldx`. Frente a la variante monómero, la versión Multimer incorpora MSAs emparejados y características relativas entre cadenas para modelar interacciones proteína-proteína. Su relevancia radica en que permite predecir complejos proteicos con una implementación abierta y reproducible, algo crítico en biología estructural y diseño de fármacos.

La ficha se basa únicamente en la información disponible en Hugging Face y la model card; muchos datos de entrenamiento, benchmarks y requisitos de hardware no están publicados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + 4 bloques Extra-MSA + modulo estructural de atencion invariante a puntos (8 bloques); predictor de estructura condicionado por MSA y plantillas |
| Parametros totales | 93.310.091 (93,31 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre MSA de tamano 256 y representaciones de pares de 128 y singles de 384) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AlphaFold 2 Multimer actualiza conjuntamente representaciones de MSA y de pares de residuos mediante un tronco Evoformer de 48 bloques, seguido de 4 bloques Extra-MSA y un módulo estructural de 8 bloques basado en atención invariante a puntos (invariant point attention). El módulo estructural predice marcos de cadena principal (backbone frames), ángulos de cadena lateral, coordenadas atómicas y valores de confianza. La variante Multimer añade MSAs emparejados y características relativas entre cadenas para modelar complejos proteicos, y realiza hasta 21 pasadas del tronco (incluida la inicial), con parada temprana cuando la estructura predicha converge. Las dimensiones internas son MSA de 256, pares de 128 y singles de 384.

El entrenamiento utiliza objetivos estructurales y de MSA enmascarado. La model card no detalla el número de tokens, la composición del dataset ni si se empleó RLHF/DPO (no aplicable en este dominio). Se trata de una implementación no oficial escrita por el equipo OFoldX, no por los autores originales de AlphaFold 2 (DeepMind), y el modelo corresponde a `model_1_multimer_v3`. La model card menciona también variantes monómero (`oteam/alphafold2` y `oteam/alphafold2-ptm`) con 93,315 M y 93,323 M de parámetros respectivamente.

## Capacidades

- Predicción de estructura tridimensional de complejos proteicos multi-cadena a partir de secuencias de aminoácidos.
- Predicción de estructura de monómeros (variantes monómero del mismo autor).
- Uso de alineamientos múltiples (MSA) y plantillas estructurales opcionales como condicionamiento.
- Predicción de marcos de backbone, ángulos de cadena lateral y coordenadas atómicas.
- Estimación de confianza: pLDDT, y en la variante pTM también PAE y pTM.
- Parada temprana cuando la estructura predicha converge (hasta 21 pasadas del tronco).
- Integración con relajación de Amber (requiere OpenMM y PDBFixer) para refinar la mejor estructura.
- Evaluación de complejos target-binder usando coordenadas existentes como "initial guess" (variante `alphafold2-initial-guess`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Predicción de complejos proteína-proteína: el modelo modela interacciones entre cadenas mediante MSAs emparejados y características relativas, adecuado para estudiar interfaces de unión en biología estructural.
- Diseño de fármacos y anticuerpos: permite predecir la estructura de complejos antígeno-anticuerpo o target-ligando para priorizar candidatos antes de validación experimental.
- Análisis de variantes y mutaciones: al predecir estructuras de complejos con secuencias mutadas, se pueden evaluar cambios en la interfaz y en la confianza (pLDDT) de las regiones afectadas.
- Evaluación de modelos de diseño de binders: la variante initial-guess permite evaluar complejos target-binder usando sus coordenadas existentes como punto de partida, útil en pipelines de diseño de proteínas de novo.
- Ensamblaje de estructuras en CASP14: el ensemble de cinco modelos permite clasificar predicciones por pLDDT medio y relajar la mejor estructura con Amber.
- Investigación reproducible en biología computacional: al ser una implementación abierta con código en GitHub y pesos en safetensors, facilita la reproducción de experimentos y la integración en pipelines propios con la librería `ofoldx`.
- Anotación funcional de proteomas: predecir estructuras de complejos de organismos poco caracterizados para inferir función a partir de la forma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 0,4 GB, lo que da una cota inferior del espacio de pesos, pero el consumo real depende del tamaño del MSA y de la longitud de las secuencias.
- GPU recomendadas: no disponible. La model card menciona ejecución en `platform="CPU"` para el pipeline de ensemble, lo que indica que existe soporte de CPU, aunque no se detallan GPUs concretas.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`); el pipeline `fold` acepta parámetros como `seed`, `num_samples`, `models_to_relax` y `platform`. La relajación de Amber requiere OpenMM y PDBFixer.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / MSA | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-multimer-model-5 | 93,31 M | MSA 256, pares 128, singles 384 | Complejos multi-cadena | AGPL-3.0 | Hugging Face (13 descargas) |
| oteam/alphafold2 | 93,315 M | MSA 256, pares 128, singles 384 | Monómeros con pLDDT | AGPL-3.0 | Hugging Face |
| oteam/alphafold2-ptm | 93,323 M | MSA 256, pares 128, singles 384 | Monómeros con PAE y pTM | AGPL-3.0 | Hugging Face |
| google-deepmind/alphafold (oficial) | No disponible en la información | No disponible | Monómeros y multímeros | No disponible en la información | Repositorio oficial en GitHub |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico frente a AlphaFold 3 u otras alternativas de predicción de complejos.

## Limitaciones y advertencias

- Es una implementación no oficial: la model card advierte explícitamente de que el equipo de DeepMind no escribió esta model card ni respalda esta versión.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de software derivado; revisar antes de integrar en productos propietarios.
- Riesgo de alucinación estructural: como todo predictor, puede generar coordenadas plausibles pero incorrectas; la confianza (pLDDT, PAE, pTM) debe interpretarse con cautela.
- Limitaciones de contexto: el tamaño de MSA (256) y las dimensiones internas fijas pueden limitar la precisión en complejos muy grandes o con alineamientos pobres.
- Dependencia de la librería `ofoldx`: el modelo no es directamente utilizable con frameworks estándar sin esa librería.
- La relajación de Amber solo está soportada para monómeros proteicos lineales estándar y requiere OpenMM y PDBFixer.
- El argumento `templates` solo funciona con checkpoints que incluyan módulo de plantillas.
- No hay información sobre sesgos, idiomas ni datos de entrenamiento detallados; no es un modelo de lenguaje y no debe evaluarse como tal.
- El número de descargas (13) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria de esta réplica concreta.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-multimer-model-5
- Variante monómero: https://huggingface.co/oteam/alphafold2
- Variante monómero pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Librería OFoldX: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess: https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
