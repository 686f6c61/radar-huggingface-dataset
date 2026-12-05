# s-ds-hiro/qwen35-08b-matsuoken2-sft-v3

## Resumen

Qwen3.5-0.8B Matsuoken2 SFT v3 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario s-ds-hiro en el marco del curso de LLM "Matsuo Lab LLM Course 2" de 2026 como proyecto final. El modelo parte de la arquitectura original de Qwen3.5 (aproximadamente 853 millones de parametros segun los pesos en safetensors) y se ha entrenado mediante LoRA sobre el modelo base, fusionando despues los adaptadores para conservar la arquitectura nativa. El pipeline declarado es image-text-to-text, lo que indica que hereda la capacidad multimodal del modelo base.

El objetivo del ajuste es especializar al modelo en tareas de respuesta a preguntas (QA) en japones con contexto de recuperacion (RAG), usando un conjunto de datos compuesto por datasets publicos de QA japoneses y fragmentos de Wikipedia en japones. Se trata, por tanto, de un modelo de investigacion academica orientado a evaluar tecnicas de SFT con contexto recuperado, no de un modelo de proposito general listo para produccion.

La relevancia de esta ficha radica en que documenta un caso concreto de fine-tuning de un modelo pequeno (sub-1000M) para QA japones con RAG, con licencia Apache 2.0 y pesos en formato safetensors compatibles con transformers. Es util como referencia para quien quiera reproducir el pipeline o comparar estrategias de SFT sobre modelos compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B); pipeline image-text-to-text |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado principalmente con datos en japones) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.5-0.8B original, sin cambios estructurales: se aplico un ajuste LoRA (r=16, lora_alpha=32, learning_rate=0.0001, num_epochs=2, seed=43, cid_loss_weight=1.5) y posteriormente se fusionaron los adaptadores en los pesos base. El entrenamiento se realizo sobre el modelo base en la revision 2fc06364715b967f1860aea9cf38778875588b17, con licencia Apache 2.0.

Los datos de entrenamiento combinan cuatro fuentes: cl-nagoya/auto-wiki-qa (con problemas de dos articulos construidos mecanicamente mediante reglas de cadena, sin uso de LLM), JEMHopQA (particion train, preguntas de tipo constructivo y no Yes/No, tras exclusion de validacion cruzada), JSQuAD/JGLUE (particion train) y NIILC QA (particiones dev y test). Todos los datasets tienen licencia CC BY-SA 4.0, y en todos los casos se transformaron mecanicamente a un formato de entrenamiento con resultados de recuperacion de fragmentos como contexto. La mezcla de contexto declarada es context_mix={"k6_s2_qctx_focus_none": 0.6, "current": 0.25, "k6_s2_qctx_focus_none@after1": 0.15}, con rank2_repeat=3 y jemhop_repeat=2. No se redistribuyen los datasets originales.

## Capacidades

- Generacion de texto y respuesta a preguntas en japones, especialmente en escenarios con contexto recuperado (RAG).
- Respuesta a preguntas multi-salto (multi-hop) gracias al entrenamiento con JEMHopQA.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque no se documenta su alcance tras el SFT.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no documentadas; el entrenamiento se centra en japones.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion.

## Casos de uso

- Respuesta a preguntas sobre Wikipedia en japones: el modelo se entreno especificamente con fragmentos de Wikipedia como contexto, por lo que puede integrarse en un pipeline RAG que recupere articulos y genere respuestas citando el contexto.
- Sistemas de QA multi-salto: el uso de JEMHopQA permite abordar preguntas que requieren combinar informacion de varias entidades o pasajes.
- Evaluacion academica de tecnicas de SFT: sirve como baseline reproducible para comparar estrategias de LoRA, mezcla de contexto y repeticion de datos en modelos pequenos.
- Prototipado de asistentes documentales en japones: con 853M de parametros y licencia Apache 2.0, es adecuado para entornos de desarrollo con recursos limitados.
- Extraccion de respuestas en dominios con documentacion estructurada: al haberse entrenado con contextos recuperados, puede emplearse para tareas de lectura comprensiva sobre pasajes.
- Investigacion en modelos multimodales pequenos: al heredar el pipeline image-text-to-text, permite experimentar con ajustes sobre entradas imagen-texto, aunque su comportamiento en esta modalidad no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 852.985.920 parametros, en precision completa (fp32) serian aproximadamente 3,4 GB; en fp16/bf16 unos 1,7 GB; en cuantizacion de 8 bits alrededor de 0,9 GB y en 4 bits aproximadamente 0,5 GB. Estas cifras son estimaciones teoricas a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM deberia poder ejecutar el modelo en fp16; para fp32 se recomienda al menos 8 GB. GPU de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, especialmente con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas en la informacion, aunque al ser un transformer estandar de Qwen3.5 es probable su compatibilidad con dichos frameworks.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v3 | 852.985.920 | no disponible | apache-2.0 | SFT LoRA sobre Qwen3.5-0.8B, QA japones con RAG |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | apache-2.0 | Modelo base sin ajuste; pipeline image-text-to-text |
| Otros modelos de ~1B para QA japones | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; solo se puede contrastar con el modelo base del que deriva.

## Limitaciones y advertencias

- El modelo es un ajuste academico de un curso; no se documentan evaluaciones formales de calidad ni benchmarks.
- El entrenamiento se limita a japones y a tareas de QA con contexto recuperado; su rendimiento fuera de ese dominio es incierto.
- Riesgo de alucinacion: al ser un modelo pequeno (853M) ajustado con SFT, puede generar respuestas plausibles pero incorrectas, especialmente sin contexto de recuperacion.
- Sesgos conocidos: no documentados; los datasets de origen (Wikipedia, JGLUE, JEMHopQA, NIILC) pueden introducir sesgos propios.
- Restricciones de licencia: los pesos del modelo son Apache 2.0, pero los datasets de entrenamiento son CC BY-SA 4.0; aunque no se redistribuyen, conviene revisar las obligaciones de atribucion si se reutiliza el modelo en productos derivados.
- No se documenta la longitud de contexto soportada ni el comportamiento multimodal tras el SFT.
- El numero de descargas (18) y likes (0) indica baja adopcion; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de fragmentos: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
