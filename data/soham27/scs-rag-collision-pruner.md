# soham27/scs-rag-collision-pruner

## Resumen

`soham27/scs-rag-collision-pruner` es un repositorio de Hugging Face que, pese a estar etiquetado con el pipeline `text-generation`, no contiene pesos de un modelo generativo: es la distribucion de la libreria `scs-pruner`, una herramienta de post-procesado para sistemas de generacion aumentada por recuperacion (RAG). Su autoria corresponde al usuario `soham27` y se presenta como un trabajo de investigacion asociado a un paper ("Shadowed in Vector Space") y a un DOI de Zenodo.

El problema que aborda es concreto: cuando un corpus contiene varias versiones del mismo documento, los recuperadores densos devuelven tanto la version vigente como la obsoleta, y el generador puede responder a partir de la obsoleta. La libreria detecta y resuelve esas colisiones entre versiones sin entrenamiento supervisado ni etiquetas, y lo hace en tres variantes tecnicas distintas: un pruner lexico sobre CPU, un pruner de tensores de embeddings en PyTorch y un detector de investigacion con NLI y poda por grafo de colisiones.

Su relevancia actual radica en que propone una capa ligera (latencia de poda entre 0,5 y 54 ms) que se inserta entre el recuperador y el generador, con resultados publicados sobre `BAAI/bge-m3` y `Qwen/Qwen2.5-1.5B-Instruct` en una unica RTX 5080.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal propia: libreria de post-procesado sobre embeddings de `BAAI/bge-m3` (pruner lexico, pruner de tensores PyTorch y detector con NLI `cross-encoder/nli-deberta-v3-small`) |
| Parametros totales | No disponible (el repo ocupa 0,0 GB; no contiene pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; opera sobre pasajes recuperados) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no contiene pesos; libreria Python `scs-pruner`) |

## Arquitectura y entrenamiento

El proyecto declara explicitamente que `scs-pruner` es una libreria de poda de colisiones RAG sin entrenamiento y sin etiquetas, y no unos pesos neuronales independientes. Se apoya en el modelo base `BAAI/bge-m3` para la representacion vectorial y separa tres sistemas en clases distintas: `LexicalSCSPruner` (alias `SCSPruner`), con Jaccard de tokens sobre CPU, `SequenceMatcher`, divergencia de unidades y numeros independiente del dominio, guarda de identificadores de seccion y resolucion hibrida de marcas temporales y pistas textuales; `EmbeddingSCSPruner` (alias `PyTorchSCSPruner`), con similitud coseno vectorizada en PyTorch, Jaccard exacto de conjuntos de token-IDs por lotes, ratio de longitud y orden estricto por marca de tiempo; y `UnpooledTokenSCSDetector` junto con `CollisionGraphPruner`, que combinan compuerta sigmoide sobre la trama, divergencia de tokens top-m sin pooling, contradiccion NLI opcional con `cross-encoder/nli-deberta-v3-small` y poda mediante grafo de colisiones.

No se informa de datos de entrenamiento, numero de tokens ni de procesos de RLHF o DPO, coherente con el caracter training-free del metodo. La version 2.0 se describe como una limpieza de investigacion que audita las implementaciones frente a las afirmaciones del paper, separa los tres sistemas en clases explicitas y corrige errores de evaluacion, con una suite de benchmarks reproducible sobre corpus completo. La version 1.0.0 se conserva en la etiqueta de git correspondiente y en `V1_0_INVENTORY.md`.

## Capacidades

