# reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF

## Resumen

DualMind-TKD-Agentic-1.7B-GGUF es la distribucion en formato GGUF de un modelo de lenguaje conversacional de 1.720.574.976 parametros (aproximadamente 1,7 mil millones), publicado por el usuario reaperdoesntknow en Hugging Face. El identificador interno del repositorio apunta a una base Qwen3, y la model card indica que el ajuste fino y la conversion a GGUF se realizaron con Unsloth. El objetivo declarado en el nombre es un modelo orientado a tareas agenticas ("Agentic") derivado de una linea bautizada como "DualMind-TKD".

Su relevancia practica radica en el formato y el tamano: al tratarse de un GGUF de 1,7B de parametros, es desplegable en hardware de consumo mediante llama.cpp y Ollama, con un repositorio de 8,7 GB que aloja las cuantizaciones Q4_K_M, Q6_K y Q8_0. El modelo se publica bajo la etiqueta de compatibilidad con endpoints y como modelo conversacional, con 4.195 descargas registradas en el momento de la consulta.

La informacion publicada por el autor es muy reducida: no se documentan licencia, idiomas, longitud de contexto, datos de entrenamiento ni resultados de benchmarks, por lo que buena parte de las especificaciones tecnicas de esta ficha figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (según el tag `qwen3`; detalles de la arquitectura base no disponibles) |
| Parametros totales | 1.720.574.976 (aproximadamente 1,7B) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (ficheros GGUF publicados) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (generado con llama.cpp mediante el flujo de Unsloth) |

## Arquitectura y entrenamiento

El repositorio no incluye una descripcion arquitectonica propia. Los metadatos y la model card permiten inferir que se trata de un transformer de la familia Qwen3 con 1.720.574.976 parametros totales, convertido a GGUF tras un ajuste fino realizado con Unsloth. La nomenclatura "DualMind-TKD-Agentic" sugiere un ajuste orientado a comportamiento agentico y conversacional, pero el autor no detalla que significa "DualMind", "TKD" ni el procedimiento concreto de entrenamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de tecnicas de alineacion como RLHF o DPO, ni posibles innovaciones tecnicas (atencion lineal, decodificacion especulativa, modos de razonamiento). La unica referencia tecnica explicita es el uso de Unsloth para el ajuste fino y la conversion a GGUF, y la recomendacion de emplear la flag `--jinja` en `llama-cli` o `llama-mtmd-cli`, lo que indica que la plantilla de chat del modelo depende del soporte de plantillas Jinja de llama.cpp.

## Capacidades

- Generacion de texto conversacional de tipo chat, segun el pipeline y los tags del repositorio.
- Comportamiento orientado a agentes y flujos multi-paso, segun el sufijo "Agentic" del nombre del modelo; no se documenta formalmente.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecucion local via llama.cpp y ecosistema GGUF (Ollama, LM Studio y similares).
- Posible soporte multimodal por la referencia a `llama-mtmd-cli` en la model card, pero el repositorio solo publica ficheros GGUF de texto y no lo confirma.
- Soporte de tool calling / function calling: no documentado.
- Capacidades multilingues: no documentadas.
- Modos especiales (thinking, vision, audio): no documentados.

## Casos de uso

- Chat local en portatil o equipo de escritorio: con 1,7B de parametros y cuantizacion Q4_K_M, el modelo cabe en GPU de consumo o incluso en CPU con RAM suficiente, lo que permite prototipar asistentes conversacionales sin conexion a la nube.
- Agentes ligeros embebidos en aplicaciones de escritorio: el sufijo "Agentic" y la compatibilidad con endpoints de inferencia permiten integrarlo como motor de decision en asistentes de escritorio o herramientas CLI que necesitan ejecucion local y barata.
- Prototipado de pipelines con llama.cpp: la disponibilidad de tres cuantizaciones (Q4_K_M, Q6_K, Q8_0) permite comparar calidad frente a consumo de memoria antes de fijar un despliegue definitivo.
- Integracion en dispositivos con recursos limitados: al ser un GGUF de 1,7B, es candidato para entornos de Raspberry Pi 5 con RAM suficiente o mini-PC con CPU y sin GPU dedicada, siempre que el usuario valide el rendimiento real.
- Evaluacion comparativa de cuantizaciones: util como bancada para medir degradacion de calidad entre Q4_K_M, Q6_K y Q8_0 en tareas conversacionales y agenticas.
- Filtrado o clasificacion conversacional previa: modelo de bajo coste para tareas auxiliares (reformulacion, extraccion de intenciones, generacion de prompts breves) dentro de un sistema mayor que delegue el razonamiento en modelos mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun cuantizacion y tamano de contexto:
  - Q4_K_M: aproximadamente 1,0-1,3 GB de pesos mas la KV cache.
  - Q6_K: aproximadamente 1,4-1,6 GB de pesos mas la KV cache.
  - Q8_0: aproximadamente 1,8-2,0 GB de pesos mas la KV cache.
  - Las cifras son estimaciones a partir del tamano de parametros; la KV cache depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM (RTX 3050, RTX 4060, RTX 4090 con margen amplio), aunque por su tamano tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 4 GB o mas; con Q4_K_M tambien puede ejecutarse en CPU con 4-8 GB de RAM disponible.
- Opciones de despliegue: llama.cpp (`llama-cli -hf reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF --jinja`), llama-mtmd-cli, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI requeririan pesos safetensors no publicados en este repositorio.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B-GGUF | 1,72B | No disponible | GGUF | No disponible | No disponible |
| Qwen3-1.7B (modelo base probable) | 1,7B | No disponible en esta ficha | Safetensors y GGUF | Segun el proyecto Qwen | No disponible |
| Llama 3.2 1B Instruct | 1,2B | 128K tokens | Safetensors y GGUF | Llama 3.2 Community License | Publicado por el autor |
| Gemma 2 2B Instruct | 2,6B | 8K tokens | Safetensors y GGUF | Gemma Terms of Use | Publicado por el autor |

La comparativa se ofrece solo como referencia estructural: en la informacion disponible no hay datos verificables sobre la licencia, el contexto ni el rendimiento de este modelo mas alla del tamano de pesos y de la base Qwen3 inferida.

## Limitaciones y advertencias

- Licencia no disponible: al no estar declarada, no es seguro asumir un uso comercial; hay que contactar con el autor o consultar la legislacion aplicable sobre modelos derivados de Qwen3.
- Sin datos de sesgos ni de alineacion publicados: el riesgo de sesgos y de alucinacion no ha sido evaluado por el autor.
- Riesgo de alucinacion propio de un modelo de 1,7B: para tareas de razonamiento complejo o generacion de codigo en produccion conviene combinarlo con validacion externa.
- Contexto no documentado: cualquier caso de uso que exija ventanas largas requiere verificar experimentalmente la longitud soportada y el comportamiento del modelo fuera de la misma.
- Idiomas no documentados: aunque la base Qwen3 tiene buen soporte de ingles y chino, no hay garantia de calidad en castellano ni en otros idiomas.
- Comportamiento "agentico" no verificado: el sufijo del nombre no viene acompanado de evaluaciones de tool calling ni de tareas multi-paso.
- Repositorio con muy pocos datos de soporte: 4.195 descargas y 1 like sugieren una adopcion limitada y poco feedback comunitario.
- Compatibilidad con `--jinja`: usar llama.cpp sin esa flag puede producir resultados incorrectos al no aplicarse correctamente la plantilla de chat.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF
- Unsloth: https://github.com/unslothai/unsloth
