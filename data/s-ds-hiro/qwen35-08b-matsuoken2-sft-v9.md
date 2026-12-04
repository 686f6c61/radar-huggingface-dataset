# s-ds-hiro/qwen35-08b-matsuoken2-sft-v9

## Resumen

`qwen35-08b-matsuoken2-sft-v9` es un ajuste fino supervisado (SFT) del modelo `Qwen/Qwen3.5-0.8B` de Alibaba, desarrollado por el usuario `s-ds-hiro` en el contexto del curso de LLM "松尾研 LLM講座2 2026" (Matsuo Lab). Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura transformer de aproximadamente 853 millones de parametros, orientado a tareas de pregunta-respuesta sobre contexto documental en japones, especialmente QA extractivo y multi-salto sobre articulos de Wikipedia.

El modelo parte de una cadena de ajustes previos (v8, v9) y se entrena mediante LoRA SFT (r=32, alpha=64) sobre un conjunto de datasets publicos de QA japones (auto-wiki-qa, JEMHopQA, JSQuAD, NIILC QA, JaQuAD) y datos sinteticos derivados de fragmentos de Wikipedia. El objetivo es que el modelo responda preguntas cuando se le proporciona contexto recuperado, simulando un escenario RAG (retrieval-augmented generation).

Su relevancia radica en ser un ejemplo de ajuste fino de bajo coste sobre un modelo pequeno (sub-1000M) para una tarea concreta en un idioma no ingles, con licencia Apache 2.0, lo que facilita su inspeccion y reutilizacion. No obstante, la informacion publica disponible es muy limitada y no se han publicado benchmarks ni especificaciones detalladas de contexto o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 852.985.920 (aprox. 853M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura original de `Qwen/Qwen3.5-0.8B` (revision `2fc06364715b967f1860aea9cf38778875588b17`) sin cambios estructurales; el ajuste se realizo mediante LoRA y posterior fusion (merge) de los adaptadores en los pesos base. El entrenamiento se ejecuto con `r=32`, `lora_alpha=64`, `dropout=0.05`, `learning_rate=1e-5`, `num_epochs=1.0`, `seed=42`, `neftune_noise_alpha=5.0`, `cid_loss_weight=1.5` y `ans_boundary_weight=1.5`, con `include_section_heading=True`.

Los datos de entrenamiento combinan cinco fuentes de QA japones (auto-wiki-qa, JEMHopQA, JSQuAD/JGLUE, NIILC QA y JaQuAD) mas un conjunto sintetico `corpus_2hop_syn` derivado de fragmentos de Wikipedia. El numero de filas usadas por fuente (antes de repeticion) fue: awq1=2200, chain=2600, corpus_2hop_syn=17, jaquad=1800, jemhop=536, jsquad=1500, niilc=132. Las preguntas se reformularon para incluir contexto de recuperacion ("retrieval context") mediante reglas mecanicas y reescritura con el propio modelo base, con verificacion automatica. No se menciona el uso de RLHF ni DPO; se trata exclusivamente de SFT supervisado.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre contexto documental (QA extractivo y multi-salto).
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text` declarado), aunque no se detallan capacidades visuales concretas.
- Manejo de preguntas de tipo "bridge" y "comparison" (procedentes de JEMHopQA) en japones.
- Respuesta condicionada a fragmentos de Wikipedia recuperados (escenario RAG).
- Capacidad multilingue no documentada; el entrenamiento se centra en japones.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso agentico.
- No se documenta modo "thinking" ni etiquetas think en la informacion disponible.

## Casos de uso

- QA sobre documentacion interna en japones: el modelo puede recibir fragmentos recuperados de una base documental y generar respuestas extractivas, adecuado por su entrenamiento especifico en contexto QA.
- Sistemas RAG para Wikipedia japonesa: integrado en un pipeline de recuperacion + generacion, responde preguntas multi-salto usando los fragmentos como contexto.
- Asistente de soporte tecnico en japones: con contexto inyectado (manuales, FAQs), genera respuestas acotadas al material proporcionado.
- Prototipado educativo de pipelines SFT: sirve como ejemplo reproducible de ajuste LoRA sobre un modelo sub-1000M con licencia permisiva.
- Extraccion de respuestas en tareas de comprension lectora: util para evaluar modelos pequenos en benchmarks japoneses tipo JSQuAD o JaQuAD.
- Experimentacion con modelos multimodales ligeros: al declarar pipeline image-text-to-text, permite explorar tareas imagen-texto en entornos con recursos limitados, aunque las capacidades visuales no estan documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 853M parametros, en fp16 requiere aproximadamente 1,7 GB de pesos; en cuantizacion int8 alrededor de 0,9 GB; en int4 alrededor de 0,5 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargar el modelo en cuantizacion; para fp16 se recomienda 6-8 GB.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (libreria declarada); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, aunque al ser safetensors de transformers es probable su conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen35-08b-matsuoken2-sft-v9 | 853M | no disponible | Apache 2.0 | SFT en japones sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache 2.0 | Modelo base multimodal sin ajuste especifico de QA japones |
| Modelos QA japoneses pequenos (p. ej. variantes de llm-jp) | variable | no disponible | variable | No se dispone de datos comparativos verificados |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real es desconocido.
- Entrenado principalmente con datos en japones; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: al ser un modelo pequeno (853M) con SFT sobre QA, puede generar respuestas plausibles pero incorrectas cuando el contexto es ambiguo o insuficiente.
- Sesgos: los datasets de origen (Wikipedia, JEMHopQA, etc.) pueden introducir sesgos propios del contenido enciclopedico japones.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las licencias de los datasets de entrenamiento (CC BY-SA 3.0/4.0) si se redistribuye el modelo o derivados; el autor indica que no redistribuye los datos originales.
- La model card menciona "v10" en el titulo mientras el ID del repositorio es "v9", lo que puede generar confusion sobre la version exacta.
- Capacidades multimodales declaradas pero no documentadas: no se especifica que tareas imagen-texto soporta realmente.
- No se documenta soporte de tool calling ni comportamiento agentico, por lo que no es adecuado para pipelines que dependan de ello sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v9
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de pesos iniciales: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v8-soup-blend
- Dataset de fragmentos: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
