# Xylolabs/Qwen2.5-14B-Instruct-tt-model

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-tt-model es un paquete de despliegue (bundle) que permite ejecutar el modelo Qwen2.5-14B-Instruct de Alibaba sobre aceleradores Tenstorrent Blackhole, concretamente en una placa P150 (un chip Blackhole). No es un modelo entrenado desde cero: reproduce los pesos de Qwen2.5-14B-Instruct cuantizados en bfp8-packed (17,16 GB) y los expone mediante un servidor HTTP compatible con la API de OpenAI, apoyándose en los repositorios tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El interés práctico del paquete es la portabilidad a hardware alternativo: permite servir un transformer denso de 14.000 millones de parámetros en un acelerador no-GPU con una única petición concurrente y una ventana de contexto limitada a 4224 tokens. El proyecto lo mantiene Xylolabs Inc. como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc., y se gestiona a través de tt-model-manager, con pesos cacheados desde el repositorio Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix.

La ficha es relevante ahora porque muestra un caso concreto y medido de inferencia en Blackhole con datos de latencia por token (22,55 tok/s en P150; 42,06 tok/s con cuatro chips) y porque el repositorio se ha actualizado el 2026-12-27 con correcciones en el formato de resultados de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), pesos originales de Qwen/Qwen2.5-14B-Instruct; empaquetado para Tenstorrent Blackhole |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4224 tokens en el servidor incluido (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8-packed (block floating point de 8 bits) |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base) |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle); pesos sujetos a la licencia Apache-2.0 de Qwen2.5-14B-Instruct |
| Formato de pesos | bfp8-packed (17,16 GB), cacheados desde Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix (`ab1529390b41`) |

## Arquitectura y entrenamiento

El bundle no define una arquitectura nueva: carga los pesos de Qwen/Qwen2.5-14B-Instruct, un transformer denso de 14.000 millones de parámetros de la familia Qwen2, cuantizados a bfp8 y empaquetados en el directorio bfp8-packed. La ejecución se realiza con tensix-runner y tensix-kernels (commits fijados en `install.sh`) sobre ttnn 0.83.0, con el servidor HTTP compatible con OpenAI que expone tt-model-manager.

No se ha publicado en la información disponible información sobre el entrenamiento del modelo base (número de tokens, composición del dataset ni uso de RLHF/DPO). Tampoco se documentan innovaciones técnicas adicionales del paquete más allá de la cuantización bfp8-packed, la compilación de kernels TT-NN en caché (`.tt-cache`) por longitud de prompt en el primer arranque y el soporte de etiquetas de herramientas (`tool tags`) en las respuestas, añadido en el changelog del 2026-12-27.

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (no se detallan en la información disponible).
- Razonamiento y resolución de problemas propios de Qwen2.5-14B-Instruct.
- Generación y comprensión de código, heredada del modelo base.
- Soporte de tool calling / function calling, con verificación específica mediante `tt-model check --tools`.
- Resultados de herramientas devueltos en el formato propio del modelo y etiquetas de herramientas conservadas en las respuestas (cambio del 2026-12-27).
- Razonamiento multi-paso y uso en agentes (orientado a flujos de agentes de código mediante el prompt de quickstart).
- Servidor HTTP local compatible con la API de OpenAI para integración directa.
- Etiquetas think heredadas del modelo base (no se detalla su comportamiento en el bundle).

## Casos de uso

