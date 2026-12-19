# Xylolabs/Qwen3.8-Flash-Next-Strata-tt-model

## Resumen

Qwen3.8-Flash-Next-Strata-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base Qwen/Qwen3.8-Flash-Next sobre hardware Tenstorrent Blackhole, concretamente en una configuración P300x2 con cuatro chips en anillo 1x4 (TT-QuietBox 2). No se trata de un modelo nuevo entrenado desde cero, sino de un port comunitario con cuantización y sharding específicos para el acelerador, distribuido a través del ecosistema tt-model-manager de Tenstorrent con un servidor HTTP compatible con la API de OpenAI.

El modelo subyacente es un transformer de tipo MoE (mixture of experts) de la familia Qwen3.8, según las etiquetas de la model card. El paquete emplea paralelismo tensorial y de expertos en una malla TP4+EP4 sobre los cuatro chips Blackhole, con un almacén de pesos EP4 en NVMe de aproximadamente 242 GB que se construye en el primer arranque a partir de los pesos originales de Qwen. La relevancia actual reside en que demuestra la viabilidad de servir modelos MoE grandes en aceleradores alternativos a GPU, con métricas de rendimiento publicadas y un flujo de despliegue reproducible mediante comandos `tt-model`.

La información disponible es limitada en cuanto a arquitectura interna, datos de entrenamiento y benchmarks de calidad: la model card se centra en el despliegue y el rendimiento en hardware, no en las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según etiqueta `moe`; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto en el servidor incluido |
| Tipos de cuantizacion | no disponible (se menciona cuantización BFP/GPTQ en el repositorio tensix-bfp-gptq, sin detalle de formatos) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 para los pesos; Apache-2.0 para scripts y servidor del bundle |
| Formato de pesos | Almacén EP4 Strata en NVMe (~242 GB); pesos originales en el repositorio Qwen/Qwen3.8-Flash-Next (commit `812d96e10a0d`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de la etiqueta `moe`. El paquete de Xylolabs implementa un runtime de inferencia sobre `ttnn==0.83.0` con los componentes tt-strata, tensix-runner y tensix-kernels, configurado en modo TP4+EP4 sobre cuatro chips Blackhole p300c conectados en un anillo FABRIC_1D_RING. El almacén de pesos se genera localmente en el primer arranque a partir de los pesos upstream de Qwen y ocupa aproximadamente 242 GB en NVMe; una vez empaquetado, la carga en la GDDR6 de los cuatro chips tarda unos 136 segundos en frío.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones técnicas propias del modelo base. La innovación del paquete es de despliegue: un servidor HTTP compatible con OpenAI, decodificación trazada simple (sin MTP, es decir, sin decodificación especulativa multi-token), y soporte de tool calling verificado mediante el comando `tt-model check --tools`.

## Capacidades

- Generación de texto en modo conversacional y de completado, con servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling / function calling, comprobable con `tt-model check --tools`.
- Razonamiento multi-turno limitado por la ventana de contexto por defecto de 4.224 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles; el pipeline es text-generation y la model card indica explícitamente "text-only serving".
- Concurrencia: el servidor está configurado con `max_num_seqs: 1`, es decir, un único usuario simultáneo.

## Casos de uso

- Evaluación de modelos MoE en aceleradores Tenstorrent: el paquete permite medir TTFT, throughput y consumo energético de Qwen3.8-Flash-Next en Blackhole sin depender de GPU, útil para equipos que comparan plataformas de inferencia.
- Prototipado de asistentes conversacionales en entornos con restricciones de suministro de GPU: el servidor compatible con OpenAI permite conectar clientes existentes (SDK de OpenAI, frameworks de agentes) cambiando solo la URL base.
- Pruebas de tool calling en pipelines de agentes: la verificación integrada `--tools` y la compatibilidad con la API de OpenAI facilitan validar flujos de function calling en un entorno controlado de un solo usuario.
- Investigación en paralelismo de expertos: la configuración TP4+EP4 sobre cuatro chips y el almacén EP4 documentado sirven como referencia reproducible para estudiar sharding de MoE en hardware no-GPU.
- Benchmarking energético: las métricas publicadas (196,4 W agregados, 3,202 J/token) permiten usar el paquete como banco de pruebas para eficiencia energética de inferencia.
- Demostraciones en ferias o laboratorios con TT-QuietBox 2: el flujo `tt-model pull/serve/check` ofrece una puesta en marcha reproducible para mostrar inferencia local de un modelo Qwen3.8 en hardware Tenstorrent.
- Validación de paridad numérica: la model card indica que la paridad capa por capa en CPU FP32 pasa, lo que permite usar el paquete como referencia para depurar kernels o comparar implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento del servidor en hardware Blackhole:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 1.151,2 | 444,76 | 61,34 | 196,4 | 3,202 | 4 chips TP4+EP4; d4096: 60,07 tok/s; 25,39 GiB/chip |

Medido en TT-QuietBox 2 (4 x Blackhole p300c, anillo 1x4, TDP de 125 W por chip), batch 1, decodificación trazada simple sin MTP, ttnn 0.83.0, potencia sumada de los cuatro chips a 4 Hz.

## Requisitos de hardware

- Hardware obligatorio: 4 chips Tenstorrent Blackhole en anillo 1x4 (TT-QuietBox 2 o 2 x p300c). No es ejecutable en GPU convencional ni en CPU.
- Memoria: aproximadamente 25,39 GiB de GDDR6 por chip en la configuración TP4+EP4.
- Almacenamiento: unos 242 GB en NVMe para el almacén EP4 Strata, construido en el primer arranque.
- Sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (el `install.sh` lo aprovisiona en el venv del bundle si es necesario).
- Software: `ttnn==0.83.0`, tt-model-manager (`tt-model`), tt-strata, tensix-runner y tensix-kernels.
- Despliegue: servidor HTTP compatible con OpenAI en el puerto 20000 mediante `tt-model serve`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: TTFT de 1.151,2 ms con ISL 512 y OSL 128; 444,76 tok/s de prefill y 61,34 tok/s de generación para un usuario.
- Tiempo de carga en frío: aproximadamente 136 s una vez empaquetado el almacén Strata.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El paquete es un port específico de hardware y la model card no incluye comparaciones con otras implementaciones de Qwen3.8-Flash-Next ni con modelos de tamaño similar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Strata-tt-model | no disponible | 4.224 (por defecto) | 61,34 tok/s tg en P300x2 | qwen-community-1.0 (pesos) / Apache-2.0 (bundle) | Hugging Face, ecosistema tt-model |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en anillo 1x4; no hay soporte para configuraciones menores ni para GPU.
- El primer arranque construye un almacén de pesos de ~242 GB en NVMe, lo que exige espacio en disco y tiempo de preparación.
- Servicio solo de texto, un único usuario simultáneo (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens, insuficiente para muchas tareas de contexto largo.
- Port comunitario experimental: la paridad capa por capa en CPU FP32 pasa, pero no se han ejecutado suites completas de tareas downstream, por lo que la calidad de salida no está validada de forma exhaustiva.
- La carga en frío de pesos tarda unos 136 s, lo que afecta a escenarios de arranque frecuente o escalado.
- Licencia de los pesos qwen-community-1.0: es necesario revisar sus términos antes de uso comercial; los scripts y el servidor del bundle son Apache-2.0.
- Proyecto independiente no afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica del modelo base en la documentación disponible.
- El modelo base no está descrito en detalle en esta ficha; para evaluar calidad conviene consultar la documentación de Qwen/Qwen3.8-Flash-Next.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-Flash-Next-Strata-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio tt-strata: https://github.com/XylolabsInc/tt-strata/tree/a5dd6a4ce54401fde6a4760b99ef5c58c6f9a60a
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
