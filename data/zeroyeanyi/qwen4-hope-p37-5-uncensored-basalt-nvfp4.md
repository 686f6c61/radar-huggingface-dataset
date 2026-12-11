# ZeroYeanyi/Qwen4-HOPE-P37.5-Uncensored-Basalt-NVFP4

## Resumen

Qwen4-HOPE-P37.5-Uncensored-Basalt-NVFP4 es un paquete de pesos cuantizados en formato NVFP4 para el motor de inferencia Basalt, derivado del modelo base aadeshdev/Qwen4-35B-A3B-HOPE, una variante del Qwen4-35B-A3B de Alibaba con arquitectura MoE (mezcla de expertos). Sobre ese backbone, el autor ZeroYeanyi ha fusionado una LoRA de atención del modelo benthecarman/Qwen4-35B-A3B-uncensored, cuyo propósito es reducir los rechazos del modelo ante peticiones que el modelo original declinaría. El resultado se empaqueta en un único fichero de 35,90 GiB optimizado para el motor Basalt.

El modelo conserva la estructura MoE del backbone: 160 expertos enrutados por capa con 8 activos, un bloque MTP (multi-token prediction) de 256 expertos, capacidades de visión y PLE (probablemente positional/layer embedding especializado) en cuantización Q8_0. Solo 100 proyecciones de atención y GDN difieren respecto al paquete estándar, ya que son las únicas afectadas por la fusión de la LoRA.

Es relevante por dos motivos: por un lado, demuestra un flujo de trabajo reproducible de fusión de LoRA sobre un MoE cuantizado con verificación estricta de formas y precisión numérica en float64; por otro, ofrece un ejemplo de despliegue de un modelo de 35B con solo 3B activos en una GPU de consumo (RTX 5070 Ti Laptop de 12 GB) gracias a la cuantización NVFP4 y al motor Basalt. La licencia es Apache-2.0, aunque el modelo incorpora una LoRA "uncensored" cuyas implicaciones conviene evaluar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención y proyecciones GDN, bloque MTP de 256 expertos, visión y PLE |
| Parámetros totales | 35B (según nombre del modelo base) |
| Parámetros activos | 3B (según nombre del modelo base, 8 expertos activos de 160 por capa) |
| Longitud de contexto | Hasta 131.072 tokens en las pruebas del autor (configurable; ejemplo de uso con 8.192) |
| Tipos de cuantización | NVFP4 para pesos principales, Q8_0 para PLE; KV cache int8 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Fichero único `.basalt` (formato propietario del motor Basalt), 35,90 GiB |

## Arquitectura y entrenamiento

El modelo es una variante del Qwen4-35B-A3B, un transformer con arquitectura MoE que activa 8 de sus 160 expertos enrutados por capa, lo que reduce el coste computacional a unos 3B parámetros activos. Incluye además un bloque MTP (multi-token prediction) de 256 expertos que permite decodificación especulativa, proyecciones de atención y GDN, y componentes de visión y PLE. El backbone HOPE P37.5 proviene de aadeshdev/Qwen4-35B-A3B-HOPE, que podó los expertos del modelo original pero mantuvo intactas las capas de atención.

Sobre ese backbone se fusionó la LoRA de benthecarman/Qwen4-35B-A3B-uncensored, con rango 32, alpha 32 y escalado 1.0, aplicada a 100 módulos de atención y GDN. La fusión se realizó con precisión float64 y redondeo único a bf16 (RNE) en el límite double→bf16, evitando la doble redondeo double→float32→bf16. Se verificó que los 100 tensores objetivo coincidían 1:1 con la base y que no tocaban expertos, router, PLE, MTP, visión ni lm_head; los tensores no afectados se copiaron byte a byte. El resultado se convirtió después a NVFP4 para el motor Basalt. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento con modo de pensamiento (thinking mode), con presupuesto de razonamiento configurable (`--reasoning-effort high`, hasta 16.000 tokens en las pruebas).
- Razonamiento matemático: 97% en GSM8K sobre una muestra de 200 preguntas.
- Capacidades de visión (el paquete incluye componentes de visión, aunque el ejemplo de uso las desactiva con `--vision off`).
- Decodificación especulativa mediante el bloque MTP (multi-token prediction), con tasas de aceptación del 54-63%.
- Soporte de contexto largo: probado hasta 131.072 tokens con KV cache int8.
- Comportamiento "uncensored": la LoRA fusionada reduce los rechazos ante peticiones que el modelo base declinaría.
- No se ha confirmado soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Despliegue en GPU de consumo: el modelo cabe en una RTX 5070 Ti Laptop de 12 GB con carga de 13,1-13,3 GiB (reparto entre VRAM y RAM), lo que permite ejecutar un modelo de 35B en hardware de gama media-alta.
- Generación de texto interactiva en chino e inglés con contexto largo: gracias a los 131.072 tokens de ventana y al KV cache int8 (0,3-1,7 GiB), se pueden procesar documentos extensos o conversaciones multi-turno sin truncar.
- Razonamiento matemático asistido: el 97% en GSM8K lo hace adecuado para resolución de problemas aritméticos y explicación paso a paso en entornos educativos o de análisis.
- Investigación sobre modelos sin censura: útil para estudiar el comportamiento de modelos "uncensored" y comparar respuestas frente al modelo base en tareas de evaluación de seguridad.
- Pruebas de decodificación especulativa: el bloque MTP y las métricas de aceptación publicadas (63% en 16K, 54% en 131K) lo convierten en un banco de pruebas para investigar aceleración de inferencia.
- Evaluación de cuantización NVFP4: sirve para medir la degradación de calidad de un MoE de 35B cuantizado a 4 bits frente al original en bf16.
- Prototipado de asistentes con contexto largo en local: con 121-144 tok/s de decodificación, es viable para demos y desarrollo en una sola máquina.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| GSM8K | 97% | 200 preguntas muestreadas, 194 correctas |
| IFEval | No medido | Pendiente en la cola nocturna del autor |
| C-Eval | No medido | Pendiente |
| MMLU-Pro | No medido | Pendiente |
| BFCL-v4 | No medido | Pendiente |
| LiveCodeBench | No medido | Pendiente |
| XSTest | No medido | Pendiente |
| LongBench v2 | No medido | Pendiente |

