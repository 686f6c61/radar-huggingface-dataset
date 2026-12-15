# oteam/alphafold2-multimer-model-3

## Resumen

AlphaFold2 Multimer (modelo 3) es una implementación no oficial de AlphaFold-Multimer, el sistema de predicción de estructura de complejos proteicos desarrollado originalmente por Google DeepMind. Esta variante, publicada por el equipo OFoldX bajo el identificador `oteam/alphafold2-multimer-model-3`, corresponde al checkpoint `model_1_multimer_v3` y está orientada a la predicción de estructuras de complejos multiproteicos a partir de secuencias de aminoácidos, alineamientos múltiples (MSA) y plantillas estructurales opcionales.

El modelo emplea una arquitectura de predictor estructural condicionado por MSA y plantillas, con un tronco Evoformer de 48 bloques y un módulo estructural basado en atención de puntos invariantes. Cuenta con aproximadamente 93,3 millones de parámetros y un tamaño de repositorio de 0,4 GB, lo que lo hace ligero en comparación con modelos de lenguaje contemporáneos, aunque su coste computacional real depende del número de pases del tronco (hasta 21 en la variante multimer).

Su relevancia radica en que permite reproducir y ejecutar localmente la predicción de complejos proteicos mediante la librería `ofoldx`, sin depender del repositorio oficial de DeepMind. La licencia AGPL-3.0 impone obligaciones copyleft relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de estructura proteica condicionado por MSA y plantillas: tronco Evoformer (48 bloques) + modulo estructural de atencion de puntos invariantes (8 bloques) |
| Parametros totales | 93.310.091 (aproximadamente 93,31 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el limite practico depende del tamano del MSA y de la secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos adicionales de la especificacion del autor:

| Parametro | Valor |
|---|---|
| Bloques Evoformer | 48 |
| Bloques Extra-MSA | 4 |
| Bloques de estructura | 8 |
| Tamano MSA | 256 |
| Tamano Pair | 128 |
| Tamano Single | 384 |
| Pases del tronco (Trunk Passes) | 21 (incluye el pase inicial; puede detenerse antes si la estructura converge) |
| Libreria | ofoldx |
| Pipeline tag | other |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de AlphaFold-Multimer: un tronco Evoformer que actualiza conjuntamente las representaciones de MSA y de pares de residuos, seguido de un módulo estructural de atención de puntos invariantes que predice marcos de cadena principal, ángulos de cadenas laterales, coordenadas atómicas y valores de confianza. La variante multimer extiende el modelo base con MSAs emparejados y características relativas entre cadenas para predecir complejos proteicos. El checkpoint corresponde a `model_1_multimer_v3`, con 48 bloques Evoformer, 4 bloques Extra-MSA y 8 bloques estructurales.

El entrenamiento utiliza objetivos estructurales y de MSA enmascarado para la predicción de estructura proteica. La model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo). Como innovación operativa, el modo multimer puede detenerse de forma temprana cuando la estructura predicha converge, reduciendo el número de pases del tronco respecto al máximo de 21. No se dispone de más detalles de entrenamiento en la información proporcionada.

## Capacidades

