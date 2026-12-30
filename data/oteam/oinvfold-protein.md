# oteam/oinvfold-protein

## Resumen

OInvFold es un conjunto de modelos preentrenados para inverse folding de polímeros (proteínas, ADN y ARN) y asignación provisional de elementos atómicos de ligandos a partir de coordenadas fijas. Lo desarrolla el equipo OTeam/Valhalla Technology, en el marco del framework ODesign descrito en el preprint "ODesign: A World Model for Biomolecular Interaction Design" (arXiv:2510.22304), y forma parte del ecosistema de código abierto ofoldx. Esta ficha cubre la variante `oteam/oinvfold-protein`, orientada al diseño de secuencias de proteínas.

El modelo resuelve el problema inverso al plegamiento: dada una estructura 3D de backbone, predice la identidad de la secuencia de residuos que la soporta. Se implementa como un modelo de grafos geométricos con message passing SE(3)-equivariante, con 128 dimensiones ocultas, 12 bloques de encoder, 4 cabezas de atención y 32 átomos virtuales, lo que da un total aproximado de 8,37 millones de parámetros y un vocabulario de salida de 25 clases.

Su relevancia actual radica en que es la liberación oficial del módulo de inverse folding del framework ODesign, publicado bajo licencia AGPL-3.0 y disponible en Hugging Face con la librería ofoldx. Al ser un modelo compacto, cabe en GPU de consumo, lo que facilita su uso en pipelines de diseño computacional de proteínas y en investigación biomolecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos geométrica SE(3)-equivariante con message passing; encoder de 12 bloques y 4 cabezas de atención |
| Parametros totales | 8.374 M (metadatos Hub: 8.390.209) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre grafos de estructura, no sobre contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

OInvFold convierte coordenadas cartesianas globales en marcos de coordenadas locales específicos de la modalidad y los procesa con una red neuronal de grafos SE(3)-equivariante compartida, apoyada en marcos globales virtuales derivados de PCA. Para polímeros (proteínas, ADN y ARN) decodifica secuencias de forma autorregresiva, mientras que para ligandos realiza predicción paralela no autorregresiva de elementos y propiedades químicas. La variante de proteínas usa un tamaño oculto de 128, 12 bloques de encoder, 4 cabezas de atención, 32 átomos virtuales y 25 clases de salida.

El informe técnico de ODesign describe el corpus de entrenamiento a nivel de framework: estructuras cristalográficas de PDB determinadas experimentalmente y estructuras destiladas de AlphaFold2/OpenFold. Sin embargo, no especifica por separado los conjuntos de datos empleados para entrenar OInvFold. Tampoco se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de ajuste por preferencias, ni el número exacto de tokens o estructuras de entrenamiento. La model card se interrumpe en la descripción del procedimiento de entrenamiento, por lo que no hay más detalle.

## Capacidades

- Inverse folding de proteínas: predice la secuencia de residuos a partir de coordenadas fijas de backbone.
- Decodificación greedy y por beam search (`use_beam=True`, `num_beams` configurable), devolviendo candidatos ordenados por log-probabilidad.
- Procesamiento de estructuras en formato CIF mediante `ofoldx.io.read_structure`.
- Integración en pipeline de diseño (`ofoldx.pipeline("design", ...)`) con soporte nativo de la librería ofoldx.
- Capacidades análogas en las variantes hermanas para ADN y ARN (inverse folding de ácidos nucleicos) y para asignación de elementos atómicos de ligandos (variante ligando).
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio.
- No es un modelo multilingüe ni de generación de texto: no aplica la noción de idioma natural.

## Casos de uso