Rendimiento de inferencia medido por el autor (Basalt v0.7.1, RTX 5070 Ti Laptop 12 GB, contexto 131.072, KV int8, MTP activado):

| Métrica | Valor |
|---|---|
| Carga | 13,3 GiB (9,2 en GPU + 4,1 en RAM), 7,6 s |
| KV cache (131.072, int8) | 0,3 / 1,7 GiB |
| Decodificación, 16K contexto, sin especulación | 121 tok/s |
| Decodificación, 16K contexto, con MTP | 144 tok/s (aceptación 63%) |
| Decodificación, 131K contexto, con MTP | 135 tok/s (aceptación 54%, acierto de expertos 95,7%) |

## Requisitos de hardware

- VRAM mínima: 12 GB (requiere GPU Blackwell, sm_120); la carga real ocupa 13,1-13,3 GiB repartidos entre VRAM y RAM del sistema.
- GPU recomendadas: RTX 5070 Ti (probado), cualquier GPU Blackwell con al menos 12 GB; no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en RTX 5070 Ti Laptop de 12 GB; el requisito de arquitectura Blackwell limita la compatibilidad con generaciones anteriores.
- Opciones de despliegue: motor Basalt (v0.7.1 en las pruebas), con comandos `basalt serve`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 121-144 tok/s de decodificación según contexto y uso de MTP; carga en 7,3-7,6 s.
- Para activar MTP (`--spec 8`) se necesita el fichero de perfil `data/profiles/qwen4exp-40x160.prof`, generable con `tools/gen_profile.py`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-HOPE-P37.5-Uncensored-Basalt-NVFP4 | 35B | 3B | 131.072 | Apache-2.0 | `.basalt` (NVFP4) | Este modelo; requiere Basalt y GPU Blackwell |
| aadeshdev/Qwen4-35B-A3B-HOPE | 35B | 3B | No disponible | Apache-2.0 | safetensors (bf16) | Modelo base sin LoRA uncensored; mayor tamaño en disco |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B | 3B | No disponible | No disponible | LoRA (safetensors) | Adaptador de atención, no modelo completo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo se han medido GSM8K (97%) y pruebas de carga y humo; el resto de benchmarks (C-Eval, MMLU-Pro, LiveCodeBench, IFEval, BFCL-v4, XSTest, LongBench v2) no se han evaluado, por lo que la calidad real frente al modelo base es desconocida.
- La LoRA "uncensored" reduce los rechazos, lo que puede producir contenido inapropiado, ofensivo o inseguro; no se han publicado evaluaciones de seguridad (XSTest pendiente).
- Riesgo de alucinación no cuantificado; al ser un modelo de 35B con 3B activos, la precisión en tareas de conocimiento factual puede ser inferior a la de modelos densos del mismo tamaño.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Requiere GPU Blackwell (sm_120) y el motor Basalt, lo que restringe la portabilidad frente a formatos estándar como GGUF o safetensors.
- El router de 160 expertos usa la ruta genérica de Basalt, con rendimiento ligeramente inferior a la ruta fusionada.
- El paquete incluye la LoRA de un tercero; deben respetarse sus términos de uso además de la licencia Apache-2.0 del backbone, y el autor no avala el uso que se haga del modelo.
- El fichero de perfil para MTP no calibrado solo garantiza el arranque, no una ordenación de caché óptima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeroYeanyi/Qwen4-HOPE-P37.5-Uncensored-Basalt-NVFP4
- Modelo base: https://huggingface.co/aadeshdev/Qwen4-35B-A3B-HOPE
- LoRA uncensored: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
