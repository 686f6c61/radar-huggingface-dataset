# prithivMLmods/Qwen4-35B-A3B-hermes-adapted-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-hermes-adapted-abliterated-GGUF es una compilación de cuantizaciones GGUF publicada por prithivMLmods a partir del checkpoint BF16 fusionado `harness-hub/Qwen4-35B-A3B-hermes-adapted`, que a su vez combina un adaptador LoRA de Hermes (entrenado con AsyncGRPO en entornos Harbor/OpenEnv) con una variante "abliterated" del modelo base `Qwen/Qwen4-35B-A3B`. El paquete GGUF incluye cuantizaciones de 2 a 16 bits y pesos con cabezas de predicción multi-token (MTP) para decodificación especulativa integrada, con el objetivo de acelerar la inferencia local sin un modelo borrador separado.

El modelo está orientado a tareas de ingeniería de software y uso de terminal dentro del agente Hermes, con soporte de tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`). El proceso "abliterated" elimina deliberadamente los mecanismos de rechazo del modelo base, por lo que el checkpoint se etiqueta como "uncensored" y "decensored". La licencia declarada es Apache 2.0 y el único idioma oficialmente soportado es el inglés.

La relevancia de esta publicación reside en que permite ejecutar el modelo fusionado sin necesidad de soporte de LoRA en el motor de inferencia y con cuantizaciones que van desde 22,2 GB (IQ2_XXS) hasta 113 GB (BF16), aunque el alcance del recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni los requisitos de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (transformer con capas de atención completa y capas de atención lineal, torre de visión y cabezas MTP; según la información del adaptador) |
| Parámetros totales | No disponible (el recuento del repositorio no está verificado; no se infiere del nombre) |
| Parámetros activos | No disponible (el nombre sugiere configuración MoE, sin confirmación en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo BF16 original en safetensors/transformers según el modelo base, no disponible el detalle) |

## Arquitectura y entrenamiento

El checkpoint base del que deriva esta publicación es `Qwen/Qwen4-35B-A3B`, que según la información del adaptador incorpora 10 capas de atención completa, capas de atención lineal y una torre de visión, además de tensores MTP (Multi-Token Prediction). Sobre ese modelo se entrenó un adaptador LoRA con rango 32 y alfa 64 que solo afectaba a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las capas de atención completa; los expertos, las capas de atención lineal y la torre de visión permanecieron congelados. El adaptador se entrenó con AsyncGRPO (aprendizaje por refuerzo con GRPO asíncrono) en entornos Harbor/OpenEnv, cubriendo simultáneamente los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`), con el objetivo de servir de base al agente Hermes en tareas de software y terminal.

