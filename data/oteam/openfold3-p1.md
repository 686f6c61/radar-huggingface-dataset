# oteam/openfold3-p1

## Resumen

OpenFold3-p1 es una implementación no oficial de OpenFold3 publicada por el equipo OFoldX (oteam) en Hugging Face. Se trata de un modelo de predicción de estructura biomolecular a nivel de todos los átomos (all-atom) que abarca proteínas, ácidos nucleicos (RNA y DNA), moléculas pequeñas y sus complejos, con soporte para cadenas no canónicas y plantillas estructurales. El modelo sigue la estela de AlphaFold 3 y resuelve el problema de predecir coordenadas atómicas, distancias de pares y métricas de confianza (pLDDT, PAE, PDE, pTM, ipTM) a partir de secuencias y contextos moleculares.

Arquitectónicamente es un predictor basado en Pairformer con tronco de reciclado condicionado por MSA, embeddings de plantillas, difusión de coordenadas y cabezas de distograma y confianza. Cuenta con 368,4 millones de parámetros y se distribuye en formato safetensors bajo la librería `ofoldx`. Esta variante concreta corresponde a los parámetros legacy de OpenFold3-preview (`of3_ft3_v1.pt`), entrenada durante 78.000 pasos.

Su relevancia radica en que ofrece una alternativa abierta y reproducible para investigación estructural, aunque conviene señalar que se trata de una implementación no oficial: el equipo original de OpenFold3 no ha redactado esta model card. La licencia AGPL-3.0 condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con tronco MSA-conditioned, bloques de plantilla, difusión de coordenadas y cabezas de distograma/confianza |
| Parametros totales | 368.433.022 (368,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo estructural, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de estructura biomolecular, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Tamano del repositorio | 1,5 GB |
| Pasos de entrenamiento (variante p1) | 78.000 |

## Arquitectura y entrenamiento

OpenFold3 combina embeddings de átomos y tokens con un tronco Pairformer que se recicla condicionado por MSA, embeddings de plantillas estructurales para cadenas proteicas, un generador de coordenadas basado en difusión y cabezas que producen distograma y métricas de confianza. La salida incluye coordenadas atómicas, distancias de pares, pLDDT, PAE, PDE, pTM e ipTM. Los bloques del tronco, el número de etapas MSA, los bloques de plantilla, los bloques del denoiser, el tamaño de representaciones single/pair (384 y 128), los pases del tronco (4) y los pasos de muestreo (200) se detallan en la especificación del modelo.

El entrenamiento se realiza con objetivos de difusión, distograma y confianza sobre estructuras biomoleculares del PDB junto con datasets de autodestilación de monómeros y RNA (MGnify 2025_03 y Rfam v15.1). La receta de preview2 sigue el protocolo suplementario de AlphaFold 3 (131.500 pasos iniciales a 384 tokens, 8.000 pasos a 640 tokens y 15.500 a 768 tokens) sobre 256 NVIDIA H100 con precisión mixta bf16. La variante p1 aquí descrita corresponde a parámetros legacy de preview entrenados 78.000 pasos; la receta OpenBind-0 (otra variante del mismo repo OFoldX) entrena 174.000 pasos con corte de junio de 2025 y normalización de capa actualizada en el diffusion-transformer.

## Capacidades

- Predicción de estructura all-atom de proteínas, RNA, DNA y moléculas pequeñas, así como de sus complejos.
- Soporte para cadenas de aminoácidos y nucleótidos no canónicas.
- Plantillas estructurales para cadenas proteicas.
- Predicción de coordenadas atómicas y distograma de pares.
- Métricas de confianza por residuo y por pares: pLDDT, PAE, PDE, pTM e ipTM.
- Generación por difusión de coordenadas con control de semilla (`seed`).
- Integración con pools MSA (`msa=`) y plantillas (`templates=`).
- No es un modelo de lenguaje: no se aplican generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Predicción de estructura de proteínas monoméricas: se alimenta la secuencia (y opcionalmente un MSA) al pipeline `fold` para obtener coordenadas atómicas y métricas de confianza por residuo, útil en validación previa a trabajos de modelado molecular.
- Modelado de complejos proteína-proteína: dado un fichero CIF con múltiples cadenas, el modelo predice la estructura del complejo y sus interfaces, empleando las métricas PAE e ipTM para priorizar candidatos de interacción.
- Predicción de interacciones proteína-ligando: al incorporar moléculas pequeñas en la entrada, permite generar hipótesis de bolsas de unión y poses para cribado virtual preliminar.
- Modelado de ácidos nucleicos y complejos proteína-DNA/RNA: soporta cadenas de DNA y RNA eucariótico y no canónico, adecuado para estudiar sitios de unión y complejos nucleoproteicos.
- Cribado estructural en pipelines de investigación: la generación con semilla y el reciclado del tronco permiten integrar el modelo en flujos de generación de candidatos y evaluación con pLDDT/pTM en entornos HPC.
- Análisis comparativo con plantillas: para objetivo con estructura homóloga conocida, la inclusión de plantillas mejora la precisión y sirve para validar experimentos (cristalografía, crio-EM) frente a predicciones.
- Priorización de variantes y estudios de mutagénesis: ejecutando predicciones con secuencias mutadas se puede analizar el impacto estructural y usar las métricas de confianza como indicador comparativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 368,4 millones de parámetros y un repo de 1,5 GB en safetensors, se espera que la inferencia full-precision requiera del orden de varios GB de memoria, pero no hay cifras oficiales.
- GPU recomendadas: el entrenamiento se realizó sobre 256 NVIDIA H100 con bf16 mixto; se recomiendan H100 y A100 para uso de producción o predicciones con entradas grandes. Las RTX 4090 podrían ejecutar inferencias de complejos pequeños, aunque no hay datos confirmados.
- Cabida en GPU de consumo: no confirmada en la información disponible; plausible en tarjetas con suficiente VRAM para entradas de tamaño moderado.
- Opciones de despliegue: la librería nativa `ofoldx` (pip install ofoldx) con el pipeline `ofoldx.pipeline("fold", model="oteam/openfold3")`. No se documentan integraciones en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Se detallan 200 pasos de muestreo de difusión y 4 pases del tronco, que condicionan el coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / especificidad | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFold3-p1 (este modelo) | 368,4 M | Predicción estructural all-atom; sin ventana textual; soporta proteínas, RNA, DNA, moléculas pequeñas y complejos | Benchmarks no disponibles | AGPL-3.0 | Hugging Face (oteam/openfold3-p1), librería ofoldx |
| oteam/openfold3 (OpenBind-0) | 368,297 M segun especificacion | Misma arquitectura; entrenado 174.000 pasos con corte junio 2025 | Benchmarks no disponibles | AGPL-3.0 (según repo) | Hugging Face |
| oteam/openfold3-p2-155k | 368,3 M (variante de la misma arquitectura) | OpenFold3-preview2, 155.000 pasos | Benchmarks no disponibles | AGPL-3.0 (según repo) | Hugging Face |
| AlphaFold 3 (DeepMind) | No disponible | Predicción all-atom; referencia cerrada | Datos publicados en Nature (2024) no comparables directamente aquí | No disponible en la información | No disponible como pesos abiertos en la información |

## Limitaciones y advertencias

- Implementación no oficial: el equipo de OpenFold3 no ha redactado esta model card; el repositorio oficial es aqlaboratory/openfold-3 y conviene verificar fidelidad de resultados frente al mismo.
- Benchmarks ausentes: no hay tablas comparativas oficiales en la información disponible, por lo que el rendimiento real frente a AlphaFold 3 u otras variantes no está verificado aquí.
- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere revisión legal y, en muchos casos, liberar el código derivado.
- Sesgos y errores específicos no documentados: no se detallan sesgos conocidos ni tasas de alucinación en predicciones estructurales.
- Variante legacy: p1 corresponde a OpenFold3-preview con 78.000 pasos; variantes posteriores como OpenBind-0 (174.000 pasos) o p2-155k pueden ofrecer mejor precisión. Se recomienda evaluar antes de producción.
- Dependencias: requiere la librería `ofoldx` y sus dependencias; no es un modelo de lenguaje ni soporta tareas de texto.
- Restricciones de contexto e idioma no aplicables; las limitaciones son de tamaño de entrada y precisión estructural, no detalladas aquí.
- Fechas de corte del entrenamiento: preview2 usa corte de septiembre de 2021; la variante aquí descrita (legacy) no especifica corte en la información disponible.
- Sin cuantizaciones oficiales ni despliegues estándar (GGUF/Ollama): la integración y optimización de inferencia quedan a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/openfold3-p1
- Codigo OFoldX (modelo): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/openfold3
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Repositorio oficial OpenFold3: https://github.com/aqlaboratory/openfold-3
- Paper OpenFold3-preview2: https://portal.openfold.omsf.io/reports/of3p2_technical_report.pdf
- Anuncio OpenBind-0: https://openbind.uk/news/blog-openbind-0-advancing-open-molecular-structure-prediction/
- Variante oteam/openfold3: https://huggingface.co/oteam/openfold3
- Variante oteam/openfold3-p2-155k: https://huggingface.co/oteam/openfold3-p2-155k
- Variante oteam/openfold3-p2-145k: https://huggingface.co/oteam/openfold3-p2-145k
- PDB: https://www.rcsb.org/
- AlphaFold 3 (Nature, 2024): https://doi.org/10.1038/s41586-024-07487-w
