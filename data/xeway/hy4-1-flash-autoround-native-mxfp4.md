# XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4

## Resumen

Hy4.1-Flash-AutoRound-Native-MXFP4 es un empaquetado nativo para el motor de inferencia XeWay del modelo Hy4.1-Flash de Tencent, en su variante cuantizada con AutoRound (MXFP4/MXFP8) publicada por Intel AI. El pack lo firma el usuario XeWay y contiene un único fichero autocontenido en formato propietario `xeway-native-plain-v1`, sin GGUF, pensado exclusivamente para GPUs Intel Arc (Alchemist y Battlemage). El modelo original es un transformer MoE de 42 bloques: 1 bloque denso inicial y 41 capas MoE con 512 expertos enrutados y 16 activos por token, además de 4 capas Engram y un drafter especulativo DFly2.1 de 5 capas.

La relevancia de este pack radica en que mantiene las 41 capas MoE en MXFP4 sin doble cuantización (4,25 bits por peso), empaqueta proyecciones densas, embeddings, LM head y la tabla Engram transmitida por streaming en Q8_0 (reduciendo 59,8 GB frente a la build anterior con Engram en BF16) y conserva el drafter especulativo del checkpoint. El repositorio ocupa 290,9 GB en total, aunque el pack principal pesa 156,1 GB (145,3 GiB) y su parte residente en VRAM son 86,7 GB.

No hay información pública de descargas ni de idiomas soportados; el pack está orientado a despliegue local en hardware Intel Arc y no dispone de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 42 bloques (1 bloque denso inicial + 41 capas MoE con 512 expertos enrutados y 16 activos por token), 4 capas Engram y drafter especulativo DFly2.1 de 5 capas |
| Parametros totales | No disponible (el pack principal ocupa 156,1 GB / 145,3 GiB con 4,25 bpw en expertos) |
| Parametros activos | 16 expertos enrutados por token de 512 disponibles; cifra total de parametros activos no disponible |
| Longitud de contexto | Hasta 32.768 tokens en la configuración medida (`--max-context 32768`) |
| Tipos de cuantizacion | MXFP4 sin perdida (`BlockX8`, 4,25 bpw) en expertos MoE; Q8_0 en proyecciones densas, embeddings, LM head y tabla Engram; F32 en normas, routers, indexadores e hiperconexiones; BF16/Q8_0 en el drafter DFly2.1 |
| Idiomas soportados | No disponible |
| Licencia | `tencent-hy-license` (otra; enlace en la model card) |
| Formato de pesos | XeWay Native (`xeway-native-plain-v1`), sin GGUF: `xeway_model.json`, `experts.bin`, `tensors.bin`, `dfly/tensors.bin` |

## Arquitectura y entrenamiento

El modelo base Hy4.1-Flash de Tencent emplea una arquitectura MoE de 42 bloques: un bloque denso inicial seguido de 41 capas MoE con 512 expertos enrutados y 16 activos por token, complementadas con 4 capas Engram y un drafter especulativo DFly2.1 de 5 capas que actúa sobre las capas objetivo 25, 29, 33, 37 y 41. El pack de XeWay mantiene todas las capas MoE en MXFP4 sin pérdida (`BlockX8`, 136 bytes por cada 256 valores, 4,25 bpw) sin doble cuantización, y utiliza Q8_0 para las proyecciones densas, embeddings, LM head y la tabla Engram transmitida en streaming (`per_layer_token_embd.weight`, 660.006.416 filas × 96, 67,3 GB). Las normas, routers, indexadores e hiperconexiones se conservan en F32 exacto.

El checkpoint procede de `intel-ai/Hy4.1-flash-MXFP4-AutoRound` (revisión `ef8237b5816e966177ce025a6420dca28d3944fc`), una cuantización AutoRound MXFP4/MXFP8 de `tencent/Hy4.1-flash`. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El tokenizador es BPE nativo `hy_v4` con un vocabulario de 120.832 entradas y 119.744 fusiones, con plantilla de chat y mapeo especial `:opensource`. La decodificación especulativa DFly2.1 incluye proyecciones BF16, vectores protegidos en F32 y cabezas `k_b`/`v_b` y `lm_head` privado en Q8_0.

## Capacidades

- Generación de texto en modo chat con plantilla incorporada y streaming SSE.
- Razonamiento matemático básico verificado: la prueba de aritmética corta devolvió `391` de forma consistente en dos ejecuciones.
- Manejo de contexto largo: pruebas needle de 2.500 y 8.000 tokens dentro de la ventana de 32.768 tokens.
- Llamada a herramientas (tool calling): 35/40 llamadas exitosas en la prueba `qual.py tools`, con 20/20 en `get_weather` y 15/20 en `add_numbers`.
- Compatibilidad con API de OpenAI y Anthropic (endpoint `/v1/messages` verificado).
- Decodificación especulativa mediante drafter DFly2.1 integrado con 22,9 % de aceptación de borradores.
- Modo de razonamiento ("thinking") desactivable en la configuración medida.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Visión, audio u otras modalidades: no disponibles; se trata de un pack text-only (`max_par: 1`).
- Soporte de agentes multi-paso: no documentado explícitamente en la model card.

