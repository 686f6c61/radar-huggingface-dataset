# RupakKadhare/Llama-3.2-3B-Wilo-variant1-GGUF

## Resumen

Llama-3.2-3B-Wilo-variant1-GGUF es un ajuste fino mediante LoRA del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario RupakKadhare en formato GGUF cuantizado a 4 bits (Q4_K_M). El modelo está orientado a Wilo, una extension de Chrome cuyo objetivo es ayudar a los usuarios a utilizar las redes sociales de forma intencionada, sirviendo como motor conversacional local dentro de dicha extension.

El ajuste se realizo con LoRA de rango 16 sobre todas las capas lineales, durante 4 epocas sobre un conjunto de solo 58 ejemplos, empleando MLX sobre un Apple M1 y un system prompt especifico definido en el repositorio de codigo asociado. Se trata, por tanto, de un experimento de fine-tuning muy ligero sobre la base de 3.210 millones de parametros de Llama 3.2, no de un modelo entrenado desde cero.

Su relevancia es limitada y acotada: demuestra un flujo de trabajo de personalizacion de un LLM pequeno para ejecucion en el navegador (wllama/llama.cpp) con un unico fichero GGUF de aproximadamente 2 GB. No dispone de benchmarks publicados ni de documentacion tecnica extensa, y el numero de descargas (231) y likes (0) sugiere una adopcion muy reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Llama 3.2 3B Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (4 bits, un unico fichero GGUF) |
| Idiomas soportados | No disponibles (los de la base Llama 3.2, no declarados) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y tokenizador de Llama 3. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 16 en todas las capas lineales, durante 4 epocas sobre 58 ejemplos, ejecutado con MLX en un Apple M1. El resultado se exporto a GGUF con cuantizacion Q4_K_M para su uso en llama.cpp y wllama.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales. La innovacion tecnica destacable es operativa mas que arquitectonica: el modelo esta pensado para inferencia local en el navegador mediante wllama, con un system prompt especifico (variant1) que define el comportamiento de la extension Wilo.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones, condicionado por el ajuste fino ligero.
- Comportamiento especializado en el dominio de uso intencionado de redes sociales, segun el system prompt variant1.
- Ejecucion local en navegador mediante wllama y en llama.cpp por el formato GGUF.
- Soporte de tool calling / function calling: no documentado en este ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no declaradas; dependen de la base Llama 3.2.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Extension de Chrome Wilo: el modelo actua como motor conversacional local que guia al usuario a usar redes sociales de forma intencionada, gracias a su ajuste especifico sobre el system prompt variant1 y a su ejecucion en el navegador con wllama.
- Procesamiento en el dispositivo sin enviar datos a la nube: al ser un GGUF de 4 bits de unos 2 GB, puede ejecutarse en el equipo del usuario, lo que evita transmitir conversaciones a servidores externos.
- Prototipado de asistentes conversacionales embebidos: sirve como referencia para equipos que quieran desplegar un LLM pequeno en una extension o aplicacion de escritorio con llama.cpp.
- Experimentacion academica con LoRA: el repositorio de codigo asociado documenta el flujo de fine-tuning con MLX, util para reproducir ajustes ligeros sobre Llama 3.2 3B.
- Generacion de respuestas breves y guiadas: adecuado para tareas de dialogo acotado donde el contexto y el dominio estan definidos por el system prompt.
- Base para nuevos ajustes finos: al estar cuantizado y ser pequeno, puede servir como punto de partida para experimentos adicionales en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantizacion Q4_K_M incluida en el repositorio.
- GPU recomendadas: no especificadas; el modelo se entreno en un Apple M1 y esta pensado para ejecucion local en CPU o GPU integrada.
- Cabe en GPU de consumo: si, en cualquier GPU con 3 GB o mas de VRAM, y en CPU mediante llama.cpp o wllama.
- Opciones de despliegue: llama.cpp, wllama (navegador), y cualquier runtime compatible con GGUF; no se documenta soporte especifico para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-Wilo-variant1-GGUF | 3.212.749.888 | No disponible | GGUF Q4_K_M | Llama 3.2 Community License | Ajuste LoRA con 58 ejemplos, dominio Wilo |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.888 | No disponible en esta ficha | Safetensors, GGUF | Llama 3.2 Community License | Modelo base oficial de Meta, sin ajuste de dominio |
| Otros ajustes comunitarios de Llama 3.2 3B | Variable | Variable | GGUF | Llama 3.2 Community License | No se dispone de datos comparativos verificados |

No se dispone de benchmarks ni de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Entrenamiento con solo 58 ejemplos y 4 epocas: riesgo elevado de sobreajuste y de degradacion de capacidades generales respecto al modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el ajuste ligero no garantiza respuestas veraces.
- Sesgos conocidos: no documentados; hereda los sesgos de Llama 3.2 3B Instruct.
- Idiomas soportados: no declarados; el comportamiento multilingue depende de la base y no esta verificado tras el ajuste.
- Longitud de contexto: no confirmada en la model card; no debe asumirse un contexto mayor que el de la base.
- Licencia: Llama 3.2 Community License, con las restricciones de uso comercial y de atribucion que establece dicha licencia.
- Uso en produccion: la documentacion es minima y no hay benchmarks; no se recomienda su despliegue en produccion sin una evaluacion propia.
- El modelo esta disenado para un system prompt concreto (variant1); su comportamiento fuera de ese contexto no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/RupakKadhare/Llama-3.2-3B-Wilo-variant1-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Codigo del proyecto (Mobile-LLM-Finetuning-Benchmarks): https://github.com/JustinLungu/Mobile-LLM-Finetuning-Benchmarks
