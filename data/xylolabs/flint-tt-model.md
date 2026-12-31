# Xylolabs/flint-tt-model

## Resumen

`flint-tt-model` es un bundle de despliegue publicado por Xylolabs (cuenta de Hugging Face `Xylolabs`) que empaqueta los pesos del modelo `RecursiveSI/flint` en un formato cuantizado `bfp4` específico para el hardware Tenstorrent Blackhole. No es un modelo nuevo en sentido estricto: es un artefacto de portabilidad que permite ejecutar `RecursiveSI/flint` sobre un chip Blackhole `P150` mediante el runtime `tensix-runner` y el ecosistema `tt-model-manager`, exponiendo un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la brecha entre un checkpoint de propósito general y su ejecución real sobre aceleradores de Tenstorrent, que no usan pilas CUDA. El bundle fija la versión de `ttnn` (`0.83.0`), empaqueta los pesos en `bfp4-packed/` (23,33 GB) y aporta los scripts y el manifiesto necesarios para cargar el modelo en una única instancia de hardware.

Su relevancia ahora es que el proyecto aparece como un caso temprano y reproducible de puesta en producción de un LLM sobre silicio alternativo a NVIDIA, con licencia Apache-2.0 tanto para scripts como para pesos. La información disponible no detalla arquitectura, número de parámetros ni datos de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `RecursiveSI/flint`; no se especifica transformer, MoE u otra) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantización | `bfp4` (block floating point de 4 bits, formato `bfp4-packed/`); pesos empaquetados de 23,33 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto; pesos heredan la licencia de `RecursiveSI/flint`, también Apache-2.0) |
| Formato de pesos | `bfp4-packed/` (block floating point 4 bits); safetensors y GGUF no disponibles |

## Arquitectura y entrenamiento

No se publica en la información disponible la arquitectura interna de `RecursiveSI/flint`, su número de parámetros, la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card únicamente identifica `RecursiveSI/flint` como modelo base y declara que este bundle es un fine-tune/adaptación de despliegue sobre hardware Tenstorrent.

Lo que sí se documenta es la capa de ejecución: el modelo se sirve con `tensix-runner` sobre `ttnn==0.83.0`, con pesos cuantizados a `bfp4` (block floating point de 4 bits) empaquetados en un directorio `bfp4-packed/` de 23,33 GB. El servidor es compatible con la API HTTP de OpenAI y, por defecto, opera con `max_num_seqs = 1` y `max_model_len = 4224`, es decir, en modo de petición única y sin batching concurrente. La primera ejecución compila los kernels de TT-NN; las siguientes arrancan en aproximadamente 150 segundos medidos sobre 4 núcleos de un Ryzen 9 9950X. El repositorio asociado de Xylolabs sugiere una propuesta de cuantización GPTQ para tensores BFP (`tensix-bfp-gptq`), pero la información proporcionada no detalla el procedimiento.

## Capacidades

- Generación de texto autoregresiva mediante un servidor HTTP compatible con la API de OpenAI, lo que permite usar clientes estándar sin adaptadores propietarios.
- Soporte de *tool calling* / *function calling*: el quickstart incluye una comprobación específica (`tt-model check --tools`) y el changelog del 30 de diciembre de 2026 menciona mejoras en la gestión de tipos de argumentos en llamadas a herramientas.
- Salida en streaming: el changelog indica que el streaming preserva listas y oculta las cadenas de parada.
- Detección temprana de errores de puerto ocupado antes de cargar el modelo, orientada a despliegues automatizados.
- Ejecución en un único acelerador Blackhole `P150`, sin necesidad de GPU NVIDIA.
- Capacidades multilingües, visión, audio, modo *thinking* o razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local sobre hardware Tenstorrent: el modelo se sirve como endpoint HTTP compatible con OpenAI, de modo que un frontend o una CLI que ya use esa API puede apuntar a `http://localhost:20000` sin cambios de código. Encaja en entornos donde no se dispone de GPU NVIDIA o se quiere evaluar silicio alternativo.
- Prototipado de agentes con herramientas: el soporte de *tool calling* verificado con `tt-model check --tools` permite conectar el modelo a un bucle de agente básico (una herramienta por paso) siempre que se respete el límite de una petición concurrente (`max_num_seqs = 1`).
- Evaluación reproducible de cuantización de bajo bit: al fijarse `bfp4`, `ttnn==0.83.0` y una revisión concreta de pesos (`c7843f24c212`), el bundle sirve para comparar calidad frente al checkpoint original y medir la degradación introducida por 4 bits.
- Despliegues en borde o en equipos de laboratorio con placas Tenstorrent: el modelo cabe en un solo chip y se administra con `tt-model-manager` (`pull`, `serve`, `check`, `stop`), lo que simplifica la operación en máquinas Linux x86_64 con TT-KMD ≥ 2.11.
- Generación de texto de una sola petición en pipelines por lotes: con `max_model_len = 4224` y `max_num_seqs = 1`, el caso realista es el procesamiento secuencial de documentos cortos o medianos más que el chat multiusuario.
- Integración en CI de plataformas alternativas: los comandos `tt-model check` y `tt-model check --tools` permiten añadir pruebas de fumado en pipelines que validen la instalación de `SFPI` y del runtime antes de exponer un servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha de `Xylolabs/flint-Tenstorrent-Tensix` para las mediciones de rendimiento y los informes de precisión, pero esos datos no están incluidos en el material proporcionado.

