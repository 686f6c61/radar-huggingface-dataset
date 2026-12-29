# NovruzMammadov/nci-ai-coder-7b

## Resumen

nci-ai-coder-7b es un ajuste fino (finetune) publicado por el usuario NovruzMammadov sobre el modelo base unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit, que a su vez es una version cuantizada a 4 bits del Qwen2.5-Coder-7B-Instruct de Alibaba. El modelo conserva la arquitectura Qwen2 (transformer decoder-only) y el enfoque de generacion de codigo y asistencia tecnica de la familia Qwen2.5-Coder, orientado a tareas de programacion, razonamiento y conversacion en ingles.

La relevancia de esta ficha es limitada: se trata de un repositorio recien creado (29 de diciembre de 2026) con cero descargas y cero likes, sin licencia declarada y sin model card detallada mas alla de la plantilla generada por Unsloth. El entrenamiento se realizo con las herramientas de Unsloth, que el autor indica que aceleran el proceso aproximadamente 2x, pero no se documentan el dataset utilizado, la duracion del entrenamiento, los hiperparametros ni los resultados.

El tamano del repositorio es de 0.2 GB, coherente con pesos cuantizados a 4 bits de un modelo de 7B parametros. La informacion disponible es escasa, por lo que muchas especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), segun tags del repositorio |
| Parametros totales | 7B (segun el nombre del modelo base Qwen2.5-Coder-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (derivado de un base bnb-4bit); otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 (transformer decoder-only con atencion por ventanas y RoPE) del checkpoint Qwen2.5-Coder-7B-Instruct. El ajuste fino se realizo a partir de la version bnb-4bit de Unsloth, lo que implica que el entrenamiento partio de pesos cuantizados a 4 bits y que el resultado final tambien esta cuantizado a 4 bits, con un tamano de repositorio de 0.2 GB.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. La unica referencia tecnica es el uso de Unsloth, que segun el autor permite entrenar 2 veces mas rapido. El pipeline declarado en los tags incluye transformers, text-generation-inference y trl, lo que sugiere un ajuste fino supervisado con la libreria TRL.

## Capacidades

- Generacion de texto y codigo en ingles (capacidad heredada del modelo base Qwen2.5-Coder).
- Asistencia en programacion: el nombre del modelo y su base apuntan a tareas de coding.
- Razonamiento y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; el resto no disponible.
- Capacidad de thinking mode, vision o audio: no disponible.

## Casos de uso

- Autocompletado de codigo en IDE: integrandolo como modelo cuantizado a 4 bits via llama.cpp o TGI, adecuado para entornos con VRAM limitada.
- Generacion de fragmentos de codigo en ingles: util como asistente de programacion en pipelines internos, siempre que se valide la calidad tras el finetune.
- Explicacion de codigo y refactorizacion: el modelo base Qwen2.5-Coder destaca en comprension de codigo, aunque el finetune no documenta degradacion ni mejora.
- Prototipado rapido de asistentes conversacionales en ingles con despliegue ligero gracias a los pesos a 4 bits.
- Pruebas de experimentacion en fine-tuning: el repo sirve como referencia de un pipeline Unsloth reproducible sobre Qwen2.5-Coder-7B-Instruct-bnb-4bit.
- Educacion y demos de IA generativa en entornos de bajo presupuesto de GPU, dado el tamano reducido del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para pesos a 4 bits (0.2 GB en repositorio, con overhead de activaciones y KV cache), estimacion basada en 7B a 4 bits; no confirmada por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano cabria en RTX 3090, RTX 4090, A100 y H100.
- Caben en GPU de consumo: si, por el tamano de 7B a 4 bits es probable que quepa en GPUs consumer de 8-16 GB, aunque no esta confirmado.
- Opciones de despliegue: transformers (declarado), text-generation-inference (tag), Unsloth; llama.cpp y Ollama no estan declarados pero serian compatibles si se exporta a GGUF, no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nci-ai-coder-7b | 7B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible | no disponible en esta ficha | Hugging Face (oficial) |
| unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit | 7B (4 bits) | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa detallada de rendimiento, licencia y contexto no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio sin documentacion tecnica: no hay dataset, hiperparametros ni evaluacion publicados.
- Sin licencia declarada: no se puede garantizar el uso comercial; ademas, la licencia depende de la licencia del modelo base Qwen2.5-Coder, que no esta disponible en esta ficha.
- Solo ingles declarado; no hay soporte multilingue confirmado.
- Riesgo de alucinacion en codigo y texto: al ser un finetune sin evaluacion publicada, no se puede descartar degradacion respecto al modelo base.
- Cero descargas y cero likes: el modelo no ha sido validado por la comunidad.
- Cuantizacion a 4 bits heredada: puede perder precision frente al modelo base en tareas complejas.
- Uso en produccion desaconsejado sin una evaluacion propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/NovruzMammadov/nci-ai-coder-7b
- Repositorio de Unsloth mencionado en la model card: https://github.com/unslothai/unsloth
