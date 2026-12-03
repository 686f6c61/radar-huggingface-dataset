# okyanus-11/PebbleLM

## Resumen

PebbleLM (nombre de aplicacion "Pebble 1.0") es un paquete de pesos distribuido por okyanus-11 que consiste en una copia renombrada del checkpoint cuantizado Qwen2.5-1.5B-Instruct en formato GGUF Q4_K_S. No es un modelo entrenado desde cero ni un fine-tune: el autor lo declara explicitamente como una redistribucion de un checkpoint de terceros (bartowski/Qwen2.5-1.5B-Instruct-GGUF, fichero `Qwen2.5-1.5B-Instruct-Q4_K_S.gguf`) renombrado a `pebble1.0.gguf` para integrarlo en su aplicacion de chat local PebbleLM.

El modelo subyacente es Qwen2.5-1.5B-Instruct, desarrollado por el equipo Qwen de Alibaba Cloud, un transformer decoder-only de 1.543.714.304 parametros con licencia Apache-2.0 y capacitado para conversacion instructiva. El valor de este repositorio no esta en aportar capacidades nuevas, sino en ofrecer un artefacto de ~940 MB optimizado para inferencia en CPU con llama.cpp, pensado para ejecucion offline en ordenadores de consumo.

Es relevante para desarrolladores que quieran desplegar un asistente conversacional ligero sin GPU, con un runtime preconfigurado (llama-cpp-python) y un contexto por defecto de 4096 tokens. Cualquier evaluacion tecnica del modelo debe remitirse a las capacidades y benchmarks del Qwen2.5-1.5B-Instruct original, no a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens por defecto en el runtime de PebbleLM; la capacidad nativa del Qwen2.5-1.5B-Instruct no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_S (unico fichero distribuido, ~940 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`pebble1.0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE, en la linea de la familia Qwen2. La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni las etapas de alineacion (SFT, RLHF o DPO) del modelo original; esos datos deben consultarse en la model card de Qwen2.5-1.5B-Instruct.

Este repositorio no introduce ningun entrenamiento adicional. La unica transformacion aplicada es la cuantizacion Q4_K_S realizada por bartowski sobre los pesos originales y el renombrado del fichero. La cuantizacion Q4_K_S emplea bloques de cuantizacion con escalas de superbloque (k-quants) para reducir el peso a aproximadamente 940 MB manteniendo una calidad razonable en CPU. No hay innovaciones tecnicas propias de este proyecto en el plano del modelo; las mejoras de la aplicacion (memoria SQLite, recuperacion de documentos, system prompt) son features del runtime PebbleLM, no del checkpoint.

## Capacidades

- Generacion de texto conversacional en estilo asistente, con formato de prompt ChatML.
- Razonamiento basico e instrucciones de un solo turno o multi-turno dentro de la ventana de contexto configurada.
- Generacion de codigo y matematicas a nivel de modelo pequeno (1.5B), sin garantias de correccion en tareas complejas.
- Ejecucion offline en CPU mediante llama.cpp / llama-cpp-python.
- Integracion con la aplicacion PebbleLM, que anade system prompt propio, memoria local en SQLite y recuperacion de documentos.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite exponer el modelo a traves de interfaces compatibles con OpenAI en despliegues gestionados.
- Soporte multilingue: no disponible en la informacion proporcionada para este repositorio.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking en este paquete.

## Casos de uso

- Asistente de chat local en portatil sin GPU: el fichero Q4_K_S de ~940 MB cabe en RAM convencional y se ejecuta con llama.cpp, permitiendo conversaciones interactivas sin conexion a internet.
- Prototipado de aplicaciones conversacionales: util para validar prompts, flujos de system prompt y formato ChatML antes de migrar a modelos mayores, gracias a su baja huella de memoria.
- Entornos con requisitos de privacidad: al ejecutarse 100% offline, los datos de conversacion no salen del equipo, adecuado para pruebas internas con datos sensibles de baja criticidad.
- Educacion y demos de IA generativa: permite mostrar el funcionamiento de un LLM cuantizado en talleres o aulas con hardware modesto.
- Base para experimentos de RAG ligero: la aplicacion PebbleLM ya incluye recuperacion de documentos sobre SQLite, de modo que el modelo puede usarse como generador en un pipeline RAG de pequena escala.
- Automatizacion de tareas de texto simples: resumenes cortos, reformulacion, clasificacion rudimentaria o generacion de borradores en scripts locales donde no se justifica una GPU.
- Pruebas de integracion con endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo detras de servidores tipo OpenAI para testear clientes sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas propias y, al ser una redistribucion cuantizada del Qwen2.5-1.5B-Instruct, cualquier cifra deberia referenciarse a la model card del modelo original, que no forma parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el runtime por defecto de PebbleLM desactiva las capas en GPU y ejecuta todo en CPU.
- RAM estimada: en torno a 1-2 GB para el fichero de 940 MB mas overhead del runtime y la cache KV; el contexto de 4096 tokens incrementa el uso de memoria respecto a 2048.
- GPU recomendadas: no aplica para el flujo soportado; opcionalmente podria descargarse parte del modelo a GPU con llama.cpp, pero no esta documentado ni soportado por la aplicacion.
- Cabe en cualquier ordenador de consumo con al menos 2-3 GB de RAM libre; no requiere GPU dedicada.
- Opciones de despliegue: llama.cpp via `llama-cpp-python` (ruta oficial documentada), aplicacion PebbleLM (`python -m pebble chat-base`), y potencialmente otros runtimes compatibles con GGUF (Ollama, llama.cpp CLI, servidores compatibles con endpoints) aunque no se documentan en el repositorio.
- Latencia y throughput: no disponibles; dependen fuertemente del procesador y del build del runtime, como advierte el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| PebbleLM (este repo) | 1,5B | 4096 por defecto en runtime | GGUF Q4_K_S | Apache-2.0 | Redistribucion renombrada de Qwen2.5-1.5B-Instruct |
| Qwen2.5-1.5B-Instruct (original) | 1,5B | no disponible en la informacion | safetensors y GGUF | Apache-2.0 | Modelo upstream, con card y benchmarks propios |
| bartowski/Qwen2.5-1.5B-Instruct-GGUF | 1,5B | no disponible en la informacion | GGUF con multiples cuantizaciones (Q4_K_S entre ellas) | Apache-2.0 | Fuente directa del fichero redistribuido |

No se dispone de datos de rendimiento comparado en la informacion proporcionada; la comparativa se limita a trazabilidad de origen, formato y licencia.

## Limitaciones y advertencias

- No es un modelo original ni un fine-tune: es una copia renombrada de un GGUF de terceros; no debe citarse como modelo propio de okyanus-11.
- Modelo pequeno (1.5B): puede producir informacion incorrecta, incompleta o desactualizada; no es apto como unica fuente en decisiones medicas, legales o financieras.
- La cuantizacion Q4_K_S reduce el tamano pero puede degradar la calidad frente a pesos de mayor precision.
- El contexto efectivo esta limitado por la configuracion del runtime (4096 por defecto); ampliarlo incrementa el consumo de RAM.
- Idiomas soportados no documentados en este repositorio; el comportamiento multilingue depende del modelo base.
- La velocidad de inferencia en CPU varia sustancialmente segun procesador y build de llama.cpp.
- La memoria local y la recuperacion de documentos son funcionalidades de la aplicacion PebbleLM, no capacidades anadidas a los pesos.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion al modelo Qwen original y respetar los avisos de terceros (`THIRD_PARTY_NOTICES.md`).
- No se documenta soporte de tool calling ni de agentes multi-paso; no asumir dichas capacidades en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/okyanus-11/PebbleLM
- Modelo upstream Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio GGUF de bartowski: https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF
- Codigo fuente de la aplicacion PebbleLM: https://github.com/okyanus-11/PebbleLM
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/main/LICENSE
