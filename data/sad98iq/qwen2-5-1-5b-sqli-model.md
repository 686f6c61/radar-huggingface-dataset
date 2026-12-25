# Sad98iq/qwen2.5-1.5b-sqli-model

## Resumen

`Sad98iq/qwen2.5-1.5b-sqli-model` es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por el usuario Sad98iq y publicado en Hugging Face. Por el nombre del repositorio, el ajuste esta orientado a tareas de tipo SQL injection (sqli), aunque la model card no documenta el dataset ni el objetivo exacto del entrenamiento. Se distribuye en formato GGUF (cuantizacion Q4_K_M) y en safetensors, con soporte para llama.cpp y un Modelfile de Ollama incluido.

El modelo parte de la variante cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`), una base de 1,5B parametros de la familia Qwen2.5 con contexto nativo de 32K tokens (heredado de Qwen2.5, aunque no se documenta en la ficha del autor). El ajuste se realizo con Unsloth, lo que permite entrenar y convertir a GGUF de forma rapida. El repositorio ocupa 1,1 GB y tiene 190 descargas y 0 likes en el momento de la consulta.

Su relevancia es limitada pero practica: es un ejemplo de fine-tune pequeno y ligero para despliegue local, con licencia Apache 2.0 (la misma del modelo base Qwen2.5), lo que facilita su uso en entornos de investigacion de seguridad ofensiva o defensiva, siempre que se evalue su calidad real antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2.5, decoder-only) |
| Parametros totales | 1,5B (heredado del base Qwen2.5-1.5B-Instruct; no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha (Qwen2.5-1.5B-Instruct soporta 32K nativos) |
| Tipos de cuantizacion | Q4_K_M (GGUF); safetensors sin cuantizar disponible en el repo |
| Idiomas soportados | Ingles (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, basada en attention con RoPE, normalizacion RMSNorm y FFN SwiGLU. La base utilizada es la version cuantizada en 4 bits de Unsloth, lo que acelera el entrenamiento y la conversion a GGUF, pero implica que el fine-tune parte de pesos ya cuantizados.

El fine-tune se realizo con la libreria Unsloth y se convirtio a GGUF para su uso con llama.cpp. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o SFT. El nombre del repositorio sugiere un dataset centrado en SQL injection, pero no se aporta informacion verificable al respecto. Tampoco se describen innovaciones tecnicas adicionales mas alla del propio proceso de entrenamiento acelerado y cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo (heredado de Qwen2.5-1.5B-Instruct).
- Soporte de chat multi-turno con plantilla Jinja (`--jinja` en llama-cli).
- Capacidad de seguir instrucciones (instruct) y, en teoria, ajuste hacia tareas de seguridad/SQLi segun el nombre del modelo.
- Soporte de tool calling y function calling: no documentado en la ficha; el base Qwen2.5-1.5B-Instruct lo soporta, pero se desconoce si el fine-tune lo conserva.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este fine-tune.
- Capacidades multilingues: solo se declara ingles en los metadatos.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- **Auditoria de seguridad y pentesting web**: el modelo puede usarse como asistente para generar payloads SQLi, explicar tecnicas de ataque o revisar fragmentos de codigo en busca de vulnerabilidades, aprovechando su ajuste especifico (si el fine-tune cumple el objetivo sugerido por el nombre). Requiere validacion previa de calidad.
- **Educacion en ciberseguridad**: como herramienta de apoyo en laboratorios controlados para explicar conceptos de SQL injection, con la ventaja de ser un modelo ligero ejecutable en local.
- **Despliegue local en entornos aislados**: gracias al formato GGUF Q4_K_M y al Modelfile de Ollama incluido, permite ejecutar el modelo en maquinas sin GPU dedicada o con GPU de consumo, ideal para entornos air-gapped.
- **Prototipado de asistentes conversacionales**: con 1,5B parametros y plantilla de chat Jinja, sirve para pruebas rapidas de pipelines conversacionales en ingles antes de escalar a modelos mayores.
- **Investigacion de fine-tuning ligero**: como caso de estudio reproducible de ajuste con Unsloth sobre una base cuantizada en 4 bits y exportacion a GGUF.
- **Generacion de codigo auxiliar en pipelines**: si conserva las capacidades de Qwen2.5-1.5B-Instruct, puede integrarse en scripts que requieran autocompletado o generacion de consultas SQL, aunque el fine-tune puede haber degradado estas habilidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para el archivo GGUF Q4_K_M (tamano aproximado ~1 GB por el repo de 1,1 GB), se estiman en torno a 1,5-2 GB de VRAM incluyendo overhead de contexto; para safetensors en fp16, en torno a 3-4 GB.
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM para fp16, o >=2 GB para Q4_K_M; RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles (estas ultimas sobredimensionadas).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con mas de 2-4 GB de VRAM, y tambien en CPU (inferencia lenta pero viable).
- Opciones de despliegue: llama.cpp (`llama-cli -hf Sad98iq/qwen2.5-1.5b-sqli-model --jinja`), Ollama (Modelfile incluido), vLLM y TGI (compatibles con safetensors de Qwen2.5), transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-sqli-model (este) | 1,5B | No disponible (base: 32K) | No disponible | Apache 2.0 | Hugging Face (190 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Publicados por Alibaba (no incluidos aqui) | Apache 2.0 | Hugging Face oficial |
| Llama 3.2 1B Instruct | 1,23B | 128K | Publicados por Meta | Llama Community License | Hugging Face oficial |
| SmolLM2 1.7B Instruct | 1,7B | 8K | Publicados por Hugging Face | Apache 2.0 | Hugging Face oficial |

La comparativa se limita a modelos de tamano similar de la misma categoria (LLM pequenos instruct). No se dispone de resultados de benchmarks de este fine-tune para comparar rendimiento real.

## Limitaciones y advertencias

- Alucinacion: como todo LLM de 1,5B, tiende a inventar contenido, especialmente en tareas tecnicas como generacion de payloads o codigo SQL.
- Sesgos conocidos: heredados de Qwen2.5-1.5B-Instruct y del dataset de fine-tune, no documentados.
- Idioma: solo se declara soporte en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: no se especifica la longitud de contexto efectiva del fine-tune; el fine-tune sobre una base cuantizada en 4 bits puede degradar la calidad respecto al original.
- Uso dual: el ajuste orientado a SQL injection puede ser utilizado para fines maliciosos; debe restringirse a entornos de investigacion y pruebas autorizadas.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar tambien la licencia del modelo base Qwen2.5 (Apache 2.0) y el cumplimiento de politicas de uso responsable.
- Produccion: no se han publicado evaluaciones de calidad; no se recomienda su uso en produccion sin validacion previa.
- Falta de documentacion: la model card no describe el dataset, hiperparametros ni metricas de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Sad98iq/qwen2.5-1.5b-sqli-model
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Qwen2.5-1.5B-Instruct (original): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- llama.cpp (uso via `llama-cli`): https://github.com/ggml-org/llama.cpp
