# nvidia/Nemotron-3.5-Rerank-1B-NVFP4

## Resumen

Nemotron-3.5-Rerank-1B-NVFP4 es la version cuantizada en NVFP4 del reranker multimodal Nemotron-3.5-Rerank-1B-BF16 de NVIDIA. Se trata de un cross-encoder que recibe un par consulta-documento (donde el documento puede ser texto, imagen o una combinacion de ambos, incluyendo graficos, tablas e infografias) y devuelve un logit crudo de relevancia. Esta pensado para insertarse como etapa de reordenacion en pipelines de retrieval aumentado por generacion (RAG), tanto clasicos como agentiles con vision.

El modelo se construye sobre el modelo base Ministral-3-3B-Instruct-2512-BF16 de Mistral AI, del que hereda una torre de lenguaje bidireccional, y anade un encoder visual basado en Pixtral y una cabeza de puntuacion lineal. El checkpoint publicado tiene 1.554.712.576 parametros (aproximadamente 1,55B) y una longitud de contexto maxima de 32.768 tokens. La cuantizacion NVFP4 se aplica a pesos y activaciones de las capas lineales tanto de la torre de lenguaje como del encoder visual, y el checkpoint se distribuye en formato compressed-tensors.

Su relevancia actual radica en dos factores: por un lado, cubre recuperacion multilingue evaluada en 34 idiomas para texto y 18 para imagen, lo que lo hace util en sistemas RAG internacionales; por otro, la cuantizacion NVFP4 reduce el coste de memoria y acelera la inferencia en GPUs NVIDIA, un aspecto critico cuando el reranker debe procesar decenas o cientos de candidatos por consulta en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder: encoder visual basado en Pixtral, torre de lenguaje bidireccional Ministral-3 y cabeza de puntuacion lineal |
| Parametros totales | 1.554.712.576 (aprox. 1,55B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones de capas lineales); checkpoint en formato compressed-tensors de 8 bits; existe version BF16 del mismo modelo |
| Idiomas soportados | Multilingue; 34 idiomas evaluados en texto (en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, hinglish, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi) y 18 en imagen (ar, bn, zh, en, fa, fi, fr, de, hi, id, ja, ko, ru, es, sw, te, th, yo) |
| Licencia | OpenMDW-1.1 (modelo base Ministral-3 bajo Apache 2.0) |
| Formato de pesos | safetensors, compressed-tensors (NVFP4) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: procesa conjuntamente la consulta y el documento y emite una puntuacion de relevancia, en lugar de generar embeddings independientes como haria un bi-encoder. La red combina tres componentes: un encoder visual derivado de Pixtral que procesa imagenes RGB (con `longest_edge` por defecto de 1.120 pixeles, ampliable a 1.540), una torre de lenguaje Ministral-3 de 3B convertida a atencion bidireccional y una cabeza lineal que produce un unico logit por par consulta-documento. La base es el modelo Ministral-3-3B-Instruct-2512-BF16 de Mistral AI.

La cuantizacion NVFP4 se aplica exclusivamente a los pesos y activaciones de las capas lineales del modelo de lenguaje y del encoder visual, apuntando al tipo de dato NVFP4 para inferencia eficiente. El checkpoint resultante se convierte al formato compressed-tensors para su distribucion. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible en los materiales proporcionados. El informe tecnico asociado (arXiv:2612.02850) es la referencia para los detalles de entrenamiento.

## Capacidades

- Reordenacion de documentos multimodales: puntua la relevancia de un documento (texto, imagen o combinacion) respecto a una consulta textual.
- Procesamiento de documentos visuales: maneja graficos, tablas, infografias y capturas de pagina completa.
- Recuperacion multilingue: evaluado en 34 idiomas para texto y 18 para imagen.
- Integracion en pipelines RAG clasicos y agentiles con vision.
- Salida como logit crudo, lo que permite umbrales de corte y calibracion propios.
- Compatible con vLLM y con endpoints de Hugging Face (`endpoints_compatible`).
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, al no ser su funcion.

## Casos de uso

