# StephenDev/qwen3-4b-sculta-lora

## Resumen

`qwen3-4b-sculta-lora` es un ajuste fino (LoRA) publicado por el usuario StephenDev sobre el modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, una version cuantizada a 4 bits del Qwen3-4B-Instruct-2507 de Alibaba. El modelo se ha entrenado mediante SFT (supervised fine-tuning) con la libreria TRL y el framework Unsloth, segun los metadatos del repositorio.

Se trata de un modelo derivado de 4.000 millones de parametros orientado a generacion de texto conversacional, con el ajuste aplicado sobre una copia cuantizada en 4 bits del modelo original. El repositorio ocupa 2,8 GB y se distribuye en formato safetensors compatible con `transformers`. La relevancia practica es limitada: se trata de un experimento de ajuste personal con cero descargas registradas en el momento de la consulta y sin model card detallada sobre el dataset, la tarea concreta ni los hiperparametros empleados.

Al estar construido sobre Qwen3-4B-Instruct-2507, hereda las capacidades del modelo base (generacion de texto, razonamiento, codigo, soporte multilingue y etiquetas think para modo de razonamiento), aunque no hay documentacion publicada que confirme que estas capacidades se conserven tras el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507); detalles exactos no disponibles |
| Parametros totales | 4.000 millones (heredados del modelo base Qwen3-4B; el adaptador LoRA anade parametros adicionales no cuantificados, cantidad no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-4B-Instruct-2507 soporta contextos largos, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | Base cuantizado en 4 bits (bnb-4bit segun el identificador del modelo base); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el campo aparece como `license: license` sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (low-rank adaptation) sobre `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, una version del Qwen3-4B-Instruct-2507 de Alibaba cuantizada a 4 bits con bitsandbytes y optimizada por Unsloth. El entrenamiento se ha realizado con SFT usando TRL 1.20.0, Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

La model card no aporta informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos, la duracion del entrenamiento ni si se aplicaron tecnicas adicionales como DPO o RLHF. Tampoco se documenta si el adaptador se ha fusionado con los pesos base o si se distribuye por separado: el tamano del repositorio (2,8 GB) y el formato safetensors sugieren pesos fusionados o adaptador junto a la base cuantizada, pero el dato no se confirma. No consta ninguna innovacion tecnica propia mas alla del propio pipeline de ajuste con Unsloth, disenado para reducir el consumo de memoria durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato chat (el ejemplo de la model card usa `pipeline("text-generation")` con mensajes de rol `user`).
- Razonamiento y matematicas: capacidades heredadas del modelo base Qwen3-4B-Instruct-2507; no confirmadas especificamente tras el ajuste.
- Generacion de codigo: heredada del modelo base; no verificada.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen3 lo soporta, pero no hay evidencia de que el ajuste lo conserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (el modelo base Qwen3 es multilingue, pero la ficha del autor no lo detalla).
- Modo de razonamiento con etiquetas think: caracteristica del modelo base Qwen3; la model card no indica si se mantiene activo tras el ajuste.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado rapido de chatbots: el modelo puede cargarse con `pipeline("text-generation", device_map="auto")` y responder a mensajes de usuario en formato conversacional, adecuado para pruebas de concepto en local con una unica GPU consumer.
- Evaluacion de pipelines de SFT con TRL: como ejemplo reproducible de un flujo completo de ajuste supervisado con Unsloth y TRL, util para investigadores que quieran replicar la receta o comparar hiperparametros.
- Experimentos de investigacion sobre ajuste con cuantizacion 4 bits: el modelo sirve como referencia de como se comporta un LoRA entrenado sobre una base ya cuantizada, un escenario cada vez mas comun por restricciones de memoria.
- Generacion de texto en entornos con VRAM limitada: al estar basado en una version bnb-4bit, el modelo puede desplegarse en GPUs de gama media (por ejemplo, RTX 3060 de 12 GB o superiores) para tareas de generacion de texto de proposito general.
- Base para ajustes adicionales: al ser un modelo pequeno y abierto en formato safetensors, puede utilizarse como punto de partida para nuevos fine-tunings orientados a dominios especificos, siempre que se resuelva la ambiguedad de licencia.
- Estudio de casos de ajuste sin documentacion: util como ejemplo de buenas y malas practicas en model cards (falta de dataset, licencia y metricas) para quienes documentan modelos en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion, ni comparaciones con el modelo base, ni datos de perdida o accuracy durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Como referencia, un modelo de 4.000 millones de parametros en 4 bits (bnb-4bit) suele requerir del orden de 4-6 GB de VRAM para pesos, mas overhead de activaciones y KV cache; el repositorio ocupa 2,8 GB en disco.
- GPU recomendadas: no especificadas por el autor. Por tamano, GPUs como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o aceleradores A100/H100 pueden ejecutar el modelo con holgura.
- Compatibilidad con GPU consumer: previsiblemente si, en GPUs con 8 GB o mas de VRAM, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: `transformers` con `device_map="auto"` (unico metodo indicado en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato safetensors y la cuantizacion bnb-4bit complican un uso directo en llama.cpp u Ollama sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| StephenDev/qwen3-4b-sculta-lora | 4.000 M (base en 4 bits) | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base no cuantizado) | 4.000 M | No disponible en la informacion | Apache 2.0 (segun el modelo base de Qwen; no verificado en esta ficha) | Hugging Face |
| unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit (base directo) | 4.000 M (4 bits) | No disponible | No disponible en la informacion | Hugging Face |
| Llama 3.2 3B Instruct | 3.000 M | 128.000 tokens (referencia publica del modelo original) | Licencia comunitaria de Llama | Hugging Face |

La comparativa se limita a la informacion disponible: no hay datos de rendimiento del ajuste de StephenDev, y la licencia y el contexto no estan documentados en su model card. El modelo base Qwen3-4B-Instruct-2507 y la version de Unsloth son las alternativas mas directas y deberian ser la opcion por defecto salvo que el ajuste aporte mejoras verificadas, algo que no se demuestra en la informacion disponible.

## Limitaciones y advertencias

- Licencia ambigua: el campo `license` aparece como `license` sin especificar, lo que impide confirmar si se permite uso comercial y bajo que condiciones. No debe usarse en produccion sin aclarar este punto.
- Sin documentacion del dataset de entrenamiento: no se puede evaluar si el modelo ha heredado sesgos, datos personales o contenido problematico del corpus de SFT.
- Riesgo de alucinacion: inherente a los modelos de 4.000 millones de parametros y agravado por la falta de evaluacion; no hay benchmarks que cuantifiquen la fiabilidad.
- Cuantizacion base en 4 bits: la propia base ya esta cuantizada, por lo que el ajuste se ha realizado sobre pesos degradados; el rendimiento final puede diferir del de un ajuste sobre pesos en precision completa.
- Capacidades no verificadas: al no haber evaluacion, no se puede confirmar que el modelo conserve el soporte de tool calling, modo de razonamiento, multilingue o codigo del Qwen3-4B original.
- Cero descargas y un solo "like": no hay comunidad que haya validado el modelo; el riesgo de encontrar pesos defectuosos o incompletos es alto.
- Compatibilidad de despliegue limitada: la cuantizacion bnb-4bit no es directamente portable a llama.cpp, GGUF ni Ollama sin conversion y posiblemente sin perder el ajuste.
- Contexto y longitud maxima no documentados: no se recomienda usarlo con entradas largas sin comprobar empiricamente el limite real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StephenDev/qwen3-4b-sculta-lora
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Libreria TRL: https://github.com/huggingface/trl
- Documentacion de Transformers (pipeline de generacion de texto): no disponible como enlace especifico en la informacion proporcionada
- Paper, blog o demo del ajuste: no disponible
