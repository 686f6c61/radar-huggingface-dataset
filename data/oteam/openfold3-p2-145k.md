# oteam/openfold3-p2-145k

## Resumen
OpenFold3-p2-145k es un checkpoint intermedio de OpenFold3-preview2, un modelo de prediccion de estructura biomolecular all-atom distribuido por el equipo OFoldX (OTEAM-AI4S) como implementacion no oficial de OpenFold3. Predice coordenadas atomicas de proteinas (incluidas cadenas no canonicas), ARN, ADN, moleculas pequenas y sus complejos, junto con metricas de confianza como pLDDT, PAE, PDE, pTM e ipTM. Es relevante porque replica en abierto el enfoque de difusion de AlphaFold 3 con pesos descargables y una libreria de inferencia propia, ofreciendo una alternativa reproducible frente a modelos cerrados de prediccion de complejos.

El checkpoint corresponde a un paso temprano dentro de la familia preview2: 145.000 pasos de entrenamiento, situandose entre el modelo legacy de preview1 (78.000 pasos) y el modelo p2-155k. Se distribuye en formato safetensors con 368,4 millones de parametros y un repositorio de 1,5 GB. La model card advierte explicitamente de que no ha sido escrita por el equipo original de OpenFold3, sino por OFoldX, y de que el modelo depende de la libreria `ofoldx` (libreria `ofoldx`, pipeline `other`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con tronco MSA-conditioned, embeddings de plantilla y difusion de coordenadas (denoiser de 24 bloques) |
| Parametros totales | 368,4 M (368.433.022 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como tokens de texto; entrenado con hasta 768 tokens estructurales (secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje; la model card indica idiomas no disponibles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Detalles adicionales de la arquitectura (variant OpenBind-0 de referencia en la misma model card, del que se hereda el esquema): 48 bloques Pairformer, 4 etapas de MSA, 2 bloques de plantilla, 24 bloques de denoiser, single size 384, pair size 128, 4 pasadas de tronco y 200 pasos de muestreo; 1.360 GFLOPs y 678 GMACs por forward sobre la entrada sintetica pequena de ejemplo.

## Arquitectura y entrenamiento
OpenFold3 combina embeddings de atomos y de tokens con un tronco Pairformer condicionado por MSA y reciclado, embeddings de plantilla estructural para cadenas proteicas, un denoiser de difusion para generar coordenadas atomicas y cabezas de distograma y confianza. El pipeline produce coordenadas junto con pLDDT, PAE, PDE, pTM e ipTM, y admite como entrada cadenas proteicas estandar y no canonicas, ARN, ADN, moleculas pequenas y complejos, ademas de pools de MSA y plantillas alineadas.

El entrenamiento sigue la receta complementaria de AlphaFold 3: 131.500 pasos iniciales a 384 tokens, 8.000 pasos a 640 tokens y 15.500 pasos a 768 tokens, sobre 256 GPU NVIDIA H100 con precision mixta bf16. Los datos provienen del PDB junto con conjuntos de autodestilacion de monomeros y ARN (MGnify 2025_03 y Rfam v15.1), con fecha de corte del 30 de septiembre de 2021 para la receta preview2. El modelo p2-145k corresponde a los parametros tempranos de preview2 (`of3-p2-145k.pt`); la variante OpenBind-0 (174.000 pasos, corte de junio de 2025) anade normalizacion de capa por pares en el diffusion-transformer.

## Capacidades
- Prediccion de estructura all-atom de proteinas, ARN, ADN y moleculas pequenas, incluidas cadenas no canonicas.
- Prediccion de complejos biomoleculares (proteinas con ligandos y acidos nucleicos).
- Salidas de confianza: pLDDT, PAE, PDE, pTM e ipTM por muestra.
- Generacion de multiples muestras ordenadas por muestreo,y por tanto jerarquia de estructuras candidatas.
- Soporte de plantillas estructurales para cadenas proteicas (`templates=`) y de pools de MSA (`msa=`).
- Capacidad de condicionar la inferencia con semilla (`seed=`) para reproducibilidad.
- No es un modelo de lenguaje: no admite generacion de texto ni de codigo, ni tool calling ni agentes.

## Casos de uso
- Modelado de homo- y heterocomplejos proteicos: usar el modelo para predecir la interfaz de dos o mas cadenas y filtrar candidatos por ipTM y PAE antes de validacion experimental.
- Prediccion de uniones proteina-ligando: introducir la proteina y el ligando en un mismo complejo (`read_structure("input.cif")`) para priorizar compuestos en cribado virtual con la salida de distograma y pLDDT.
- Anotacion de variantes: predecir la estructura de un alelo mutado y comparar coordenadas y metricas de confianza con la forma silvestre para priorizar variantes en estudios de proteina patologica.
- Modelado de complejos proteina-ARN o proteina-ADN: aprovechar el soporte nativo de acidos nucleicos para cribar estructuras de reguladores sobre sus secuencias diana.
- Prediccion de estructuras de ARN: usar la autodestilacion de Rfam implicita en el entrenamiento para generar modelos de ARN con metricas pTM que guien diseno de sondas o diseno experimental.
- Generacion de plantillas para pipelines de diseno iterativo: produccir estructuras candidatas y su confianza que alimenten un bucle de diseno in silico de proteinas o peptidos.
- Evaluacion comparativa interna en un laboratorio de biologia computacional: usar el checkpoint 145k como referencia frente a 155k y OpenBind-0 para medir el efecto de pasos adicionales de entrenamiento sobre pLDDT y PDE en un conjunto de validacion propio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 368,4 M de parametros en bf16 el peso ocupa aproximadamente 0,74 GB, pero la memoria real de inferencia depende de la longitud de la cadena, el MSA, las plantillas y los 200 pasos de muestreo de la variante OpenBind-0 (los pasos de muestreo de p2-145k no estan especificados).
- GPU recomendadas: NVIDIA H100 (usada para entrenamiento, 256 unidades en bf16); A100 como alternativa razonable para inferencia de cadenas largas.
- Cabe en GPU consumer: muy probablemente en RTX 4090 (24 GB), aunque no hay datos publicados de consumo de memoria para la entrada de ejemplo.
- Opciones de despliegue: la libreria oficial del modelo es `ofoldx` (`pip install ofoldx`), con pipeline `ofoldx.pipeline("fold", model="oteam/openfold3")`; no se dispone de informacion de soporte en vLLM, llama.cpp, Ollama o TGI (no aplica, por no ser un modelo autoregresivo de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| oteam/openfold3-p2-145k | 368,4 M | proteinas, ARN, ADN, ligandos, complejos | AGPL-3.0 | Hugging Face, safetensors, `ofoldx` | Checkpoint temprano de preview2 (145.000 pasos) |
| oteam/openfold3-p2-155k | 368 M (variant OpenBind-0) | proteinas, ARN, ADN, ligandos, complejos | AGPL-3.0 | Hugging Face, safetensors, `ofoldx` | Misma arquitectura, 155.000 pasos |
| oteam/openfold3 (OpenBind-0) | 368,3 M | proteinas, ARN, ADN, ligandos, complejos | AGPL-3.0 | Hugging Face, safetensors, `ofoldx` | 174.000 pasos, corte junio 2025, normalizacion de capa por pares en el diffusion-transformer |
| oteam/openfold3-p1 | no disponible | no disponible | AGPL-3.0 | Hugging Face | Modelo legacy preview1 (`of3_ft3_v1.pt`), 78.000 pasos |

No se dispone de datos de benchmarks comparativos para establecer una comparativa de rendimiento frente a AlphaFold 3 u otras alternativas.

## Limitaciones y advertencias
- Implementacion no oficial: la model card advierte de que la escribio OFoldX y no el equipo original de OpenFold3; puede haber desviaciones respecto a la implementacioon de referencia.
- Riesgo de alucinacion estructural: como todo modelo de prediccion de estructura, puede generar conformaciones plausibles pero incorrectas; las metricas pLDDT, PAE, PDE, pTM e ipTM son la unica senal de confianza y deben interpretarse siempre.
- Corte de datos: la receta preview2 usa datos del PDB hasta el 30 de septiembre de 2021, por lo que puede tener sesgo hacia estructuras antiguas y no haber visto plegados recientes.
- Plantillas: solo se soportan plantillas estructurales para cadenas proteicas; no hay plantillas para acidos nucleicos ni ligandos.
- Licencia AGPL-3.0: impone obligaciones de copyleft que afectan al uso comercial y a la redistribucion de derivados; conviene evaluar antes de uso industrial.
- Checkpoint intermedio: 145.000 pasos lo situa antes de p2-155k y de OpenBind-0; en igualdad de condiciones y sin validacion propia, es preferible partir de las variantes mas entrenadas.
- Dependencia estricta de la libreria `ofoldx` y del formato de entrada CIF; no hay informacion de cuantizaciones ni de despliegue en runtimes de inferencia estandar.
- Idiomas: no aplica como modelo de lenguaje, pero la model card no documenta ningun requisito linguistico ni de texto.

## Enlaces
- Hugging Face: https://huggingface.co/oteam/openfold3-p2-145k
- Variante p2-155k: https://huggingface.co/oteam/openfold3-p2-155k
- Variante OpenBind-0: https://huggingface.co/oteam/openfold3
- Variante preview1 (legacy): https://huggingface.co/oteam/openfold3-p1
- Codigo de la libreria: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/openfold3
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Repositorio oficial OpenFold3: https://github.com/aqlaboratory/openfold-3
- Informe tecnico OpenFold3-preview2: https://portal.openfold.omsf.io/reports/of3p2_technical_report.pdf
- Anuncio de OpenBind-0: https://openbind.uk/news/blog-openbind-0-advancing-open-molecular-structure-prediction/
- Documentacion de la libreria: https://ofoldx.valtech.ai/
- Paper de referencia (AlphaFold 3, Abramson et al. 2024): https://doi.org/10.1038/s41586-024-07487-w
- Zenodo de OpenFold3-preview: https://doi.org/10.5281/zenodo.17485509
