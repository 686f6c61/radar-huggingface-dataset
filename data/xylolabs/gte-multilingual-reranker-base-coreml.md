# Xylolabs/gte-multilingual-reranker-base-CoreML

## Resumen

gte-multilingual-reranker-base-CoreML es la conversion a Core ML en int8 del cross-encoder Alibaba-NLP/gte-multilingual-reranker-base, publicada por Xylolabs el 28 de diciembre de 2026. Su proposito es puntuar la relevancia de un pasaje respecto a una consulta (text-ranking) directamente sobre el Apple Neural Engine de chips Apple silicon con macOS 15 o superior, sin necesidad de GPU dedicada. El paquete ocupa 308 MB y procesa pares de hasta 512 tokens en mas de 70 idiomas.

Es relevante ahora porque permite ejecutar la etapa de reranking de un pipeline RAG en local sobre hardware de consumo Apple (M1 en adelante), con una latencia media de 12,7 ms por par en un M4 y una perdida de calidad practicamente nula frente al modelo original en FP32 (78,51 frente a 78,59 de nDCG@10 en Ko-StrategyQA; 71,50 frente a 71,51 en SciFact). El modelo se complementa con gte-multilingual-base-CoreML para la primera fase de recuperacion densa.

La ficha corresponde al artefacto Core ML; los datos de arquitectura del modelo subyacente no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (arquitectura base GTE multilingual reranker); convertida a Core ML con funciones s64, s128, s256 y s512 que comparten pesos |
| Parametros totales | No disponible (modelo base de la familia gte-multilingual-reranker-base; recuento no indicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por par (maximo 507 tokens de consulta; los pares que exceden 512 tokens truncan el final del pasaje) |
| Tipos de cuantizacion | int8 (unico formato publicado en este paquete) |
| Idiomas soportados | Mas de 70 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc), 308 MB; int32 para `ids`, FP16 para `hide` y `score` |

## Arquitectura y entrenamiento

Se trata de la version cuantizada a int8 y empaquetada en Core ML del reranker GTE multilingual de Alibaba-NLP, un cross-encoder que recibe una consulta y un pasaje y devuelve un logit de relevancia. La conversion expone cuatro funciones especializadas por longitud (`s64`, `s128`, `s256`, `s512`) que comparten los mismos pesos, de modo que el usuario elige la de menor ventana que admita el par. La entrada `ids` es int32 con padding a 1; `hide` es una mascara FP16 (0 para tokens, -10000 para padding); la salida `score` es un logit FP16.

La model card no proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de alineacion (RLHF/DPO). El paquete se etiqueta como `base_model_relation: quantized`, es decir, sin reentrenamiento adicional respecto al modelo original, mas alla de la cuantizacion y compilacion para el Neural Engine. Se recomienda usar `computeUnits = .cpuAndNeuralEngine` en Swift y mantener referenciados los arrays de entrada mientras el modelo este cargado en Python para evitar cierres inesperados por pausas entre llamadas.

## Capacidades

- Reranking de pasajes para busqueda y RAG: asigna un score de relevancia a cada par consulta-pasaje.
- Soporte multilingue en mas de 70 idiomas, con evaluacion especifica en ingles (SciFact) y coreano (Ko-StrategyQA).
- Ejecucion en Apple Neural Engine, CPU o GPU mediante Core ML, con tiempos medianos por par de 2,0 a 20 ms segun longitud en Neural Engine.
- Compilacion previa del paquete en la primera ejecucion (unos 45 s) y arranques posteriores de aproximadamente 1 s.
- Interoperabilidad como segunda etapa de recuperacion junto a gte-multilingual-base-CoreML.
- No incluye generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un modelo de puntuacion.

## Casos de uso

- **RAG local en Mac**: combinar gte-multilingual-base-CoreML para recuperacion inicial y este reranker para reordenar el top 20 de pasajes. A 12,7 ms por par en un M4, reordenar 20 candidatos cuesta unos 0,25 s, viable para asistentes documentales en portatil.
- **Aplicaciones macOS nativas de busqueda semantica**: integrar el paquete en apps Swift usando `computeUnits = .cpuAndNeuralEngine` para reordenar resultados sin servidor ni conexion a internet.
- **Busqueda multilingue en empresas**: reordenar resultados en mas de 70 idiomas para intranets o bases de conocimiento con contenido mixto, aprovechando el malloc/batch de Core ML.
- **Filtrado de FAQ y soporte**: dada una pregunta de usuario, puntuar respuestas candidatas y devolver la mejor; los pares cortos (hasta 64 tokens) se resuelven en 2,0 ms en Neural Engine.
- **Evaluacion de respuestas en pipelines offline**: cuantificar la relevancia pasaje-consulta en conjuntos de datos de evaluacion; los benchmarks del autor usan 17 840 pares con una media de 12,7 ms por par, lo que reduce el coste de experimentacion.
- **Procesamiento en servidor GPU o CPU sin Neural Engine**: la misma cuantizacion ofrece 33 ms (CPU) y 39 ms (GPU) por par en M4, util en Mac Pro o Mac Studio con cargas concurrentes.
- **Filtrado previo a generacion en asistentes**: reducir el contexto enviado al LLM seleccionando solo los pasajes mejor puntuados, lo que baja el coste de tokens y el riesgo de alucinacion.