Datos de rendimiento operativo sí documentados:

| Métrica | Valor |
|---|---|
| Arranque tras la primera ejecución | ~150 s sobre 4 núcleos de un Ryzen 9 9950X |
| Primera ejecución | compilación de kernels TT-NN (tiempo no especificado) |
| Concurrencia del servidor | `max_num_seqs = 1` |
| Ventana máxima de servidor | `max_model_len = 4224` |

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta sobre memoria del chip Tenstorrent Blackhole `P150`, no sobre VRAM de GPU NVIDIA.
- Peso en disco de los pesos empaquetados: 23,33 GB (`bfp4-packed/`), por lo que conviene reservar espacio adicional para caché y kernels compilados.
- GPU recomendadas: ninguna; el requisito de acelerador es un chip Blackhole `P150` (1 Blackhole).
- Cabida en GPU de consumo: no disponible; el bundle no está diseñado para CUDA.
- Sistema y controlador: Linux x86_64, TT-KMD ≥ 2.11 y `tt-model` (tenstorrent/tt-model-manager). `install.sh` instala SFPI `7.96.0` en el entorno virtual del bundle si es necesario.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull --with-weights`, `tt-model serve --port 20000`) y `tensix-runner` sobre `ttnn==0.83.0`. vLLM, llama.cpp, Ollama y TGI no están soportados según la información disponible.
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de arranque (~150 s tras la compilación inicial).

## Comparativa con modelos similares

| Modelo | Hardware objetivo | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/flint-tt-model` | 1 Blackhole `P150` | 4224 tokens | `bfp4` | Apache-2.0 | HF (0 descargas, 0 likes en el momento de la consulta) |
| `RecursiveSI/flint` (modelo base) | GPU convencional (no especificado) | no disponible | no disponible | Apache-2.0 | HF |
| `Xylolabs/flint-Tenstorrent-Tensix` | 1 Blackhole `P150` | no disponible | `bfp4-packed/` (23,33 GB) | Apache-2.0 | HF |
| Otros bundles `tt-model-catalog` para Blackhole | 1 Blackhole `P150` | no disponible | `bfp4` | no disponible | HF |

No se dispone de datos de benchmarks ni de parámetros que permitan comparar el rendimiento entre estas opciones, por lo que la comparativa se limita a hardware objetivo, formato y licencia. Modelos comparables fuera del ecosistema Tenstorrent: no disponible.

## Limitaciones y advertencias

- Concurrencia nula: el servidor fija `max_num_seqs = 1`, por lo que no admite batching ni varias peticiones simultáneas; para un servicio multiusuario harían falta despliegues paralelos.
- Contexto efectivo limitado a 4224 tokens en la configuración de servicio, muy por debajo de lo habitual en modelos contemporáneos.
- El primer arranque compila kernels TT-NN y añade una penalización de latencia considerable; hay que preverlo en arranques en frío y en despliegues con reinicios frecuentes.
- Dependencias frágiles: Linux x86_64, TT-KMD ≥ 2.11, `ttnn==0.83.0` y SFPI `7.96.0`. Cualquier cambio de versión del stack puede invalidar el bundle.
- Tipo de cuantización de 4 bits (`bfp4`): es esperable cierta degradación de calidad frente al checkpoint en precisión completa, aunque no se ha publicado la magnitud en la información disponible.
- Riesgo de alucinación: no cuantificado ni documentado; al tratarse de un modelo conversacional base sin datos de alineación publicados, no puede asumirse un control de veracidad.
- Idiomas y sesgos: no disponibles; no se documenta cobertura lingüística ni evaluación de sesgos.
- Licencia: Apache-2.0 permiten uso comercial, pero los pesos dependen de la licencia de `RecursiveSI/flint` (Apache-2.0) y conviene verificar que no existan avisos adicionales (`NOTICE`) que impongan condiciones.
- Marcas: el proyecto es independiente; no está afiliado ni patrocinado por Tenstorrent Inc., y los términos Blackhole, Tensix y Wormhole pertenecen a dicha compañía.
- Adopción mínima: el repositorio figure con 0 descargas y 0 likes en el momento de la consulta, lo que indica una comunidad muy reducida y poca validación externa.
- No se documentan planes de mantenimiento ni compatibilidad con versiones futuras de `ttnn`.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Xylolabs/flint-tt-model
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Pesos específicos para Tenstorrent: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/flint-tt-model/
- Repositorio `tenstorrent/tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Recursos del repo (logotipos): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
