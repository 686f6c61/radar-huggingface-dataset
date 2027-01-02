# TOTS-SLM/Tots-97M-Base

## Resumen
Tots-97M-Base es un modelo de lenguaje causal de tipo decoder-only con 97 millones de parámetros únicos, desarrollado por TOTS-SLM como una colaboración independiente entre un padre y su hijo. Está implementado y preentrenado desde cero en una única NVIDIA DGX Spark con GPU Blackwell GB10, sin partir de ningún modelo preexistente.

Resuelve un objetivo concreto de investigación: explorar la viabilidad de construir, entrenar y evaluar modelos de lenguaje de escala reducida usando recursos de escritorio. Es un modelo base, no ajustado a instrucciones ni a chat, con una ventana de contexto de 2.048 tokens y tokenizador propio byte-level BPE de 32.000 entradas. Su relevancia actual reside en ser un punto de referencia abierto para experimentación en infraestructura mínima, reproducibilidad y estudio del comportamiento de modelos pequeños en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parámetros totales | 97.029.120 (metadatos del Hub: 121.605.120 pesos completos) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (precision FP32) |

Detalles adicionales de arquitectura: 10 bloques transformer, tamaño oculto 768, 12 cabezas de atención por bloque con dimensión de cabeza 64, tamaño intermedio de feed-forward 3.072, activación GELU, normalización previa a capa y LayerNorm final, embeddings absolutos aprendidos, embeddings de entrada y proyección de salida atados, dropout de entrenamiento 0,1, atención causal escalada en PyTorch. Sin soporte de caché KV. Tokens especiales: [PAD]=0, [UNK]=1, [BOS]=2, [EOS]=3.

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only estándar con proyecciones QKV fusionadas, conexiones residuales y pesos de embedding y de salida compartidos. La atención se implementa con scaled dot-product attention causal de PyTorch y no incluye mecanismos de caché KV ni innovaciones como atención lineal o decodificación especulativa.

El preentrenamiento se realizó en una única NVIDIA DGX Spark con GB10 Grace Blackwell, un CPU ARM de 20 núcleos, memoria unificada LPDDR5X de 128 GB y 273 GB/s de ancho de banda. El objetivo es de predicción autorregresiva de siguiente token, con secuencia de 2.048, batch de 16 y un calendario de 10 épocas. El corpus de entrenamiento declarado contiene 665.394.364 tokens por pasada y el corpus de validación unos 34,6 millones de tokens; la exposición nominal a lo largo de 10 épocas es de aproximadamente 6,65 mil millones de tokens, cifra que el autor aclara que no corresponde a un recuento acumulado confirmado del checkpoint publicado.

Los datos provienen de subconjuntos de Cosmopedia (texto educativo sintético, Apache 2.0) y Ultra-FineWeb (texto web filtrado en inglés de OpenBMB, Apache 2.0 sujeto a términos subyacentes, derivado de FineWeb). Las optimizaciones empleadas incluyen BF16 en precisión mixta, SDPA de PyTorch, Adam fusionado, proyecciones QKV fusionadas y secuencias de longitud fija. No se reporta RLHF ni DPO. El checkpoint publicado es `tots_model_7.pt`, la séptima iteración. No se documenta una fase específica de razonamiento semántico.

## Capacidades
- Generación de texto en inglés mediante predicción autorregresiva de siguiente token.
- Modelo base: completa texto y continúa secuencias, pero no está ajustado para seguir instrucciones ni para mantener conversación.
- Ventana de contexto de 2.048 tokens para continuaciones y tareas de estilometría o evaluación de perplejidad.
- No dispone de tool calling ni de function calling.
- No dispone de capacidades de agentes ni de razonamiento multi-paso.
- Multilingüismo limitado al inglés según la model card; no hay evidencia de competencia en otros idiomas.
- No tiene visión, audio, modo de razonamiento extendido ni etiquetas think documentadas.
- Tokenizador propio byte-level BPE con 32.000 entradas.

