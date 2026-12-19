# Xylolabs/gemma-4-31B-it-tt-model

## Resumen

`Xylolabs/gemma-4-31B-it-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo denso `google/gemma-4-31B-it` sobre hardware Tenstorrent Blackhole P300, en concreto sobre una placa con dos chips Blackhole en paralelo tensorial (TP2). El repositorio no almacena pesos: carga directamente los pesos cuantizados de `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` (commit `859d39e1e8f8`) y expone el modelo mediante un servidor HTTP compatible con la API de OpenAI.

El bundle se apoya en `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, y se gestiona con las herramientas `tt-model` (`tt-model pull`, `tt-model serve`, `tt-model check`). La cuantización empleada es bfp4 con empaquetado MLP (bfp4-mlp-packed), orientada a ejecución eager y trazada sobre el acelerador.

Su relevancia radica en ser una alternativa de inferencia sobre aceleradores Tenstorrent (no GPU NVIDIA/AMD) para un modelo de 31B parámetros, con un perfil de rendimiento medido y publicado en la propia model card: 502,1 ms de TTFT, 1.021,8 tok/s de prefill y 26,96 tok/s por usuario en decodificación con ISL 512 y OSL 128. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `google/gemma-4-31B-it`); despliegue con TP2 sobre 2 chips Tenstorrent Blackhole |
| Parametros totales | 31B (según el identificador del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.352 tokens por defecto en este bundle |
| Tipos de cuantizacion | bfp4 (bfp4-mlp-packed) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos cargados desde `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` (no almacenados en este repo); formato concreto no disponible |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-31B-it`, un transformer denso de 31.000 millones de parámetros ajustado para instrucciones. Este repositorio es un paquete de ejecución, no un entrenamiento nuevo: no se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO en la información disponible.

La innovación técnica del bundle está en la capa de despliegue: ejecución con paralelismo tensorial de 2 vías (1x2 TP2) sobre dos chips Blackhole en una placa P300, con kernels Tensix (`tensix-kernels`) y runtime `tensix-runner` sobre `ttnn==0.83.0`. El perfil publicado indica decodificación trazada simple (MTP desactivado) y 32 de 32 capas en modo eager frente a trazado. El servidor HTTP es compatible con OpenAI y se gestiona mediante `tt-model-manager`. La torre de visión del modelo base no está habilitada en Blackhole en este bundle.

## Capacidades

- Generación de texto en modo chat/instrucciones (pipeline `text-generation`).
- Soporte de tool calling: la model card incluye el comando de verificación `tt-model check --tools`.
- Servidor HTTP compatible con la API de OpenAI, lo que facilita la integración con clientes y frameworks existentes.
- Ejecución sobre aceleradores Tenstorrent Blackhole P300 con TP2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no habilitada en este bundle (solo texto).
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en hardware Tenstorrent: equipos con una placa Blackhole P300 (TT-QuietBox 2) pueden servir un modelo de 31B sin GPU NVIDIA, usando `tt-model serve` y el endpoint compatible con OpenAI.
- Asistentes de chat de un solo usuario: el bundle está configurado con `max_num_seqs: 1` y 4.352 tokens de contexto, adecuado para estaciones de trabajo individuales con conversaciones de contexto moderado.
- Integración con tool calling en flujos de automatización: el soporte de herramientas permite conectar el modelo a funciones externas (consultas a APIs, cálculo, acceso a datos) desde clientes compatibles con OpenAI.
- Evaluación y benchmarking de aceleradores: el perfil de rendimiento publicado (TTFT, prefill, decode, energía) sirve para comparar Tenstorrent frente a GPU en cargas de 512/128 tokens.
- Prototipado de aplicaciones de generación de texto en entornos de investigación con hardware Tenstorrent, aprovechando la licencia Apache-2.0 del bundle y de los pesos.
- Despliegue en entornos air-gapped o con requisitos de soberanía de hardware: al no depender de GPU y cargar pesos desde un repositorio Hugging Face controlado, se puede replicar en infraestructura propia con Linux x86_64 y TT-KMD >= 2.11.

## Benchmarks y rendimiento

Perfil medido en una placa Blackhole p300c (2 chips, TT-QuietBox 2), batch 1, decodificación trazada simple (MTP desactivado), `ttnn` 0.83.0:

| Profile | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/u) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300 | 512 | 128 | 1 | 502,1 | 1.021,8 | 26,96 | No disponible | No disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: 2 chips Tenstorrent Blackhole en una placa P300 (1x2 tensor parallel).
- Sistema operativo: Linux x86_64.
- Controlador: TT-KMD >= 2.11; SFPI 7.96.0 se instala automáticamente en el venv del bundle si la toolchain del host difiere.
- VRAM: no aplica (no es GPU); los pesos se cargan en la memoria de los chips Blackhole. El consumo exacto de memoria por chip no está disponible.
- No cabe en GPU de consumo: requiere hardware Tenstorrent Blackhole.
- Opciones de despliegue: `tt-model` (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), servidor HTTP compatible con OpenAI; el bundle referencia `vllm` en sus etiquetas, pero el despliegue documentado es el de `tt-model-manager`.
- Latencia y throughput: TTFT de 502,1 ms, prefill de 1.021,8 tok/s y decodificación de 26,96 tok/s por usuario con ISL 512 y OSL 128 en un único usuario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-31B-it-tt-model` | 31B (denso) | 4.352 tokens (por defecto en el bundle) | Tenstorrent Blackhole P300 (2 chips, TP2) | Apache-2.0 | Hugging Face (bundle) |
| `google/gemma-4-31B-it` | 31B (denso) | No disponible | GPU / CPU estándar | Apache-2.0 (según el bundle) | Hugging Face |
| `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` | 31B (denso) | No disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face (pesos) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere exactamente 2 chips Blackhole en una placa P300 (1x2 TP2); no funciona en configuraciones de un solo chip ni en GPU.
- Solo texto: la torre de visión del modelo base no está habilitada en Blackhole en este bundle.
- Servicio de un solo usuario (`max_num_seqs: 1`) y contexto por defecto de 4.352 tokens, lo que limita su uso en cargas concurrentes o conversaciones muy largas.
- Decodificación greedy por defecto en dispositivo.
- Requiere Linux x86_64, TT-KMD >= 2.11 y toolchain SFPI 7.96.0 (instalación automática si es necesario).
- El repositorio no almacena pesos; depende de `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` (commit `859d39e1e8f8`) para cargarlos.
- Riesgo de alucinación y sesgos: propios del modelo base `google/gemma-4-31B-it`; no se documentan análisis específicos en este bundle.
- Licencia Apache-2.0 en scripts y servidor; los pesos conservan la licencia upstream (`apache-2.0` según la model card). Verificar términos de uso del modelo base antes de producción.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan idiomas soportados ni benchmarks de calidad.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/gemma-4-31B-it-tt-model
- Pesos: https://huggingface.co/Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-bfp-gptq` (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
