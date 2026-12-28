# oteam/openfold3-p2-155k

## Resumen

OpenFold3-preview2-155k (identificador `oteam/openfold3-p2-155k`) es una implementación no oficial de OpenFold3, un modelo de predicción de estructura biomolecular a nivel de todos los átomos (all-atom) para proteínas, ácidos nucleicos, moléculas pequeñas y sus complejos. Lo publica el equipo OFoldX dentro del proyecto OTeam-AI4S, pero el modelo original y su receta de entrenamiento proceden de The OpenFold3 Team (repositorio `aqlaboratory/openfold-3`).

El modelo combina embeddings de átomos y tokens con un tronco Pairformer condicionado por MSA y reciclado, embeddings de plantillas estructurales, un módulo de difusión de coordenadas y cabezas de distograma y confianza. Predice coordenadas atómicas, distancias por pares y métricas de confianza como pLDDT, PAE, PDE, pTM e ipTM. Es relevante porque ofrece una alternativa abierta (licencia AGPL-3.0) a AlphaFold 3 para plegado de complejos biomoleculares, con pesos en safetensors de 368,43 millones de parámetros y un repositorio de 1,5 GB.

Esta variante concreta corresponde a los parámetros de OpenFold3-preview2 entrenados durante 155.000 pasos (fichero `of3-p2-155k.pt`), dentro de una familia que incluye OpenBind-0 (174.000 pasos, corte de datos en junio de 2025), preview2-145k y la variante legacy preview1 (78.000 pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con difusion de coordenadas y cabezas de distograma y confianza |
| Parametros totales | 368.433.022 (368,43 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con fases de 384, 640 y 768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (fichero original `of3-p2-155k.pt`) |

Datos adicionales de la especificacion del autor: 48 bloques Pairformer, 4 etapas de MSA, 2 bloques de plantilla, 24 bloques de denoiser, tamaño single 384, tamaño pair 128, 4 pasadas de tronco y 200 pasos de muestreo. La estimacion de FLOPs es de 1.360 G y la de MACs de 0.678 G para una pasada simple con la entrada sintetica por defecto de la API.

## Arquitectura y entrenamiento

El modelo sigue el esquema de AlphaFold 3: embeddings de átomos y tokens, un tronco Pairformer condicionado por MSA con reciclado (4 pasadas), embeddings de plantillas estructurales para cadenas de proteína, un módulo de difusión de coordenadas con 24 bloques de denoiser y 200 pasos de muestreo, y cabezas de distograma y confianza que devuelven pLDDT, PAE, PDE, pTM e ipTM. Admite cadenas de proteína estándar y no canónica, ARN, ADN, moléculas pequeñas y complejos entre ellos.

El entrenamiento usa estructuras del PDB junto con datasets de autodestilación de monómeros y de ARN (MGnify 2025_03 y Rfam v15.1). La receta de preview2 sigue el entrenamiento suplementario de AlphaFold 3: 131.500 pasos iniciales a 384 tokens, 8.000 pasos a 640 tokens y 15.500 pasos a 768 tokens, ejecutados sobre 256 GPU NVIDIA H100 con precisión mixta bf16. El modelo se entrenó con objetivos de difusión, distograma y confianza. La receta de preview2 aplica un corte de datos del 30 de septiembre de 2021.

## Capacidades

- Predicción de estructura all-atom de proteínas, ARN, ADN, moléculas pequeñas y complejos multiméricos.
- Soporte de cadenas proteicas estándar y no canónicas.
- Uso de plantillas estructurales para cadenas de proteína.
- Integración de pools de MSA externos mediante el argumento `msa=` y de plantillas alineadas mediante `templates=`.
- Salida de coordenadas atómicas, distancias por pares y métricas de confianza: pLDDT, PAE, PDE, pTM e ipTM.
- Muestreo estocástico con semilla (`seed`) que devuelve estructuras en orden de muestreo junto con sus valores de confianza.
- No dispone de generación de texto, tool calling, capacidades multilingües ni modo de razonamiento: es un modelo especializado de plegado estructural.

## Casos de uso

- Diseño de fármacos basado en estructura: predecir el complejo entre una proteína diana y una molécula pequeña candidata para priorizar compuestos antes de ensayos experimentales, aprovechando la predicción all-atom y las métricas de confianza (pTM e ipTM) como filtro.
- Biología estructural de complejos proteína-ARN o proteína-ADN: modelar interacciones de ácidos nucleicos que las herramientas limitadas a proteínas no cubren, con pLDDT y PAE para evaluar fiabilidad por residuo.
- Anotación de proteínas no canónicas: predecir la estructura de cadenas con residuos modificados o no estándar en estudios de modificaciones postraduccionales o ingeniería de proteínas.
- Validación de modelos previos: usar PAE y PDE para detectar dominios mal plegados en estructuras experimentales o modelos generados por otros métodos y decidir qué regiones requieren reanálisis.
- Predicción de interfaces en estudios de interacción macromolecular: estimar ipTM para clasificar pares de cadenas con probabilidad de formar complejo estable antes de experimentos de co-inmunoprecipitación o cristalografía.
- Pipeline de descubrimiento de anticuerpos: modelar complejos antígeno-anticuerpo con plantillas estructurales para priorizar clones candidatos.
- Investigación académica en métodos de difusión para biología: servir como referencia reproducible de la receta AlphaFold 3 con pesos abiertos y código del proyecto OFoldX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los 368,43 M de parámetros implican unos 0,74 GB en fp16 y unos 1,47 GB en fp32 solo para pesos, sin contar MSA, tronco y pasos de difusión (200 pasos de muestreo).
- GPU recomendadas: no disponibles. El entrenamiento se realizó con 256 NVIDIA H100.
- Encaje en GPU de consumo: no confirmado; por tamaño de pesos podría caber en tarjetas con 8 GB o más en fp16, pero el coste de la inferencia con 200 pasos de difusión y reciclado del tronco no está documentado.
- Opciones de despliegue: la librería `ofoldx` mediante `pip install ofoldx` y la API `ofoldx.pipeline("fold", model="oteam/openfold3")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openfold3-p2-155k | 368,43 M | no disponible | sin benchmarks publicados | AGPL-3.0 | Hugging Face y libreria ofoldx |
| oteam/openfold3 (OpenBind-0) | 368,297 M | no disponible | sin benchmarks publicados; 174.000 pasos y corte de junio de 2025 | AGPL-3.0 | Hugging Face |
| oteam/openfold3-p2-145k | no disponible | no disponible | sin benchmarks publicados | AGPL-3.0 | Hugging Face |
| oteam/openfold3-p1 | no disponible | no disponible | sin benchmarks publicados; 78.000 pasos | AGPL-3.0 | Hugging Face |

El modelo original OpenFold3 official (aqlaboratory/openfold-3) no tiene datos de comparativa disponibles en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial escrita por el equipo OFoldX; el equipo de OpenFold3 no ha revisado esta model card.
- Solo se admiten plantillas estructurales para cadenas de proteína; no para ácidos nucleicos ni moléculas pequeñas.
- Receta de entrenamiento con corte de datos del 30 de septiembre de 2021 para preview2, lo que limita el conocimiento de estructuras posteriores.
- Riesgo de alucinación estructural en complejos sin homólogos claros o sin MSA de calidad; las métricas de confianza deben usarse para filtrar predicciones.
- Licencia AGPL-3.0: impone obligaciones de código abierto para uso en red y puede ser incompatible con productos propietarios sin revisión legal.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación externa.
- No se documentan sesgos ni limitaciones específicas de idioma porque el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/openfold3-p2-155k
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/openfold3
- Librería ofoldx: https://ofoldx.valtech.ai/
- Repositorio oficial de OpenFold3: https://github.com/aqlaboratory/openfold-3
- Informe técnico OpenFold3-preview2: https://portal.openfold.omsf.io/reports/of3p2_technical_report.pdf
- Anuncio de OpenBind-0: https://openbind.uk/news/blog-openbind-0-advancing-open-molecular-structure-prediction/
- Variantes: https://huggingface.co/oteam/openfold3, https://huggingface.co/oteam/openfold3-p2-145k, https://huggingface.co/oteam/openfold3-p1
- PDB: https://www.rcsb.org/
- Paper AlphaFold 3 (Abramson et al., Nature 630, 493-500, 2024): https://doi.org/10.1038/s41586-024-07487-w
- DOI OpenFold3-preview: https://doi.org/10.5281/zenodo.17485509
- Incidencias del modelo: https://github.com/OTeam-AI4S/OFoldX/issues
