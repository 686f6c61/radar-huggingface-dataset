# Orthosie/phobos-1

## Resumen

phobos-1 es un modelo de lenguaje conversacional publicado por Orthosie en Hugging Face, distribuido exclusivamente en formato GGUF y derivado de Qwen2.5-1.5B-Instruct. El repositorio contiene un unico archivo de pesos cuantizado en Q4_K_M, lo que reduce el modelo a aproximadamente 1 GB, y esta preparado para su uso directo con llama.cpp y Ollama. El autor indica que el ajuste fino y la conversion a GGUF se realizaron con Unsloth.

El modelo resuelve el caso de uso de inferencia local en hardware modesto: al partir de una base de 1.543.714.304 parametros (1,5B) y ofrecer una cuantizacion Q4_K_M, puede ejecutarse en CPU o en GPUs de consumo con poca VRAM. La model card no documenta el dataset de ajuste fino, la licencia, los idiomas soportados ni resultados de evaluacion, por lo que su adopcion en produccion requiere validacion propia.

La relevancia de phobos-1 es limitada y experimental: se trata de un derivado de Qwen2.5-1.5B-Instruct sin benchmarks publicados ni traccion en el Hub (0 descargas, 0 likes en el momento de la consulta). Su interes principal es como ejemplo de pipeline Unsloth -> GGUF y como base ligera para prototipos conversacionales en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct; detalles no disponibles) |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); compatible con Ollama via Modelfile incluido |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal y mecanismos propios de la familia Qwen2 (RoPE, normalizacion RMSNorm y sesgos de atencion QKV, segun la arquitectura Qwen2 estandar). El autor no documenta modificaciones estructurales respecto a la base.

El proceso de entrenamiento descrito en la model card se limita a indicar que el modelo fue ajustado (finetuned) y convertido a GGUF usando Unsloth, con el reclamo de un entrenamiento "2x mas rapido" gracias a dicha herramienta. No se especifican el numero de tokens de ajuste fino, la composicion del dataset, si hubo RLHF, DPO o cualquier otra etapa de alineacion posterior, ni hiperparametros de entrenamiento. Tampoco se detalla si se aplicaron tecnicas como LoRA o QLoRA durante el ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-1.5B-Instruct.
- Instrucciones y respuesta a prompts en formato chat; la model card menciona el uso de `--jinja` en llama.cpp, lo que sugiere plantilla de chat compatible con Jinja.
- Soporte de razonamiento basico y matematicas simples, limitado por el tamano de 1,5B parametros (no verificado con benchmarks).
- Generacion de codigo basica, sujeta a las limitaciones de un modelo de 1,5B.
- Compatibilidad con llama.cpp y Ollama para despliegue local.
- Tool calling / function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (thinking mode, vision, audio): no documentadas. La model card menciona un comando `llama-mtmd-cli` "para modelos multimodales", pero no confirma que phobos-1 sea multimodal.

## Casos de uso

- Prototipado de chatbots locales: el modelo puede desplegarse con `llama-cli -hf Orthosie/phobos-1 --jinja` o mediante el Modelfile de Ollama incluido, lo que permite tener un asistente conversacional funcional en un portatil sin GPU dedicada gracias al tamano de 1 GB en Q4_K_M.
- Inferencia en CPU y dispositivos de borde: con 1,5B parametros cuantizados a Q4_K_M, es viable ejecutarlo en Raspberry Pi de gama alta, mini-PC o portatiles sin GPU, para tareas de generacion de texto de baja latencia y bajo coste.
- Clasificacion y extraccion de informacion simple: reformulando la tarea como prompt conversacional, puede usarse para etiquetar textos, resumir parrafos cortos o extraer entidades en pipelines offline.
- Generacion de respuestas en asistentes de documentacion interna: al ser un modelo pequeno, encaja en entornos con requisitos de privacidad donde los datos no pueden salir a la nube, ejecutandose localmente con llama.cpp.
- Educacion y experimentacion con fine-tuning: al estar construido con Unsloth y publicado en GGUF, sirve como base para experimentos de ajuste fino con LoRA/QLoRA en GPUs de consumo (por ejemplo, RTX 3060 o superiores).
- Pruebas de integracion de llama.cpp y Ollama en CI: el repositorio incluye un Modelfile de Ollama, lo que facilita usarlo como modelo de humo en tests de integracion de pipelines de despliegue de LLM.
- Generacion de texto creativo breve: cuentos, descripciones o borradores, con la advertencia de que la calidad sera inferior a la de modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el archivo Q4_K_M; con overhead de contexto y runtime, entre 1,5 y 2,5 GB en funcion de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre, como GTX 1650, RTX 3050, RTX 4060 o superiores. En GPUs de datacenter (A100, H100) funcionaria, pero esta sobredimensionado para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM; tambien puede ejecutarse integramente en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (Modelfile incluido) y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI, que normalmente requieren pesos en safetensors.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa para un modelo de 1,5B en Q4_K_M, en CPU moderna se esperan decenas de tokens por segundo y en GPU consumer cientos, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orthosie/phobos-1 | 1,5B | no disponible | GGUF (Q4_K_M) | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun model card oficial de Qwen) | safetensors, GGUF | Apache 2.0 (segun model card oficial) | Hugging Face, ampliamente adoptado |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens (segun model card oficial) | safetensors, GGUF | Llama 3.2 Community License | Hugging Face |
| google/gemma-2-2b-it | 2,6B | 8.192 tokens (segun model card oficial) | safetensors, GGUF | Gemma Terms of Use | Hugging Face |

Nota: los datos de los modelos comparativos provienen de sus model cards oficiales; los de phobos-1 no estan documentados en la informacion disponible. phobos-1 carece de benchmarks publicados, por lo que no es posible comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o consultar el repositorio antes de usarlo en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, razonamiento, codigo o matematicas.
- Sin documentacion del dataset de ajuste fino: se desconocen los sesgos introducidos por el entrenamiento y la posible contaminacion de datos.
- Riesgo de alucinacion: inherente a los modelos de 1,5B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Contexto no documentado: se desconoce la ventana de contexto efectiva; no se debe asumir la de Qwen2.5-1.5B-Instruct sin verificacion.
- Idiomas no documentados: aunque la base Qwen2.5 es multilingue, no se confirma que el ajuste fino haya preservado esa capacidad.
- Traccion nula en el Hub: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Un solo archivo de cuantizacion (Q4_K_M): no hay opciones de mayor o menor precision para ajustar el equilibrio calidad/rendimiento.
- Fecha de creacion futura en los metadatos (2026-12-14): inconsistencia que conviene verificar antes de confiar en los metadatos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Orthosie/phobos-1
- Unsloth (herramienta de ajuste fino y conversion): https://github.com/unslothai/unsloth
- Qwen2.5-1.5B-Instruct (modelo base): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
