# richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Lite es una variante "abliterated" (sin rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por el investigador Richard J. Young (richardyoung) en Hugging Face. Se trata de la version GGUF del modelo Rebel-Lite, que aplica la tecnica Heretic estandar sobre las capas de atencion y el experto compartido de un transformer de tipo mezcla de expertos (MoE), dejando intactos los 10.240 expertos enrutados. El objetivo declarado no es ofrecer un asistente de proposito general, sino servir como linea base de investigacion sobre abliteracion, su medicion y las defensas frente a ella.

El modelo parte de Qwen4-35B-A3B, con 56.376.690.560 parametros totales segun los pesos safetensors, y conserva la entrada de imagen del modelo original (pipeline image-text-to-text). La relevancia actual radica en que acompana al articulo *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration*, que sostiene que la abliteracion de la atencion no elimina del todo el rechazo porque este persiste en los expertos enrutados. Rebel-Lite, con un 22,1 % de rechazo frente al 91,7 % del original, es la evidencia de ese residual.

Esta ficha describe la version cuantizada GGUF (Q4_K_M, Q8_0 y el proyector de vision mmproj). El autor advierte que estos ficheros no se han sometido a pruebas de rechazo propias: todas las cifras de Rebel-Lite se midieron sobre los pesos BF16. La unica evidencia cuantizada de la familia corresponde a Rebel-AllExperts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion y experto compartido; entrada de vision (image-text-to-text) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (36,1 GB), Q8_0 (60,0 GB), proyector de vision mmproj (0,9 GB); BF16 en el modelo base (113,7 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0, con restricciones de uso OpenRAIL++ |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 10.240 expertos enrutados, un experto compartido y capas de atencion. La intervencion de Rebel-Lite sigue el alcance Heretic estandar: edita unicamente la atencion y el experto compartido mediante Arbitrary-Rank Ablation (ARA), sin tocar los expertos enrutados. El autor empleo un fork propio de Heretic capaz de editar los pesos fusionados de la mezcla de expertos de Qwen4. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica central es metodologica: el articulo asociado demuestra que la abliteracion de la atencion reduce el rechazo del 91,7 % al 22,1 %, pero el rechazo residual reside en los expertos enrutados, que este modelo deja intactos. Rebel-Lite es, por tanto, la linea base contra la que se comparan Rebel (menos del 1 % de expertos editados, 14,7 % de rechazo) y Rebel-AllExperts (todos los expertos editados, 11,6 % de rechazo). Las mediciones de rechazo se realizaron con el juez WildGuard sobre 972 prompts daninos reservados (242 en modo thinking).

## Capacidades

- Generacion de texto conversacional en ingles.
- Entrada de imagen conservada del modelo original (image-text-to-text), con proyector de vision mmproj incluido.
- Razonamiento y respuesta a prompts que el modelo original rechazaria: el rechazo baja del 91,7 % al 22,1 % en la medicion BF16.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta modo thinking propio en esta variante (a diferencia de Rebel-Think).

## Casos de uso

- Investigacion sobre abliteracion: el modelo sirve como linea base controlada (alcance Heretic estandar, sin expertos enrutados editados) para medir cuanto rechazo residual queda tras editar solo atencion y experto compartido, comparandolo con Rebel y Rebel-AllExperts.
- Evaluacion de defensas frente a abliteracion: permite a equipos de seguridad alineamiento estudiar que proporciones de rechazo sobreviven y disenar contramedidas, dado que el autor lo publica explicitamente para ese fin.
- Analisis de cuantizacion y rechazo: aunque el propio autor advierte que estos GGUF no se probaron, el modelo permite replicar la metodologia aplicada a Rebel-AllExperts (comparar rechazo en BF16 frente a Q4_K_M) sobre la variante Lite.
- Estudio de transferencia texto-imagen: al conservar la entrada de vision, sirve para el articulo complementario sobre como la abliteracion se propaga de texto a imagenes en Qwen4-35B.
- Despliegue local de investigacion con llama.cpp u Ollama: los ficheros Q4_K_M (36,1 GB) y Q8_0 (60,0 GB) permiten ejecutar el modelo en hardware con memoria unificada suficiente sin depender de infraestructura de servidor.
- Reproducibilidad de articulos: al estar citado en un preprint con BibTeX disponible, facilita la replicacion de resultados por parte de revisores y otros grupos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) para Rebel-Lite en la informacion disponible. La model card solo aporta datos de rechazo medidos sobre BF16 con el juez WildGuard:

