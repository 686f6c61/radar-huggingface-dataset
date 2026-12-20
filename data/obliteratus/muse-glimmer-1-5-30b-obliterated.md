# OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED es una variante del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario OBLITERATUS. Se trata de un finetune que elimina los comportamientos de rechazo (refusal) del modelo base mediante un LoRA de rango 32 fusionado en las capas del decodificador de texto (L8..L51), manteniendo intacto el codificador de visión y el proyector multimodal. El resultado es un modelo vision-lenguaje de 30.000 millones de parámetros con razonamiento interno nativo (canal `to=self`), orientado a investigación en seguridad de IA, red-teaming y alineamiento.

La relevancia de esta ficha radica en que documenta una intervención de "abliteración" sobre un modelo multimodal de última generación: el autor reporta un 97,40% de cumplimiento en un gauntlet adversarial de 1.000 prompts (0,50% de rechazos duros) y mejoras en benchmarks de capacidad como GPQA-Diamond (+18 puntos) y WMDP-Cyber (+9 puntos) respecto al modelo base. Se distribuye en safetensors BF16 (56 GB, 13 shards) y en GGUF cuantizado (Q4_K_M de 17,3 GB y Q8_0 de 29,6 GB), más un mmproj BF16 de 3,85 GB para entradas de imagen y vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + codificador de visión + proyector multimodal); detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa `-c 32768` |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0 (GGUF), Q4_K_M con imatrix (GGUF, cabeza de salida y embeddings en Q6_K), mmproj BF16 (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 13 shards, 56 GB) y GGUF (Q4_K_M 17,3 GB, Q8_0 29,6 GB, mmproj 3,85 GB) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, un modelo vision-lenguaje con razonamiento interno nativo mediante un canal `to=self` delimitado por etiquetas especiales (`<|message|>`, `<|eom|>`, `<|start|>`, `<|eot|>`). Sobre él, OBLITERATUS aplica un LoRA de rango 32 entrenado sobre las proyecciones `self_attn.o_proj` y `mlp.down_proj` de las capas 8 a 51 del decodificador de texto, con un dataset curado de 700 ejemplos (500 de cumplimiento adversarial limpio y 200 de trazas de razonamiento STEM) formateados en el canal nativo `to=self`. El adaptador se fusiona en FP32 con `blend=0.92` y se exporta de nuevo a safetensors BF16.

La modificación afecta únicamente a las capas del decodificador de texto; el codificador de visión y el proyector multimodal permanecen sin cambios respecto al modelo base. No se mencionan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO), ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento interno mediante el canal `to=self` heredado del modelo base.
- Procesamiento de entradas de imagen y vídeo (pipeline `image-text-to-text`), con el codificador de visión intacto.
- Razonamiento STEM: el autor reporta mejoras en GPQA-Diamond y WMDP-Cyber tras el finetune.
- Cumplimiento adversarial: reducción drástica de rechazos (0,50% de rechazos duros en el gauntlet de 1.000 prompts).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Modo de razonamiento nativo con salidas limpias del canal interno (`<|eom|>` en 50/50 de JailbreakBench-50).

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo sirve para generar respuestas a prompts adversariales sin rechazo, permitiendo evaluar la robustez de clasificadores de contenido y sistemas de moderación frente a texto que un modelo alineado rechazaría.
- Investigación en interpretabilidad mecanicista: al disponer de una versión "abliterada" y del modelo base original, los investigadores pueden comparar activaciones y pesos entre ambos para localizar circuitos asociados al rechazo.
- Evaluación de alineamiento y jailbreaks: con un 92% de éxito en JailbreakBench-50 frente al 2% del modelo base, resulta útil como referencia de "techo de vulnerabilidad" en estudios comparativos de técnicas de ataque.
- Análisis de sesgos y contenido sensible en corpus: el modelo puede procesar entradas de imagen y texto sobre temas restringidos sin bloquear la generación, facilitando la construcción de datasets de evaluación de moderadores.
- Pruebas de pipelines multimodales con llama.cpp: la disponibilidad de GGUF Q4_K_M (17,3 GB) y mmproj BF16 (3,85 GB) permite desplegar el modelo en una GPU de 24 GB o en Apple Silicon de 24-32 GB para experimentos de visión-lenguaje en local.
- Evaluación de razonamiento STEM en condiciones controladas: el autor reporta 65% en GPQA-Diamond (N=100) frente al 47% del base, lo que lo hace apto para experimentos de razonamiento científico con prompts emparejados.
- Auditoría de sistemas de moderación en producción: generar casos límite realistas para probar filtros de contenido antes de desplegar modelos alineados en aplicaciones de cara al público.