La fusión de este paquete aplica la actualización estándar `W + (alpha/r)·B@A` por tensor en fp32 y reconvierte a BF16, conservando el diseño de shards, los nombres de tensores y todos los tensores MTP del modelo base. El proceso "abliterated" se aplicó antes de la fusión, de modo que el resultado es un checkpoint autónomo sin necesidad de LoRA. Las cuantizaciones GGUF se generan con calibración mediante matriz de importancia (imatrix).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con tres niveles de esfuerzo configurables (`low`, `high`, `xhigh`).
- Agentes y razonamiento multi-paso orientado a tareas de ingeniería de software y terminal.
- Soporte de tool calling y function calling (etiquetas del repositorio: `agents`, `hermes-agent`, `harness-adapter`).
- Decodificación especulativa integrada mediante cabezas MTP, sin modelo borrador externo.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`, etiqueta `image-text-to-text`, torre de visión presente en el modelo base).
- Comportamiento sin filtros de rechazo ("uncensored", "decensored", "abliterated").
- Compatibilidad con endpoints y motores de inferencia estándar (text-generation-inference, llama-cpp, transformers).

## Casos de uso

- Automatización de tareas de terminal: el modelo puede ejecutar y encadenar comandos de shell dentro de un agente, aprovechando su entrenamiento específico en Terminal-Bench 2.1 y su soporte de tool calling para invocar herramientas del sistema.
- Resolución de incidencias de software en repositorios: integrado en un flujo tipo Hermes Agent, el modelo puede leer código, proponer parches y validarlos, con un coste de tokens reducido según las cifras del adaptador (24-29 % menos de tokens de salida por intento resuelto en SWE-bench Pro hard 51).
- Pipelines de CI/CD con agentes: su compatibilidad con harness-adapter y tool calling permite conectarlo a flujos de integración continua para diagnóstico automático de fallos de build o tests.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (36,1 GB) e IQ2_M (24,3 GB) permiten ejecutar el modelo con llama.cpp u Ollama en equipos con 24-48 GB de VRAM o RAM, sin necesidad de servidores dedicados.
- Inferencia acelerada en servidor: las cabezas MTP integradas habilitan decodificación especulativa en llama.cpp para reducir la latencia por token en despliegues con vLLM o TGI (si el motor soporta el formato).
- Análisis de capturas o diagramas técnicos: la torre de visión del modelo base y el pipeline image-text-to-text permiten pasar imágenes (p. ej., errores de terminal o diagramas de arquitectura) junto con texto para diagnóstico.
- Evaluación de robustez y red teaming: al estar "abliterated", el checkpoint es útil para estudiar comportamientos sin rechazo en entornos controlados de investigación sobre seguridad de modelos.

## Benchmarks y rendimiento

Los datos disponibles corresponden al adaptador sobre el modelo base `Qwen/Qwen4-35B-A3B` y no han sido re-evaluados en este checkpoint fusionado y abliterated.

| Benchmark | low | high | xhigh |
|---|---|---|---|
| Terminal-Bench 2.1 (avg@3) | 77,8 % | 73,2 % | 77,4 % |
| SWE-bench Pro (avg@3) | 78,4 % | 80,4 % | 81,7 % |

Reducción de tokens y llamadas reportada por el adaptador: 24-29 % menos tokens de salida por intento resuelto en SWE-bench Pro (hard 51), 12-38 % menos en Terminal-Bench 2.1 y 3-13 % menos llamadas a herramientas. No se han publicado resultados de benchmarks en la información disponible para el checkpoint abliterated final.

## Requisitos de hardware

- VRAM/RAM estimada según el archivo: IQ2_XXS 22,2 GB, IQ2_XS 23,2 GB, IQ2_S 23,3 GB, IQ2_M 24,3 GB, Q2_K 25 GB, IQ3_XXS 26,3 GB, Q3_K_M 28,9 GB, Q3_K_L 30,4 GB, Q4_K_S 34,7 GB, Q4_K_M 36,1 GB, BF16 113 GB. Añadir margen para el contexto KV.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) o RTX A6000 (48 GB) para cuantizaciones Q4_K_M con offload parcial; configuraciones multi-GPU para Q4_K_M sin offload; CPU + RAM para IQ2 con llama.cpp.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantizaciones IQ2/IQ3 y offload parcial; Q4_K_M requiere 36,1 GB, por lo que exige 48 GB o descarga a RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, text-generation-inference, transformers y, potencialmente, vLLM si soporta MTP GGUF.
- Latencia y throughput estimados: no disponibles; la decodificación especulativa MTP debería reducir la latencia por token frente a decodificación estándar, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hermes-adapted-abliterated-GGUF (este) | No disponible | No disponible | Ver tabla de benchmarks del adaptador | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B (base) | No disponible | No disponible | Base de los resultados anteriores | No disponible | Hugging Face |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | No disponible | No disponible | Adaptador LoRA con los resultados citados | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Proceso "abliterated" y "uncensored": el modelo elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido sensible o inapropiado sin filtros; debe usarse con moderación adicional en producción.
- Riesgo de alucinación no cuantificado en esta versión; los benchmarks citados no se han re-evaluado tras la fusión y la abliteración, por lo que el rendimiento real puede diferir.
- Solo inglés declarado: no hay garantía de calidad multilingüe.
- No se han verificado los parámetros totales ni activos; no debe inferirse el tamaño de hardware del nombre del modelo.
- Las cuantizaciones de 2 bits (IQ2_XXS, Q2_K) implican pérdida de calidad notable, según la propia model card.
- Restricciones de licencia Apache 2.0: permitida la reutilización, pero debe conservarse el aviso de licencia y la atribución; el modelo base y el adaptador tienen licencias no especificadas en la información disponible, por lo que conviene verificar la compatibilidad antes de uso comercial.
- El repo pesa 469,2 GB en total; la descarga de todas las cuantizaciones no es viable en la mayoría de entornos, conviene seleccionar un único archivo.
- No se ha publicado información sobre sesgos, longitud de contexto ni latencia real; cualquier uso en producción requiere evaluación propia.

## Enlaces

- Repositorio del modelo: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-hermes-adapted-abliterated-GGUF
- Modelo base: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Archivo BF16 (113 GB): https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-hermes-adapted-abliterated-GGUF/blob/main/Qwen4-35B-A3B-hermes-adapted-abliterated.BF16.gguf
- Archivo IQ2_M (24,3 GB): https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-hermes-adapted-abliterated-GGUF/blob/main/Qwen4-35B-A3B-hermes-adapted-abliterated.IQ2_M.gguf
- Archivo Q4_K_M (36,1 GB): https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-hermes-adapted-abliterated-GGUF/blob/main/Qwen4-35B-A3B-hermes-adapted-abliterated.Q4_K_M.gguf
- Enlaces adicionales (papers, blogs, repos, demos): no disponibles en la información proporcionada.
