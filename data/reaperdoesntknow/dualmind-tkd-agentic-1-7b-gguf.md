# reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF

## Resumen

DualMind-TKD-Agentic-1.7B es un modelo de lenguaje de 1.720.574.976 parametros (~1,7B) publicado por el usuario reaperdoesntknow en Hugging Face, distribuido exclusivamente en formato GGUF para su uso con llama.cpp. Por las etiquetas del repositorio (qwen3, unsloth, llama.cpp, endpoints_compatible, conversational) se infiere que se trata de un fine-tuning del modelo base Qwen3 de 1,7B, entrenado y cuantizado mediante la libreria Unsloth. El nombre "Agentic" y "DualMind" sugiere un enfoque hacia tareas de agente y posiblemente un modo de razonamiento dual, aunque la model card no documenta estas capacidades de forma explicita.

El modelo esta pensado para inferencia local en hardware modesto: con 1,7B de parametros y cuantizaciones Q4_K_M, Q6_K y Q8_0, puede ejecutarse en GPUs de consumo e incluso en CPU. La ausencia de datos sobre licencia, idiomas y pipeline limita su evaluacion formal, y no se han publicado benchmarks ni detalles del dataset de entrenamiento.

Su relevancia actual radica en la tendencia de fine-tunes pequenos orientados a agentes y tool calling que caben en equipos de desarrollo sin GPU dedicada, aunque la documentacion disponible es muy escasa para validar su calidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, segun tags) |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors para el conteo de parametros) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se basa en la familia Qwen3 (tag `qwen3`) y que fue fine-tuneado y convertido a GGUF con Unsloth, herramienta que acelera el entrenamiento y la cuantizacion de modelos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. El sufijo "TKD" y "DualMind" no se explican en la model card.

No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento explicitos. La unica indicacion practica es el uso de `--jinja` en llama.cpp, lo que sugiere que el modelo incluye una plantilla de chat Jinja para formatear conversaciones.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Orientacion a tareas de agente (sufijo "Agentic" en el nombre), aunque no se detalla el soporte de tool calling.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en servicios tipo API.
- Inferencia local via llama.cpp con plantilla Jinja.
- Capacidades multilingues: no disponibles.
- Vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de agentes locales: el modelo puede integrarse en un bucle de agente con llama.cpp para tareas de razonamiento multi-paso en entornos de desarrollo sin GPU dedicada, gracias a su tamano reducido.
- Asistente conversacional embebido: su cuantizacion Q4_K_M permite desplegarlo en portatiles o mini-PC para chatbots de soporte interno con baja latencia.
- Generacion de texto en pipelines de CI: al ser compatible con endpoints, puede exponerse como servicio HTTP para pruebas automatizadas de prompts y evaluacion de calidad.
- Educacion e investigacion: sirve como base para experimentos de fine-tuning con Unsloth en hardware de consumo, dado su bajo coste de entrenamiento.
- Procesamiento de texto por lotes en CPU: con llama.cpp y cuantizacion Q4_K_M puede ejecutarse sin GPU para tareas de clasificacion o resumen de documentos cortos.
- Desarrollo de demos offline: al no requerir conexion, es util para demostraciones en ferias o entornos aislados donde no se permite enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~1,1-1,3 GB; Q6_K ~1,5-1,7 GB; Q8_0 ~2,0-2,2 GB (estimacion por tamano de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas de gama media y baja.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (importando el GGUF), servidores compatibles con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B | 1,7B | no disponible | no disponible | GGUF | Fine-tune de Qwen3 con Unsloth |
| Qwen3-1.7B | 1,7B | no disponible en esta ficha | Apache 2.0 (base) | safetensors, GGUF | Modelo base original |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Alternativa pequena de Meta |
| Gemma 3 1B | 1B | 32K | Gemma Terms of Use | safetensors, GGUF | Alternativa pequena de Google |

Los datos de contexto y licencia de los modelos comparados deben verificarse en sus respectivas fichas; aqui se indican como referencia general.

## Limitaciones y advertencias

- Documentacion muy escasa: no hay informacion sobre licencia, idiomas, dataset ni benchmarks, lo que impide garantizar su uso comercial.
- Riesgo de alucinacion elevado por su tamano reducido (1,7B) y la falta de evaluacion publicada.
- No se confirma el soporte real de tool calling ni de razonamiento multi-paso pese al nombre "Agentic".
- Longitud de contexto desconocida: puede no ser adecuado para tareas con documentos largos.
- Sesgos desconocidos al no documentarse la composicion del dataset de entrenamiento.
- La cuantizacion GGUF introduce perdida de precision respecto al modelo original en safetensors.
- Sin garantias de mantenimiento: el autor es un usuario individual y el repositorio no indica versionado ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
