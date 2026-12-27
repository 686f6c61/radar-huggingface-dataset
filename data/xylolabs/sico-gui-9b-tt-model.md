# Xylolabs/Sico-GUI-9B-tt-model

## Resumen

Sico-GUI-9B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-9B (9B parámetros, familia Qwen3) sobre hardware Tenstorrent Blackhole, en concreto sobre una tarjeta P150. No es un modelo nuevo: es un bundle de scripts, manifiesto y pesos reempaquetados en formato bfp8 en el repositorio Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix (12,18 GB) que expone el modelo a través de un servidor HTTP compatible con la API de OpenAI mediante tensix-runner, tensix-kernels y ttnn 0.83.0.

Su relevancia radica en que permite servir un modelo de 9B en aceleradores Tenstorrent sin GPU convencional, con cifras medidas en QuietBox 2 (hasta 4 chips p300c a 180 W TDP): entre 28,51 tokens/s en un chip P150 y 78,00 tokens/s en configuración de 4 chips. El bundle está orientado a desarrolladores que quieran integrar Sico-GUI-9B en entornos de inferencia Tenstorrent con un flujo de instalación reproducible (tt-model pull / serve / check).

La licencia del bundle (scripts y manifiesto) es Apache-2.0 y los pesos heredan la licencia MIT del modelo base microsoft/Sico-GUI-9B. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (según tags del bundle; detalles del modelo base no disponibles) |
| Parametros totales | 9B (por el nombre del modelo base; no disponible como cifra explícita) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len del servidor HTTP) |
| Tipos de cuantizacion | bfp8-packed (formato nativo Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos, heredada de microsoft/Sico-GUI-9B); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp8-packed (12,18 GB en Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix) |

## Arquitectura y entrenamiento

El bundle no documenta el entrenamiento del modelo base; la información disponible indica que se trata de un transformer de la familia Qwen3 (tag `qwen3`) afinado desde microsoft/Sico-GUI-9B. El bundle en sí no modifica la arquitectura: los pesos se convierten a bfp8-packed y se ejecutan con tensix-kernels sobre ttnn 0.83.0 en chips Blackhole.

No se especifican en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo RLHF o DPO. El único dato técnico de entrenamiento/inferencia destacable es el soporte de modo thinking mediante `chat_template_kwargs: {"enable_thinking": true}` (desactivado por defecto).

## Capacidades

- Generación de texto en inglés y otros idiomas no especificados (capacidad multilingüe no documentada).
- Soporte de tool calling: el bundle expone `tt-model check --tools` y maneja resultados de herramientas en el formato propio del modelo.
- Modo thinking activable por petición (`enable_thinking: true`).
- Servidor HTTP compatible con OpenAI (vía tt-model / tensix-runner).
- Capacidades de visión y audio no disponibles a través de este bundle: el endpoint HTTP solo sirve texto.
- Razonamiento, código y matemáticas: capacidades inferidas por la familia Qwen3, pero no documentadas explícitamente en la información disponible.

## Casos de uso

- Inferencia local en hardware Tenstorrent Blackhole: servir Sico-GUI-9B en una P150 sin GPU NVIDIA, usando `tt-model serve` y consumiendo el endpoint OpenAI-compatible desde aplicaciones existentes.
- Prototipado de agentes con tool calling en entornos de bajo consumo: el bundle verifica el soporte con `tt-model check --tools` y gestiona resultados de herramientas, permitiendo validar flujos agente-herramienta en hardware Tenstorrent.
- Asistentes de chat en modo thinking para tareas de razonamiento de un solo turno o conversaciones cortas: activando `enable_thinking` por petición para razonamiento profundo, o dejándolo desactivado para respuestas rápidas.
- Evaluación de rendimiento en configuraciones multi-chip: comparar p150, p300 y p300x2 (28,51 / 47,83 / 78,00 tokens/s) para dimensionar despliegues en QuietBox 2.
- Integración en pipelines de CI de modelos: la instalación reproducible (commits fijados en install.sh, tt-model pull) permite comprobar regresiones de respuestas en cada actualización del bundle.
- Benchmarking de conversión bfp8: comparar el comportamiento del modelo en bfp8-packed frente a otras precisiones, usando como referencia los datos de KL divergence del repositorio Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 235,4 | 2.175,2 | 28,51 | 67,3 | 2,328 | 1 chip bfp8-packed (d4096: 27,80) |
| p300 | 512 | 128 | 1 | 145,5 | 3.518,2 | 47,83 | 126,5 | 2,560 | 2 chips bfp8-packed (d4096: 47,45) |
| p300x2 | 512 | 128 | 1 | 101,7 | 5.033,9 | 78,00 | 238,3 | 2,916 | 4 chips bfp8-packed (d4096: 76,94) |

## Requisitos de hardware

- Hardware obligatorio: Linux x86_64, chip Tenstorrent Blackhole P150, TT-KMD >= 2.11.
- Software: tt-model (tt-model-manager), ttnn 0.83.0, tensix-runner y tensix-kernels (commits fijados en install.sh); SFPI 7.96.0 se provisiona automáticamente si es necesario.
- Pesos: 12,18 GB en bfp8-packed; consumo del perfil p150: 67,3 W; p300: 126,5 W; p300x2: 238,3 W.
- Escalado horizontal: de 1 a 4 chips Blackhole (p150, p300, p300x2).
- No es compatible con GPU de consumo (RTX, etc.): el bundle está atado a la pila Tenstorrent.
- Latencia y throughput estimados: TTFT 235,4 ms (1 chip) a 101,7 ms (4 chips) con ISL 512 y OSL 128; 28,51–78,00 tokens/s de generación; 2,175–5,034 tokens/s de prefill; 2,328–2,916 J/token.
- Primera ejecución: compila kernels TT-NN por longitud de prompt en `.tt-cache`, por lo que el arranque inicial es lento.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad de Sico-GUI-9B-tt-model ni de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa numérica fiable.

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-tt-model | 9B (modelo base) | 4224 tokens (servidor) | Tenstorrent Blackhole P150 / p300 / p300x2 | MIT (pesos) + Apache-2.0 (bundle) | HF + repo Xylolabs |
| microsoft/Sico-GUI-9B (base) | 9B | no disponible | GPU convencional | MIT | HF |
| Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix (pesos) | 9B | no disponible | Tenstorrent | MIT (pesos) | HF |

## Limitaciones y advertencias

- Servidor HTTP de una sola petición simultánea: `max_num_seqs = 1`. No apto para cargas multiusuario sin desplegar varias instancias.
- Contexto máximo de 4224 tokens en el servidor, inferior a los contextos largos habituales en modelos de la familia Qwen3.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP, pese a que el modelo base pueda soportarlas.
- Primera ejecución lenta por la compilación de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Riesgo de alucinación y sesgos inherentes al modelo base no documentados en la información disponible.
- Requiere hardware Tenstorrent Blackhole y Linux x86_64; no ejecutable en GPU de consumo ni en otras plataformas.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia: pesos MIT (uso comercial permitido con atribución del modelo base); scripts y manifiesto Apache-2.0.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Sico-GUI-9B-tt-model
- Pesos en Tenstorrent Tensix: https://huggingface.co/Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de conversión bfp8: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
