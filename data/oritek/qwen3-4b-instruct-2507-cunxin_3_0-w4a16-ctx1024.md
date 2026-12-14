# oritek/Qwen3-4B-Instruct-2507-Cunxin_3_0-W4A16-CTX1024

## Resumen

Este repositorio contiene una conversión del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen a formato OfflineModel mediante la herramienta Cunxin 3.0, con cuantización W4A16 (pesos de 4 bits, activaciones de 16 bits) y una longitud de contexto recortada a 1024 tokens. El resultado está pensado para su despliegue en plataformas de chips NPU compatibles con Cunxin 3.0, no para inferencia convencional en GPU. Lo publica el usuario oritek bajo licencia Apache 2.0, heredada del modelo base.

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de aproximadamente 4.000 millones de parámetros, ajustado para instrucciones y sin modo de razonamiento explícito (la variante 2507 es la versión "instruct" no thinking de la familia Qwen3). Esta conversión no modifica los pesos semánticamente: los reempaqueta y los cuantiza para ejecución en hardware embebido o aceleradores específicos.

La relevancia de este artefacto es acotada: no es un modelo nuevo ni un checkpoint utilizable con transformers, vLLM o llama.cpp, sino un binario de despliegue para el ecosistema Cunxin. Para cualquier uso fuera de esas plataformas conviene acudir directamente al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | Aproximadamente 4.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (recortada respecto al modelo base) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | Chino (zh) e ingles (en) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | OfflineModel propietario de Cunxin 3.0 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507, un transformer decoder-only denso de la familia Qwen3. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de capas, dimensiones ocultas, cabezas de atencion ni sobre la composicion del dataset de entrenamiento, el numero de tokens vistos o las etapas de RLHF/DPO aplicadas al modelo base. Esos datos deben consultarse en la model card oficial de Qwen/Qwen3-4B-Instruct-2507.

La innovacion de este repositorio no esta en el entrenamiento sino en el pipeline de conversion: la herramienta `omg` de Cunxin 3.0 toma el checkpoint original (index de safetensors, config y tokenizer), aplica cuantizacion W4A16 y genera un OfflineModel ejecutable en las NPU soportadas por dicha toolchain. El contexto se fija a 1024 tokens en la conversion, lo que reduce los requisitos de memoria KV en el dispositivo de destino.

## Capacidades

- Generacion de texto conversacional e instruccional, heredada del modelo base.
- Razonamiento de un solo paso (la variante 2507 no incluye modo thinking explicito).
- Generacion de codigo y respuesta a preguntas tecnicas, en la medida en que lo soporte el modelo base.
- Capacidades multilingues limitadas a chino e ingles segun la model card.
- Servido mediante `openai_server` en dos modos: prompt unico y servidor HTTP compatible con la API de chat completions de OpenAI.
- Integracion con clientes tipo ChatBox a traves del endpoint compatible con OpenAI.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling nativo ni razonamiento multi-paso.

## Casos de uso

- Despliegue en dispositivos NPU con Cunxin 3.0: el caso principal; el OfflineModel esta empaquetado para ejecutarse en las plataformas de chips soportadas por la toolchain, con el binario `openai_server` como runtime.
- Asistente conversacional en dispositivo embebido: con 1024 tokens de contexto y cuantizacion W4A16, encaja en escenarios de Q&A de turno unico o conversaciones cortas en hardware con recursos limitados.
- Pruebas de integracion con clientes OpenAI: el modo servidor permite conectar herramientas como ChatBox u otros agentes compatibles con el protocolo chat completions para validar el comportamiento del modelo en el dispositivo.
- Evaluacion comparativa de cuantizacion en NPU: util para medir la degradacion de calidad de W4A16 frente al checkpoint original en tareas cortas de generacion de texto.
- Prototipado de asistentes en chino e ingles en entornos sin GPU: al ejecutarse en NPU, permite montar demos de generacion de texto donde no hay aceleradores graficos disponibles.
- Validacion de pipelines de conversion: sirve como referencia para equipos que quieran reproducir el flujo `omg` sobre otros modelos Qwen y verificar el resultado con `openai_server`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma de destino: chips NPU soportados por Cunxin 3.0 (consultar `npu_toolchain_doc`); no se especifican modelos concretos de chip en la model card.
- VRAM estimada en GPU: no disponible; el artefacto no esta pensado para inferencia en GPU convencional.
- GPU recomendadas: no aplica para este formato; para el modelo base en precision completa se requeriria del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB, pero esos calculos corresponden al checkpoint original, no a este OfflineModel.
- Compatibilidad con GPU de consumo: no aplica a este repositorio; el modelo base Qwen3-4B-Instruct-2507 si cabe en GPUs de consumo de 8 GB o mas en cuantizaciones de 4 bits.
- Opciones de despliegue: `openai_server` en modo prompt o modo servidor HTTP; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles; dependen del chip NPU concreto y del driver utilizado.
- Tamano del repositorio: 6,5 GB, coherente con pesos cuantizados a 4 bits mas artefactos de la toolchain.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso previsto |
|---|---|---|---|---|---|
| oritek/Qwen3-4B-Instruct-2507-Cunxin_3_0-W4A16-CTX1024 | ~4.000 M | 1024 | OfflineModel Cunxin 3.0 | Apache 2.0 | NPU Cunxin 3.0 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 M | Contexto nativo del modelo base (no disponible en la informacion) | safetensors | Apache 2.0 | GPU/CPU con transformers, vLLM, llama.cpp |
| Otras cuantizaciones GGUF/AWQ del mismo base | ~4.000 M | Segun configuracion | GGUF, AWQ, GPTQ | Apache 2.0 | GPU de consumo, CPU, edge |

La diferencia clave frente al modelo base y frente a cuantizaciones estandar es el formato propietario y el recorte de contexto a 1024 tokens; a cambio, habilita ejecucion en NPU con Cunxin 3.0.

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens: insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de RAG con contexto amplio.
- Formato no estandar: no se puede cargar con transformers, vLLM, llama.cpp, Ollama ni TGI; requiere la toolchain Cunxin 3.0 y hardware NPU compatible.
- Dependencia de version de driver: la model card advierte que si el driver no es la ultima version hay que descargar la rama de release correspondiente en lugar del artefacto del branch por defecto.
- Idiomas: solo chino e ingles documentados; el rendimiento en castellano no esta garantizado.
- Cuantizacion W4A16: puede introducir degradacion de calidad frente al modelo base, especialmente en tareas de razonamiento y codigo; no se publican evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones especificas para esta conversion.
- Sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base Qwen3.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue esta condicionado por las plataformas de hardware y la toolchain Cunxin.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oritek/Qwen3-4B-Instruct-2507-Cunxin_3_0-W4A16-CTX1024
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Documentacion de la toolchain NPU (`npu_toolchain_doc`): no disponible como enlace publico en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
