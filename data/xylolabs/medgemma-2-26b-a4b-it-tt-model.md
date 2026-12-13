# Xylolabs/medgemma-2-26B-A4B-it-tt-model

## Resumen

MedGemma-2-26B-A4B-it-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo medico google/medgemma-2-26B-A4B-it sobre hardware Tenstorrent Blackhole (una unica chip P150). No se trata de un modelo nuevo entrenado desde cero, sino de un bundle de scripts y servidor compatible con la API de OpenAI que carga los pesos ya convertidos desde el repositorio Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix, apoyandose en tensix-runner y tensix-kernels sobre ttnn 0.83.0. El interes principal reside en que permite servir un modelo medico de gran tamano en aceleradores Tenstorrent en lugar de GPUs convencionales, con metricas de rendimiento y consumo energetico publicadas.

El modelo base es un Mixture of Experts (MoE) de la familia Gemma 4, con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token (el sufijo A4B lo indica), afinado por Google para el dominio medico dentro de su programa Health AI Developer Foundations. Esta orientado a generacion de texto clinico, razonamiento medico y soporte de tool calling, y su licencia queda restringida al marco de terminos de Google para IA sanitaria.

La relevancia de esta ficha es doble: por un lado documenta las capacidades del modelo medico subyacente; por otro, describe una via de despliegue alternativa (Tenstorrent) con cifras concretas de latencia, throughput y eficiencia energetica, lo que resulta util para equipos que evaluan infraestructura no-NVIDIA para inferencia de modelos medicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (familia Gemma 4), empaquetado para Tenstorrent Blackhole |
| Parametros totales | 26.000 millones (26B) |
| Parametros activos | 4.000 millones (4B, segun nomenclatura A4B) |
| Longitud de contexto | 4.352 tokens por defecto en este bundle (maximo del modelo base: no disponible) |
| Tipos de cuantizacion | bfp4 (perfil principal) y bfp8 (variante) en el bundle Tenstorrent; otras cuantizaciones del modelo base: no disponible |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (pesos); scripts y servidor del bundle Apache-2.0 |
| Formato de pesos | Pesos alojados en Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix (formato Tenstorrent/TT-NN); safetensors/GGUF del modelo base: no disponible |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-26B-A4B-it es un transformer con arquitectura Mixture of Experts de la familia Gemma 4: 26.000 millones de parametros totales con unos 4.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El sufijo "it" indica ajuste por instrucciones, y el prefijo "med" senala un afinado especifico para el dominio medico dentro de Health AI Developer Foundations de Google. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El bundle de Xylolabs no modifica la arquitectura: empaqueta los pesos convertidos para ejecutarse sobre Tenstorrent Blackhole mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. El primer arranque compila kernels TT-NN y construye caches locales de MoE, y cada nueva longitud de prompt se compila una vez en cache. La decodificacion es "plain traced decode" con MTP (multi-token prediction) desactivado.

## Capacidades

- Generacion de texto y razonamiento en el dominio medico (el modelo base esta afinado para contenido clinico).
- Soporte de tool calling / function calling, verificado en el bundle mediante `tt-model check --tools`.
- Servicio mediante API compatible con OpenAI, lo que facilita la integracion con clientes existentes.
- Capacidades multilingues: no disponible.
- Vision: el modelo base podria soportarla, pero en este bundle Blackhole la entrada de imagen no esta activa (servicio solo texto).
- Modo thinking: la model card no menciona etiquetas think para este bundle.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion disponible.

## Casos de uso

