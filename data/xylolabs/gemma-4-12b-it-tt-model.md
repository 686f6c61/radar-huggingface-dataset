# Xylolabs/gemma-4-12B-it-tt-model

## Resumen

Xylolabs/gemma-4-12B-it-tt-model es un bundle de inferencia para Tenstorrent Blackhole que empaqueta una cuantización bfp4 del modelo denso google/gemma-4-12B-it. Lo desarrolla Xylolabs, proyecto comunitario independiente no afiliado a Tenstorrent, y su objetivo es ejecutar un LLM de 12.000 millones de parámetros en aceleradores Tenstorrent (P150, P300 y TT-QuietBox 2) mediante tensix-runner, tensix-kernels y ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI.

Es relevante para desarrolladores de hardware alternativo porque demuestra un flujo completo de despliegue (descarga con tt-model, compilación de kernels TT-NN y servicio local) con métricas publicadas: 44,48 tokens por segundo en una sola Blackhole P150 y 59,03 tokens por segundo en configuración TP2 de dos chips. El modelo subyacente es un transformer denso de 12B parámetros, cuantizado en bfp4 y pensado para servir text-only a un único usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-12B-it); empaquetado para hardware Tenstorrent con tensix-runner y tensix-kernels sobre ttnn 0.83.0 |
| Parametros totales | 12B (12.000 millones, segun el identificador del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.352 tokens por defecto en este bundle (`max_num_seqs: 1`) |
| Tipos de cuantizacion | bfp4 (bfp4-packed) |
| Idiomas soportados | No disponible (la model card no detalla el conjunto de idiomas) |
| Licencia | Apache-2.0 (scripts y servidor del bundle); pesos conservan la licencia ascendente apache-2.0 |
| Formato de pesos | Paquete propietario del bundle (tt-model), procedente de Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix, revision 64fc328c87c6 |

## Arquitectura y entrenamiento

El modelo empaquetado replica google/gemma-4-12B-it, un transformer denso de 12.000 millones de parámetros distribuido como cuantización bfp4 (bloque flotante con 4 bits) específicamente dispuesta para Tensor Cores Tensix de Blackhole. El bundle no redefine la arquitectura: la model card describe únicamente el runtime, con tensix-runner y tensix-kernels cuyas versiones se fijan en install.sh, ejecutando sobre ttnn 0.83.0 con servidor HTTP compatible con OpenAI.

No hay en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset, fases de RLHF/DPO ni innovaciones de entrenamiento del modelo base. En el plano de inferencia, el bundle usa decodificación trazada convencional (MTP desactivado) y decodificación codiciosa en dispositivo por defecto, con compilación de kernels TT-NN a caché en el primer arranque para cada longitud de prompt nueva.

## Capacidades

- Generación de texto en servidor local compatible con la API OpenAI.
- Soporte de tool calling y function calling, verificado con `tt-model check --tools`.
- Ejecución de prompts largos dentro de la ventana de 4.352 tokens configurada por defecto.
- Inferencia en uno o dos chips Tenstorrent Blackhole (P150 en modo single-chip, P300/QuietBox 2 en TP2).
- Decodificación en dispositivo (greedy) con reutilización de kernels compilados en caché.
- Compatibilidad con agentes de código mediante tt-model-manager y el prompt de quickstart proporcionado.
- Capacidades multimodales (visión y audio) no habilitadas en este bundle, pese a las del modelo base.

## Casos de uso

- Prototipos en hardware Tenstorrent: servir un LLM de 12B localmente sobre una P150 para validar flujos de tt-model, ttnn y tensix-kernels antes de pasar a producción en QuietBox 2.
- Asistente de código en estación de trabajo: integrado por HTTP compatible con OpenAI en un IDE o CLI con tool calling (verificado por `tt-model check --tools`) para completar funciones y refactors sobre repos locales.
- Automatización de agentes de un solo usuario: el bundle fija `max_num_seqs: 1`, lo que encaja en bucles de agente personales con contexto de hasta 4.352 tokens y sin necesidad de concurrencia.
- Evaluación de eficiencia energética: métricas publicadas de 73,3 W en P150 y 1,605 J/token permiten comparar J/token frente a GPU para cargas de decodificación en lote 1.
- Investigación en cuantización bfp4: plataforma para medir la pérdida de calidad de la cuantización bfp4-packed frente al modelo base sin cuantizar en tareas de razonamiento y texto.
- Puntos de servicio internos aislados: despliegue en red local compatible con clientes OpenAI (SDK Python, curl) sin dependencia de servicios en la nube ni envío de datos a terceros.
- Benchmarking de escalado TP: comparar el mismo modelo en un chip (44,48 tg/s) y dos chips TP2 (57,71 tg/s; 59,03 tg/s con prompt de 512) para dimensionar despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de rendimiento del bundle:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 206,7 | 2.476,6 | 44,48 | 73,3 | 1,605 | 1 chip, bfp4-packed; tg512 45,70; d4096 43,36 |
| p300 | 512 | 128 | 1 | 162,4 | 3.155,7 | 57,71 | 121,0 | 2,050 | 2 chips TP2, bfp4-packed; tg512 59,03; d4096 55,32 |

Mediciones en Blackhole p300c (TT-QuietBox 2, 125 W TDP por chip), batch 1, decodificación trazada (MTP desactivado), ttnn 0.83.0 y hwmon a 4 Hz. En dos chips con el comando `-- --chips 2`, la model card cita 59,03 tokens por segundo en decodificación sostenida.

## Requisitos de hardware

- Un chip Tenstorrent Blackhole mínimo (P150); P300 y TT-QuietBox 2 con dos chips para TP2.
- Sistema Linux x86_64, TT-KMD >= 2.11 y tt-model-manager; SFPI 7.96.0 se provisiona automáticamente en el entorno venv si falta.
- Memoria de dispositivo no especificada en la información disponible; el peso en bfp4 de un modelo de 12B se reduce respecto a fp16, pero la model card no publica cifras de memoria.
- No es compatible con GPU NVIDIA/AMD ni con CUDA: el runtime usa ttnn 0.83.0 y kernels Tensix.
- No cabe en GPU de consumo; tampoco se mencionan despliegues con llama.cpp, Ollama, vLLM ni TGI (vLLM aparece solo como etiqueta).
- Throughput y latencia: TTFT de 206,7 ms (P150) y 162,4 ms (P300); pp de 2.476,6 y 3.155,7 tok/s; tg de 44,48 y 57,71 tok/s; consumo de 73,3 W y 121,0 W; eficiencia de 1,605 y 2,050 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-tt-model | 12B denso, cuantizado bfp4 | 4.352 tokens (bundle) | Tenstorrent Blackhole, ttnn 0.83.0, HTTP compatible OpenAI | Apache-2.0 | Hugging Face (62 descargas, 1 like) |
| google/gemma-4-12B-it | 12B denso | No disponible | Cualquier runtime del ecosistema Gemma | Apache-2.0 (segun el bundle) | Hugging Face (modelo base) |
| Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix | 12B denso | No disponible | Pesos para Tenstorrent (dependencia de este bundle) | apache-2.0 (licencia ascendente) | Hugging Face |

Otros modelos comparables de la misma categoría en hardware Blackhole no están documentados en la información disponible.

## Limitaciones y advertencias

- Solo texto: las entradas de imagen y audio no están habilitadas en este bundle, aunque el modelo base sea multimodal.
- Servicio de un único usuario (`max_num_seqs: 1`) y contexto reducido a 4.352 tokens por defecto; no apto para cargas concurrentes ni ventanas largas.
- Decodificación codiciosa por defecto en dispositivo: sin muestreo configurado, la variabilidad de salida es baja.
- El primer arranque compila kernels TT-NN a caché y cada nueva longitud de prompt implica compilación adicional, con latencia inicial mayor.
- Dependencias estrictas de plataforma: Linux x86_64, al menos una Blackhole y TT-KMD >= 2.11.
- Riesgo de alucinación heredado del modelo base; la model card no documenta sesgos ni tasas de error.
- Idiomas soportados y detalles de entrenamiento no disponibles; no se puede evaluar el comportamiento multilingüe desde la información publicada.
- Licencia Apache-2.0 en scripts y servidor, con pesos que mantienen la licencia ascendente apache-2.0; verificar obligaciones de atribución en redistribución.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