- Diseño de secuencias para estructuras backbone de proteínas: dado un backbone en CIF, el pipeline genera secuencias candidatas con su log-probabilidad para priorizar diseños plausibles en investigación estructural.
- Aumentación de datasets de plegamiento: uso de OInvFold para generar secuencias compatibles con estructuras de PDB, alimentando pipelines de entretenimiento o validación de modelos de predicción de estructura.
- Rediseño de sitios activos o regiones de superficie: fijando coordenadas y aplicando beam search para obtener varias propuestas y comparar log-probabilidades medias por candidato.
- Investigación en ingeniería de proteínas: cribado computacional de variantes secuenciales sobre backbones diseñados de novo antes de validación experimental.
- Componente de un flujo ODesign completo: al ser el módulo de inverse folding del framework ODesign, se integra con los demás módulos de interacción biomolecular (ácidos nucleicos y ligandos) en un mismo pipeline.
- Prototipado en GPU de consumo: al tener 8,37 M de parámetros y admitir decodificación con beam search, permite experimentación local en portátiles o estaciones con una sola GPU.
- Educación y demostración de inverse folding: la API de ofoldx permite ejemplos mínimos sobre estructuras CIF pequeñas, útil en docencia o en validación de pipelines bioinformáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de coste computacional de una pasada hacia delante sobre una entrada sintética pequeña: para la variante de ligando, 0,201 G FLOPs y 0,100 G MACs; para la variante de polímero, estos valores no están reportados. No hay datos de MMLU, HumanEval, GSM8K ni métricas específicas de inverse folding (como perplejidad o tasa de recuperación de secuencia) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 8,37 M de parámetros en safetensors, el peso en FP32 ronda los 33 MB y en FP16 los 17 MB; no se dispone de cifras oficiales de VRAM ni de tipos de cuantización soportados.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU moderna con unos pocos GB de VRAM es suficiente, incluidas A100, H100, RTX 4090, RTX 3090 o GPUs de gama media.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo actual; la model card no lo confirma explícitamente.
- Opciones de despliegue: la vía documentada es la librería ofoldx (`pip install ofoldx`), con pipelines `ofoldx.pipeline("design", ...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La única métrica computacional publicada es el coste por pasada de la variante de ligando (0,201 G FLOPs, 0,100 G MACs).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/oinvfold-protein | Inverse folding de proteínas (GNN SE(3)) | 8,37 M | Estructura CIF (grafo) | AGPL-3.0 | Hugging Face + ofoldx |
| oteam/oinvfold-dna | Inverse folding de ADN | no disponible | Estructura CIF (grafo) | AGPL-3.0 | Hugging Face + ofoldx |
| oteam/oinvfold-rna | Inverse folding de ARN | no disponible | Estructura CIF (grafo) | AGPL-3.0 | Hugging Face + ofoldx |
| oteam/oinvfold-ligand | Asignación de elementos de ligandos | 6,43 M | Estructura CIF (grafo) | AGPL-3.0 | Hugging Face + ofoldx |

No se dispone en la información proporcionada de modelos comparables externos a la familia OInvFold (por ejemplo, otros modelos de inverse folding de proteínas publicados), por lo que no se ofrece comparación con terceros.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código derivado; conviene revisar las implicaciones para uso comercial o integración en productos propietarios.
- Modelo biológico y no lingüístico: no genera texto, no soporta tool calling ni agentes, y no aplica la noción de contexto conversacional.
- Asignación provisional en ligandos: la variante de ligando produce asignaciones elementales sin topología de enlaces, carga formal ni identidad canónica de componente; esos aspectos quedan sin resolver.
- Datos de entrenamiento no desglosados: el informe técnico no especifica los conjuntos usados para entrenar OInvFold en particular, lo que dificulta evaluar sesgos del corpus.
- Riesgo de alucinación estructural: como modelo generativo de secuencias, puede proponer secuencias con alta probabilidad pero no necesariamente plegables ni funcionales para el backbone dado; requiere validación posterior.
- Sin métricas de rendimiento publicadas: no hay benchmarks de precisión de inverse folding ni de tasa de acierto en la información disponible.
- Repositorio pequeño: 28 descargas y 0 likes en Hugging Face; uso reducido en la comunidad y validación externa escasa.
- La model card original aparecía truncada en el procedimiento de entrenamiento, lo que limita la reproducibilidad documentada.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/oinvfold-protein
- Variante ADN: https://huggingface.co/oteam/oinvfold-dna
- Variante ARN: https://huggingface.co/oteam/oinvfold-rna
- Variante ligando: https://huggingface.co/oteam/oinvfold-ligand
- Paper: https://arxiv.org/abs/2510.22304
- Repositorio original (ODesign): https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Código ofoldx.models.oinvfold: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/oinvfold
- Librería ofoldx: https://ofoldx.valtech.ai/
