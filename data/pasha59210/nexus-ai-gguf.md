# Pasha59210/nexus-ai-gguf

## Resumen
nexus-ai-gguf es un ajuste fino (finetuning) del modelo Qwen2.5-3B-Instruct distribuido en formato GGUF para ejecucion local con llama.cpp y Ollama. Lo publica el usuario de Hugging Face Pasha59210 y lo convierte a GGUF mediante Unsloth, una libreria de entrenamiento optimizada.

El modelo esta pensado para uso conversacional en local, con la simplicidad de un unico archivo cuantizado en Q4_K_M que ocupa aproximadamente 1,9 GB. Con 3.085.938.688 parametros, es un modelo pequeno de la familia Qwen2.5 capaz de ejecutarse en GPU de consumo o incluso CPU.

Su relevancia radica en la facilidad de despliegue: un comando de llama-cli lo descarga y lo ejecuta directamente desde el Hub, y se incluye un Modelfile de Ollama. No obstante, el autor no publica model card detallada ni resultados de evaluacion, por lo que su calidad comparativa no esta documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la model card) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible (base Qwen2.5, sin lista explicita) |
| Licencia | no disponible |
| Formato de pesos | GGUF (1 archivo: Qwen2.5-3B-Instruct.Q4_K_M.gguf) |

## Arquitectura y entrenamiento
Se trata de un finetuning del modelo Qwen2.5-3B-Instruct, un transformer causal decoder-only con 3,09 mil millones de parametros. El proceso de entrenamiento se realizo y se convirtio a GGUF mediante Unsloth, segun indica la model card. No se especifican los datos de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se emplearon tecnicas de alineacion adicionales (RLHF, DPO) en el ajuste fino.

La unica innovacion tecnica explicitada es el uso de Unsloth para acelerar el entrenamiento y simplificar la conversion a GGUF, algo que segun el autor resulto en un entrenamiento 2 veces mas rapido. No se documentan otras tecnicas como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional en formato de chat.
- Ejecucion local via llama.cpp (comando `llama-cli -hf Pasha59210/nexus-ai-gguf --jinja`).
- Compatibilidad con `llama-mtmd-cli` para modelos multimodales, segun la model card (aunque la base Qwen2.5-3B-Instruct es textual).
- Despliegue mediante Ollama gracias al Modelfile incluido.
- Hereda teoricamente capacidades de Qwen2.5-3B-Instruct: razonamiento basico, codigo y matematicas, si bien no se documentan explicitamente.
- No se confirma soporte de tool calling, agentes ni modo de razonamiento en la informacion disponible.
- Capacidades multilingues: no documentadas, aunque Qwen2.5 multilingue es conocido (no verificable en esta ficha).

## Casos de uso
- Asistente conversacional local: el modelo puede ejecutarse en un portatil con llama.cpp y gestionar conversaciones multi-turno en formato chat; su tamano reducido (3B) permite inferencia en CPU o en GPU modesta sin latencia alta.
- Prototipado rapido de chatbots: gracias a la descarga directa desde el Hub con `llama-cli -hf`, se puede validar un flujo conversacional en minutos, util para pruebas de concepto de integracion con interfaz web.
- Despliegue en entornos con restricciones de red: al ser un unico archivo GGUF de 1,9 GB, se puede copiar a maquinas air-gapped y ejecutar con llama.cpp sin dependencias pesadas.
- Generacion de texto en aplicaciones de escritorio: integracion en herramientas tipo Ollama para tareas de redaccion, resumen o generacion de ideas sin enviar datos a la nube.
- Educacion e investigacion en IA local: util como modelo de referencia para experimentar con cuantizacion Q4_K_M y estudiar el efecto del ajuste fino sobre el comportamiento de Qwen2.5-3B.
- Evaluacion comparativa de finetunings comunitarios: permite comparar un ajuste fino ligero frente al Qwen2.5-3B-Instruct original en tareas conversacionales mediante benchmarks propios del usuario.
- Base para experimentos de fine-tuning adicional: al heredar la arquitectura Qwen2.5-3B, puede servir como punto de partida para nuevos ajustes con Unsloth.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en inferencia: aproximadamente 2,2-2,6 GB con cuantizacion Q4_K_M (el archivo pesa 1,9 GB y se anade la sobrecarga del contexto y del runtime).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para ejecucion aceptable; RTX 3060, RTX 4060, RTX 4090 sobran.
- Compatibilidad con GPU de consumo: si, cabe holgadamente en GPU integradas o de gama baja (GTX 1650, RTX 3050) y en Apple Silicon con 8 GB unificados.
- Ejecucion en CPU: viable con llama.cpp (rendimiento dependiente del numero de nucleos y del ancho de banda de memoria).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles (no documentados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| nexus-ai-gguf (este) | 3,09B | no disponible | no disponible | GGUF Q4_K_M | no disponible |
| Qwen2.5-3B-Instruct (base) | 3,09B | 32K (segun Qwen, no verificado en esta ficha) | Apache 2.0 (segun Qwen) | safetensors, GGUF | no disponible en esta ficha |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | no disponible en esta ficha |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | safetensors, GGUF | no disponible en esta ficha |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada sobre este modelo y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias
- Falta de documentacion: la model card no incluye datos de entrenamiento, licencia, idiomas ni benchmarks, lo que dificulta evaluar su calidad y su idoneidad en produccion.
- Licencia incierta: la licencia no esta declarada; usar en produccion o comercialmente puede ser arriesgado sin confirmar las condiciones de la base Qwen2.5-3B-Instruct y del ajuste fino.
- Riesgo de alucinacion: como modelo de 3B, es especialmente propenso a errores factuales y a inventar informacion en tareas complejas.
- Contexto no documentado: no se indica la longitud de contexto, por lo que no se puede planificar su uso en conversaciones largas sin medir el comportamiento.
- Capacidades no verificadas: no se confirman tool calling, agentes ni soporte multilingue en esta ficha; recomendable probar antes de integrar.
- Nombre sugestivo ("nexus-ai"): el nombre del modelo no indica la base, por lo que en entornos productivos es preferible identificar la base real (Qwen2.5-3B-Instruct) y su licencia.
- Sin historial de descargas ni validacion comunitaria (0 descargas, 0 likes en el momento de la consulta): no existe evidencia de uso o revision por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/Pasha59210/nexus-ai-gguf
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio llama.cpp (implicto en las instrucciones de uso): https://github.com/ggml-org/llama.cpp
