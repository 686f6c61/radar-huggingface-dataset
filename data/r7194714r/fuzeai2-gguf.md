# r7194714R/FuzeAI2-gguf

## Resumen

FuzeAI2-gguf es un modelo de lenguaje conversacional derivado de Qwen2.5-Coder-7B-Instruct y publicado por el usuario r7194714R en Hugging Face. El autor indica que el modelo fue afinado y convertido a formato GGUF mediante Unsloth, y que la arquitectura base pertenece a la familia Qwen2, segun los tags del repositorio (qwen2, llama.cpp, llama-cpp, unsloth, conversational).

El repositorio contiene un unico archivo de pesos en precision F16 denominado Qwen2.5-Coder-7B-Instruct.F16.gguf, con 7.615.616.512 parametros totales segun los metadatos del Hub, lo que corresponde a un modelo denso de aproximadamente 7,6 mil millones de parametros. El tamano total del repositorio es de 28,0 GB, coherente con pesos F16 mas posibles archivos auxiliares.

Su relevancia es limitada: se trata de un fine-tune comunitario sin documentacion tecnica detallada, sin licencia declarada y sin resultados de evaluacion publicados. Resulta util principalmente como ejemplo de flujo de trabajo Unsloth a GGUF para despliegue local con llama.cpp u Ollama, no como un modelo con garantias de calidad o soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen2 (tag qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 en el repositorio; el formato GGUF permite cuantizaciones adicionales generadas por el usuario con llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo Qwen2.5-Coder-7B-Instruct.F16.gguf) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen2, segun los tags del repositorio y el nombre del archivo de pesos, que apunta a Qwen2.5-Coder-7B-Instruct como modelo base. El autor declara que el modelo fue afinado (finetuned) y convertido a GGUF con Unsloth, una libreria que acelera el fine-tuning y la exportacion a formatos de inferencia local.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, el uso de RLHF, DPO o SFT, ni sobre innovaciones tecnicas especificas del fine-tune. Tampoco se documenta si el ajuste fue supervisado con datos propios o si se limito a la conversion de formato. El modelo base Qwen2.5-Coder-7B-Instruct es conocido por su orientacion a generacion de codigo e instrucciones, pero las capacidades finales de este fine-tune concreto no estan verificadas en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, segun el tag conversational del repositorio.
- Generacion y asistencia de codigo, heredada presumiblemente del base Qwen2.5-Coder-7B-Instruct (no verificado en la model card).
- Ejecucion local mediante llama.cpp con el comando `llama-cli -hf r7194714R/FuzeAI2-gguf --jinja`.
- Soporte de plantillas de chat mediante la flag `--jinja` de llama.cpp.
- Despliegue en Ollama mediante el Modelfile incluido en el repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multimodales: la model card menciona `llama-mtmd-cli` como ejemplo generico, pero no se confirma que este modelo concreto tenga vision.
- Tool calling, function calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de codigo en local: al estar en formato GGUF y derivar de Qwen2.5-Coder-7B-Instruct, puede usarse con llama.cpp para autocompletado y explicacion de codigo en entornos sin conexion, siempre que se valide la calidad del fine-tune.
- Despliegue en estaciones de trabajo sin GPU dedicada: el formato GGUF permite cuantizaciones Q4/Q5 generadas por el usuario que reducen la huella de memoria a unos pocos GB, facilitando inferencia en CPU.
- Integracion en Ollama: el Modelfile incluido permite levantar el modelo con `ollama run` para prototipos conversacionales locales y pruebas de prompts.
- Chat conversacional de proposito general: el tag conversational sugiere uso en dialogos multi-turno, aunque la longitud de contexto no esta documentada y debe medirse antes de produccion.
- Evaluacion comparativa de fine-tunes comunitarios: util como caso de estudio del pipeline Unsloth a GGUF para investigadores que quieran replicar el flujo.
- Pruebas de integracion con endpoints compatibles: el tag endpoints_compatible indica que puede servirse detras de APIs estilo OpenAI mediante llama.cpp server u Ollama, para validar pipelines de aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en F16: aproximadamente 15,2 GB solo para pesos (7.615.616.512 parametros x 2 bytes), mas overhead de contexto y KV cache, lo que situa el requisito practico en torno a 16-20 GB.
- VRAM estimada con cuantizacion Q4_K_M (generada por el usuario): aproximadamente 4,5-5 GB de pesos, con overhead adicional segun contexto.
- GPU recomendadas para F16: A100 40GB, H100, RTX 4090 24GB, RTX 3090 24GB, A6000 48GB.
- GPU consumer: cabe en RTX 4090/3090 en F16 con contexto moderado; en cuantizacion Q4 cabe en GPUs de 8-12 GB como RTX 3060 12GB, RTX 4060 Ti 16GB o RTX 4070.
- Despliegue: llama.cpp (`llama-cli -hf r7194714R/FuzeAI2-gguf --jinja`), Ollama (Modelfile incluido), llama.cpp server para endpoints compatibles. vLLM y TGI no son compatibles directamente con GGUF sin conversion previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FuzeAI2-gguf (este) | 7,6B | no disponible | no disponible | GGUF en HF, 269 descargas | Fine-tune comunitario sin benchmarks |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32K (segun documentacion publica del base) | Apache 2.0 (base Qwen) | safetensors y GGUF oficiales | Modelo base presumible; benchmarks publicados por Alibaba |
| Llama 3.1 8B Instruct | 8B | 128K | Llama Community License | safetensors y GGUF | Alternativa generalista con licencia restrictiva para algunos usos |
| Mistral 7B Instruct v0.3 | 7,2B | 32K | Apache 2.0 | safetensors y GGUF | Alternativa densa de tamano similar con licencia permisiva |

La comparativa con el base Qwen2.5-Coder-7B-Instruct es la mas directa: este fine-tune no documenta mejoras medibles sobre el base, por lo que en produccion conviene preferir el modelo oficial salvo que se valide el ajuste.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- Sin benchmarks ni evaluacion publicada: no hay evidencia de que el fine-tune mejore al base Qwen2.5-Coder-7B-Instruct.
- Sin documentacion de datos de entrenamiento: riesgo de sesgos desconocidos y de comportamientos no previstos introducidos por el dataset de ajuste.
- Longitud de contexto no documentada: no se puede asumir la ventana del base sin verificacion empirica.
- Riesgo de alucinacion estandar en modelos de 7B, agravado por la ausencia de evaluaciones.
- Repositorio con 0 likes y 269 descargas: poca validacion comunitaria.
- El tag endpoints_compatible y la mencion a `llama-mtmd-cli` no garantizan soporte multimodal real; debe comprobarse.
- El tamano del repo (28 GB) es superior al de un unico F16 de 7,6B (~15 GB), lo que sugiere archivos adicionales no documentados en la model card.
- Fecha de creacion en el Hub (2026-12-18) y actualizacion el mismo dia: modelo muy reciente y sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/r7194714R/FuzeAI2-gguf
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Modelo base presumible (Qwen2.5-Coder-7B-Instruct): no se proporciona enlace en la informacion disponible; buscar en https://huggingface.co/Qwen