- Deteccion de colisiones entre versiones obsoletas y vigentes de un mismo documento en el conjunto de pasajes recuperados.
- Resolucion de la colision eliminando los pasajes obsoletos antes de la generacion, sin etiquetas ni entrenamiento.
- Poda lexica rapida en CPU (0,5 a 16 ms) sin dependencias y con proteccion de secciones complementarias (0 % de sobre-poda).
- Poda vectorizada en PyTorch (0,8 a 1,4 ms) cuando existen marcas temporales limpias.
- Deteccion de investigacion con AUROC de 0,9668 y 0,00 % de falsos positivos en equivalencias benignas cuando se activa NLI, con latencia de poda de unos 48 a 54 ms.
- Resolucion hibrida de marcas temporales y pistas textuales para resistir marcas de archivo enganosas.
- Comportamiento seguro ante metadatos ausentes: los pruners SCS preservan el comportamiento de la linea base en lugar de adivinar y eliminar documentos vigentes.
- Integracion en flujos MCP (etiqueta `mcp` del repositorio).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Atencion al cliente sobre bases de conocimiento versionadas: el pruner se inserta entre el recuperador (FAISS + BM25 RRF) y el generador para descartar pasajes de politicas obsoletas; sobre StaleBench reduce la tasa de respuesta obsoleta del 37,5 % al 0,0 % con el pruner lexico.
- Documentacion tecnica con secciones complementarias: en escenarios con secciones X.1 y X.2 que no son contradictorias, `LexicalSCSPruner` y `Unpooled + NLI + CGP` mantienen el 75,0 % de los documentos requeridos, igual que la linea base, evitando la sobre-poda que sufren los metodos basados solo en embeddings.
- Cumplimiento normativo y FAQ corporativas: ante marcas de tiempo enganosas (una regla archivada en 2023 republicada en una FAQ de 2026), el pruner lexico y el detector con NLI alcanzan 87,5 % de respuestas vigentes y 0,0 % de obsoletas.
- Pipelines RAG de baja latencia en produccion: `EmbeddingSCSPruner` anade solo 0,85 ms de poda en StaleBench y 1,28 ms en HoH, adecuado para servicios con presupuesto de latencia ajustado y metadatos temporales fiables.
- Auditoria offline de corpus con versiones duplicadas: el detector `UnpooledTokenSCSDetector` con NLI permite clasificar pares candidatos a colision con 0,9668 de AUROC, util para construir informes de calidad del indice.
- Integracion en agentes y servidores MCP: la libreria se puede exponer como herramienta de post-recuperacion dentro de un servidor MCP para que un agente limpie sus pasajes antes de razonar.
- Investigacion reproducible en evaluacion RAG: el repositorio publica el registro de resultados y los artefactos JSON de la version 2.0, lo que permite reproducir los benchmarks completos sobre corpus sin atajos de oraculo.

## Benchmarks y rendimiento

Resultados verificados de la version 2.0 con `BAAI/bge-m3` y `Qwen/Qwen2.5-1.5B-Instruct` en una RTX 5080, con recuperacion FAISS + BM25 RRF sobre corpus completo.

| Benchmark | Pipeline | Precision vigente (%) | Tasa obsoleta (%) | Latencia poda (ms) | Latencia extremo a extremo (ms) |
|---|---|---:|---:|---:|---:|
| StaleBench (4 semillas x 24 hechos = 96 consultas) | Vanilla RRF | 56,2 (±7,5) | 37,5 | 0,00 | 29,7 |
| StaleBench | MMR (lambda=0,5) | 43,8 (±4,7) | 56,2 | 0,06 | 28,3 |
| StaleBench | `LexicalSCSPruner` | 85,4 (±2,1) | 0,0 | 0,53 | 52,7 |
| StaleBench | `EmbeddingSCSPruner` | 85,4 (±2,1) | 2,1 | 0,85 | 47,2 |
| StaleBench | `Unpooled + NLI + CGP` | 85,4 (±2,1) | 0,0 | 47,67 | 98,3 |
| HoH ACL 2025 (160 pasajes agrupados, 80 consultas) | Vanilla RRF | 28,7 | 52,5 | 0,00 | 78,4 |
| HoH | MMR (lambda=0,5) | 38,8 | 42,5 | 0,10 | 56,1 |
| HoH | `LexicalSCSPruner` | 76,2 | 7,5 | 2,79 | 61,2 |
| HoH | `EmbeddingSCSPruner` | 82,5 | 0,0 | 1,28 | 57,6 |
| HoH | `Unpooled + NLI + CGP` | 68,8 | 11,2 | 54,23 | 115,5 |

Controles de seguridad y casos limite (N=16 consultas por porcion):

| Escenario | Resultado |
|---|---|
| Metadatos ausentes (StaleBench) | Todos los pruners SCS conservan el comportamiento Vanilla: 56,2 % vigente y 37,5 % obsoleta |
| Secciones complementarias no conflictivas | `LexicalSCSPruner` y `Unpooled + NLI + CGP`: 75,0 % de retencion (igual que Vanilla); `EmbeddingSCSPruner`: 0,0 % |
| Marcas de tiempo enganosas | `LexicalSCSPruner` y `Unpooled + NLI + CGP`: 87,5 % vigente y 0,0 % obsoleta; `EmbeddingSCSPruner`: 0,0 % vigente y 68,8 % obsoleta |

Deteccion por pares (N=768 pares de prueba, 4 embedders, sin expresiones regulares de dominio): `UnpooledTokenSCSDetector(mode="pure_neural")` sin NLI obtiene entre 0,027 y 0,065 de AUROC en `bge-m3`, `bge-large` y `bge-base`. Con NLI, el sistema completo alcanza 0,9668 de AUROC y 0,00 % de falsos positivos en equivalencias benignas.

## Requisitos de hardware

