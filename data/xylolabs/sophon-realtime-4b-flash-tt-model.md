# Xylolabs/Sophon-Realtime-4B-Flash-tt-model

## Resumen

Sophon-Realtime-4B-Flash-tt-model es un paquete de despliegue portado por Xylolabs que permite ejecutar el modelo de generacion de texto adventists-ai/Sophon-Realtime-4B-Flash sobre aceleradores Tenstorrent Blackhole, en concreto una unica chip P150. No es un modelo entrenado desde cero, sino un bundle de scripts, manifiesto y pesos cuantizados en bfp8 (8.06 GB) que se sirve mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI.

El modelo base tiene 4.000 millones de parametros segun indica su nombre, y el paquete esta orientado a inferencia de baja latencia en hardware no-GPU. La relevancia de esta ficha radica en que documenta una alternativa de despliegue sobre silicio Tenstorrent con metricas publicadas de TTFT, throughput y consumo energetico, algo poco habitual en el ecosistema open source.

Su ambito practico esta acotado: servidor de una sola peticion concurrente (max_num_seqs = 1) y una longitud maxima de modelo de 4224 tokens, pensado para cargas interactivas de un usuario sobre QuietBox 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de generacion de texto, detalles no publicados en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp8 (Block Floating Point de 8 bits, formato nativo de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp8 (carpeta bfp8/, 8.06 GB); pesos cargados desde Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix (revision 5e899f7a8bcc) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base adventists-ai/Sophon-Realtime-4B-Flash: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimension de atencion o vocabulario. El nombre sugiere un modelo de 4B parametros orientado a inferencia en tiempo real ("Realtime"), pero no hay datos verificables sobre su diseno.

Respecto al entrenamiento, no se han publicado en la informacion proporcionada el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es el proceso de portado: los pesos originales se convierten a bfp8 para ejecutarse en Blackhole P150 mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0. La cuantizacion bfp8 es un formato de bloque con exponente compartido que reduce el ancho de banda de memoria frente a FP16, lo que explica el tamano de 8.06 GB para un modelo de 4B parametros (aproximadamente 2 bytes por parametro efectivo incluyendo escalas y metadatos).

## Capacidades

- Generacion de texto autoregresiva mediante servidor HTTP compatible con OpenAI.
- Soporte de tool calling: el quickstart incluye el comando `tt-model check --tools`, lo que confirma capacidad de function calling.
- Razonamiento multi-turno limitado por la ventana de 4224 tokens.
- Capacidades multilingues: no disponible (no se declaran idiomas soportados).
- Modo thinking: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el pipeline es text-generation.
- Concurrencia: una sola peticion simultanea (max_num_seqs = 1).

## Casos de uso

- Asistente interactivo de baja latencia en local: con un TTFT de 104,2 ms en P150 para 512 tokens de entrada, el modelo es adecuado para chat de un unico usuario donde la percepcion de inmediatez es critica, por ejemplo en entornos de escritorio o laboratorio con hardware Tenstorrent.
- Automatizacion de tool calling en agentes simples: el soporte de function calling verificado con `tt-model check --tools` permite integrar el modelo en flujos donde debe invocar APIs externas, como consulta de bases de datos o ejecucion de comandos, siempre que la tarea quepa en 4224 tokens.
- Prototipado de aplicaciones sobre Blackhole: investigadores que desarrollen con ttnn 0.83.0 pueden usar este bundle como referencia funcional para validar kernels y pipelines antes de portar modelos mayores.
- Evaluacion energetica de despliegues: las metricas publicadas (0,822 J/token en P150, 72,5 W) permiten comparar el coste por token frente a GPUs en estudios de eficiencia de inferencia.
- Generacion de codigo asistida en un unico hilo: para completar funciones o explicar fragmentos cortos, el throughput de 84,97 tokens/s en P150 es suficiente para experiencias interactivas de un usuario.
- Servicio de resumen o reescritura de documentos cortos: con 4224 tokens de contexto se pueden procesar articulos, correos o tickets de soporte de longitud moderada en una pasada.
- Demostraciones y validacion de hardware en ferias o entornos de desarrollo: el despliegue con `tt-model pull` y `tt-model serve` en QuietBox 2 permite montar una demo reproducible con un solo comando.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) con ISL 512 y OSL 128, un usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 104,2 | 4.914,5 | 84,97 | 72,5 | 0,822 | 1 chip bfp8 (d4096: 71,73) |
| p300 | 512 | 128 | 1 | 78,3 | 6.537,0 | 122,58 | 136,8 | 1,018 | 2 chips bfp8 (d4096: 102,70) |
| p300x2 | 512 | 128 | 1 | 69,6 | 7.355,5 | 131,92 | 223,7 | 1,554 | 4 chips bfp8 (d4096: 114,32) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix para datos de divergencia KL y precision de answer-check, que no se incluyen aqui.

## Requisitos de hardware

- VRAM equivalente: pesos bfp8 de 8,06 GB, mas espacio para cache KV y buffers de ejecucion; el modelo cabe en una unica chip Blackhole P150.
- GPU recomendadas: no aplica; el bundle esta disenado para Tenstorrent Blackhole P150, p300 y p300x2 (QuietBox 2). No se documenta ejecucion en GPU NVIDIA o AMD.
- Consumo: 72,5 W en P150, 136,8 W en p300 y 223,7 W en p300x2, segun las mediciones publicadas.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0 y SFPI 7.96.0 (el install.sh lo aprovisiona en el venv del bundle si es necesario).
- Despliegue: `tt-model pull ... --with-weights` y `tt-model serve ... --port 20000`; el servidor es compatible con la API HTTP de OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (la etiqueta vllm aparece en los tags, pero la documentacion describe tensix-runner).
- Latencia y throughput: TTFT de 69,6 a 104,2 ms y generacion de 84,97 a 131,92 tokens/s segun el perfil, con ISL 512 y OSL 128.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

No se dispone de datos de calidad (benchmarks) del modelo base ni de caracteristicas detalladas de arquitectura, por lo que una comparativa tecnica rigurosa no es posible con la informacion proporcionada. Se indica "no disponible" para la comparacion con alternativas de 4B parametros.

| Aspecto | Sophon-Realtime-4B-Flash-tt-model | Alternativas 4B | Alternativas en Tenstorrent |
|---|---|---|---|
| Parametros | 4B | no disponible | no disponible |
| Contexto | 4224 tokens | no disponible | no disponible |
| Licencia | Apache-2.0 | no disponible | no disponible |
| Hardware objetivo | Blackhole P150/p300 | GPU | no disponible |
| Benchmarks de calidad | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Concurrencia limitada a una sola peticion (max_num_seqs = 1): no es apto para servir a multiples usuarios simultaneos sin replicar instancias.
- Ventana de contexto de 4224 tokens: insuficiente para documentos largos, conversaciones extensas o tareas de razonamiento con muchas iteraciones.
- Primer arranque lento por compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Dependencia fuerte de versiones concretas: ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0 y Linux x86_64; cambios de version pueden romper el bundle.
- Idiomas soportados no declarados: no se garantiza un rendimiento multilingue adecuado, especialmente en castellano.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de answer-check en esta ficha; la model card remite a otro repositorio para esos datos.
- Sesgos: no disponibles; no hay informacion sobre composicion del dataset de entrenamiento.
- Licencia Apache-2.0 en scripts y manifiesto, y los pesos siguen la licencia del modelo base (tambien Apache-2.0), por lo que el uso comercial esta permitido con las obligaciones habituales de atribucion y aviso.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documenta soporte en GPUs convencionales: el despliegue esta restringido a hardware Blackhole.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-tt-model
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
