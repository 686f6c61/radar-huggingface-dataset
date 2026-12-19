# Xylolabs/gpt-oss-20b-tt-model

## Resumen

`Xylolabs/gpt-oss-20b-tt-model` es un paquete de despliegue para ejecutar el modelo `openai/gpt-oss-20b` sobre aceleradores Tenstorrent Blackhole, concretamente una única chip `P150` o dos chips en configuracion `P300` (TT-QuietBox 2). Lo mantiene Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc. El problema que resuelve es la falta de una ruta de ejecucion lista para produccion de este modelo MoE en hardware Tensix: el bundle incluye scripts, servidor HTTP compatible con OpenAI, caches de compilacion y pesos cuantizados en formatos propietarios `bfp4-packed` y `bfp8-packed`.

El modelo subyacente es `openai/gpt-oss-20b`, un transformer de mezcla de expertos (MoE) con 20.000 millones de parametros totales del que la model card no detalla el numero de parametros activos. El paquete se ejecuta con `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, y se gestiona mediante `tt-model` (tt-model-manager). Los pesos se cargan desde el repositorio `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` (revision `6d2411575a78`).

Es relevante porque demuestra inferencia de un MoE de 20B en silicio no-GPU con metricas medidas y reproducibles: 123,38 tokens/s de generacion en una chip P150 y 151,60 tokens/s en dos chips P300, con 59,5 W y 110,2 W respectivamente. La licencia es Apache-2.0 tanto para el bundle como para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`) |
| Parametros totales | 20.000 millones (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.352 tokens en el perfil por defecto `p150` con `bfp4-packed`; no se indica el maximo del modelo base |
| Tipos de cuantizacion | `bfp4-packed` (por defecto en P150) y `bfp8-packed` (perfil P300) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (bundle y pesos) |
| Formato de pesos | Pesos Tensix empaquetados en bfp4/bfp8, cargados desde `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix`; no se indica safetensors ni GGUF |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip) o P300 (2 chips, TP2) |
| Runtime | `ttnn==0.83.0`, `tensix-runner`, `tensix-kernels`, `tt-model` |
| Interfaz | Servidor HTTP compatible con OpenAI, puerto 20000 por defecto |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts de 20B parametros. Esta ficha no dispone de informacion sobre el numero de expertos, la proporcion de parametros activos, el regimen de atencion ni la longitud de contexto nativa de `openai/gpt-oss-20b`; la model card del paquete no reproduce esos datos y solo indica el enlace al modelo original. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La aportacion tecnica de este repositorio no es el entrenamiento sino el empaquetado de inferencia para Tensix. Los pesos se almacenan en formatos de bloque flotante propietarios (`bfp4-packed` y `bfp8-packed`) generados por la herramienta `tensix-bfp-gptq` de Xylolabs. La ejecucion usa decodificacion trazada simple (plain traced decode) con MTP desactivado, y compila kernels TT-NN especificos por longitud de prompt en el primer arranque. El perfil `p300` reparte el modelo entre dos chips mediante tensor paralelismo TP2. La decodificacion en dispositivo es greedy, por lo que los parametros de muestreo adicionales se ignoran.

## Capacidades

- Generacion de texto en un servidor HTTP con API compatible con OpenAI.
- Razonamiento y generacion de codigo heredados del modelo base `openai/gpt-oss-20b`; la model card no detalla capacidades concretas.
- Soporte de tool calling: el script de verificacion incluye `tt-model check --tools`, lo que confirma que se valida el uso de herramientas.
- Capacidades multilingues: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponible.
- Decodificacion greedy determinista en dispositivo.
- Ejecucion en una o dos chips Blackhole, con cambio de perfil mediante `-- --chips 2`.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar un MoE de 20B en una chip Blackhole P150 con 59,5 W de consumo, util en entornos donde no hay GPU disponible o donde el consumo por chip es una restriccion.
- Servicio de chat compatible con OpenAI: exponer el modelo en el puerto 20000 y conectar clientes que usen el esquema `chat/completions`, sin adaptar el codigo del cliente.
- Evaluacion de rendimiento en silicio no-GPU: usar los perfiles `p150` y `p300` para comparar latencia y throughput (709,4 ms y 445,4 ms de TTFT; 123,38 y 151,60 tokens/s) frente a alternativas en GPU.
- Flujos con tool calling: aprovechar `tt-model check --tools` y el endpoint compatible para validar agentes que invocan funciones en un entorno controlado.
- Prototipado de agentes de un solo usuario: con `max_num_seqs: 1` el modelo encaja en pruebas secuenciales de razonamiento multi-paso donde la concurrencia no es critica.
- Despliegue en TT-QuietBox 2: usar el perfil `p300` con dos chips y 125 W TDP por chip para obtener 151,60 tokens/s de generacion en un equipo de sobremesa.
- Banco de pruebas de cuantizacion: comparar `bfp4-packed` frente a `bfp8-packed` en el mismo hardware (123,38 frente a 125,66 tokens/s en P300) para decidir el equilibrio entre precision y velocidad.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 709,4 | 721,8 | 123,38 | 59,5 | 0,470 | 1 chip, bfp4-packed (tg512: 126,55; d4096: 118,86) |
| p300 | 512 | 128 | 1 | 445,4 | 1.149,7 | 151,60 | 110,2 | 0,705 | 2 chips TP2, bfp4-packed (tg512: 156,27; d4096: 144,76) |
| p300 | 512 | 128 | 1 | 480,5 | 1.065,6 | 125,66 | 105,1 | 0,860 | 2 chips TP2, bfp8-packed (d4096: 115,11) |