## Casos de uso

- Asistencia conversacional local en hardware Intel Arc: el pack corre en 3× Intel Arc Pro B70 32 GB con la API compatible OpenAI/Anthropic del motor XeWay, permitiendo integrar el modelo en herramientas tipo chatbot ya existentes sin reescribir el cliente.
- Atención al cliente con contexto largo: la ventana de 32.768 tokens permite mantener historiales extensos y documentos de referencia dentro de la misma ventana, con needles verificados a 8.000 tokens en 86,6 segundos.
- Ejecución de herramientas estructuradas: con 35/40 llamadas exitosas en la prueba de tool calling, el modelo es adecuado para flujos tipo `get_weather` o funciones aritméticas donde la precisión en argumentos XML/JSON es crítica.
- Generación de texto creativo con decodificación especulativa: el drafter DFly2.1 incluido acelera la generación greedy a 23,1 tok/s agregados y 27,1 tok/s por chat en el conjunto probado de 4 prompts de escritura de 512 tokens.
- Despliegue privado en entornos con GPUs Intel Arc Alchemist o Battlemage: aplicaciones que exigen no enviar datos a la nube y disponen de tarjetas Intel, usando `xeway get` y `xeway start` desde la CLI.
- Pruebas de evaluación de cuantizaciones MXFP4 en entornos de investigación: el pack documenta SHA-256 de cada fichero y un pipeline reproducible de evaluación (`q0..q8`, 9/9 PASS) que sirve como referencia para comparar cuantizaciones AutoRound.
- Integración en pipelines de CI/CD con API compatible: el endpoint `/v1/messages` tipo Anthropic y el formato SSE permiten sustituciones de llamadas a modelos en la nube en pruebas automáticas sin cambiar el SDK.
- Aplicación en atención de contexto acotado con límite estricto: el documento verifica que las peticiones por encima de la ventana devuelven HTTP 400, lo que facilita la gestión de errores en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye mediciones internas del pack en 3× Intel Arc Pro B70 32 GB (91,7 GiB de RAM, `release/xeway-2.0.0`, `--max-context 32768 --spec 8 --draft mtp`):

| Prueba | Resultado |
|---|---|
| Arranque del servidor y VRAM | 184,05 s; 22,3 / 25,9 / 30,7 GiB usados sobre 31,9 GiB por tarjeta |
| Comprobaciones básicas, escalera de contexto y límite | 7/7 PASS (SSE, `/v1/messages`, needles 2.500 y 8.000 tokens, HTTP 400 al exceder el límite) |
| Tool calling (`qual.py tools`, 40 llamadas) | 35/40 PASS (20/20 `get_weather`, 15/20 `add_numbers`) |
| Calidad greedy determinista `q0..q8` | 9/9 PASS en 433,7 s |
| Decodificación (`c=1`, 4 prompts × 512 tokens, temperature 0) | 23,1 tok/s agregados; 27,1 tok/s por chat |
| Aceptación de borradores DFly2.1 | 22,9 % (2.504 de 10.953 borradores) |
| Needle de 2.500 tokens | 2.522 tokens en 43,148 s |
| Needle de 8.000 tokens | 7.925 tokens en 86,648 s |

No se han medido configuraciones de 1, 2, 4, 6 u 8 tarjetas, ni Alchemist, ni vision nativa, ni el sondeo completo de calidad de 24 preguntas muestreadas y greedy.

## Requisitos de hardware

