# OpenferenceLabs/OFL-27B-Uncensored-GGUF

## Resumen

OFL-27B-Uncensored-GGUF es la distribucion en formato GGUF del modelo OpenferenceLabs/OFL-27B-Uncensored, un transformer de 27.320.697.856 parametros (unos 27,3 mil millones) afinado por Openference Labs, la division de investigacion de Openference. El modelo parte de la familia Qwen3 (asi lo indica la etiqueta `qwen3` de la model card) y ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo, orientandolo a roleplay, conversacion sin filtros y personalidad personalizada (custom-identity).

La relevancia practica de este repositorio es que ofrece cuantizaciones listas para llama.cpp con mediciones publicas de perplejidad, throughput y VRAM para cada nivel de cuantizacion, algo poco habitual en modelos "uncensored". El autor documenta el protocolo de medida (llama-perplexity a contexto 2048, llama-bench con `-p 512 -n 128` sobre una A100 80GB) y publica los JSON de resultados en su repositorio de recetas.

La licencia es Apache 2.0 y el repositorio ocupa 103,7 GB, incluyendo el F16 de referencia (50,9 GiB) y cinco cuantizaciones que van de Q8_0 (27,0 GiB) a IQ4_XS (14,5 GiB). Es un modelo solo de texto, sin vision ni audio, pensado para despliegue local y para integraciones compatibles con la API de endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (derivado, con abliteration) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 16384`) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repositorio | 103,7 GB |
| Plantilla de chat | embebida en el GGUF (compatible con `--jinja`) |
| Tool calling | convencion `qwen3_xml`, heredada del modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de unos 27,3 mil millones de parametros, construido sobre la arquitectura de la familia Qwen3 segun la etiqueta `qwen3` de la model card. Sobre esa base, Openference Labs aplica una tecnica de abliteration (abliterated) destinada a suprimir la direccion de activacion asociada al rechazo, y anade un componente de identidad personalizada (custom-identity) orientado a roleplay y conversacion con persona definida.

No se dispone en la informacion proporcionada de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card remite al modelo base (OpenferenceLabs/OFL-27B-Uncensored) para los detalles de entrenamiento y para los resultados medidos de rechazo, roleplay e identidad, asi como para los "gate failures" declarados por el autor. En el plano de inferencia, el repositorio documenta el uso de plantilla de chat embebida y tool calling con la convencion `qwen3_xml`, lo que permite invocar funciones desde llama.cpp sin capa adicional.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en roleplay y personajes con identidad definida.
- Respuestas sin mecanismos de rechazo (abliterated): el modelo no aplica las negativas tipicas de los modelos alineados por defecto.
- Tool calling / function calling mediante la convencion `qwen3_xml` del modelo base, compatible con `llama-server --jinja`.
- Razonamiento multi-paso y uso como agente conversacional, heredado de la base Qwen3.
- Soporte de plantilla de chat embebida en el GGUF, lo que simplifica el despliegue con llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la model card no declara lista de idiomas).
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado especificamente para mantener personajes coherentes en conversaciones largas; con `-c 16384` en llama-server se pueden sostener sesiones extensas con historial completo.
- Asistentes de personaje con identidad fija: la etiqueta custom-identity indica que el autor ha trabajado una persona concreta, util para bots de comunidad, videojuegos o ficcion interactiva donde la consistencia de voz importa.
- Generacion creativa sin filtros editoriales: escritura de ficcion adulta, dialogos crudos o tramas sensibles donde los modelos alineados rechazan la peticion; el proceso de abliteration reduce esas negativas.
- Prototipado local de agentes: al soportar tool calling `qwen3_xml` y plantilla Jinja, se puede integrar en un bucle de agente con llama.cpp y herramientas externas sin infraestructura en la nube.
- Evaluacion de seguridad y red teaming: util para estudiar como se comporta un modelo sin rechazo y calibrar clasificadores o filtros de salida en un pipeline propio.
- Despliegue en hardware de gama alta de consumo: la cuantizacion IQ4_XS ocupa 14,5 GiB y Q4_K_M 15,8 GiB, lo que permite ejecutarlo en GPUs con 16-24 GB de VRAM para prototipos y demos.
- Sustitucion de API propietaria en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable con llama.cpp, los datos no salen del equipo.

## Benchmarks y rendimiento

El autor publica mediciones de cuantizacion (perplejidad, throughput y VRAM) pero no benchmarks de tareas como MMLU, HumanEval o GSM8K en la informacion disponible.

| Cuantizacion | Tamano | Perplejidad | pp512 (t/s) | tg128 (t/s) | VRAM en reposo |
|---|---|---|---|---|---|
| F16 | 50,9 GiB | 2,5356 ± 0,0271 | no medido | no medido | no medido |
| Q8_0 | 27,0 GiB | 2,5261 ± 0,0269 | 1410,15 | 41,85 | 27.280 MiB |
| Q6_K | 20,9 GiB | 2,5560 ± 0,0277 | 1275,08 | 44,24 | 21.362 MiB |
| Q5_K_M | 18,3 GiB | 2,7216 ± 0,0316 | 1375,47 | 46,58 | 18.898 MiB |
| Q4_K_M | 15,8 GiB | 2,3857 ± 0,0238 | 1407,26 | 50,50 | 16.580 MiB |
| IQ4_XS | 14,5 GiB | 2,6003 ± 0,0286 | 1464,67 | 59,92 | 15.262 MiB |

Protocolo declarado: perplejidad con llama-perplexity `-c 2048` sobre 200K tokens de calibracion; throughput con llama-bench `-p 512 -n 128` en una A100 80GB con `-ngl 99`; VRAM pico con nvidia-smi durante una carga dedicada de llama-server. El autor advierte que la dispersion de perplejidad entre cuantizaciones (hasta ±0,19 en Q5_K_M) refleja la varianza del protocolo por chunks, no una perdida real de calidad.

## Requisitos de hardware

- VRAM estimada: 27,3 GB para Q8_0, 21,4 GB para Q6_K, 18,9 GB para Q5_K_M, 16,6 GB para Q4_K_M y 15,3 GB para IQ4_XS, segun las medidas del autor en A100 80GB.
- GPU recomendadas: A100 80GB o H100 para F16 y Q8_0 con contexto largo; RTX 4090 (24 GB) para Q6_K o Q5_K_M; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M o IQ4_XS.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con IQ4_XS o Q4_K_M; en 12 GB habria que recurrir a cuantizaciones mas agresivas no publicadas o a offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; no se documenta soporte de vLLM ni TGI en la informacion disponible.
- Throughput medido en A100 80GB: 1410 t/s de prompt processing y 41,85 t/s de generacion con Q8_0; IQ4_XS alcanza 1464,67 t/s y 59,92 t/s respectivamente.
- Comando de referencia: `llama-server -m OFL-27B-Uncensored-Q4_K_M.gguf -ngl 99 -c 16384 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OFL-27B-Uncensored-GGUF | 27,3 B | no disponible | Apache 2.0 | GGUF | Abliterated, roleplay, tool calling `qwen3_xml` |
| Modelo base OFL-27B-Uncensored | 27,3 B | no disponible | Apache 2.0 | safetensors | Referencia sin cuantizar del mismo autor |
| Qwen3 de ~27B (familia base) | ~27 B | no disponible | depende de la variante | safetensors, GGUF | Base arquitectonica; alineado y con rechazo por defecto |

