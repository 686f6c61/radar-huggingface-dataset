# oteam/alphafold2-model-2

## Resumen

AlphaFold 2 es un modelo de predicción de estructura de proteínas a partir de secuencias de aminoácidos, alineamientos múltiples de secuencias (MSA) y plantillas estructurales opcionales. Esta ficha corresponde a la variante `model_2` de la implementación no oficial OFoldX (oteam/alphafold2-model-2), publicada en Hugging Face y desarrollada por el equipo OFoldX como reimplementación del AlphaFold 2 original de DeepMind, cuyo repositorio oficial es google-deepmind/alphafold.

El modelo actualiza conjuntamente representaciones de MSA y de pares de residuos mediante un tronco Evoformer y, a continuación, usa un módulo estructural de atención por puntos invariante (invariant point attention) para predecir marcos de la cadena principal, ángulos de cadenas laterales, coordenadas atómicas y puntuaciones de confianza. La arquitectura declarada en la model card es la del `model_1`: 48 bloques Evoformer, 4 bloques extra-MSA, 8 bloques estructurales, MSA de tamaño 256, pares de tamaño 128 y 4 pasadas de tronco, con 93,315 millones de parámetros.

Su relevancia actual es acotada: se trata de una reimplementación de terceros con 23 descargas y 0 likes en el Hub, pero permite ejecutar inferencia de AlphaFold 2 en el ecosistema de Python de OFoldX con pesos en `safetensors` y licencia AGPL-3.0, lo que simplifica la integración en pipelines propios frente al repositorio original de DeepMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tipo AlphaFold 2: tronco Evoformer + modulo estructural de invariant point attention |
| Parametros totales | 93.315.211 (93,315 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica longitud de secuencia maxima o MSA soportada) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se declaran variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de biologia estructural; no procesa lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card del `model_1` equivalente: 48 bloques Evoformer, 4 bloques extra-MSA, 8 bloques estructurales, MSA de 256, pares de 128, single de 384 y 4 pasadas de tronco (incluyendo la inicial).

## Arquitectura y entrenamiento

AlphaFold 2 es una red de predicción de estructura que toma una secuencia de aminoácidos, un MSA y plantillas estructurales opcionales, y actualiza de forma conjunta las representaciones de MSA y de pares de residuos a través del tronco Evoformer. Sobre esas representaciones aplica un módulo estructural de attention por puntos invariantes que produce marcos tridimensionales de la cadena principal, ángulos de cadenas laterales, coordenadas atómicas y valores de confianza (pLDDT, y en la variante pTM tambien PAE y pTM). AlphaFold-Multimer amplía el modelo con MSA emparejados y características relativas a cadenas para la predicción de complejos proteicos.

Sin embargo, la información disponible sobre esta publicación concreta no detalla el entrenamiento: no se indica el número de tokens o estructuras usadas, la composición del dataset, ni si hubo fases de ajuste con RLHF o DPO (no aplicable en el sentido habitual). La model card menciona un objetivo de pérdida `AlphaFold2MaskedMsaLoss` para entrenamiento con MSA enmascarado, pero no describe el procedimiento de entrenamiento de esta variante ni si los pesos se inicializaron desde el modelo original de DeepMind o se entrenaron desde cero. También se menciona que el multimer puede detenerse de forma temprana cuando la estructura predicha converge.

## Capacidades

- Predicción de estructura proteica monomérica a partir de secuencia de aminoácidos, MSA y plantillas estructurales opcionales.
- Salida de coordenadas atómicas, marcos de cadena principal y ángulos de cadenas laterales.
- Puntuaciones de confianza por residuo (pLDDT) en la variante monomérica; PAE y pTM en la variante `oteam/alphafold2-ptm`.
- Predicción de complejos multi-cadena en la variante `oteam/alphafold2-multimer`, con MSA emparejados y características relativas a cadenas.
- Evaluación con inicialización guiada mediante la variante `AlphaFold2InitialGuessModel`, orientada a la evaluación de hipótesis de estructura inicial.
- Actualización conjunta de representaciones MSA y de pares mediante el tronco Evoformer de 48 bloques.
- Inferencia a través de las clases `AlphaFold2Model`, `AlphaFold2Processor` y `AlphaFold2Pipeline` (y sus equivalentes Multimer e InitialGuess) de la librería OFoldX.
- No soporta generación de texto, código, tool calling, agentes ni capacidades multilingües: es un modelo especializado de biología estructural.

## Casos de uso

