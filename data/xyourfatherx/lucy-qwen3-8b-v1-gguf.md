# XyourfatherX/Lucy-Qwen3-8B-v1-GGUF

## Resumen

Lucy-Qwen3-8B-v1-GGUF es la version cuantizada en formato GGUF del modelo Lucy-Qwen3-8B-v1, un fine-tune de tipo asistente personal desarrollado por el usuario XyourfatherX. Se construye fusionando un adaptador LoRA sobre huihui-ai/Huihui-Qwen3-8B-abliterated-v2, a su vez derivado de Qwen3-8B, y se convierte a GGUF mediante el script `convert_hf_to_gguf.py` de llama.cpp en cuantizacion q8_0 (aproximadamente 8,7 GB, practicamente sin perdida).

El modelo se presenta explicitamente como un fine-tune "unaligned by design", orientado a uso personal en el hardware del propietario y no destinado a terceros, pese a declarar licencia Apache 2.0. La variante abliterated elimina los mecanismos de rechazo del modelo original, lo que lo hace relevante para quienes investigan modelos sin censura, pero tambien plantea riesgos importantes de seguridad y de cumplimiento. El repositorio incluye `chat_template.jinja` para servir con `--jinja` y soporte de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-8B, no se detalla variante concreta) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion (el ejemplo de servicio usa `--ctx-size 8192`) |
| Tipos de cuantizacion | q8_0 (incluida en el repo); el autor sugiere Q4_K_M (~5 GB) generada localmente con `llama-quantize` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo; el modelo base esta en otro repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B en su variante abliterated de huihui-ai (Huihui-Qwen3-8B-abliterated-v2), sobre la que se fusiona un adaptador LoRA de XyourfatherX/Lucy-Qwen3-8B-v1. La abliteration es una tecnica de edicion de pesos que suprime direcciones asociadas al rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder ciertas peticiones. El resultado se convierte a GGUF con llama.cpp en q8_0.

Los datos de entrenamiento del adaptador proceden del dataset QuixiAI/dolphin, en concreto la variante `flan1m-alpaca-uncensored`, un conjunto de instrucciones sin censura. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion detallada del dataset, uso de RLHF o DPO, ni hiperparametros del fine-tune. La model card no describe innovaciones tecnicas adicionales mas alla de la fusion del LoRA y la cuantizacion.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno.
- Razonamiento y respuesta a instrucciones generales heredadas de Qwen3-8B.
- Tool calling / function calling mediante la plantilla de chat incluida (`chat_template.jinja` con `--jinja`).
- Generacion de codigo y matematicas basicas (capacidades heredadas del modelo base, no verificadas en esta ficha).
- Comportamiento sin censura por diseno (abliterated): responde a peticiones que el modelo original rechazaria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Asistente personal local: el modelo esta pensado como asistente del propietario en su propio hardware; se sirve con `llama-server` y se integra en flujos personales (por ejemplo, via OpenClaw segun la model card).
- Servicio en VPS con llama.cpp: el ejemplo de la model card muestra el despliegue con `llama-server --ctx-size 8192 --jinja`, adecuado para un unico usuario o carga baja.
- Experimentacion con modelos sin censura: util para investigar el efecto de la abliteration y comparar respuestas frente al Qwen3-8B original.
- Evaluacion de tool calling en local: la plantilla de chat con `--jinja` permite probar function calling en un entorno de escritorio con aproximadamente 10 GB de RAM.
- Generacion de texto creativo sin filtros: escenarios donde se requiere un modelo que no aplique rechazos por contenido sensible, siempre bajo responsabilidad del operador.
- Prototipado de pipelines de inferencia GGUF: sirve como caso de prueba para medir throughput y latencia de q8_0 en hardware consumer antes de reducir a Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 10 GB para la cuantizacion q8_0 incluida; alrededor de 5 GB si se cuantiza a Q4_K_M con `llama-quantize`.
- GPU recomendadas: no se especifican; por tamano, encaja en GPUs consumer con 12-16 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, en modelos con al menos 12 GB de VRAM para q8_0; con Q4_K_M cabe en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por compatibilidad GGUF tambien Ollama y otros runners basados en llama.cpp; vLLM y TGI no se mencionan para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Lucy-Qwen3-8B-v1-GGUF | 8,19 B | No disponible (ejemplo con 8192) | Apache 2.0 | Fine-tune personal abliterated en GGUF q8_0 |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8 B (aprox.) | No disponible | No disponible | Modelo base abliterated del que deriva |
| Qwen3-8B (original) | 8 B (aprox.) | No disponible | No disponible | Modelo base con alineamiento estandar |
| XyourfatherX/Lucy-Qwen3-8B-v1 | 8,19 B | No disponible | Apache 2.0 | Version sin cuantizar (safetensors) del mismo fine-tune |

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo estan suprimidos, por lo que puede generar contenido danino, ilegal o inseguro sin filtros; no es apto para produccion abierta al publico.
- La model card indica explicitamente que es un fine-tune personal "not intended for use by third parties"; la licencia Apache 2.0 no elimina los riesgos de uso.
- Riesgo de alucinacion propio de un modelo de 8 B sin datos de evaluacion publicados.
- No hay informacion sobre idiomas soportados ni sobre calidad multilingue.
- El contexto maximo real no esta documentado; el ejemplo de servicio usa 8192 tokens.
- Entrenado sobre datos sin censura (flan1m-alpaca-uncensored), lo que puede introducir sesgos y contenido no filtrado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte verificable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/XyourfatherX/Lucy-Qwen3-8B-v1-GGUF
- Modelo base (fine-tune sin cuantizar): https://huggingface.co/XyourfatherX/Lucy-Qwen3-8B-v1
- Modelo abliterated de origen: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/QuixiAI/dolphin
- Herramienta de creacion (ML Intern): https://hf.co/chat?mode=ml-intern