- Prototipado de agentes de código en hardware Tenstorrent: el quickstart pide al agente de código una serie de comandos `tt-model pull/serve/check` y permite validar tool calling con `tt-model check --tools` antes de integrar el modelo en un flujo mayor.
- Evaluación de hardware Blackhole frente a GPU: el paquete permite medir TTFT, tok/s (tg), vatios y J/tok con perfiles definidos (ISL 512, OSL 128), útil para decisiones de compra o migración de infraestructura.
- Inferencia de un modelo de 14B en entornos con restricciones energéticas: los datos publicados indican 70,3 W en P150 y 126,6 W en P300, lo que resulta relevante para despliegues en borde con presupuesto térmico.
- Integración con clientes compatibles con OpenAI: al exponer un endpoint HTTP compatible, se puede conectar un cliente estándar (por ejemplo, `tt-model check` o cualquier SDK de OpenAI) en redes locales con Linux x86_64.
- Automatización de consultas puntuales de bajo volumen: con `max_num_seqs = 1` y 22,55 tok/s en un chip, encaja en tareas de resumen, clasificación o generación asistida donde no se requiere concurrencia.
- Experimentación con cuantización bfp8 en transformers: útil para estudiar la degradación de calidad respecto al modelo original, con métricas de divergencia KL y precisión publicadas en el repositorio de pesos.
- Despliegue con múltiples chips mediante las variantes p300 (2 chips) y p300x2 (4 chips) para aumentar throughput (32,91 y 42,06 tok/s) en un mismo nodo QuietBox 2.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 272,1 | 1.881,5 | 22,55 | 70,3 | 2,996 | 1 chip bfp8-packed (d4096: 21,73) |
| p300 | 512 | 128 | 1 | 841,4 | 608,5 | 32,91 | 126,6 | 3,770 | 2 chips bfp8-packed (d4096: 30,23) |
| p300x2 | 512 | 128 | 1 | 138,0 | 3.709,4 | 42,06 | 219,7 | 5,061 | 4 chips bfp8-packed (d4096: 37,90) |

Las mediciones se han realizado en QuietBox 2 con 4 Blackhole p300c (180 W TDP) y ttnn 0.83.0. Para métricas de divergencia KL y exactitud de comprobación de respuestas, la model card remite al repositorio Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Linux x86_64, Blackhole P150 o nodo QuietBox 2 con p300c (2 o 4 chips para las variantes p300 y p300x2), TT-KMD >= 2.11 y tt-model-manager.
- Peso en disco de los pesos: 17,16 GB en bfp8-packed.
- VRAM: no aplica; el despliegue se ejecuta sobre memoria de los chips Tensix, no sobre GPU.
- GPU recomendadas: no aplica a este paquete.
- Despliegue: `tt-model pull` y `tt-model serve` con servidor HTTP compatible con OpenAI en el puerto indicado (ejemplo: 20000). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible, aunque la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput: TTFT de 272,1 ms y 22,55 tok/s con un chip P150 (ISL 512, OSL 128, un usuario); 138,0 ms de TTFT y 42,06 tok/s con cuatro chips p300x2.
- Consumo: 70,3 W en P150, 126,6 W en p300, 219,7 W en p300x2.
- Advertencia de arranque: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`; `install.sh` instala SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-tt-model | 14B | 4224 tokens | TTFT 272,1 ms, 22,55 tok/s en P150 | Apache-2.0 | Bundle para Blackhole P150 / QuietBox 2 |
| Qwen/Qwen2.5-14B-Instruct | 14B | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Original en Hugging Face, ejecutable en GPU |
| Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix | 14B | no disponible en la informacion | Incluye KL divergence y answer-check accuracy | Apache-2.0 (pesos de Qwen) | Repositorio de pesos bfp8-packed (17,16 GB) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita a los tres artefactos citados en la información disponible; el bundle se diferencia del modelo original por el backend de ejecución (Tensix/Blackhole) y del repositorio de pesos por incluir servidor, script de instalación y manifiesto.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente: el modelo sagrado impone `max_num_seqs = 1`, por lo que no sirve para cargas concurrentes altas.
- Contexto reducido a 4224 tokens en este bundle, muy por debajo del máximo del modelo base.
- Primer arranque lento: compilación de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Restricción de plataforma: requiere Linux x86_64, Blackhole P150 o QuietBox 2, TT-KMD >= 2.11 y ttnn 0.83.0; commits de tensix-runner y tensix-kernels fijados en `install.sh`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Calidad numérica sujeta a la cuantización bfp8; consúltese la divergencia KL y la exactitud documentadas en el repositorio de pesos antes de producción.
- Riesgo de alucinación y sesgos: no se aportan datos específicos en la información disponible; se heredan los del modelo base Qwen2.5-14B-Instruct.
- Licencia: Apache-2.0 para scripts y manifiesto del bundle; los pesos siguen la licencia Apache-2.0 de Qwen2.5-14B-Instruct, con copyright de Jiyong Youn (hletrd) y Xylolabs Inc. (2026) para el bundle.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Activos de marca del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