## Benchmarks y rendimiento

Datos de la model card (nDCG@10 x 100 tras reordenar los 20 mejores pasajes por consulta; tiempo medio sobre 17 840 pares, procesados uno a uno en Apple M4):

| Build | Ejecucion | Ko-StrategyQA | SciFact | Tiempo por par |
|---|---|---|---|---|
| Original, FP32 | GPU server | 78,59 | 71,51 | — |
| Este paquete, int8 | Neural Engine | 78,51 | 71,50 | 12,7 ms |
| Este paquete, int8 | CPU | 78,64 | 71,52 | 33 ms |
| Este paquete, int8 | GPU | 78,62 | 71,54 | 39 ms |

La model card advierte que el orden inicial de bge-m3 en Ko-StrategyQA parte de 79,52, por lo que ni el original ni este paquete mejoran ese resultado en dicho conjunto.

Tiempos medianos por longitud del par:

| Tokens en el par | Hasta 64 | 65 a 128 | 129 a 256 | 257 a 512 |
|---|---|---|---|---|
| Neural Engine | 2,0 ms | 3,0 ms | 7,3 ms | 20 ms |
| CPU | 7,7 ms | 12,8 ms | 24 ms | 48 ms |
| GPU | 9,7 ms | 15,3 ms | 28 ms | 55 ms |

## Requisitos de hardware

- **VRAM/ memoria**: el paquete pesa 308 MB en int8; no se especifica el pico de memoria en ejecucion, pero el uso en Neural Engine es modesto.
- **Hardware recomendado**: Apple silicon con macOS 15 o superior; los tiempos publicados son sobre un Apple M4. No se ha documentado soporte en Mac con Intel ni en plataformas no Apple.
- **GPU de consumo**: no aplica GPU dedicada; el modelo esta disenado para el Neural Engine. Funciona en CPU y GPU de la propia Apple silicon con latencias de 33 y 39 ms por par, respectivamente.
- **Despliegue**: Core ML (coremltools, huggingface_hub, tokenizers, numpy); no hay versiones GGUF, vLLM, TGI, llama.cpp ni Ollama en la informacion disponible.
- **Latencia y rendimiento**: 12,7 ms por par de media (17 840 pares) en Neural Engine; 2,0 ms para pares de hasta 64 tokens; 20 ms para pares de 257 a 512 tokens.
- **Inicio**: compilacion inicial de ~45 s, arranques posteriores de ~1 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto por par | nDCG@10 Ko-StrategyQA | nDCG@10 SciFact | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Xylolabs/gte-multilingual-reranker-base-CoreML (int8) | No disponible | 512 tokens | 78,51 (NE) / 78,64 (CPU) | 71,50 (NE) / 71,52 (CPU) | Apache-2.0 | Core ML (Apple silicon, macOS 15+) |
| Alibaba-NLP/gte-multilingual-reranker-base (FP32) | No disponible | No disponible | 78,59 | 71,51 | Apache-2.0 | GPU server |
| bge-m3 (orden inicial citado en la model card) | No disponible | No disponible | 79,52 | No disponible | No disponible | No disponible |

No se dispone de datos de parametros para los tres modelos en la informacion proporcionada; las cifras de nDCG proceden exclusivamente de la model card citada.

## Limitaciones y advertencias

- **Truncamiento**: los pares de mas de 512 tokens pierden el final del pasaje; la consulta admite como maximo 507 tokens.
- **Ecosistema restringido**: solo funciona en Core ML; no hay conversion disponible a GGUF, ONNX ni formatos para servidores Linux/NVIDIA en la informacion facilitada.
- **Estabilidad en Python**: mantener referenciadas las ultimas matrices de entrada de cada funcion mientras el modelo este cargado; de lo contrario, una pausa entre llamadas puede provocar un fallo del proceso.
- **Requisito de sistema**: macOS 15 o superior y Apple silicon; no se documenta soporte en versiones anteriores ni en otras arquitecturas.
- **Calidad en Ko-StrategyQA**: el modelo no supera el orden inicial de bge-m3 (79,52 frente a 78,51 en Neural Engine).
- **Idiomas**: aunque la model card declara mas de 70 idiomas, no se publican metricas por idioma ni evaluacion en castellano.
- **Uso comercial**: licencia Apache-2.0, sin restricciones adicionales conocidas; revisar LICENSE y NOTICE del repositorio.
- **Alucinacion**: el modelo solo devuelve un logit; no genera texto, pero sus puntuaciones pueden no reflejar relevancia factual si el corpus es ruidoso.
- **Popularidad**: 18 descargas y 0 likes en el momento de la consulta; el paquete es reciente (creado el 28 de diciembre de 2026).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gte-multilingual-reranker-base-CoreML
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Modelo companion de embeddings: https://huggingface.co/Xylolabs/gte-multilingual-base-CoreML
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gte-multilingual-reranker-base-coreml/
- Repositorio del autor referenciado en la card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados del paquete: archivo BENCHMARKS.md en el repositorio del modelo
