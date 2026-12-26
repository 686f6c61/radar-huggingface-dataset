# neocihan/turkce-borsa-10k-v2-3b-gguf

## Resumen

`turkce-borsa-10k-v2-3b-gguf` es un modelo de lenguaje conversacional derivado de Qwen2.5-3B-Instruct, afinado por el usuario neocihan y distribuido en formato GGUF para su uso con llama.cpp y Ollama. El nombre sugiere un ajuste orientado al dominio bursatil turco ("turkce borsa"), aunque la model card no documenta el dataset ni el procedimiento de entrenamiento. Cuenta con 3.085.938.688 parametros (aproximadamente 3,09 mil millones) y un repositorio de 1,9 GB con una unica cuantizacion Q4_K_M.

El modelo esta pensado para inferencia local en hardware de consumo, ya que un transformer denso de 3B en Q4_K_M ocupa del orden de 1,9 GB en disco y puede ejecutarse en GPU con 4-6 GB de VRAM o incluso en CPU. Su relevancia practica es limitada: se trata de un fine-tune pequeno, sin benchmarks publicados, sin descargas ni likes en el momento de la consulta, y sin informacion sobre licencia o idiomas soportados.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card, que es muy escueta. Cualquier dato no documentado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-3B-Instruct, tag `qwen2`) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M (unico archivo GGUF publicado) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (`Qwen2.5-3B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de Qwen con atencion causal estandar, y se ha afinado mediante tecnicas de Unsloth (fine-tuning eficiente en memoria) antes de convertirlo a GGUF. La model card indica que el entrenamiento fue "2x mas rapido con Unsloth", pero no detalla el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros.

No se documenta ninguna innovacion tecnica adicional: no hay decodificacion especulativa, atencion lineal ni arquitectura hibrida. El repositorio incluye un Modelfile de Ollama y, segun la model card, instrucciones de uso con `llama-cli` y `llama-mtmd-cli`; la mencion a modelos multimodales parece ser texto generico de la plantilla de Unsloth, no una capacidad real de este modelo.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla Jinja (`--jinja` en llama.cpp).
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen2.5-3B-Instruct.
- Generacion de codigo y matematicas basicas, en la medida en que lo permite un modelo de 3B.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no hay confirmacion de que se haya preservado tras el fine-tune.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas; el nombre sugiere foco en turco y el modelo base es multilingue, pero no hay confirmacion.
- Capacidades especiales: no disponibles (no se menciona modo thinking, vision ni audio).

## Casos de uso

- Asistente conversacional local en turco: el modelo puede responder preguntas en un entorno sin conexion ejecutandose con llama.cpp u Ollama, gracias a su tamano de 3B y cuantizacion Q4_K_M de 1,9 GB.
- Consultas sobre el dominio bursatil turco: el fine-tune parece orientado a ese dominio, por lo que podria emplearse como punto de partida para pruebas de concepto sobre terminologia financiera y preguntas frecuentes de inversion.
- Prototipado rapido de chatbots: al ser un GGUF compatible con Ollama y llama.cpp, permite validar flujos conversacionales en portatiles o equipos sin GPU dedicada.
- Inferencia en el borde o en CPU: el tamano reducido permite desplegar el modelo en servidores modestos o dispositivos con 8 GB de RAM, util para demos internas.
- Generacion de borradores de texto financiero: redaccion de resumenes o explicaciones de conceptos bursatiles, siempre con revision humana por el riesgo de alucinacion.
- Fine-tuning posterior: el modelo puede servir como base para experimentos adicionales con Unsloth sobre datasets propios, reutilizando el pipeline de conversion a GGUF.

En todos los casos conviene validar la calidad real del fine-tune, ya que no hay evaluaciones publicadas que confirmen su rendimiento en el dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones en turco o en dominio bursatil para este modelo. Tampoco se conocen medidas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con Q4_K_M, incluyendo overhead de contexto; el archivo pesa 1,9 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, como RTX 3050, RTX 4060, RTX 4090, A100 o H100; el modelo no aprovechara GPUs grandes por su tamano.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con 4-6 GB de VRAM, y tambien en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf neocihan/turkce-borsa-10k-v2-3b-gguf --jinja`), Ollama (incluye Modelfile), y servidores compatibles con endpoints de llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| neocihan/turkce-borsa-10k-v2-3b-gguf | 3,09B | No disponible | No disponible | GGUF (Q4_K_M) | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 (modelo base) | safetensors, GGUF | Ampliamente disponible |
| Llama 3.2 3B Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Ampliamente disponible |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | safetensors, GGUF | Ampliamente disponible |

El modelo se posiciona como un fine-tune de nicho sobre Qwen2.5-3B-Instruct; frente a los modelos base y alternativas generalistas, carece de documentacion de licencia, benchmarks y soporte de contexto declarado, por lo que solo resulta preferible si el dominio bursatil turco justifica la especializacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-3B-Instruct hereda los sesgos del modelo base, que no se han evaluado tras el fine-tune.
- Riesgo de alucinacion: alto en un modelo de 3B afinado sobre un dominio sensible como el bursatil; no debe usarse para asesoramiento financiero sin verificacion humana.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados no estan declarados, aunque el nombre sugiere foco en turco.
- Restricciones de licencia: la licencia no esta disponible en el Hub, lo que impide confirmar si el uso comercial es permitido; conviene consultar al autor antes de cualquier despliegue productivo.
- Caveats para produccion: solo se publica una cuantizacion Q4_K_M, no hay benchmarks, el modelo tiene 0 descargas y 0 likes, y la model card incluye texto generico de plantilla sobre modelos multimodales que no aplica. No se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/neocihan/turkce-borsa-10k-v2-3b-gguf
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
