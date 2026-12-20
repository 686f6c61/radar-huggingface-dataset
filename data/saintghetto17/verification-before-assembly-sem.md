# Saintghetto17/verification-before-assembly-sem

## Resumen

Verification Before Assembly — Judge A es un modelo de emparejamiento imagen-texto desarrollado por Saintghetto17, presentado en el articulo "Verification Before Assembly: A Low-Cost Verifier for Generated Scientific Video Frames" (NeurIPS 2026 Workshop on AI for Meta-Science). Se trata de un ajuste fino completo del backbone `google/siglip-base-patch16-224` (203 millones de parametros) al que se anade una cabeza de clasificacion binaria denominada `MatchHead` (1,8 millones de parametros) que consume las representaciones de imagen y texto junto con sus interacciones.

El modelo resuelve un problema concreto: detectar corrupciones locales en figuras cientificas generadas por IA, como etiquetas intercambiadas, flechas invertidas, ejes erroneos o bloques editados, donde un coseno CLIP o SigLIP estandar puede dar una puntuacion alta pese a que la figura contradiga su pie de figura. Devuelve un unico valor `score_sem` en el rango [0, 1], interpretable como la probabilidad de que imagen y texto sean consistentes.

Es relevante porque forma parte de un verificador de bajo coste compuesto por un router ConvNeXt-Tiny, tres jueces (semantico, estructural/OCR y de objetos zero-shot) y un arbitro XGBoost/LogReg que decide entre PASS y REGENERATE. El autor lo describe como el juez individual mas fuerte del sistema. El contexto de texto se amplia de 64 a 128 tokens mediante interpolacion lineal de los embeddings posicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (vision-language transformer) con cabeza MLP `MatchHead` sobre `[img, txt, img·txt, |img−txt|]` |
| Parametros totales | 203 M (backbone) + 1,8 M (MatchHead) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens de texto (ampliado desde 64) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `sem.pt` (PyTorch, ~820 MB) con `backbone_state_dict` y `head_state_dict` |

## Arquitectura y entrenamiento

El backbone es `google/siglip-base-patch16-224`, un modelo SigLIP de 203 millones de parametros con parches de 16x16 y resolucion de entrada 224x224, ajustado completamente (no solo la cabeza). Sobre las representaciones normalizadas de imagen y texto (`image_embeds`, `text_embeds`, dimension 768) se aplica `MatchHead`, un MLP con arquitectura 4x768 -> 512 -> 512 -> 1, activacion GELU y dropout de 0,1. La salida se pasa por una sigmoide para obtener `score_sem`.

La innovacion tecnica principal es la extension del contexto de texto de 64 a 128 tokens mediante interpolacion lineal de los embeddings posicionales, lo que permite manejar pies de figura y afirmaciones mas largas. El checkpoint corresponde a la configuracion final del articulo (`agent_v5_balanced_final`, tipo `sem_match_v1`) y se entreno sobre el dataset `Saintghetto17/verification-before-assembly`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Emparejamiento imagen-texto zero-shot orientado a figuras cientificas: devuelve `score_sem` en [0, 1] como probabilidad de consistencia.
- Deteccion de corrupciones locales: etiquetas intercambiadas, flechas invertidas, ejes erroneos y bloques editados.
- Clasificacion zero-shot de imagenes (pipeline `zero-shot-image-classification`).
- Verificacion multimodal de hechos (multimodal fact-checking) en el dominio de meta-ciencia.
- Integracion como juez semantico dentro de un pipeline de verificacion con router y arbitro.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo, no generativo.

## Casos de uso

- Verificacion de figuras en articulos cientificos generados por IA: dado un frame de video cientifico y su pie de figura, el modelo puntua la consistencia y permite descartar figuras con etiquetas o ejes corruptos antes de su publicacion.
- Control de calidad en pipelines de generacion de video cientifico: integrado como Judge A en el verificador completo, alimenta el vector de 37 caracteristicas del arbitro que decide entre PASS y REGENERATE.
- Filtrado de datasets de figuras cientificas: puntuar pares imagen-caption para eliminar ejemplos inconsistentes antes de entrenar modelos generativos o multimodales.
- Deteccion de manipulacion en figuras: identificar figuras donde un coseno CLIP/SigLIP estandar resulta enganosamente alto pero el contenido contradice el texto.
- Auditoria de material docente o divulgativo: comprobar que diagramas y esquemas acompanan correctamente a su explicacion textual.
- Investigacion en meta-ciencia: medir la tasa de corrupcion local en figuras generadas por distintos modelos y comparar configuraciones de verificacion.
- Componente de sistemas de fact-checking multimodal: como juez semantico dentro de una arquitectura de verificacion multi-juez con pesos suavizados por un router.

## Benchmarks y rendimiento

La model card declara las metricas `f1`, `accuracy` y `roc_auc`, pero no se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp32 para el checkpoint de ~820 MB mas el backbone; menos de 1 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: el autor recomienda el codigo oficial del repositorio de GitHub (`agent_backend.judges.semantic.JudgeSemantic`) o uso standalone con `transformers` y `torch`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo discriminativo de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verification Before Assembly — Judge A | 203 M + 1,8 M | 128 tokens | Verificacion imagen-texto en figuras cientificas | Apache 2.0 | Hugging Face |
| google/siglip-base-patch16-224 | 203 M | 64 tokens | Emparejamiento imagen-texto generico | Apache 2.0 | Hugging Face |
| CLIP ViT-B/16 | ~150 M | 77 tokens | Emparejamiento imagen-texto generico | MIT (segun variante) | Hugging Face |

La diferencia clave frente a SigLIP y CLIP genericos es que Judge A esta ajustado para detectar corrupciones locales en figuras cientificas, donde los cosenos estandar resultan enganosos, y amplia el contexto de texto a 128 tokens.

## Limitaciones y advertencias

- Es un modelo discriminativo: no genera texto ni responde instrucciones; solo puntua pares imagen-texto.
- Dominio restringido a figuras cientificas; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de falsos positivos y negativos en corrupciones sutiles; el autor lo integra en un sistema multi-juez precisamente para mitigar este riesgo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluacion fuera del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base SigLIP y el dataset deben verificarse por separado.
- El checkpoint se carga con `weights_only=False` en el ejemplo standalone, lo que implica ejecutar codigo pickle; conviene auditar el fichero antes de cargarlo en entornos no confiables.
- Requiere modificar manualmente los embeddings posicionales del backbone para ampliar el contexto de 64 a 128 tokens; no funciona como un `from_pretrained` directo sin ese paso.

## Enlaces

- Hugging Face: https://huggingface.co/Saintghetto17/verification-before-assembly-sem
- Dataset: https://huggingface.co/datasets/Saintghetto17/verification-before-assembly
- Router (ConvNeXt): https://huggingface.co/Saintghetto17/verification-before-assembly-router
- Codigo en GitHub: https://github.com/Saintghetto17/Verification-Before-Assembly
- Articulo en OpenReview: https://openreview.net/forum?id=cNyEkRsJgC
- Modelo base: https://huggingface.co/google/siglip-base-patch16-224