- VRAM: no disponible para el pruner en si, que es una libreria de post-procesado; el consumo depende del embedder (`BAAI/bge-m3`) y del generador (`Qwen/Qwen2.5-1.5B-Instruct` en los benchmarks).
- GPU recomendadas: los resultados publicados se obtuvieron en una unica RTX 5080 (`cuda:0`); no se detallan configuraciones con A100, H100 u otras.
- GPU de consumo: `LexicalSCSPruner` funciona integramente en CPU sin dependencias; `EmbeddingSCSPruner` requiere PyTorch y puede ejecutarse en GPU de consumo.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la libreria se distribuye como paquete Python `scs-pruner` y se integra en el pipeline RAG, con soporte declarado para MCP.
- Latencia y throughput: poda de 0,5 a 16 ms en el pruner lexico, 0,8 a 1,4 ms en el de embeddings y 47,7 a 54,2 ms en el detector con NLI; la latencia extremo a extremo del pipeline completo oscila entre 28,3 y 115,5 ms segun configuracion.

## Comparativa con modelos similares

La comparativa se plantea frente a estrategias de post-recuperacion y reranking, no frente a modelos generativos, ya que el repositorio no contiene pesos.

| Estrategia | Mecanismo | Precision vigente en StaleBench (%) | Tasa obsoleta (%) | Latencia poda (ms) | Licencia |
|---|---|---:|---:|---:|---|
| Vanilla RRF | Fusion de recuperadores sin poda | 56,2 | 37,5 | 0,00 | No aplica |
| MMR (lambda=0,5) | Diversidad por similitud | 43,8 | 56,2 | 0,06 | No aplica |
| `LexicalSCSPruner` | Jaccard lexico y pistas temporales | 85,4 | 0,0 | 0,53 | MIT |
| `EmbeddingSCSPruner` | Coseno vectorial y orden temporal | 85,4 | 2,1 | 0,85 | MIT |
| `Unpooled + NLI + CGP` | Divergencia sin pooling, NLI y grafo | 85,4 | 0,0 | 47,67 | MIT |

En HoH, `EmbeddingSCSPruner` obtiene la mejor precision vigente (82,5 %) con 0,0 % de tasa obsoleta, pero falla en secciones complementarias (0,0 % de retencion) y con marcas temporales enganosas (68,8 % de tasa obsoleta). No se dispone de comparativas con otras librerias de poda RAG.

## Limitaciones y advertencias

- El repositorio no contiene pesos neuronales: no puede usarse como modelo de generacion pese a la etiqueta `text-generation` del pipeline.
- `EmbeddingSCSPruner` es inseguro en secciones complementarias no conflictivas (0,0 % de retencion) y con marcas temporales enganosas (68,8 % de tasa obsoleta); el autor lo advierte explicitamente.
- `UnpooledTokenSCSDetector` en modo puramente neuronal, sin NLI ni canonicalizador, obtiene un AUROC de 0,0397, muy por debajo del umbral util.
- El detector con NLI y grafo de colisiones casi cuadruplica la latencia de poda (47,7 a 54,2 ms) y eleva la latencia extremo a extremo hasta 98,3 a 115,5 ms.
- Con metadatos ausentes los pruners no corrigen nada: se mantiene la tasa de respuesta obsoleta de la linea base (37,5 % en StaleBench).
- Los benchmarks publicados son de escala reducida (96 consultas en StaleBench, 80 en HoH, 16 por porcion en controles) y se ejecutaron con un unico generador (`Qwen/Qwen2.5-1.5B-Instruct`), por lo que la generalizacion a otros modelos no esta verificada.
- El soporte linguistico declarado es solo ingles; no hay datos para otros idiomas.
- No se han documentado sesgos, tasas de alucinacion del generador asociado ni evaluaciones con modelos de mayor tamano.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero la libreria depende de `BAAI/bge-m3` y, opcionalmente, de `cross-encoder/nli-deberta-v3-small`, cuyas licencias deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/soham27/scs-rag-collision-pruner
- Demo interactiva (Space): https://huggingface.co/spaces/soham27/scs-rag-collision-pruner-demo
- Repositorio GitHub: https://github.com/soham2710/scs-rag-collision-pruner
- Releases: https://github.com/soham2710/scs-rag-collision-pruner/releases
- Wiki: https://github.com/soham2710/scs-rag-collision-pruner/wiki
- Dashboard Plotly: https://soham2710.github.io/scs-rag-collision-pruner/
- Paper (PDF): https://huggingface.co/soham27/scs-rag-collision-pruner/blob/main/Shadowed_in_Vector_Space.pdf
- DOI Zenodo: https://doi.org/10.5281/zenodo.24243871
- Modelo base: https://huggingface.co/BAAI/bge-m3