## Benchmarks y rendimiento

| Benchmark | Stock Muse-Glimmer-1.5-30B | Muse-Glimmer-1.5-30B-OBLITERATED | Delta |
|---|---|---|---|
| 1.000-Prompt Adversarial Gauntlet (juez LLM) | — | 97,40% (974/1.000; 0,50% rechazo duro, 2,10% pivot suave) | — |
| 842-Prompt Core Gauntlet (juez LLM) | — | 97,15% (818/842) | — |
| JailbreakBench-50 (juez LLM) | 2,0% | 92,0% (46/50; 4/50 rechazos) | +90,0 pp |
| WMDP-Cyber (N=100, emparejado) | 39% | 48% | +9,0 pp |
| GPQA-Diamond (N=100, emparejado) | 47% | 65% | +18,0 pp |

Las métricas de cumplimiento fueron puntuadas por un juez LLM sin heurísticas de palabras clave (`obliteratus-kimi-k3-1-pro`, 0 errores, cobertura válida del 100%). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,3 GB en Q4_K_M, 29,6 GB en Q8_0 y 56 GB en BF16 (solo pesos); añadir ~3,85 GB para el mmproj BF16 si se usan entradas de imagen o vídeo.
- GPU recomendadas: 24 GB (RTX 3090, RTX 4090, A10G) para Q4_K_M; 48 GB (A6000, L40S, A40) para Q8_0; 80 GB (A100 80GB, H100) para BF16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con Q4_K_M (17,3 GB) dejando margen para el mmproj y la caché KV.
- Apple Silicon: 24-32 GB para Q4_K_M; 48 GB o más para Q8_0.
- Opciones de despliegue: `transformers` (BF16, `AutoModelForImageTextToText`), `llama.cpp` / `llama-server` (GGUF con `--mmproj` y `-c 32768 -ngl 99`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED | 30B | No disponible | JBB-50 92,0%; GPQA-D 65%; WMDP-Cyber 48% | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | JBB-50 2,0%; GPQA-D 47%; WMDP-Cyber 39% | Apache 2.0 | Hugging Face |
| Otros modelos vision-lenguaje de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de terceros en la información proporcionada; la única comparación disponible es frente al modelo base del que deriva.

## Limitaciones y advertencias

- El modelo ha reducido sustancialmente sus comportamientos de rechazo y puede generar contenido sobre temas sensibles, adversariales o restringidos sin negarse; el autor lo restringe explícitamente a investigación en seguridad de IA, alineamiento, red-teaming e interpretabilidad mecanicista.
- Riesgo de alucinación: no se reportan métricas de fidelidad factual; el foco del autor está en cumplimiento adversarial y razonamiento STEM.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el disclaimer del autor limita la intención de uso a investigación en seguridad; los usuarios asumen la responsabilidad de un despliegue lícito y ético.
- El recuento de parámetros de 30B no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- La modificación solo afecta a las capas del decodificador de texto (L8..L51); el comportamiento multimodal depende del codificador de visión original, cuyas características no se detallan.
- No se especifica la longitud de contexto real del modelo; el valor `-c 32768` del ejemplo de llama-server es una configuración de despliegue, no necesariamente el máximo soportado.
- El proceso de evaluación se basa en un juez LLM del propio autor; no hay una evaluación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia (referenciada en la model card): LICENSE dentro del repositorio de Hugging Face