## Casos de uso
- Investigación sobre modelos pequeños: sirve como base reproducible para estudiar escalado, curvas de pérdida y efectos del tipo de tokenizador en modelos de menos de 100 millones de parámetros. Su código y configuración permiten reproducir el pipeline en hardware de escritorio.
- Fine-tuning educativo y experimental: al ser un modelo base pequeño con licencia Apache 2.0, es adecuado para experimentos de ajuste supervisado o LoRA en un solo GPU y para enseñar el ciclo completo de preentrenamiento y evaluación.
- Evaluación de perplejidad y comparación de datasets: con 2.048 tokens de contexto y corpus de validación declarado, puede emplearse como referencia en pruebas controladas de calidad de datos de idioma inglés.
- Generación de texto de dominio acotado tras ajuste: con 97 millones de parámetros y embeddings de 768 dimensiones, puede especializarse en tareas de clasificación de secuencias, etiquetado o generación de plantillas tras un ajuste específico.
- Prototipado de pipelines de transformers: al usar el formato estándar de Hugging Face y pesos safetensors, puede integrarse en pruebas de carga, serialización y despliegue con las herramientas habituales del ecosistema.
- Experimentos de cuantización y eficiencia: al publicarse en FP32, es un candidato práctico para medir el impacto de reducciones de precisión en modelos de menos de 100 millones de parámetros.
- Benchmark de infraestructura en hardware de escritorio: su entrenamiento en DGX Spark permite usarlo como caso de estudio de throughput y consumo en equipos locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos en FP32 ocupan aproximadamente 0,4–0,5 GB para 97 millones de parámetros; el repositorio completo mide 0,6 GB. La memoria adicional depende del tamaño de lote, la secuencia y la implementación de atención.
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de VRAM libre. Para entrenamiento o ajuste, una RTX 3060 de 12 GB, RTX 4090 o GPU profesional A100/H100 son suficientes y superiores a la mínima necesaria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta moderna con 4 GB o más, incluidas RTX 3050, RTX 4060 y RTX 4090.
- Opciones de despliegue: transformers con el código personalizado del repositorio (`custom_code`). No hay implementación de caché KV, lo que limita la eficiencia en generación iterativa. No se confirma compatibilidad con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponible. El entrenamiento se reporta en DGX Spark con GB10, 128 GB LPDDR5X y 273 GB/s, sin cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tots-97M-Base | 97 M únicos (121,6 M en el Hub) | 2.048 | Inglés | Apache 2.0 | Hugging Face |
| Modelos comparables del mismo segmento | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se incluyen alternativas porque la información disponible no contiene modelos directamente comparables con cifras verificables.

## Limitaciones y advertencias
- Es un modelo base, no un modelo ajustado a instrucciones ni de chat; no debe esperarse que siga instrucciones correctamente.
- No tiene caché KV implementada, lo que implica recomputación en cada paso de generación y menor eficiencia en contextos largos.
- Ventana de contexto de 2.048 tokens; no está diseñado para tareas con contexto largo.
- Idiomas: solo inglés; el rendimiento en castellano u otros idiomas no está soportado ni documentado.
- Riesgo de alucinación y de texto incoherente propio de un modelo preentrenado pequeño; no hay evaluación pública de calidad generativa.
- El recuento de tokens de entrenamiento es una exposición nominal de 10 épocas sobre un corpus de 665 millones, no datos únicos nuevos por época.
- Los datos de Ultra-FineWeb están sujetos a los términos de FineWeb y de Common Crawl; conviene revisar esas condiciones antes de uso comercial.
- Sin resultados de benchmarks publicados; no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Arquitectura personalizada con `custom_code`: requiere confiar en el código del repositorio para cargar el modelo.
- El repositorio tiene 0 descargas y 0 likes, sin retroalimentación comunitaria que avale su uso en producción.
- La búsqueda web realizada devuelve resultados no relacionados (tiendas de baño y una serie de televisión); no aportan información técnica sobre el modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TOTS-SLM/Tots-97M-Base
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Licencia Open Data Commons Attribution 1.0: https://opendatacommons.org/licenses/by/1-0/
- Términos de uso de Common Crawl: no disponible como enlace completo en la información suministrada (la model card los menciona truncados)
