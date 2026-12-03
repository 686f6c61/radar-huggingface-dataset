# shoumenchougou/RWKV7-G1m-7.2B-GGUF

## Resumen

RWKV7-G1m-7.2B-GGUF es la distribucion en formato GGUF del modelo base RWKV-7 "Goose" de 7.200 millones de parametros, publicada por el usuario shoumenchougou a partir del checkpoint original de BlinkDL (BlinkDL/rwkv7-g1). RWKV-7 es una arquitectura de lenguaje recurrente sin atencion: sustituye el mecanismo de atencion por un estado recurrente de tamano constante, de modo que el coste de inferencia por token generado no crece con la longitud del contexto previo, a diferencia del KV cache de los transformers clasicos.

Este repositorio concreto resuelve el problema del despliegue local: ofrece pesos cuantizados en GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16) listos para Ollama 0.33.2 o superior y llama.cpp, con un Modelfile incluido que fija contexto de 65.536 tokens y una plantilla conversacional explicita. El checkpoint G1m corresponde a la revision del 30 de noviembre de 2026 con contexto de 65.536 tokens.

Es relevante porque combina un modelo de 7.2B con huella de memoria de estado fija y una licencia Apache 2.0 permisiva, lo que facilita su uso comercial y su ejecucion en hardware de consumo. Conviene tener presente que se trata de un modelo base, no de un asistente alineado por instrucciones, por lo que su seguimiento de ordenes es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 "Goose", recurrente sin atencion (attention-free), causal LM |
| Parametros totales | 7.200.194.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configuracion del Modelfile y del checkpoint G1m) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (origen en .pth de 14.400.007.869 bytes) |

## Arquitectura y entrenamiento

RWKV-7 es un modelo de lenguaje causal recurrente que prescinde de la atencion multi-cabeza. Mantiene un estado recurrente de tamano fijo en lugar de un KV cache que crece con la secuencia, lo que produce un coste de computo constante por token generado y un uso de memoria de estado independiente de la longitud del contexto. El entrenamiento sigue siendo paralelizable, lo que permite entrenar a gran escala sin la penalizacion secuencial de las RNN clasicas. El paper de referencia es arXiv:2503.14456.

El checkpoint G1m corresponde a la revision del 30 de noviembre de 2026 con contexto de 65.536 tokens; el archivo fuente inmutable tiene SHA-256 a826471d95073fdc3c57a158fa39c6b0e2edd39922ecf76b63e1f576442e0f3c. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. El GGUF embebe la plantilla Jinja NAS G1m en tokenizer.chat_template y el Modelfile de Ollama define una plantilla "Go Bot" explicita con modo de pensamiento (etiquetas think) y parametros de muestreo concretos: temperature 0.96, top_p 0.9, frequency_penalty 0.09, presence_penalty 1.0.

## Capacidades

- Generacion de texto causal en 12 idiomas: ingles, chino, frances, espanol, aleman, portugues, ruso, italiano, japones, coreano, vietnamita y arabe.
- Modo conversacional mediante la plantilla Go Bot incluida en el Modelfile, con soporte de modo de pensamiento (etiquetas think) activable mediante el flag .Think.
- Inferencia con estado recurrente de tamano constante, lo que permite contextos largos (hasta 65.536 tokens) sin crecimiento del KV cache.
- Capacidad de razonamiento y generacion de codigo propia de un modelo base, aunque sin garantia de seguimiento fiable de instrucciones.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- No se documentan capacidades de vision ni audio.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp/Ollama.

## Casos de uso

- Despliegue local en estaciones de trabajo: el archivo Q4_K_M de 4,27 GiB permite ejecutar el modelo en GPU de consumo y mantener conversaciones multi-turno con contexto largo gracias al estado recurrente de tamano fijo.
- Generacion de texto en servidores con memoria limitada: al no crecer el estado con la secuencia, se pueden atender peticiones de hasta 65.536 tokens sin incrementar la memoria de estado, lo que simplifica el dimensionado del servicio.
- Procesamiento por lotes de documentos largos: resumen y extraccion sobre textos extensos en los 12 idiomas soportados, aprovechando el contexto de 65.536 tokens.
- Investigacion en arquitecturas recurrentes: banco de pruebas para comparar RWKV-7 frente a transformers con atencion en tareas de lenguaje, midiendo latencia y memoria con llama.cpp.
- Base para fine-tuning: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado orientado a dominios concretos (legal, sanitario, tecnico).
- Prototipado de asistentes conversacionales: la plantilla Go Bot y el Modelfile permiten levantar un chatbot local con Ollama en pocos comandos, util para demos y validacion de producto.
- Traduccion y generacion multilingue: cobertura de 12 idiomas para tareas de traduccion asistida o generacion de contenido en entornos con requisitos de privacidad que impiden usar APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun el archivo: Q4_K_M 4,27 GiB, Q5_K_M 5,02 GiB, Q6_K 5,81 GiB, Q8_0 7,39 GiB, FP16 13,48 GiB. El tamano del archivo no garantiza el uso total de RAM o VRAM, que depende del runtime, contexto, batch y backend.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano de pesos, Q4_K_M y Q5_K_M son aptos para GPU de consumo con 8 GB o mas; Q8_0 requiere al menos 8-10 GB y FP16 al menos 16 GB, aunque estas cifras son estimaciones por tamano y no datos publicados.
- Cabe en GPU de consumo: si, en principio con las cuantizaciones Q4_K_M a Q8_0 en tarjetas de 8 GB o superiores; FP16 requiere tarjetas de 16 GB o mas.
- Opciones de despliegue: Ollama 0.33.2 o superior (soporte RWKV-7) y llama.cpp. El repositorio incluye Modelfile.ollama con contexto de 65.536 tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada. La arquitectura garantiza coste de computo constante por token generado, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1m-7.2B-GGUF | 7.2B | 65.536 | Recurrente sin atencion (RWKV-7) | Apache 2.0 | GGUF en HF, Ollama, llama.cpp |
| BlinkDL/rwkv7-g1 (base) | 7.2B | 65.536 | Recurrente sin atencion (RWKV-7) | Apache 2.0 | Pesos .pth en HF |
| Alternativas transformer de ~7B | no disponible | no disponible | Transformer con atencion | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con modelos de la misma categoria en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado por instrucciones: puede no seguir instrucciones de forma consistente y requiere plantilla y parametros de muestreo adecuados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El soporte de Ollama exige la version 0.33.2 o superior con soporte RWKV-7; versiones anteriores no cargaran el modelo correctamente.
- El estado recurrente de tamano fijo no implica que el uso total de memoria sea constante: depende de pesos, runtime, configuracion de contexto, batch y hardware.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del checkpoint original de BlinkDL antes de desplegar en produccion.
- La model card advierte de que la importacion y la generacion deben comprobarse sobre los artefactos G1m reales en ambos modos de pensamiento antes de publicar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1m-7.2B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original G1m: https://huggingface.co/BlinkDL/rwkv7-g1/blob/80e0a8c49c7616d54162dd1b641844a6865aeca2/rwkv7-g1m-7.2b-20261130-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio GitHub RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Sitio web oficial RWKV: https://www.rwkv.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentacion CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
