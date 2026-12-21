# Xylolabs/clef-2-tt-model

## Resumen

`Xylolabs/clef-2-tt-model` es un paquete de despliegue (bundle) que permite ejecutar el modelo `Cloudflare/clef-2` sobre hardware Tenstorrent Blackhole, concretamente en la configuración `P300x2` (cuatro chips Blackhole). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se apoya en `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0` para exponer un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la portabilidad de un modelo de texto de gran tamaño a aceleradores Tensix: los pesos se sirven en formato `bfp4-packed` (block floating point de 4 bits) con un tamaño de 64,58 GB, lo que permite cargar el modelo en la memoria de cuatro chips Blackhole. El paquete incluye manifiesto, scripts de instalación y utilidades de `tt-model-manager` (`tt-model pull`, `serve`, `check`, `stop`).

Es relevante ahora porque demuestra una ruta de ejecución de inferencia en hardware alternativo a GPU, con un servidor compatible con OpenAI y soporte de tool calling, aunque con restricciones severas de concurrencia (una sola petición simultánea) y de longitud de contexto (2048 tokens). La información disponible no detalla la arquitectura interna ni el número de parámetros del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `Cloudflare/clef-2`; el bundle no describe la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (`max_model_len = 2048`) |
| Tipos de cuantizacion | bfp4-packed (block floating point de 4 bits), 64,58 GB de pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos bajo la licencia de `Cloudflare/clef-2`, Apache-2.0) |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`), cargado desde `Xylolabs/clef-2-Tenstorrent-Tensix` (revision `af7392d0b24f`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base `Cloudflare/clef-2` en la documentación proporcionada: no se indica si es un transformer denso, un MoE o un modelo híbrido, ni el número de parámetros o de tokens de entrenamiento. Tampoco hay datos sobre el dataset, el proceso de alineación (RLHF, DPO) ni innovaciones técnicas del modelo original.

Lo que sí describe el bundle es la capa de ejecución: el modelo se ejecuta mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, con pesos cuantizados en `bfp4-packed` y un servidor HTTP compatible con OpenAI. El primer arranque compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`, lo que implica un coste de compilación inicial dependiente de la longitud de entrada. El entorno requiere Linux x86_64, Blackhole `P300x2`, TT-KMD >= 2.11 y `tt-model-manager`; `install.sh` provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation` y el servidor expone un endpoint compatible con OpenAI.
- Tool calling / function calling: el bundle incluye una comprobación específica (`tt-model check --tools`), lo que indica soporte de llamadas a herramientas.
- Modo texto únicamente en este bundle: las entradas de imagen y audio no se enrutan a través del endpoint HTTP, aunque el modelo base pudiera soportarlas.
- Multilingüismo: no disponible; la model card no declara idiomas soportados.
- Razonamiento multi-paso y agentes: no disponible como capacidad declarada explícitamente; el soporte de tool calling es el único indicio relacionado.
- Concurrencia: una sola petición simultánea (`max_num_seqs = 1`), por lo que no hay procesamiento por lotes en el servidor.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: despliegue de `Cloudflare/clef-2` en un QuietBox 2 con cuatro chips Blackhole `p300c` mediante `tt-model serve`, útil para equipos que quieren evaluar aceleradores Tensix con un servidor compatible con OpenAI.
- Pruebas de compatibilidad de API: al exponer un endpoint OpenAI-compatible, se puede apuntar un cliente existente (SDK de OpenAI, frameworks de orquestación) al puerto 20000 para validar integraciones sin cambiar el código de cliente.
- Flujos con tool calling en un único hilo: tareas de automatización donde el modelo decide qué función invocar (`tt-model check --tools`), adecuadas para prototipos de agentes con una sola conversación activa.
- Benchmarking de eficiencia energética: con 189,4 W medidos y 2,416 J/token en el perfil `p300x2`, el bundle sirve para comparar coste energético por token frente a GPU en cargas de un solo usuario.
- Evaluación de cuantización bfp4: el paquete permite medir la degradación de calidad frente al modelo original consultando las métricas de divergencia KL y precisión de respuesta publicadas en `Xylolabs/clef-2-Tenstorrent-Tensix`.
- Generación de texto en entornos de laboratorio o investigación: con contexto de 2048 tokens y una sola secuencia, encaja en experimentos de generación corta, resúmenes breves o clasificación textual donde no se requiere concurrencia.
- Validación de pipelines de compilación TT-NN: el calentamiento de `.tt-cache` por longitud de prompt permite estudiar el impacto de la compilación de kernels en la latencia de arranque.

## Benchmarks y rendimiento

El bundle publica una única medición de rendimiento en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 377,3 | 1.356,9 | 67,54 | 189,4 | 2,416 | 4 chips, bfp4-packed (sostenido: 78,40) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite a `Xylolabs/clef-2-Tenstorrent-Tensix` para métricas de divergencia KL y precisión de respuesta, pero esos valores no se incluyen en la documentación proporcionada.

## Requisitos de hardware

- Hardware obligatorio: Blackhole `P300x2`, es decir, cuatro chips Blackhole (QuietBox 2 con 4x `p300c`, 180 W TDP). No es ejecutable en GPU convencional con este bundle.
- Memoria: los pesos en `bfp4-packed` ocupan 64,58 GB, distribuidos entre los cuatro chips Blackhole.
- Software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model-manager`, SFPI 7.96.0 (provisionado por `install.sh`).
- Despliegue: `tt-model pull Xylolabs/clef-2-tt-model --with-weights` y `tt-model serve Xylolabs/clef-2-tt-model --port 20000`; el servidor es compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de despliegue para este bundle, aunque la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput medidos: TTFT de 377,3 ms con ISL 512 y OSL 128, 1.356,9 tok/s de prefill, 67,54 tok/s de generación (78,40 tok/s en sostenido) para un solo usuario.
- Concurrencia: `max_num_seqs = 1`; no hay soporte de lotes.
- Coste de arranque: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

No disponible. La documentación proporcionada no incluye comparativas con otros modelos ni datos de parámetros, contexto o rendimiento de alternativas. La única referencia cruzada es el modelo base `Cloudflare/clef-2`, del que no se ofrecen especificaciones en esta ficha.

## Limitaciones y advertencias

- Servidor de una sola petición: `max_num_seqs = 1`, por lo que no es adecuado para cargas con usuarios concurrentes.
- Contexto limitado a 2048 tokens (`max_model_len = 2048`), insuficiente para tareas que requieran ventanas largas.
- Solo texto en este bundle: las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Compilación inicial de kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia en el primer uso de cada longitud.
- Dependencia de hardware específico (Blackhole `P300x2`) y de versiones concretas de software (TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0); no hay ruta de ejecución en GPU documentada.
- Riesgo de alucinación y sesgos: no disponible; la model card no documenta evaluación de sesgos ni tasas de alucinación.
- Idiomas soportados no declarados, por lo que no se puede garantizar calidad multilingüe.
- Licencia Apache-2.0 en scripts y manifiesto, y Apache-2.0 en los pesos según `Cloudflare/clef-2`; se recomienda revisar los ficheros `LICENSE` y `NOTICE` del bundle antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que indica una adopción aún nula y ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-2-tt-model
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Pesos en formato bfp4-packed: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/ec82aea4c15adb1bafce0ca986583ecf6501dc75
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/b77bc8545e3ad25f0e968d4dc9c00fe55fbcf2ff
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