- Predicción de estructura de proteínas monoméricas: dado un archivo FASTA y su MSA precalculado, se ejecuta el pipeline de OFoldX para obtener un modelo PDB y los valores de pLDDT por residuo, adecuado para cribados iniciales de candidatos con estructura desconocida.
- Predicción de complejos proteicos: con la variante multimer y MSA emparejados, se predice la conformación de una interfaz entre dos o más cadenas, útil en estudios de interacción proteína-proteína.
- Análisis de variantes y mutaciones: se predice la estructura de la proteína wild type y de la variante para comparar cambios en las puntuaciones de confianza (pLDDT) y las coordenadas en la región mutada, como apoyo a la priorización de mutaciones.
- Evaluación de hipótesis estructurales: usando el pipeline `AlphaFold2InitialGuessPipeline`, se compara la predicción con una estructura inicial candidata, permitiendo evaluar conformaciones alternativas antes de recurrir a métodos experimentales.
- Documentación y modelado temprano en programas de descubrimiento: como etapa previa a la cristalografía o crio-EM, se obtienen modelos de baja liberación y puntuaciones de confianza que ayudan a decidir qué construcciones merecen experimentación.
- Investigación y replicación metodológica: al ser una implementación de terceros en Python con pesos en `safetensors`, resulta útil para reproducir experimentos, para evaluación de métodos y para generar datos de entrenamiento de modelos auxiliares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unilateralmente no incluye resultados de MMLU, HumanEval, GSM8K ni métricas del CASP, pLDDT medio, GDT-TS o TM-score para esta variante. Tampoco aporta FLOPs ni MACs para `model_2`; los datos conocidos de FLOPs (1.654 G) y MACs (0.823 G) corresponden a la variante `model_1_ptm` con una entrada sintética pequeña, y no se pueden atribuir a esta publicación.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia aproximada, un modelo de 93,3 millones de parámetros en safetensors en FP32 ocupa unos 0,37 GB (el repo completo pesa 0,4 GB); en BF16/FP16 serían unos 0,19 GB, pero la model card no confirma los tipos de precisión soportados ni el impacto de las representaciones internas del Evoformer (MSA de 256, pares de 128, single de 384) y 4 pasadas de tronco, que dominan el pico de memoria durante la inferencia.
- GPU recomendadas: no se indican. No hay afirmación del autor sobre cuál GPU usar; no se puede confirmar compatibilidad con A100, H100 o RTX 4090.
- Cabe en GPU de consumo (RTX 4090, 3090 y similares) solo como estimación tentativa extrapolada del tamaño de pesos; debe validarse experimentalmente porque las activaciones del tronco Evoformer crecen con la longitud de secuencia y el tamaño del MSA y pueden ser muy superiores a los pesos.
- Opciones de despliegue: no se declaran en la model card. El único runtime documentado es el ecosistema de la librería `ofoldx` (clases Processor/Model/Pipeline de `ofoldx.models.alphafold2`). No hay mención de vLLM, llama.cpp, Ollama, TGI ni formatos GGUF/ONNX.
- Latencia y throughput: no disponibles. La única referencia numérica son las estimaciones de FLOPs/MACs para `model_1_ptm` y una entrada sintética pequeña, que no permiten inferir latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / MSA | Rostro / confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-model-2 (esta ficha) | 93.315.211 | No disponible | No disponible | AGPL-3.0 | Hugging Face, libreria `ofoldx` |
| oteam/alphafold2 (monomero, pLDDT) | 93.315 M | MSA 256, pares 128, single 384 | pLDDT | AGPL-3.0 | Hugging Face |
| oteam/alphafold2-ptm (monomero con pTM) | 93.323 M | MSA 256, pares 128, single 384 | pLDDT, PAE, pTM | AGPL-3.0 | Hugging Face |
| oteam/alphafold2-multimer (complejos) | 93.310 M | MSA 256, pares 128, single 384 | No especificado | AGPL-3.0 | Hugging Face |
| google-deepmind/alphafold (original) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Repositorio oficial google-deepmind/alphafold |

La comparación se limita a las variantes del propio proyecto OFoldX, que comparten la mayor parte de la arquitectura (48 bloques Evoformer, 4 bloques extra-MSA, 8 bloques estructurales) y difieren en el número de pasadas de tronco (4 en monómero, 21 en multimer) y en las salidas de confianza. No se dispone de datos de benchmarks comparativos ni de información verificable de modelos como ESMFold o OpenFold en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa con esos modelos.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo que publicó AlphaFold 2 (DeepMind) no escribió esta model card y que el repositorio oficial es google-deepmind/alphafold. Los pesos y resultados de esta variante no están validados por el artículo original.
- Trazabilidad de pesos: no se detalla si estos pesos derivan de los pesos originales de AlphaFold 2 o si se entrenaron de nuevo; tampoco hay métricas de validación en la model card.
- Licencia AGPL-3.0: es una licencia copyleft fuerte. Si se distribuye o se ofrece como servicio de red, puede obligar a liberar el código derivado; revísese con asesoramiento legal antes de usarlo en producción comercial.
- Idiomas y dominio: no se aplica la evaluación lingüística; no es un modelo de propósito general y no debe esperarse generación de texto ni razonamiento en lenguaje natural.
- Riesgo de alucinación estructural: como todo predictor de plegado, puede generar estructuras plausibles pero incorrectas; las puntuaciones de confianza (pLDDT/PAE/pTM) son imprescindibles para filtrar, y no se dispone de calibración verificada para esta variante.
- Contexto y longitudes no declaradas: no se especifica la longitud máxima de secuencia ni el tamaño máximo de MSA; secuencias largas pueden provocar fallos de memoria o degradación de precisión no documentada.
- Sin benchmarks ni pruebas de regresión publicadas: no hay evidencia independiente de que `model_2` reproduzca los resultados del modelo original.
- Poca adopción: 23 descargas y 0 likes; bajo esa base de usuarios es más probable encontrar incidencias sin resolver.
- No hay soporte declarado de cuantización ni de despliegues alternativos (GGUF, ONNX, TensorRT), lo que limita su uso en entornos de bajos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-model-2
- Variante monómero: https://huggingface.co/oteam/alphafold2
- Variante monómero con pTM/PAE: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Código de la implementación: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Repositorio oficial de AlphaFold 2: https://github.com/google-deepmind/alphafold
- Artículo AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Artículo AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Artículo de initial guess / de novo binder design: https://doi.org/10.1038/s41467-023-38328-5
