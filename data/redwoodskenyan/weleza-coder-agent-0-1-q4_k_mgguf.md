# Redwoodskenyan/Weleza-Coder-Agent-0.1-Q4_K_Mgguf

## Resumen

Weleza-Coder-Agent-0.1-Q4_K_Mgguf es una cuantizacion GGUF en formato Q4_K_M (4 bits, variante medium) de Weleza-Coder-Agent-0.1, un modelo orientado a generacion de codigo y tareas de agente de programacion, desarrollado por Redwoodskenyan (Simwa Mideva) y publicado en Hugging Face en noviembre de 2026. Segun la model card, el modelo base es Qwen2.5-Coder, lo que sitúa la arquitectura en la familia Qwen2.5 (transformer decoder-only) con aproximadamente 4.022 millones de parametros totales segun los metadatos del Hub.

El modelo resuelve el problema de disponer de un asistente de codigo cuantizado para inferencia local rapida mediante llama.cpp, Ollama, LM Studio o servidores compatibles con la API de OpenAI. Su relevancia actual radica en que el empaquetado GGUF Q4_K_M reduce el tamano del repositorio a 2,5 GB, lo que permite ejecutarlo en GPU de consumo, manteniendo resultados declarados de 76,2 % en HumanEval (pass@1) y 71,3 % en HumanEval+ con decodificacion greedy.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; los datos no declarados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder, segun la model card) |
| Parametros totales | 4.022.468.096 (4,02 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, variante medium, formato GGUF) |
| Idiomas soportados | en (ingles, segun la model card; no se declaran otros idiomas) |
| Licencia | Apache-2.0 / MIT segun la model card; el campo de licencia del Hub aparece como no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo base es Qwen2.5-Coder y que el artefacto publicado es una cuantizacion Q4_K_M en GGUF. No se detalla el proceso de ajuste (fine-tuning) que convierte el modelo base en "Weleza-Coder-Agent-0.1", ni el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF, DPO o entrenamiento especifico para agentes.

La cuantizacion Q4_K_M es una cuantizacion de 4 bits con mezclas de precisión (k-quants) que reduce el peso del modelo a aproximadamente 2,5 GB en disco, permitiendo inferencia local con llama.cpp y motores derivados (Ollama, LM Studio). No se declara ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.) en la informacion disponible.

## Capacidades

- Generacion de codigo en Python y otros lenguajes, evaluada con EvalPlus (HumanEval/HumanEval+).
- Orientacion a agentes de programacion ("coding-agent" en los tags): la model card la describe como modelo de generacion de codigo y agentic coding.
- Conversacion multi-turno: el tag "conversational" esta presente en el Hub.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica uso a traves de servidores compatibles con OpenAI.
- Inferencia local mediante llama.cpp, Ollama y LM Studio, segun los ejemplos de la model card.
- Idiomas: ingles (en).
- Tool calling / function calling: no disponible (no se declara).
- Capacidades de vision o audio: no disponibles (no se declaran).
- Modo "thinking" o etiquetas think: no disponible (no se menciona).

## Casos de uso

- Asistente de codigo local en portatil o estacion de trabajo: con 2,5 GB en disco y cuantizacion Q4_K_M, se puede ejecutar con llama.cpp u Ollama sin GPU dedicada y generar funciones y fragmentos de codigo en Python para tareas de desarrollo diario.
- Autocompletado y generacion de funciones en scripts de analisis de datos: el modelo declara 76,2 % pass@1 en HumanEval, lo que lo hace adecuado para generar funciones auxiliares (ordenacion, fusion de listas, parsing) con poca latencia en local.
- Integracion en pipelines de CI/CD como generador de parches o codigo de pruebas: al ser compatible con endpoints OpenAI, puede conectarse a un servidor local (vLLM con backend GGUF o llama-server) y usarse mediante la API de chat completions.
- Prototipado de agentes de programacion en entornos aislados: el tag "coding-agent" sugiere uso como backend de codigo para agentes que ejecutan pasos de edicion o generacion de archivos, aunque no se declara soporte formal de tool calling.
- Evaluacion comparativa de cuantizaciones: el modelo incluye resultados EvalPlus con decodificacion greedy, por lo que es un punto de referencia para comparar la perdida de precision entre Q4_K_M y otras cuantizaciones del mismo modelo base.
- Docencia y experimentacion con modelos de codigo open weights: permite a estudiantes e investigadores ejecutar un modelo de 4.000 millones de parametros en hardware limitado y reproducir las evaluaciones HumanEval/HumanEval+ con el comando indicado en la model card.
- Despliegue en entornos sin conectividad: al ser un GGUF local, puede usarse en maquinas aisladas para generar codigo sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), con decodificacion greedy (`temperature=0.0`, `n_samples=1`) segun la model card:

| Benchmark | Metrica | Valor |
|---|---|---|
| HumanEval | pass@1 | 76,2 % |
| HumanEval+ | pass@1 | 71,3 % |
| MBPP | pass@1 | 0,0 % (marcado como `[TBD]` en la model card) |
| MBPP+ | pass@1 | 0,0 % (marcado como `[TBD]` en la model card) |

No hay resultados de MMLU, GSM8K, LiveCodeBench ni de ninguna otra tarea en la informacion disponible. Los valores de MBPP y MBPP+ aparecen como 0,0 en el model-index, pero la model card los etiqueta explicitamente como `[TBD]` (pendientes de rellenar), por lo que no deben interpretarse como rendimiento real.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 2,5 GB; en inferencia con llama.cpp el uso de VRAM tipico es del orden de 3-4 GB si se descargan todos los tensores a la GPU, incluyendo la cache KV, aunque la cantidad exacta depende de la longitud de contexto (no declarada).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4070, RTX 4090) para descarga completa en GPU; en A100 o H100 cabe con gran margen, aunque el modelo es pequeno para esas GPU y puede ejecutarse en la CPU con mayor latencia.
- Opcion en CPU: al ser un modelo de 4.000 millones de parametros con cuantizacion de 4 bits, es viable en CPU mediante llama.cpp u Ollama, con latencia mayor que en GPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Redwoodskenyan/Weleza-Coder-Agent-0.1-Q4_K_Mgguf`), Ollama (con `Modelfile`), LM Studio y servidores locales compatibles con la API de OpenAI, segun la model card.
- Latencia y throughput: no disponibles (no se declaran mediciones). La model card recomienda `temperature=0.2` para el uso en Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Weleza-Coder-Agent-0.1-Q4_K_M | 4,02 mil millones | no disponible | GGUF Q4_K_M | Apache-2.0 / MIT (segun model card) | HumanEval 76,2 % pass@1; HumanEval+ 71,3 % pass@1 |
| Qwen2.5-Coder (modelo base) | no disponible en la informacion | no disponible | safetensors / GGUF (segun familia) | no disponible | no disponible |
| Qwen2.5-Coder-3B / 7B | 3 y 7 mil millones segun tamano de la familia | no disponible | safetensors / GGUF | Apache-2.0 segun familia | no disponible en la informacion suministrada |
| MBPP-comparable (otros modelos 4B) | 0,0 % (TBD) para Weleza en MBPP; no hay datos de los comparadores | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para construir una comparativa cuantitativa con modelos concretos de la misma categoria; los datos de Qwen2.5-Coder se mencionan solo como referencia de modelo base y sin metricas verificadas en esta ficha.

## Limitaciones y advertencias

- Licencia: la model card declara "Apache-2.0 / MIT", pero el campo de licencia del Hub aparece como no disponible; es necesario verificarlo en el repositorio antes de uso comercial.
- Idiomas: solo se declara ingles (en); el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no se declara; puede afectar a tareas con ventanas largas y a la memoria de inferencia.
- Benchmarks sin verificar: el model-index marca `verified: false`; los resultados los declara el autor.
- MBPP y MBPP+: los valores 0,0 % estan pendientes (`[TBD]`), por lo que no hay evidencia de rendimiento fuera de HumanEval/HumanEval+.
- Riesgo de alucinacion: no hay documentacion sobre tasas de alucinacion ni sobre evaluaciones de robustez.
- Tool calling y agentes: aunque el tag "coding-agent" esta presente, no se declara soporte de function calling ni de protocolos de agente; su uso como agente requiere validacion propia.
- Sesgos: no hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de ajuste.
- Trazabilidad del fine-tuning: la model card no describe el proceso de ajuste sobre Qwen2.5-Coder, lo que dificulta evaluar datos de entrenamiento y posibles contaminaciones.
- Uso en produccion: no se declara soporte, SLA ni evaluaciones de seguridad; conviene validar la calidad del codigo generado antes de integrarlo en sistemas automaticos.

## Enlaces

- Hugging Face: https://huggingface.co/Redwoodskenyan/Weleza-Coder-Agent-0.1-Q4_K_Mgguf
- EvalPlus (repositorio de evaluacion): https://github.com/evalplus/evalplus
- Modelo base mencionado en la model card: Qwen2.5-Coder (no se proporciona enlace en la informacion disponible)
