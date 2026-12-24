# Xylolabs/Phi-4-mini-instruct-tt-model

## Resumen

Phi-4-mini-instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar `microsoft/Phi-4-mini-instruct` sobre un acelerador Tenstorrent Blackhole `P150` mediante el stack de software `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero: es una adaptación de infraestructura y cuantización del modelo Phi-4-mini-instruct de Microsoft, orientada a ejecutar inferencia en hardware de Tenstorrent con pesos empaquetados en formato `bfp4-packed`.

La relevancia de este repositorio radica en que demuestra la viabilidad de servir un modelo de lenguaje de la clase Phi-4-mini sobre ASICs Blackhole de consumo o borde (QuietBox 2), con métricas medidas de TTFT, tokens por segundo, potencia y julios por token. Los pesos ocupan 4,69 GB en `bfp4-packed/` y se cargan desde el repositorio `Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix`.

Está pensado para desarrolladores que quieran probar inferencia local en hardware Tenstorrent con un flujo de trabajo gestionado por `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`), y no para quienes busquen un modelo nuevo con capacidades distintas a las de Phi-4-mini-instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `microsoft/Phi-4-mini-instruct`; no se detalla en la model card) |
| Parametros totales | no disponible en la model card (corresponde a Phi-4-mini-instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | `max_model_len = 4224` en el servidor incluido |
| Tipos de cuantizacion | `bfp4` / `bfp4-packed` (formato empaquetado para Tensix) |
| Idiomas soportados | no disponibles en la model card |
| Licencia | MIT para los pesos (heredada de Phi-4-mini-instruct); scripts y manifiesto del bundle bajo Apache-2.0 |
| Formato de pesos | `bfp4-packed/` (4,69 GB), cargados desde `Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix` |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura ni el entrenamiento de Phi-4-mini-instruct; se limita a empaquetar el modelo base `microsoft/Phi-4-mini-instruct` para su ejecución en Blackhole. La capa de infraestructura se compone de `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`), sobre `ttnn==0.83.0`, con un servidor HTTP compatible con OpenAI. Los pesos se distribuyen en formato `bfp4-packed`, una representación de bloque de punto flotante de 4 bits empaquetada para los núcleos Tensix.

No se proporcionan en la model card datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones algorítmicas del modelo base. La única información operativa relevante es que la primera ejecución compila kernels TT-NN por longitud de prompt en la caché `.tt-cache`, lo que implica un coste de arranque inicial dependiente de la longitud de la entrada.

## Capacidades

- Generación de texto en inglés y otros idiomas según las capacidades de Phi-4-mini-instruct (la model card no enumera los idiomas soportados).
- Servidor HTTP compatible con la API de OpenAI, lo que facilita integrarlo con clientes y frameworks existentes.
- Ejecución en hardware Tenstorrent Blackhole `P150` (1 chip) y configuraciones multi-chip `p300` (2 chips) y `p300x2` (4 chips).
- Gestión del ciclo de vida mediante `tt-model-manager`: descarga de pesos (`--with-weights`), arranque (`serve`), verificación (`check`) y parada (`stop`).
- Perfiles de rendimiento medidos para distintas configuraciones de chips.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar Phi-4-mini-instruct en un Blackhole `P150` o en un QuietBox 2 usando `tt-model pull` y `tt-model serve`, con un endpoint compatible con OpenAI para integrarlo en aplicaciones existentes.
- Evaluación de rendimiento energético: utilizar las métricas de vatios y julios por token (0,629 J/tok en `p150`, 0,796 J/tok en `p300`, 1,278 J/tok en `p300x2`) para comparar la eficiencia de Blackhole frente a GPU en cargas de generación de texto.
- Prototipado de asistentes de texto con contexto medio: el límite de `max_model_len = 4224` tokens permite casos de resumen, redacción y respuesta a preguntas con entradas de hasta unos pocos miles de tokens.
- Servicio de un único usuario concurrente: adecuado para estaciones de trabajo, demos y entornos de desarrollo donde `max_num_seqs = 1` no es una restricción.
- Integración en pipelines de CI/CD: usar `tt-model check "Say hello in one sentence."` como prueba de humo tras cambios en el bundle o en el entorno (`ttnn`, TT-KMD).
- Experimentación con cuantización `bfp4-packed`: comparar calidad y rendimiento frente a otras representaciones del mismo modelo base, usando las métricas de divergencia KL y precisión de respuesta publicadas en el repositorio de pesos.
- Benchmarking de escalado multi-chip: medir TTFT y tokens por segundo en configuraciones de 1, 2 y 4 chips (`p150`, `p300`, `p300x2`) para dimensionar despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) con ISL 512 y OSL 128, 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 94,8 | 5.399,7 | 114,34 | 75,6 | 0,629 | 1 chip, bfp4-packed (d4096: 95,85) |
| p300 | 512 | 128 | 1 | 68,2 | 7.505,5 | 148,35 | 123,0 | 0,796 | 2 chips, bfp4-packed (d4096: 121,82) |
| p300x2 | 512 | 128 | 1 | 54,8 | 9.339,2 | 153,60 | 202,8 | 1,278 | 4 chips, bfp4-packed (d4096: 132,57) |

Para datos de divergencia KL y precisión de respuesta se remite al repositorio `Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix`.

## Requisitos de hardware

- Hardware: Blackhole `P150` (1 chip) como mínimo; configuraciones `p300` (2 chips) y `p300x2` (4 chips) para mayor rendimiento. QuietBox 2 (4x Blackhole `p300c`, 180 W TDP) es la plataforma de medida.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI `7.96.0` (instalado por `install.sh` en el venv del bundle si es necesario), y `tt-model-manager`.
- Pesos: 4,69 GB en `bfp4-packed/`, descargados desde `Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix`.
- VRAM: no aplica; el modelo se ejecuta en memoria del ASIC Tenstorrent, no en GPU. La model card no detalla la huella de memoria del dispositivo.
- GPU recomendadas: no aplica (despliegue específico para Blackhole).
- Cabe en GPU de consumo: no aplica; este bundle está orientado a Tenstorrent.
- Opciones de despliegue: `tt-model serve` (servidor HTTP compatible con OpenAI en el puerto configurado, por ejemplo 20000), con `tensix-runner` y `tensix-kernels` como componentes subyacentes. No se documenta soporte de vLLM estándar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 94,8 ms en `p150` con ISL 512 y OSL 128; throughput de generación de 114,34 tok/s en `p150`, 148,35 tok/s en `p300` y 153,60 tok/s en `p300x2`.
- Concurrencia: `max_num_seqs = 1` (una sola petición simultánea) y `max_model_len = 4224`.
- Arranque: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

No se dispone de comparativas oficiales en la información proporcionada. A modo orientativo, este bundle compite con otras formas de servir el mismo modelo base (`microsoft/Phi-4-mini-instruct`) u otros modelos de la clase "mini" en hardware alternativo, pero no hay datos de benchmark comunes publicados en la model card.

| Aspecto | Phi-4-mini-instruct-tt-model | Phi-4-mini-instruct (original) | Alternativas en GPU (no disponibles) |
|---|---|---|---|
| Modelo base | microsoft/Phi-4-mini-instruct | microsoft/Phi-4-mini-instruct | no disponible |
| Hardware objetivo | Tenstorrent Blackhole P150/p300 | GPU (CUDA) o CPU | GPU (CUDA) |
| Cuantización | bfp4-packed | float16/bfloat16 (según repo) | GGUF, AWQ, GPTQ |
| Contexto | 4224 tokens en el servidor incluido | según configuración | no disponible |
| Licencia | MIT (pesos) + Apache-2.0 (bundle) | MIT | no disponible |
| Concurrencia | 1 petición | variable | no disponible |
| Eficiencia energética | 0,629 J/tok en p150 | no disponible | no disponible |

## Limitaciones y advertencias

- El servidor incluido solo admite una petición concurrente (`max_num_seqs = 1`), por lo que no es adecuado para cargas multiusuario sin orquestación adicional.
- La longitud máxima de contexto del servidor está limitada a 4224 tokens, inferior al contexto completo que puede soportar Phi-4-mini-instruct en otras configuraciones.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce latencia de arranque variable según las entradas.
- Requiere hardware Tenstorrent Blackhole y software específico (TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0); no es portable a GPU o CPU sin cambiar de stack.
- No es un proyecto oficial de Tenstorrent: es un proyecto comunitario independiente, sin afiliación ni patrocinio de Tenstorrent Inc.
- Los pesos heredan la licencia MIT de Phi-4-mini-instruct; los scripts y el manifiesto del bundle están bajo Apache-2.0. Verificar el cumplimiento de ambas licencias en uso comercial.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática en la model card; deben evaluarse sobre el modelo base.
- La cuantización `bfp4-packed` puede degradar la calidad respecto a bfloat16; la model card remite a métricas de divergencia KL del repositorio de pesos, que no se incluyen aquí.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-tt-model
- Repositorio de pesos: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq` (assets e implementación): https://github.com/XylolabsInc/tensix-bfp-gptq
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
