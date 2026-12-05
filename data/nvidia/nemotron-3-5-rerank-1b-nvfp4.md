# nvidia/Nemotron-3.5-Rerank-1B-NVFP4

## Resumen

Nemotron-3.5-Rerank-1B-NVFP4 es la versión cuantizada en NVFP4 del reranker multimodal de NVIDIA Nemotron-3.5-Rerank-1B-BF16, un cross-encoder disenado para reordenar documentos candidatos devueltos por un sistema de recuperacion densa (RAG textual o vision RAG). El modelo recibe un par consulta-documento, donde el documento puede ser texto, una imagen de pagina o ambos (incluyendo graficos, tablas e infografias), y devuelve un logit crudo de relevancia: cuanto mayor sea el valor, mas relevante es el documento para la consulta.

La arquitectura combina un codificador visual basado en Pixtral, una torre de lenguaje Ministral-3 bidireccional y una cabeza de puntuacion lineal, con un total de 1.554.712.576 parametros. El modelo base es mistralai/Ministral-3-3B-Instruct-2512-BF16 y el checkpoint distribuido se ha convertido al formato compressed-tensors, aplicando cuantizacion NVFP4 a pesos y activaciones de las capas lineales del modelo de lenguaje y del codificador visual.

Es relevante ahora porque cubre una necesidad concreta en pipelines de recuperacion aumentada: la etapa de reranking es la que mas impacta en la precision final de los documentos que alimentan al generador, y este modelo la extiende a documentos visuales en 18 idiomas y a texto en 34 idiomas, con licencia permisiva para uso comercial y pesos optimizados para inferencia en GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder: codificador visual Pixtral + torre de lenguaje Ministral-3 bidireccional + cabeza de puntuacion lineal |
| Parametros totales | 1.554.712.576 (1,55B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones de capas lineales), formato compressed-tensors; existe version BF16 del mismo modelo |
| Idiomas soportados | Texto evaluado en 34 idiomas (en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, hinglish, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi); imagen evaluada en 18 idiomas |
| Licencia | OpenMDW-1.1 (modelo base Ministral-3-3B bajo Apache 2.0) |
| Formato de pesos | safetensors en formato compressed-tensors (NVFP4) |
| Entrada | Texto (string) e imagen (RGB); imagen con `longest_edge` por defecto de 1.120 px, ampliable a 1.540 px |
| Salida | Lista de floats (logits de relevancia, 1D) |
| Libreria | transformers |
| Pipeline | text-ranking |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder multimodal: procesa conjuntamente la consulta y el documento en lugar de comparar embeddings independientes. La parte visual emplea un codificador Pixtral que acepta imagenes RGB con resolucion configurable (por defecto `longest_edge` de 1.120 px, hasta 1.540 px), lo que permite manejar documentos escaneados, capturas de tablas, graficos e infografias. La parte textual es una torre Ministral-3 con atencion bidireccional, derivada de mistralai/Ministral-3-3B-Instruct-2512-BF16, sobre la que se anade una cabeza lineal que proyecta la representacion conjunta a un unico logit de relevancia.

La version NVFP4 aplica cuantizacion de 4 bits en formato NVFP4 a pesos y activaciones de las capas lineales tanto del modelo de lenguaje como del codificador visual, y el checkpoint se distribuye en formato compressed-tensors para inferencia eficiente en hardware NVIDIA. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos figuran como no disponibles. La evaluacion reportada por el autor cubre 34 idiomas en recuperacion textual y 18 en recuperacion de imagenes, lo que sugiere un entrenamiento multilingue amplio, aunque sin cifras publicas de composicion.

## Capacidades

- Reranking de documentos textuales para consultas en 34 idiomas, incluyendo espanol, aleman, frances, portugues, ruso, chino, japones, coreano, arabe, hindi y tailandes, entre otros.
- Reranking multimodal: puntua documentos que contienen solo texto, solo imagen o una combinacion de ambos.
- Recuperacion de documentos visuales: graficos, tablas, infografias y paginas escaneadas, evaluado en 18 idiomas.
- Puntuacion de relevancia mediante logit crudo, lo que permite ordenar candidatos y aplicar umbrales de corte configurables.
- Integracion en pipelines de vision RAG y RAG clasico como segunda etapa tras la recuperacion densa.
- Compatibilidad con vLLM segun las etiquetas del modelo, ademas de transformers.
- Soporte de contexto largo de hasta 32.768 tokens para documentos extensos.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso; su unica salida es la puntuacion de relevancia.

## Casos de uso