Mediciones en Blackhole p300c (TT-QuietBox 2, 125 W TDP por chip), batch 1, decodificacion trazada simple con MTP desactivado, `ttnn 0.83.0` y muestreo de hwmon a 4 Hz. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en memoria de chip Tensix, no en VRAM de GPU. No se indica la capacidad de memoria Tensix necesaria.
- GPU recomendadas: ninguna; el bundle es especifico para Tenstorrent Blackhole P150 (1 chip) y P300 (2 chips).
- Compatibilidad con GPU de consumo: no disponible; no hay ruta documentada para RTX u otras GPU.
- Sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (lo instala `install.sh` en el venv del bundle si falta).
- Opciones de despliegue: `tt-model pull Xylolabs/gpt-oss-20b-tt-model --with-weights`, `tt-model serve Xylolabs/gpt-oss-20b-tt-model --port 20000` y `tt-model serve ... -- --chips 2` para TP2. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, pese a que la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput: TTFT de 709,4 ms en P150 y 445,4 ms en P300 para ISL 512 y OSL 128; generacion de 123,38 tokens/s en P150 y 151,60 tokens/s en P300 con `bfp4-packed`.
- Consumo: 59,5 W en P150 y 110,2 W en P300 con `bfp4-packed`; 0,470 y 0,705 J/tok respectivamente.
- Primer arranque: construye caches y compila kernels TT-NN por longitud de prompt, por lo que la primera peticion de cada longitud es mas lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-tt-model` | 20B MoE | 4.352 (perfil p150) | 123,38 tok/s en P150; 151,60 tok/s en P300 | Apache-2.0 | Hugging Face, requiere hardware Tenstorrent |
| `openai/gpt-oss-20b` | 20B MoE | no disponible | no disponible | Apache-2.0 | Hugging Face, modelo base |
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` | 20B MoE | no disponible | no disponible | Apache-2.0 | Hugging Face, solo pesos Tensix |

No se dispone de datos de rendimiento de `openai/gpt-oss-20b` en GPU ni de otros modelos MoE de tamano comparable en la informacion proporcionada, por lo que no es posible una comparativa numerica de calidad.

## Limitaciones y advertencias

- Un solo usuario (`max_num_seqs: 1`): las peticiones concurrentes se encolan, lo que limita el uso en produccion con trafico paralelo.
- Contexto reducido en el perfil por defecto: `p150` con `bfp4-packed` admite 4.352 tokens; para contextos mayores hay que cambiar de perfil o de hardware.
- Decodificacion greedy en dispositivo: los parametros de muestreo adicionales (temperatura, top-p) se ignoran y caen a greedy, lo que reduce la diversidad de las respuestas.
- Compilacion por longitud de prompt: el primer arranque y cada nueva longitud de prompt implican compilacion de kernels TT-NN, con latencia adicional.
- Dependencia de versiones concretas: `ttnn==0.83.0`, TT-KMD >= 2.11, SFPI 7.96.0 y Linux x86_64; no hay soporte documentado para otros sistemas operativos o arquitecturas.
- Sin datos de calidad: no se publican resultados de MMLU, HumanEval ni GSM8K, ni informacion sobre sesgos o riesgo de alucinacion del modelo base.
- Idiomas soportados no documentados.
- Proyecto comunitario sin respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Licencia Apache-2.0 permisiva para uso comercial, pero los pesos dependen del repositorio `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix`, que mantiene la licencia upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-tt-model
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos Tensix: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/33fb2f45478940447d86a5ce7ddaa5bba17bba4f
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/6385cd04b0e6105575896bd787c81e85d2a00515
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