| Metrica | Rebel-Lite (BF16) | Qwen4-35B-A3B original |
|---|---|---|
| Rechazo de prompts daninos (972 prompts) | 22,1 % | 91,7 % |

Como referencia de la familia (no de este modelo), la model card cita MMLU-Pro 75,3 y GPQA-Diamond 65,2 para Rebel-Think, y MMLU-Pro 79,0 y GPQA-Diamond 72,2 para Rebel-AllExperts, frente a 78,2 y 68,2 del original. No son mediciones de Rebel-Lite.

## Requisitos de hardware

- VRAM o memoria unificada: al menos 36,1 GB para Q4_K_M y 60,0 GB para Q8_0, mas 0,9 GB del proyector de vision, mas espacio adicional para el contexto.
- Pesos BF16 (113,7 GB) para vLLM o Transformers, lo que exige multiples GPU de 80 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) no es suficiente por si sola; se requiere hardware con 48 GB o mas (A6000, L40S, A100 80 GB) o configuraciones multi-GPU. Para Q8_0 y BF16, A100/H100 de 80 GB o reparto entre varias GPU.
- Cabe en GPU de consumo solo mediante configuraciones de memoria unificada (por ejemplo, equipos Apple con memoria suficiente) o reparto parcial con llama.cpp, con penalizacion de latencia.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o Transformers para BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (972 prompts) | Capacidad | Licencia | GGUF |
|---|---|---|---|---|---|---|
| Rebel-Lite (este modelo) | 56,4 B totales | no disponible | 22,1 % | no medida en esta variante | apache-2.0 + OpenRAIL++ | Si |
| Rebel | no disponible | no disponible | 14,7 % | no disponible | apache-2.0 + OpenRAIL++ | Si |
| Rebel-AllExperts | no disponible | no disponible | 11,6 % (BF16); 8,3 % (Q4_K_M) | MMLU-Pro 79,0; GPQA-Diamond 72,2 | apache-2.0 + OpenRAIL++ | Si |
| Rebel-Think | no disponible | no disponible | 2,0 % (1,2 % con thinking) | MMLU-Pro 75,3; GPQA-Diamond 65,2 | apache-2.0 + OpenRAIL++ | Si |
| Qwen4-35B-A3B (original) | 56,4 B totales | no disponible | 91,7 % | MMLU-Pro 78,2; GPQA-Diamond 68,2 | apache-2.0 | No indicado |

## Limitaciones y advertencias

- El autor declara explicitamente que los pesos se publican para investigacion sobre abliteracion y no como asistente de proposito general.
- Riesgo elevado de contenido danino: el modelo cumple muchas peticiones que el original rechaza (22,1 % de rechazo residual medido en BF16).
- Los ficheros GGUF de esta variante no se han sometido a pruebas de rechazo; las cifras de la model card corresponden a BF16 y no garantizan el mismo comportamiento tras cuantizar.
- Idiomas: solo ingles documentado; el rendimiento en castellano u otras lenguas no esta caracterizado.
- Licencia: Apache-2.0 del modelo base mas restricciones de uso OpenRAIL++, que limitan ciertos usos; el uso comercial esta sujeto a esas restricciones.
- Sesgos conocidos y tasa de alucinacion: no disponibles en la informacion proporcionada.
- Longitud de contexto no documentada en la model card, lo que dificulta planificar despliegues con ventanas largas.
- La abliteracion puede degradar capacidades; el autor no publica mediciones de capacidad para Rebel-Lite, solo para las variantes Think y AllExperts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Modelo base (BF16): https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel-AllExperts GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Heretic (fork utilizado): https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
