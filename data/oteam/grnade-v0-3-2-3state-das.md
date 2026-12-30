# oteam/grnade-v0.3.2-3state-das

## Resumen

gRNAde es un modelo de aprendizaje profundo geométrico para el diseño inverso de ARN (RNA inverse folding): dada una o varias conformaciones 3D de un esqueleto de ARN, predice la secuencia de nucleótidos compatible con esa estructura. El modelo original lo desarrolla el equipo de Chaitanya K. Joshi y colaboradores; la versión publicada aquí es una implementación no oficial mantenida por el equipo de OFoldX (OTeam-AI4S) bajo el identificador `oteam/grnade-v0.3.2-3state-das`.

Arquitecta el problema con un codificador GVP (geometric-vector perceptron) de 4 bloques y un decodificador autorregresivo de nucleótidos de 4 bloques, con 2,157 millones de parámetros. La variante v0.3.2 sustituye las aristas explícitas de pares de bases por vecinos más cercanos 3D con codificaciones posicionales de distancia y desplazamiento de esqueleto, y la etiqueta `3state` indica que condiciona el diseño sobre tres conformaciones alineadas de la misma molécula.

Es relevante porque el diseño inverso de ARN permite generar secuencias estables y funcionales para estructuras dadas, con aplicación directa en biología sintética, diseño de ribozimas, aptámeros y ARN terapéutico, y este release ofrece variantes multi-estado (1, 2, 3 y 5 conformaciones) para diseñar moléculas que adopten varios estados conformacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador GVP (geometric-vector perceptron) multi-conformacion con decodificador autorregresivo de nucleotidos |
| Parametros totales | 2,157 millones (2.157 M segun metadatos del Hub y model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la model card no especifica longitud de secuencia maxima |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo biologico; no procesa lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de gRNAde: un codificador geométrico de vectores (GVP) de 4 bloques que procesa representaciones de tres beads por nucleótido (P, C4' y N1/N9 del esqueleto) y combina una o varias conformaciones alineadas mediante的平均/atención antes de que el decodificador autorregresivo de 4 bloques genere la secuencia nucleótido a nucleótido. La variante v1 construía el grafo con aristas de orden 1D de esqueleto, aristas de pares de bases y pseudoknots en 2D y aristas espaciales 3D opcionales; v0.3.2 utiliza vecinos más cercanos 3D con codificaciones posicionales de distancia y desplazamiento de esqueleto, sin aristas explícitas de pares de bases. El tamaño de nodo es 128 escalares / 16 vectoriales, y el de arista 64 / 4.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o refuerzo) no están publicados en la información disponible. Sí figura el paper original (arXiv 2305.14749) y un preprint bioRxiv de 2025 sobre diseño generativo de estructura y función de ARN con gRNAde. Esta versión de OFoldX menciona un cálculo de 0,009006 GFLOPs y 0,004482 GMACs para una entrada sintética pequeña con la arquitectura por defecto.

## Capacidades

- Diseño inverso de secuencias de ARN a partir de estructuras 3D de esqueleto (full-atom backbone en tres beads).
- Condicionamiento sobre múltiples conformaciones alineadas de la misma molécula (esta variante usa 3 estados), con la primera como objetivo de diseño y las posteriores como contexto estructural.
- Generación de múltiples candidatos estocásticos con control de temperatura (`num_candidates`, `temperature`).
- Evaluación de las secuencias generadas con puntuaciones nombradas por candidato.
- Entrada de estructura en formato CIF/mmCIF y restricción mediante estructura secundaria en notación dot-bracket.
- Selección de cadena mediante `instance_id` en estructuras con varias instancias de ARN.
- No dispone de capacidades de texto, visión, tool calling, agentes, razonamiento lingüístico ni multilingüismo: es un modelo biológico de un solo propósito.

## Casos de uso

- Diseño de ribozimas y aptámeros: dado el esqueleto 3D de una estructura catalítica o de unión, el modelo genera secuencias de ARN compatibles que pueden cribarse experimentalmente; la variante de tres estados permite exigir que la molécula adopte el estado activo bajo condiciones distintas.
- Ingeniería de ARN con cambio conformacional (riboswitches): la condición multi-estado (3 conformaciones) está pensada para diseñar secuencias que mantengan un equilibrio entre estado abierto y cerrado, algo que un modelo de un solo estado no puede codificar explícitamente.
- Diseño de ARN para terapia génica y vacunas de ARN: el modelo permite optimizar secuencias con estructura secundaria y terciaria restringidas, lo que resulta útil para mejorar la estabilidad y la eficacia de traducción en constructos de ARNm.
- Molecule screening computacional: generando múltiples candidatos a distintas temperaturas (`temperature=0.2` a valores mayores) es posible construir una biblioteca priorizada para su posterior validación in vitro, reduciendo el número de síntesis necesarias.
- Integración en pipelines de biología estructurada: la pipeline `design` de `ofoldx` acepta directamente ficheros CIF, de modo que el modelo encaja en flujos existentes de predicción de estructura (por ejemplo, tras AlphaFold o RoseTTAFold) para pasar de estructura a secuencia.
- Rediseño de interfaces de ARN-proteína: partiendo de complejos experimentales, el modelo puede regenerar la secuencia del ARN preservando la geometría de la interfaz, útil en el rediseño de interacciones específicas.
- Análisis de degeneración secuencial: dado que el decodificador es autorregresivo y estocástico, el modelo sirve para estudiar qué posiciones admiten más variabilidad en una estructura dada, aportando información para análisis de mutantes de ARN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 2,157 millones de parámetros, en FP32 rondaría los 8,6 GB solo de pesos; en FP16/BF16 unos 4,3 GB. Al no documentarse cuantizaciones, el rango realista de inferencia es de 4 a 9 GB según precisión.
- GPU recomendadas: cualquier GPU con 8-16 GB de VRAM es suficiente, como RTX 3090, RTX 4090, L4 o A10G. En A100/H100 el modelo quedaría sobredimensionado en memoria, pero se aprovecharía el throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante y GPUs con al menos 8 GB en FP16.
- Opciones de despliegue: la librería `ofoldx` (instalable con `pip install ofoldx`) es la vía oficial de uso; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El cálculo publicado de 0,009 GFLOPs y 0,004 GMACs corresponde a una entrada sintética pequeña y no permite extrapolar a estructuras reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (secuencia) | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gRNAde v0.3.2 3state (este) | 2,157 M | No disponible | GVP multi-conformacion + decodificador autorregresivo | AGPL-3.0 | Hugging Face (`oteam/grnade-v0.3.2-3state-das`) |
| gRNAde v1 | 2,157 M | No disponible | GVP con aristas 1D/2D/3D + decodificador autorregresivo | AGPL-3.0 | Hugging Face (`oteam/grnade`) y repo `chaitjo/geometric-rna-design` |
| gRNAde v0.3.2 1state | 2,157 M | No disponible | Misma arquitectura, una sola conformacion | AGPL-3.0 | Hugging Face (`oteam/grnade-v0.3.2-1state-all` / `-das` / `-multi`) |

No hay en la información disponible datos de rendimiento numérico para comparar estos modelos contra otros enfoques de diseño inverso de ARN (por ejemplo, RNAinverse o métodos basados en grafos o energía). La comparación se limita a la arquitectura y la licencia.

## Limitaciones y advertencias

- Implementación no oficial: la model card aclara explícitamente que el equipo original de gRNAde no escribió esta card y que solo el repositorio `chaitjo/geometric-rna-design` es el oficial. Conviene validar las métricas antes de usarla en producción.
- Licencia AGPL-3.0: es copyleft con obligaciones de compartición de código fuente en servicios en red. Un uso comercial o SaaS exige revisar el cumplimiento legal.
- Riesgo de alucinación biológica: como generador estocástico de secuencias, puede proponer secuencias que cumplen la forma pero no la función; el diseño debe acompañarse siempre de validación experimental o de filtros energéticos.
- Alcance limitado a ARN: no maneja ADN, proteínas ni otras modalidades, ni texto natural.
- Multiconformación: las conformaciones de entrada deben corresponder a la misma secuencia y estar alineadas; el incumplimiento no está documentado como error detectado por la librería.
- Longitud máxima de secuencia no documentada: no hay cifra de contexto ni límite explícito para cadenas largas.
- Idiomas: no aplica; no existe soporte lingüístico ni de texto.
- Datos de sesgo no disponibles: la model card no incluye análisis de sesgo ni de cobertura del espacio conformacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-3state-das
- Variante v1: https://huggingface.co/oteam/grnade
- Variante v1 con ODesign: https://huggingface.co/oteam/grnade-odesign
- Variante 1state all: https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Variante 1state das: https://huggingface.co/oteam/grnade-v0.3.2-1state-das
- Variante 1state multi: https://huggingface.co/oteam/grnade-v0.3.2-1state-multi
- Variante 2state all: https://huggingface.co/oteam/grnade-v0.3.2-2state-all
- Variante 3state all: https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Variante 3state multi: https://huggingface.co/oteam/grnade-v0.3.2-3state-multi
- Variante 5state all: https://huggingface.co/oteam/grnade-v0.3.2-5state-all
- Variante 5state das: https://huggingface.co/oteam/grnade-v0.3.2-5state-das
- Variante 5state multi: https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Paper original (arXiv 2305.14749): https://arxiv.org/abs/2305.14749
- Preprint bioRxiv 2025: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Libreria OFoldX: https://ofoldx.valtech.ai/
