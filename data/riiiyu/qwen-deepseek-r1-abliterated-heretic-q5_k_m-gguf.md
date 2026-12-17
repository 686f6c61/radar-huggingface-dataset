# riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q5_K_M-GGUF

## Resumen

`riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q5_K_M-GGUF` es una cuantizacion en formato GGUF (Q5_K_M) del modelo base `riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic`, un derivado de la familia Qwen con tecnicas de abliteration y fine-tuning orientado a eliminar rechazos (heretic). El repositorio ha sido generado de forma automatica mediante el espacio GGUF-my-repo de ggml.ai, que convierte el checkpoint original a GGUF usando llama.cpp.

El modelo cuenta con 1.777.088.000 parametros (aproximadamente 1,8 mil millones) segun los metadatos del Hub, y el repositorio ocupa 1,3 GB. La relevancia de esta publicacion es limitada: se trata de una cuantizacion de un derivado experimental con 0 descargas y 0 likes en el momento de la consulta, sin model card tecnica propia ni datos de entrenamiento publicados. Su interes practico reside en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, pero la ausencia de documentacion sobre licencia, idiomas, contexto o evaluacion obliga a tratar cualquier uso en produccion con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen; detalles no disponibles) |
| Parametros totales | 1.777.088.000 (~1,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic`. El nombre sugiere una base Qwen (probablemente Qwen2.5 de ~1,5-1,8 B) sobre la que se habrian aplicado tecnicas de abliteration (ablacion de direcciones de rechazo en los pesos) y un proceso denominado "heretic", orientado a reducir los comportamientos de negativa del modelo. Esta es una inferencia a partir del nombre del repositorio, no un dato confirmado en la informacion proporcionada.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El unico proceso verificable es la conversion a GGUF mediante GGUF-my-repo, que aplica la cuantizacion Q5_K_M de llama.cpp sobre el checkpoint original.

## Capacidades

- Generacion de texto autoregresiva mediante llama.cpp.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen, aunque no hay evaluacion publicada que las cuantifique.
- Modo de razonamiento con etiquetas think: el nombre "DeepSeek-R1" sugiere que el modelo base incorpora un formato de razonamiento estilo R1, pero no se confirma en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia local en portatiles o equipos de sobremesa: con ~1,8 B de parametros y cuantizacion Q5_K_M, el modelo puede ejecutarse en CPU o en GPU de consumo mediante `llama-cli` o `llama-server`, segun los comandos documentados en la model card.
- Prototipado rapido de asistentes conversacionales: el servidor de llama.cpp expone una API compatible con endpoints, lo que permite integrarlo en aplicaciones de chat locales para pruebas de concepto.
- Experimentacion con modelos "uncensored": el proposito declarado del derivado (abliterated/heretic) es reducir rechazos, por lo que puede emplearse en investigacion sobre alineacion y comportamiento de modelos, siempre con supervision humana.
- Generacion de texto en entornos sin conexion: al ser un unico archivo GGUF de ~1,3 GB, es adecuado para despliegues air-gapped donde no se permite acceso a APIs externas.
- Educacion y aprendizaje sobre cuantizacion: el repositorio sirve como ejemplo practico del flujo GGUF-my-repo y de la ejecucion de modelos cuantizados con llama.cpp.
- Evaluacion comparativa de derivados: util como punto de partida para medir el impacto de la abliteration frente al modelo base original, aunque requerira construir un banco de pruebas propio dada la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con cuantizacion Q5_K_M (el archivo pesa ~1,3 GB y hay que sumar el contexto KV cache).
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad GGUF, potencialmente Ollama y otros runners basados en llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q5_K_M-GGUF | ~1,8 B | no disponible | no disponible | GGUF en HF (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica de Qwen) | Amplia, multiples formatos |
| Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | Amplia, multiples formatos |

La comparativa con Qwen2.5-1.5B-Instruct y Llama-3.2-1B-Instruct se ofrece como referencia de categoria por tamano; los datos de esos modelos provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda. El modelo de esta ficha carece de benchmarks y de licencia declarada, lo que lo situa en desventaja frente a alternativas con documentacion completa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse el modelo base antes de cualquier despliegue.
- Modelo derivado experimental: la abliteration y el proceso "heretic" pueden degradar la calidad del modelo y aumentar la probabilidad de generar contenido inapropiado o inseguro.
- Riesgo de alucinacion: no hay evaluacion publicada; en modelos de ~1,8 B el riesgo es inherentemente alto.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas que requieran ventanas largas.
- Idiomas no declarados: no se garantiza un rendimiento correcto en castellano u otros idiomas distintos del ingles.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que dependan de function calling.
- Repositorio sin traccion (0 descargas, 0 likes) y sin model card tecnica: no hay evidencia de uso en produccion ni de mantenimiento.
- Fecha de creacion en metadatos (2026-12-17): conviene verificar la integridad y procedencia del checkpoint antes de usarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