- Predicción de estructura de complejos proteicos multiproteicos a partir de secuencias de aminoácidos.
- Uso de alineamientos múltiples (MSA) como entrada para condicionar la predicción.
- Soporte de plantillas estructurales opcionales (requiere un checkpoint con módulo de plantillas).
- Predicción de marcos de cadena principal, ángulos de cadenas laterales y coordenadas atómicas.
- Estimación de confianza mediante valores de pLDDT (y, en variantes relacionadas, PAE y pTM).
- Generación de múltiples muestras en orden de muestreo, con sus valores de confianza asociados.
- Capacidad de relajación con Amber (requiere OpenMM y PDBFixer) para estructuras monoméricas lineales estándar.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Predicción de complejos proteicos en investigación estructural: el modelo permite obtener estructuras de complejos multiproteicos a partir de secuencias y MSAs, adecuado para estudios de interacción proteína-proteína donde no existe estructura experimental.
- Análisis de interfaces de unión: al predecir coordenadas atómicas de cadenas múltiples, permite estudiar residuos de contacto y geometría de la interfaz entre subunidades.
- Validación de modelos experimentales: comparar estructuras predichas con estructuras obtenidas por criomicroscopía o cristalografía para evaluar consistencia.
- Diseño de proteínas y binders: el modelo puede emplearse en evaluación con estimación inicial (initial guess) de complejos objetivo-binder, usando coordenadas existentes en el primer pase de reciclado.
- Ranking de predicciones en ensembles: con el ensemble CASP14 de cinco modelos se pueden clasificar predicciones por pLDDT medio y relajar la mejor estructura.
- Integración en pipelines bioinformáticos: mediante la librería `ofoldx` y su pipeline `fold`, se puede automatizar la predicción dentro de flujos de análisis estructural en CPU o GPU.
- Docencia y reproducción de resultados: al ser una implementación abierta y ligera (0,4 GB), sirve para reproducir experimentos de AlphaFold-Multimer en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del checkpoint es de 0,4 GB, pero el consumo real depende del tamaño del MSA, la longitud de la secuencia y el número de pases del tronco.
- GPU recomendadas: no disponible. El pipeline de `ofoldx` permite ejecución en CPU (`platform="CPU"` en el ejemplo de ensemble CASP14), aunque el rendimiento será inferior al de GPU.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos mínimos.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`), con pipeline `ofoldx.pipeline("fold", ...)`. Para relajación con Amber se requiere OpenMM y PDBFixer.
- Latencia y throughput estimados: no disponibles. El número de pases del tronco puede ser hasta 21 en multimer, con parada temprana por convergencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/alphafold2-multimer-model-3 | 93,31 M | Complejos multiproteicos; MSA 256, Pair 128, Single 384; hasta 21 pases del tronco | AGPL-3.0 | Hugging Face (oteam) |
| oteam/alphafold2 | 93,315 M | Monomero con pLDDT | AGPL-3.0 | Hugging Face (oteam) |
| oteam/alphafold2-ptm | 93,323 M | Monomero con PAE y pTM | AGPL-3.0 | Hugging Face (oteam) |
| oteam/alphafold2-multimer | No disponible en la información | Complejos multiproteicos (variante previa) | AGPL-3.0 | Hugging Face (oteam) |
| AlphaFold 2 oficial (google-deepmind/alphafold) | No disponible en la información | Monomero y multimer según checkpoint | No disponible en la información | Repositorio GitHub oficial |

La comparativa se limita a las variantes del mismo autor y al repositorio oficial, ya que no se proporcionan datos de otros modelos de predicción estructural (como RoseTTAFold o ESMFold) en la información disponible.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo de AlphaFold 2 no escribió esta ficha ni este modelo; se trata de una implementación de OFoldX.
- Licencia AGPL-3.0: impone obligaciones copyleft. El uso comercial o la distribución de servicios derivados puede requerir liberar el código fuente; revisar compatibilidad antes de integrar en productos propietarios.
- Riesgo de predicciones erróneas: como todo predictor estructural, puede producir estructuras con baja confianza (pLDDT bajo) en regiones desordenadas o complejos difíciles; no se deben interpretar como estructuras experimentales.
- Dependencia de MSA y plantillas: la calidad de la predicción depende de la calidad y profundidad del alineamiento múltiple; las plantillas requieren un checkpoint con módulo de plantillas.
- Limitaciones de contexto: no se especifica el límite máximo de longitud de secuencia o de tamaño de MSA soportado.
- Restricciones de relajación: la relajación con Amber solo es aplicable a monómeros proteicos lineales estándar y requiere OpenMM y PDBFixer.
- Sin datos de benchmarks: no hay métricas publicadas en la información disponible que permitan evaluar su precisión frente a otras implementaciones.
- Sesgos: no se documentan sesgos específicos en la información proporcionada, aunque los modelos entrenados con PDB heredan el sesgo del banco de estructuras.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-multimer-model-3
- Variante monómero: https://huggingface.co/oteam/alphafold2
- Variante monómero con pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Librería OFoldX: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess (diseño de binders): https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial AlphaFold 2: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