- Reordenacion en RAG documental empresarial: tras una primera fase de recuperacion densa, el modelo reordena los candidatos por relevancia real, mejorando la precision del contexto que se pasa al generador. Es adecuado porque procesa pares consulta-documento con contexto de hasta 32.768 tokens.
- Busqueda semantica sobre PDFs escaneados y presentaciones: al aceptar imagenes de pagina, puede puntuar documentos donde el texto no es extraible, cubriendo graficos y tablas que un reranker puramente textual perderia.
- Atencion al cliente con base de conocimiento multilingue: permite reordenar respuestas candidatas en 34 idiomas, util para organizaciones con soporte en varias lenguas sin desplegar un reranker por idioma.
- Analisis de informes financieros con tablas e infografias: el encoder visual permite puntuar paginas con tablas de resultados o graficos de evolucion frente a una consulta concreta.
- Pipelines agentiles de investigacion: un agente que itera sobre fuentes puede usar el reranker para decidir que documentos merecen ser leidos en detalle, reduciendo el coste de contexto.
- Filtrado de resultados en buscadores internos: con la salida como logit, se puede fijar un umbral para descartar documentos irrelevantes antes de la generacion, reduciendo alucinaciones por contexto ruidoso.
- Moderacion y deduplicacion de contenido: la puntuacion de relevancia permite agrupar o descartar documentos redundantes en grandes corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe tecnico (arXiv:2612.02850) para las evaluaciones, pero no se incluyen cifras en los materiales proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,4 GB en disco en NVFP4; en memoria, con overhead de activaciones y contexto, se puede estimar un rango de 2 a 4 GB para lotes pequenos, aunque no se proporcionan cifras oficiales.
- GPUs recomendadas: el modelo esta optimizado para GPUs NVIDIA con soporte de NVFP4 (arquitecturas Blackwell y posteriores); en GPUs sin soporte nativo de FP4 la cuantizacion puede no aportar la misma ventaja.
- Cabe en GPUs de consumo: si, el tamano reducido permite ejecutarlo en tarjetas consumer con suficiente VRAM, aunque el rendimiento optimo de NVFP4 depende de la generacion de GPU.
- Opciones de despliegue: transformers, vLLM (soporte explicito en los tags) y endpoints compatibles de Hugging Face; tambien existe la version BF16 para entornos sin soporte FP4.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-1B-NVFP4 | 1,55B | 32.768 tokens | Texto + imagen | OpenMDW-1.1 | Hugging Face |
| Nemotron-3.5-Rerank-1B-BF16 | 1,55B (BF16) | 32.768 tokens | Texto + imagen | OpenMDW-1.1 | Hugging Face |
| Nemotron-3.5-Rerank-8B-NVFP4 | 8B (aprox.) | no disponible | Texto + imagen | OpenMDW-1.1 | Hugging Face |
| Nemotron-3.5-Rerank-8B-BF16 | 8B (aprox.) | no disponible | Texto + imagen | OpenMDW-1.1 | Hugging Face |

Las alternativas dentro de la misma familia permiten escalar en calidad (8B) o en precision (BF16) segun el presupuesto de hardware. No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- No es un modelo generativo: solo emite logits de relevancia; no responde preguntas ni genera texto.
- Riesgo de calibracion: al devolver logits crudos, los umbrales deben calibrarse por dominio; un umbral fijo puede comportarse de forma distinta entre idiomas.
- Cobertura linguistica desigual: aunque se evaluo en 34 idiomas, el rendimiento puede variar; los idiomas no listados no estan garantizados.
- Dependencia de hardware NVIDIA: la cuantizacion NVFP4 esta optimizada para GPUs NVIDIA modernas; en otro hardware conviene usar la version BF16.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; como modelo derivado de un LLM instruct, puede heredar sesgos del corpus de entrenamiento.
- Licencia: OpenMDW-1.1 permite uso comercial y no comercial, pero conviene revisar sus terminos; el modelo base Ministral-3 esta bajo Apache 2.0.
- Resolucion de imagen limitada: `longest_edge` por defecto de 1.120 pixeles (ampliable a 1.540), lo que puede penalizar documentos con texto muy pequeno.
- No se documentan limitaciones especificas de contexto largo mas alla del maximo de 32.768 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-NVFP4
- Version BF16 del mismo modelo: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16
- Version 8B BF16: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Version 8B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-NVFP4
- Informe tecnico: https://arxiv.org/abs/2612.02850
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Modelo base Ministral-3-3B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Modelo base Ministral-3-8B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Sitio de NVIDIA: https://www.nvidia.com/
