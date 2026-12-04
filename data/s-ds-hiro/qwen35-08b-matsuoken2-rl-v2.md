# s-ds-hiro/qwen35-08b-matsuoken2-rl-v2

## Resumen

`s-ds-hiro/qwen35-08b-matsuoken2-rl-v2` es un ajuste fino del modelo multimodal `Qwen/Qwen3.5-0.8B` de Alibaba, desarrollado por el usuario independiente s-ds-hiro en el marco del curso de LLM "Matsuo Lab LLM Lecture 2 2026" (Universidad de Tokio). El modelo parte de un SFT previo del mismo autor (`qwen35-08b-matsuoken2-sft-v8`) y aplica un postentrenamiento con refuerzo (GRPO) guiado por una recompensa ligada directamente a metricas de competicion sobre tareas de QA en japones con contexto recuperado. El resultado se obtiene fusionando el adaptador LoRA en los pesos base e interpolando con WiSE-FT (alpha=0.5).

Se trata de un modelo pequeno (852.985.920 parametros reales segun safetensors, ~0,85B) con pipeline image-text-to-text, es decir, conserva la capacidad de entrada de imagen del Qwen3.5 base. La arquitectura, el vocabulario y la plantilla de chat no se han modificado respecto al modelo original: solo cambian los pesos. El interes practico esta en que demuestra un flujo completo de RL con recompensas de metrica sobre un modelo de menos de mil millones de parametros, con licencia Apache 2.0 y pesos en safetensors compatibles con transformers.

La relevancia es acotada: es un artefacto de investigacion educativa, con 11 descargas y sin likes en el momento de la consulta, orientado a tareas de question answering en japones sobre corpus tipo Wikipedia. No obstante, su licencia permisiva y su tamano lo hacen utilizable como punto de partida para experimentos de RLHF/GRPO en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), sin cambios estructurales respecto al base |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible oficialmente; los datos de entrenamiento son en japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer multimodal con entrada de texto e imagen (pipeline image-text-to-text). El autor indica explicitamente que no se han alterado arquitectura, vocabulario ni plantilla de chat; el ajuste se realiza mediante LoRA (r=32, alpha=64, lr=1,2e-05) sobre el checkpoint SFT `qwen35-08b-matsuoken2-sft-v8`, seguido de fusion del adaptador en los pesos base e interpolacion WiSE-FT con alpha=0.5.

El postentrenamiento usa GRPO (`rl_mode=grpo`) con `kl_beta=0.04`, un coeficiente de anclaje al SFT (`sft_anchor_coef=0.1`) e inyeccion de ancla dorada en caso de fallo (`inject_gold_anchor_on_miss=True`). Los datos de entrenamiento son exclusivamente japoneses y de tipo QA con contexto recuperado: `cl-nagoya/auto-wiki-qa`, JEMHopQA, JSQuAD/JGLUE, NIILC QA y JaQuAD, ademas de un conjunto de chunks derivado de Wikipedia japonesa (`bumbuboon/llm-course-final-2026`). Todos los conjuntos son CC BY-SA (4.0 o 3.0) y el autor declara que la seleccion de datos, el calculo de recompensas y la inyeccion de anclas se hicieron con procesos mecanicos y modelos derivados propios, sin intervencion manual ni modelos no autorizados.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas y de razonamiento multi-salto sobre contexto recuperado en japones.
- Entrada multimodal de imagen (herencia del pipeline image-text-to-text del base), aunque el ajuste se ha centrado en QA textual.
- Razonamiento sobre contexto largo de documentos tipo Wikipedia (chunks recuperados).
- Capacidad de responder en formato conversacional segun la plantilla de chat original de Qwen3.5.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento cubre preguntas multi-salto de JEMHopQA, lo que sugiere cierta tolerancia a razonamiento encadenado, sin garantias formales.
- Capacidades multilingues: no documentadas; el entrenamiento es monolingue en japones.
- Modo thinking explicito: no documentado.

## Casos de uso

- Question answering sobre Wikipedia japonesa: el modelo esta entrenado con chunks recuperados de Wikipedia y datasets de QA japoneses, por lo que encaja en pipelines RAG donde se le pasa contexto y una pregunta.
- Evaluacion de sistemas de recuperacion (retrieval): al estar optimizado contra metricas de QA con contexto, sirve como componente de respuesta en pruebas de pipelines de busqueda documental en japones.
- Experimentacion academica con GRPO: su tamano (~0,85B) y licencia Apache 2.0 permiten reproducir el flujo de RL con recompensas de metrica en una sola GPU.
- Prototipado de asistentes documentales en japones: para demos internas de atencion al cliente sobre base de conocimiento, con la advertencia de que no hay evaluacion publica de robustez.
- Fine-tuning posterior como base: al conservar arquitectura y tokenizador de Qwen3.5-0.8B, puede reutilizarse como checkpoint de partida para SFT adicional en dominios japoneses.
- Investigacion sobre interpolacion WiSE-FT: el checkpoint documenta el uso de alpha=0.5, lo que lo hace util como referencia reproducible de esta tecnica.
- Tareas multimodales ligeras: al mantener el pipeline image-text-to-text, puede emplearse en pruebas de descripcion de imagen o VQA, aunque sin datos que respalden su calidad en esa modalidad tras el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7 GB solo para pesos (0,85B x 2 bytes), mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: ~0,9 GB de pesos; en 4 bits: ~0,5 GB, aunque no se distribuyen cuantizaciones oficiales.
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) e incluso en GPUs de 4-6 GB con cuantizacion.
- Despliegue: compatible con transformers; para servirlo se puede usar vLLM o TGI (sujeto a soporte de la arquitectura qwen3_5 en la version correspondiente), y llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| s-ds-hiro/qwen35-08b-matsuoken2-rl-v2 | ~0,85B | no disponible | Apache 2.0 | Ajuste GRPO en japones sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | Apache 2.0 | Modelo base multimodal, sin ajuste especifico de QA japones |
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v8 | ~0,85B | no disponible | Apache 2.0 | Checkpoint SFT previo del mismo autor, punto de partida del RL |
| cl-nagoya/auto-wiki-qa (dataset, no modelo) | no aplica | no aplica | CC BY-SA 4.0 | Fuente de datos; se cita como referencia del dominio |

No se dispone de resultados de benchmarks que permitan comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- Modelo de investigacion educativa: no hay evaluacion publica de calidad, robustez ni seguridad; 11 descargas y 0 likes en el momento de la consulta.
- Entrenamiento exclusivamente en japones: el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion: al ser un modelo de ~0,85B ajustado para QA extractiva, puede generar respuestas plausibles pero no sustentadas en el contexto, especialmente fuera del dominio de Wikipedia japonesa.
- Sesgos: los datasets de origen (Wikipedia, JGLUE, JEMHopQA, JaQuAD) pueden introducir sesgos de cobertura y estilo; no se documenta ninguna mitigacion.
- Restricciones de licencia: los pesos son Apache 2.0, pero los datos de entrenamiento son CC BY-SA 3.0/4.0, lo que puede imponer obligaciones de atribucion y compartir-igual si se redistribuyen derivados que incorporen contenido de esos corpus.
- Contexto maximo no documentado: no se puede garantizar el comportamiento con entradas largas.
- Sin cuantizaciones oficiales ni soporte verificado en llama.cpp/Ollama.
- El autor declara no haber usado intervencion humana en la seleccion de datos ni modelos no autorizados, pero no se aportan artefactos de verificacion independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-rl-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint SFT previo: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v8
- Dataset de chunks: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