- Evaluacion de infraestructura Tenstorrent para IA medica: el bundle permite medir en una chip Blackhole P150 el rendimiento real (TTFT, prefill, decode) de un MoE medico de 26B, como paso previo a decidir si se adopta esta plataforma frente a GPUs.
- Prototipado de asistentes clinicos de texto: con 4.352 tokens de contexto y soporte de tool calling, sirve para construir prototipos de resumen de notas clinicas o respuesta a preguntas medicas en entornos de I+D.
- Investigacion en eficiencia energetica: las metricas publicadas (0,648 J/token en bfp4, 59,5 W) permiten comparar el coste energetico por token frente a alternativas GPU en cargas de un solo usuario.
- Servicio de un solo usuario para demostraciones: con `max_num_seqs: 1`, encaja en demos interactivas o validaciones internas donde la concurrencia no es requisito.
- Integracion en pipelines con clientes OpenAI: al exponer una API compatible, se puede conectar a frameworks de orquestacion existentes sin reescribir el cliente.
- Banco de pruebas de cuantizacion: la variante bfp8 frente a bfp4 permite estudiar el compromiso entre calidad y throughput (89,74 frente a 68,58 tok/s por usuario) en hardware Tenstorrent.
- Formacion y experimentacion academica: util para grupos que investigan despliegue de MoE medicos en aceleradores no convencionales.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Si incluye metricas de rendimiento del bundle en una chip Blackhole p300c (TT-QuietBox 2, limite de 125 W), batch 1:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/usuario) | Potencia (W) | Energia (J/token) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 bfp4 | 512 | 128 | 1 | 204,3 | 2.506,6 | 89,74 | 59,5 | 0,648 |
| p150 bfp8 | 512 | 128 | 1 | 247,6 | 2.067,9 | 68,58 | 62,2 | 0,894 |

Notas de la model card: en bfp4, tg512 en regimen estable alcanza 91,81 tok/s y d4096 85,73 tok/s; en bfp8, 69,58 y 65,88 tok/s respectivamente.

## Requisitos de hardware

- Acelerador: una chip Tenstorrent Blackhole P150 (probado en TT-QuietBox 2, p300c, limite de 125 W TDP).
- Sistema: Linux x86_64, TT-KMD >= 2.11; SFPI 7.96.0 se aprovisiona automaticamente durante la instalacion si la toolchain del host difiere.
- VRAM: no aplica en el sentido GPU; los pesos residen en la memoria de la chip Blackhole. No se especifica la huella de memoria exacta en la informacion disponible.
- GPU consumer: no aplica; este bundle no esta pensado para GPUs NVIDIA/AMD. El modelo base en otras cuantizaciones requeriria hardware distinto (no documentado aqui).
- Despliegue: tt-model (tt-model-manager) con `tt-model pull`, `tt-model serve` en el puerto 20000; servidor compatible con OpenAI. vLLM aparece como tag, pero el runtime efectivo es tensix-runner/ttnn.
- Latencia y throughput: TTFT de 204,3 ms (bfp4) y 247,6 ms (bfp8) con ISL 512; decode de 89,74 y 68,58 tok/s por usuario respectivamente, con concurrencia 1.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma-2-26B-A4B-it (base Google) | 26B | 4B | no disponible | health-ai-developer-foundations | Hugging Face (Google) |
| Este bundle (Xylolabs, Tenstorrent) | 26B | 4B | 4.352 tokens por defecto | health-ai-developer-foundations (pesos) | Hugging Face + hardware Blackhole |
| Alternativas de dominio medico de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con otros modelos medicos, por lo que no se puede establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Servicio solo texto en este bundle: la entrada de imagen no esta activa en Blackhole.
- Orientado a investigacion y desarrollo; no es una herramienta de diagnostico clinico segun los terminos de Health AI Developer Foundations.
- Servicio de un solo usuario (`max_num_seqs: 1`) y contexto por defecto de 4.352 tokens, lo que limita cargas concurrentes y conversaciones largas.
- El primer arranque compila kernels TT-NN y construye caches de MoE; cada nueva longitud de prompt se compila una vez, lo que anade latencia inicial.
- Dependencia estricta de hardware: Linux x86_64, una chip Blackhole y TT-KMD >= 2.11; no es portable a GPUs sin conversion adicional.
- Licencia restrictiva para uso comercial: los pesos mantienen los terminos de Google para IA sanitaria, que imponen condiciones especificas al uso en productos sanitarios.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en dominio medico por las consecuencias potenciales de informacion incorrecta.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar un rendimiento adecuado fuera del ingles u otros idiomas del modelo base.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Pesos Tenstorrent: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
