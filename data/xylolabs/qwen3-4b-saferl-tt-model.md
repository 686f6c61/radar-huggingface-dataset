# Xylolabs/Qwen3-4B-SafeRL-tt-model

## Resumen

Qwen3-4B-SafeRL-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3-4B-SafeRL sobre aceleradores Tenstorrent Blackhole, concretamente una o varias chips P150. No es un modelo entrenado desde cero: es una adaptación de inferencia que incluye scripts de instalación, servidor HTTP compatible con la API de OpenAI y pesos cuantizados en formato bfp8 que se cargan desde el repositorio Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix.

El interés practico radica en que lleva un transformer de 4.000 millones de parametros a hardware no-GPU (TT-NN, ttnn 0.83.0), con un contexto por defecto de 4.224 tokens y soporte de tool calling. El bundle se integra con el gestor tt-model de Tenstorrent, lo que permite descargar, servir y verificar el modelo con comandos de linea de comandos.

La versión actual (actualizada el 29 de diciembre de 2026) incorpora correcciones en el manejo de argumentos de tool calls, listas en streaming y gestión de puertos ocupados. Es relevante para equipos que evaluan alternativas de inferencia local con bajo consumo (71,5 W en una P150) frente a GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), inferencia sobre TT-NN (ttnn 0.83.0) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.224 tokens (por defecto en serving); longitud nativa del modelo base no disponible en la informacion |
| Tipos de cuantizacion | bfp8 (bfp8-packed) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos bajo licencia upstream apache-2.0) |
| Formato de pesos | bfp8-packed en directorio `bfp8-packed/` (5,43 GB), cargados desde Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix (commit `c59a2d8b4132`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-SafeRL, un transformer denso de 4.000 millones de parametros afinado con refuerzo para seguridad (SafeRL). Sobre el, Xylolabs ha construido una capa de ejecución para hardware Tenstorrent Blackhole usando tensix-runner y tensix-kernels, con commits fijados en el script install.sh y dependencia de ttnn 0.83.0. Los pesos se almacenan en formato bfp8-packed (5,43 GB), una cuantizacion de punto flotante de bloque orientada a los bloques Tensix.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni detalles del proceso de RLHF/DPO aplicado sobre el modelo base. El bundle soporta modo thinking desactivado por defecto, activable mediante `chat_template_kwargs` con `enable_thinking: true` en la peticion (etiquetas think gestionadas por el chat template). El servidor expone una API compatible con OpenAI y la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Capacidades

- Generacion de texto en modo conversacional con plantilla de chat.
- Razonamiento en modo thinking opcional (desactivado por defecto, activable por peticion).
- Tool calling y function calling, incluyendo preservacion de tipos de argumento en las llamadas a herramientas.
- Streaming de respuestas con manejo de listas y ocultacion de cadenas de parada.
- Servidor HTTP compatible con la API de OpenAI (endpoints de chat completions).
- Verificacion integrada mediante `tt-model check` y `tt-model check --tools`.
- Capacidades multilingues del modelo Qwen3 base: no documentadas en la informacion disponible.

## Casos de uso

- Servicio de chat local sobre Blackhole P150: el bundle permite levantar un endpoint compatible con OpenAI con `tt-model serve --port 20000`, adecuado para prototipos y laboratorios con hardware Tenstorrent.
- Automatizacion con agentes: la compatibilidad con tool calling y la verificacion `--tools` permiten integrar el modelo en flujos de agente que expongan funciones externas sin salir de la maquina.
- Inferencia de bajo consumo energetico: con 71,5 W en una P150 y 83,15 tokens/s (perfil p150), encaja en escenarios donde el consumo importa mas que el pico de rendimiento.
- Evaluacion de seguridad en modelos abiertos: al estar construido sobre Qwen3-4B-SafeRL, sirve para probar respuestas seguras en entornos controlados antes de desplegar.
- Escalado a configuraciones multi-chip: los perfiles p300 (2 chips) y p300x2 (4 chips) alcanzan hasta 131,29 tokens/s de generacion, utiles cuando se requiere mayor throughput.
- Investigacion en cuantizacion bfp8: el bundle documenta y reproduce el pipeline de pesos bfp8-packed y su integracion con TT-NN, sirviendo como referencia para portar otros modelos a Tenstorrent.
- Pruebas de CI sobre prompts cortos: el setup de linea de comandos y la latencia medida (TTFT 108,5 ms en p150) facilitan validaciones repetibles de regresiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Se incluyen, sin embargo, mediciones de rendimiento de inferencia (Blackhole p300c, TT-QuietBox 2, 180 W TDP, batch 1, decodificacion plana sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 108,5 | 4.721,0 | 83,15 | 71,5 | 0,816 | 1 chip bfp8-packed (d4096: 71,15) |
| p300 | 512 | 128 | 1 | 78,7 | 6.507,8 | 120,92 | 137,1 | 1,018 | 2 chips bfp8-packed (d4096: 98,28) |
| p300x2 | 512 | 128 | 1 | 70,5 | 7.259,4 | 131,29 | 222,2 | 1,555 | 4 chips bfp8-packed (d4096: 113,51) |

## Requisitos de hardware

- Un chip Tenstorrent Blackhole (32 GB GDDR6) como minimo; perfiles superiores requieren 2 o 4 chips.
- Conexion de hardware: Linux x86_64 y TT-KMD >= 2.11.
- Pesos bfp8-packed: 5,43 GB en disco/VRAM equivalente del chip.
- No es ejecutable en GPU convencional de consumidor (RTX 4090, etc.) con este bundle: el pipeline apunta exclusivamente a TT-NN y a las kernels de Xylolabs.
- Despliegue mediante tt-model (tt-model pull/serve/check/stop) y OpenAPI compatible; el README menciona vllm como etiqueta, pero el servidor descrito es el propio del bundle.
- Throughput de referencia: 83,15 tokens/s en p150, 120,92 en p300 y 131,29 en p300x2, con batch 1 y contexto por defecto de 4.224 tokens.
- La primera ejecucion compila kernels TT-NN por longitud de prompt y almacena resultados en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-tt-model (este) | 4B | 4.224 tokens por defecto | Tenstorrent Blackhole (1-4 chips) | Apache-2.0 | Hugging Face + tt-model-manager |
| Qwen/Qwen3-4B-SafeRL | 4B | no disponible en la informacion (longitud nativa del modelo Qwen3) | GPU convencional | Apache-2.0 | Hugging Face |
| Qwen3-4B | 4B | no disponible en la informacion (longitud nativa del modelo Qwen3) | GPU convencional | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix | 4B | no disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face (repositorio de pesos) |

La comparativa de rendimiento frente a GPU no esta disponible en la informacion recibida; no se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) en el bundle.

## Limitaciones y advertencias

- Single-user serving (max_num_seqs: 1) con contexto por defecto de 4.224 tokens; no es apto para cargas concurrentes altas sin ajustes.
- Requiere Linux x86_64, TT-KMD >= 2.11 y hardware Blackhole; no arranca en GPUs o CPUs estándar.
- La primera ejecucion compila kernels por longitud de prompt en `.tt-cache`, lo que introduce latencia y uso de disco.
- El modo thinking esta desactivado por defecto; la calidad en tareas de razonamiento depende de activarlo explicitamente por peticion.
- Riesgo de alucinacion propio de un modelo de 4B: debe supervisarse en produccion.
- Sesgos conocidos y composicion del dataset: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 cubre scripts y servidor de Xylolabs; los pesos mantienen la licencia upstream apache-2.0. Verificar condiciones en los repositorios de origen antes de redistribuir.
- Proyecto de comunidad independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- No hay datos verificables sobre cobertura de idiomas ni sobre validacion en lenguas distintas del ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Pesos Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-tt-model/
- Gestor tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (assets y logo): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