- Reranking en pipelines RAG empresariales: tras la recuperacion densa de, por ejemplo, 100 candidatos, el modelo reordena los documentos por relevancia real frente a la consulta, mejorando la precision del contexto que se pasa al generador y reduciendo alucinaciones por contexto irrelevante.
- Vision RAG sobre documentacion tecnica: indexacion de manuales con diagramas, tablas de especificaciones y capturas; el reranker puntua paginas escaneadas completas frente a la consulta del usuario, algo que un reranker puramente textual no puede hacer.
- Busqueda semantica multilingue: en un corpus con documentos en varios idiomas, el modelo puntua la relevancia cruzando idiomas, util para organizaciones con contenido en espanol, ingles, frances y portugues en el mismo indice.
- Atencion al cliente con base de conocimiento: recuperacion de articulos de ayuda, FAQ y capturas de pantalla de producto, reordenados por relevancia antes de que el LLM redacte la respuesta.
- Analisis financiero y de informes: localizacion de tablas y graficos concretos dentro de informes anuales o presentaciones, donde la consulta es textual pero la evidencia esta en una imagen de pagina.
- Sistemas de busqueda documental interna: reranking de contratos, actas y politicas internas en contexto largo (hasta 32.768 tokens), con despliegue en infraestructura NVIDIA existente.
- Moderacion y filtrado de resultados: uso del logit como umbral para descartar candidatos poco relevantes antes de etapas costosas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe los conjuntos de evaluacion (34 idiomas para texto, 18 para imagen) pero no incluye cifras numericas de metricas como nDCG, MRR o Recall en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa aproximadamente 1,4 GB en disco; en memoria, con overhead de activaciones y contexto, se estima un rango de 2 a 4 GB para lotes pequenos, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: el formato NVFP4 esta optimizado para GPUs NVIDIA con soporte de tipos FP4 (arquitecturas Blackwell y posteriores). En GPUs Ampere, Ada o Hopper puede requerir conversion o ejecutarse con menor eficiencia.
- Cabe en GPU de consumo: si, en principio en cualquier GPU NVIDIA consumer con suficiente VRAM (8 GB o mas), aunque la aceleracion NVFP4 nativa depende de la generacion de la GPU.
- Opciones de despliegue: transformers, vLLM (segun etiquetas del modelo) y, en general, frameworks que soporten el formato compressed-tensors. No se confirma soporte de llama.cpp u Ollama para NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-1B-NVFP4 | 1,55B | 32.768 tokens | Texto + imagen | OpenMDW-1.1 | Hugging Face |
| Nemotron-3.5-Rerank-1B-BF16 | 1,55B | 32.768 tokens | Texto + imagen | OpenMDW-1.1 | Hugging Face |
| Nemotron-3.5-Rerank-8B-NVFP4 | 8B (aproximado, segun nombre) | no disponible | Texto + imagen | OpenMDW-1.1 | Hugging Face |
| Nemotron-3.5-Rerank-8B-BF16 | 8B (aproximado, segun nombre) | no disponible | Texto + imagen | OpenMDW-1.1 | Hugging Face |

Los cuatro modelos de la familia Nemotron 3.5 Rerank comparten licencia y modalidad; la variante de 8B ofrece presumiblemente mayor calidad a costa de mas VRAM, mientras que la de 1B prioriza latencia y despliegue ligero. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni produce texto; solo puntua relevancia. Requiere integrarse en un pipeline con un generador separado.
- Riesgo de sesgo: al derivar de Ministral-3 y entrenarse sobre datos no detallados, puede heredar sesgos linguisticos y culturales del corpus; la model card no documenta analisis de sesgo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir ordenaciones erroneas si el documento es ambiguo o si la consulta es muy corta.
- Cobertura idiomatica desigual: 34 idiomas evaluados en texto y solo 18 en imagen; el rendimiento en idiomas no evaluados no esta garantizado.
- Restricciones de licencia: OpenMDW-1.1 permite uso comercial, pero conviene revisar los terminos completos; el modelo base Ministral-3-3B esta bajo Apache 2.0.
- Dependencia de hardware NVIDIA para aprovechar NVFP4: en GPUs sin soporte nativo de FP4 el rendimiento puede degradarse o requerir conversion a BF16.
- Resolucion de imagen limitada por defecto a 1.120 px de lado mayor; documentos de muy alta resolucion pueden requerir ajuste a 1.540 px con coste adicional de computo.
- No disponible informacion sobre latencia, throughput ni comportamiento en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-NVFP4
- Version BF16 del mismo modelo: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16
- Version 8B BF16: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Version 8B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-NVFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Licencia Apache 2.0 del modelo base: https://www.apache.org/licenses/LICENSE-2.0.txt