No se dispone de datos de benchmarks comparativos con otros modelos uncensored de tamano similar en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo abliterated: la supresion de rechazo puede aumentar la probabilidad de contenido ofensivo, ilegal o peligroso si se usa sin filtros de salida propios.
- Riesgo de alucinacion no evaluado: no se publican benchmarks de factualidad ni de tareas de conocimiento en la informacion disponible.
- Sesgos conocidos: no documentados por el autor; el proceso de abliteration puede alterar el comportamiento en dominios sensibles de forma no medida.
- Idiomas soportados no declarados: no hay garantia de calidad fuera del ingles o del chino de la base Qwen3; conviene validar en castellano antes de produccion.
- Longitud de contexto no confirmada: el ejemplo de uso emplea 16384 tokens, pero no se especifica el maximo nativo ni si se ha extendido.
- La model card remite a "gate failures" declarados por el autor en el modelo base; conviene revisar esa ficha antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de contenido sin filtros puede incumplir normativas locales (por ejemplo, la Ley de Servicios Digitales de la UE) si se ofrece como servicio publico.
- Repositorio de 103,7 GB: la descarga completa incluye todas las cuantizaciones; conviene bajar solo el archivo necesario.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenferenceLabs/OFL-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenferenceLabs/OFL-27B-Uncensored
- Documentacion y evidencia: https://labs.openference.com
- Benchmark de modelos uncensored: https://benchmark.openference.com
- Codigo y resultados: https://github.com/openferencelabs/ofl-uncensored-recipes
- Acceso alojado por API: https://openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y