- VRAM residente estimada: 86,7 GB (80,7 GiB) para la parte densa más expertos, según la tabla de la model card; la tabla Engram se transmite en streaming bajo demanda.
- Configuración medida: 3× Intel Arc Pro B70 de 32 GB (96 GB de VRAM totales), con un uso real de 22,3 / 25,9 / 30,7 GiB por tarjeta bajo el reparto de capas `--layer-split 12,25` y `--split-device 1,2`.
- RAM del host: 91,7 GiB en la configuración medida; se usa `--mmap-experts` para no cargar todos los expertos de golpe.
- GPU recomendadas: Intel Arc Alchemist y Battlemage en general, pero las pruebas reales son sobre Arc Pro B70; las variantes más pequeñas (INT3 de 140,7 GB e INT2 de 122,1 GB) están documentadas en repositorios hermanos pero no medidas.
- GPU de consumo (RTX 4090, 24 GB): no cabe en una única tarjeta con este pack; ni siquiera la parte residente de 86,7 GB reduce a un único dispositivo de 24 GB. El empaquetado es específico para GPUs Intel Arc.
- Opciones de despliegue: motor propietario XeWay (`xeway get hy41flash-autoround-native MXFP4`, `xeway start xeway-hy41flash-autoround-native`, o selección en la TUI); no usa vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 23,1 tok/s agregados (`c=1`) y 27,1 tok/s por chat con decodificación especulativa; tiempo de arranque del servidor 184,05 s; needle de 8.000 tokens resuelto en 86,648 s.
- Almacenamiento recomendado: 156,1 GB para el pack principal; el tamaño total del repositorio es de 290,9 GB.
- Se documenta en la model card que 17 capas MXFP4 en `xe2` superan 32 GB de VRAM cuando DFly2.1 fija las capas 25-41 a la última etapa, y que el modo batched prompt con spill de expertos en 3 tarjetas necesita `XEMAYA_HY4FLASH_PROMPT=windows` o `--spec 0 --layer-split 14,28`.
- Configuración medida con `--max-t 8`, `--spec 8`, `--draft mtp` y `--resident-budget-gib 10`.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Tamano en disco | Residentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4 (este) | XeWay Native, MXFP4 sin pérdida + Q8_0 | 156,1 GB (145,3 GiB) | 86,7 GB (80,7 GiB) | tencent-hy-license | Hugging Face, motor XeWay |
| XeWay/Hy4.1-Flash-AutoRound-Native-INT3 | XeWay Native, 21 roles MXFP4 + 102 roles MSE-AutoRound3 (3,25 bpw) | 140,7 GB (131,0 GiB) | 71,3 GB (66,4 GiB) | tencent-hy-license | Hugging Face, motor XeWay |
| XeWay/Hy4.1-Flash-AutoRound-Native-INT2 | XeWay Native, 21 roles MSE-AutoRound3 + 102 roles MSE-AutoRound2 (2,25 bpw) | 122,1 GB (113,7 GiB) | 52,7 GB (49,1 GiB) | tencent-hy-license | Hugging Face, motor XeWay |
| intel-ai/Hy4.1-flash-MXFP4-AutoRound | Cuantización AutoRound MXFP4/MXFP8 base | No disponible | No disponible | Licencia del modelo base | Hugging Face |
| tencent/Hy4.1-flash | Checkpoint original (BF16 u otro) | No disponible | No disponible | tencent-hy-license | Hugging Face |

Las tres variantes XeWay comparten la misma arquitectura subyacente, el mismo drafter DFly2.1 y la misma tabla Engram en Q8_0; la diferencia es el nivel de cuantización de los expertos y el tamaño residente que exigen en VRAM, con lo que la elección depende de la VRAM disponible por tarjeta. No hay comparativa de rendimiento entre ellas en la información disponible.

## Limitaciones y advertencias

- Licencia `tencent-hy-license`: es responsabilidad del usuario revisar los términos del modelo base antes de cualquier uso comercial; la model card solo enlaza al fichero de licencia sin resumir restricciones.
- Formato propietario `xeway-native-plain-v1` sin GGUF: solo funciona con el motor XeWay y con GPUs Intel Arc; no es portable a vLLM, llama.cpp, Ollama ni a GPUs NVIDIA o AMD.
- Dependencia del ecosistema XeWay (`release/xeway-2.0.0`, fichero `engine/xestrata-engine` con SHA-256 concreto): cambios de versión del motor pueden invalidar el pack.
- Bugs conocidos: la comprobación over-limit con `json_schema` falló por un bug preexistente en `plain_generate.cpp` relacionado con `default_eos` vacío en packs nativos, no por el propio pack.
- El tool calling tiene 5/40 fallos con una peculiaridad menor en el cierre de etiquetas XML bajo decodificación greedy.
- El modo batched prompt con spill de expertos en 3 tarjetas Arc Pro B70 requiere `XEMAYA_HY4FLASH_PROMPT=windows` o `--spec 0 --layer-split 14,28`; sin esas opciones el rendimiento o el arranque pueden degradarse o fallar.
- VRAM muy ajustada: en `xe2` se llega a 30,7 de 31,9 GiB; con DFly2.1 fijando capas 25-41 a la última etapa, 17 capas MXFP4 exceden 32 GB de VRAM.
- Indicador de aceptación del drafter DFly2.1 moderado (22,9 %): el ahorro de latencia es limitado comparado con la ganancia teórica máxima.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de sesgos; el modelo está pensado para uso local y no dispone de bitácora de mitigaciones.
- Idiomas soportados no disponibles: no consta cobertura de idiomas distintos del inglés.
- Solo texto: las capacidades de visión y audio no están soportadas (`max_par: 1`).
- Configuraciones de 1, 2, 4, 6 u 8 tarjetas, Alchemist y vision nativa no están medidas; no hay validación de escalabilidad documentada.
- Modelo sin descargas ni comunidad: 0 descargas y 1 like en el momento de la información; no existe soporte externo verificable más allá del repositorio del autor.
- Ruta de ejecución de XeWay Native: la documentación sugiere usar la TUI o los comandos `xeway get` y `xeway start`, no hay integración documentada con servidores de inferencia estándar.

## Enlaces

- Repositorio del pack en Hugging Face: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4
- Variante INT3 del pack: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT3
- Variante INT2 del pack: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT2
- Cuantización AutoRound de Intel AI (modelo base del pack): https://huggingface.co/intel-ai/Hy4.1-flash-MXFP4-AutoRound
- Modelo base de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Licencia Tencent Hy: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
