# qubix-ai/Qubix-1.4B

## Resumen

Qubix-1.4B es un repositorio de pesos cuantizados en formato GGUF publicado por qubix-ai. A pesar del nombre, no se trata de un modelo de 1.4B parámetros entrenado desde cero: los pesos incluidos son Qwen3.5-0.8B (752.393.024 parámetros reales) cuantizados a Q4_K_S, tal y como aclara la propia model card. El repositorio actúa como nombre de producto y base para el ecosistema Qubix.

El modelo resuelve la necesidad de ejecutar un modelo de la familia Qwen3.5 en hardware modesto mediante cuantización de 4 bits compatible con llama.cpp. El único fichero incluido, `Qwen3.5-0.8B-Q4_K_S.gguf`, ocupa 508.104.960 bytes (unos 508,1 MB), lo que permite inferencia en CPU o en GPU de gama baja con una huella de memoria mínima.

Su relevancia radica en la combinación de licencia Apache 2.0, compatibilidad con llama.cpp y un tamaño reducido que facilita despliegues locales y en el borde. No incluye el proyector multimodal (`mmproj-F32.gguf`), por lo que está pensado exclusivamente para inferencia de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer), segun el modelo base Qwen/Qwen3.5-0.8B |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `n_ctx=4096`) |
| Tipos de cuantizacion | Q4_K_S (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Los pesos corresponden a Qwen3.5-0.8B, un transformer de la familia Qwen3.5 desarrollada por Qwen (Alibaba). El repositorio no aporta información sobre el entrenamiento del modelo base: no se detallan número de tokens, composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovación técnica específica más allá de la propia arquitectura Qwen3.5.

La única transformación aplicada en este repositorio es la cuantización a Q4_K_S mediante llama.cpp, con el uso de imatrix (según las etiquetas del Hub). No existe un fine-tune específico de Qubix: la model card indica explícitamente que estos ficheros no son un modelo de 1.4B preentrenado ni un ajuste propio de Qubix.

## Capacidades

- Generación de texto conversacional en formato chat (`create_chat_completion`).
- Inferencia local compatible con llama.cpp y llama-cpp-python.
- Ejecución en CPU y en GPU mediante descarga de capas (`n_gpu_layers=-1`).
- Capacidad multimodal: no disponible en este repositorio (el proyector `mmproj-F32.gguf` se excluye deliberadamente).
- Tool calling, function calling, modo de razonamiento y soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas).

## Casos de uso

- Asistente conversacional local en equipos sin GPU dedicada: el fichero de 508 MB se ejecuta en CPU con llama.cpp y permite mantener conversaciones multi-turno con un contexto de 4096 tokens, suficiente para tareas de chat general.
- Prototipado de aplicaciones de texto en portátiles: al requerir menos de 1 GB de disco y poca RAM, es adecuado para desarrollar y probar integraciones con llama-cpp-python antes de escalar a modelos mayores.
- Despliegue en dispositivos de borde con memoria limitada: la cuantización Q4_K_S reduce la huella a unos 508 MB, lo que encaja en Raspberry Pi, mini-PC o contenedores con límites estrictos de memoria.
- Generación de texto en pipelines de CI/CD para pruebas: sirve como modelo de referencia rápido para validar integraciones de inferencia sin consumir recursos de GPU.
- Educación y experimentación con cuantización: el repositorio documenta el proceso Q4_K_S con imatrix y los comandos de ejecución, útil para aprender a desplegar GGUF con llama.cpp.
- Chat de terminal sin persistencia: el runner incluido (`run.py`) abre una conversación temporal con comandos `/clear` y `/exit`, adecuado para uso interactivo puntual en línea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para los pesos en Q4_K_S, más overhead de contexto (unos 0,3-0,5 GB adicionales con 4096 tokens, estimación orientativa).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona también íntegramente en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp y llama-cpp-python (documentados en la model card). vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible. La model card advierte que se requiere una build reciente de llama.cpp con soporte para la arquitectura Qwen3.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qubix-1.4B (Qwen3.5-0.8B Q4_K_S) | 752 M | no disponible (ejemplo con 4096) | Apache 2.0 | GGUF Q4_K_S | Cuantización de Qwen3.5-0.8B, solo texto |
| Qwen/Qwen3.5-0.8B (original) | 0,8 B | no disponible | Apache 2.0 | safetensors (previsible) | Modelo base sin cuantizar; incluye soporte multimodal con proyector aparte |
| Otros GGUF Q4 de modelos ~0,5-1 B | variable | variable | variable | GGUF | Alternativas de la misma categoría; no se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias

- El nombre "1.4B" no refleja el tamaño real: el modelo tiene 752.393.024 parámetros. Puede llevar a confusión en comparativas.
- No es un fine-tune de Qubix ni un modelo preentrenado propio; es una cuantización de Qwen3.5-0.8B.
- Sin soporte multimodal en este repositorio: el proyector `mmproj-F32.gguf` se excluye deliberadamente.
- Riesgo de alucinación propio de un modelo de menos de 1B parámetros; no apto para tareas que exijan alta fiabilidad factual sin verificación.
- Idiomas soportados no documentados; el rendimiento multilingüe no está garantizado.
- Requiere una build reciente de llama.cpp con soporte para Qwen3.5; versiones antiguas pueden fallar al cargar los pesos.
- La instalación de llama-cpp-python puede requerir wheels precompilados o compilación local según el sistema operativo.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qubix-ai/Qubix-1.4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
