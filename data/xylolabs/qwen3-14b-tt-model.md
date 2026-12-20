# Xylolabs/Qwen3-14B-tt-model

## Resumen

Qwen3-14B-tt-model es un empaquetado listo para producir de Qwen/Qwen3-14B, preparado por Xylolabs para ejecutarse sobre un único chip Tenstorrent Blackhole. El repositorio no aporta pesos nuevos: redistribuye una exportación cuantizada en formato `bfp4-packed` (block floating point de 4 bits) del modelo Qwen3-14B original, junto con el bundle de código, caché de kernels y plantilla de chat necesarios para servirlo mediante `tt-model-manager`.

El objetivo del proyecto es llevar un modelo de 14.000 millones de parámetros a aceleradores Tenstorrent (Blackhole P150, dentro de plataformas como QuietBox 2) sin depender de GPU NVIDIA, ofreciendo un endpoint compatible con la API de chat de OpenAI. Es relevante porque demuestra un flujo completo de cuantización GPTQ a BFP4 y despliegue en hardware no-CUDA, con compilación de kernels en el primer arranque.

La ficha describe el paquete de despliegue; las características del modelo base (arquitectura, contexto, capacidades) provienen de Qwen3-14B y se indican como tales cuando el repositorio no las detalla explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del modelo base Qwen3-14B (no detallada en el repositorio) |
| Parametros totales | 14.000 millones (modelo base Qwen3-14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repositorio (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 (block floating point de 4 bits, exportacion `bfp4-packed`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | Bundle propietario de `tt-model-manager` con exportación `bfp4-packed` |
| Modelo base | Qwen/Qwen3-14B |
| Hardware objetivo | Tenstorrent Blackhole (un chip) |
| Software requerido | TT-NN 0.83.0, SFPI 7.96.0, `tt-model` en x86-64 Linux |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento del modelo: es un artefacto de despliegue derivado de Qwen/Qwen3-14B. La arquitectura subyacente es la del transformer decoder-only de Qwen3-14B, con etiquetas think heredadas del modelo base para el modo de razonamiento.

La innovación técnica del paquete está en la cadena de conversión y ejecución: los pesos se exportan en `bfp4-packed` mediante la herramienta `tensix-bfp-gptq` de Xylolabs, se ejecutan con `tensix-runner` y `tensix-kernels`, y el bundle incluye una caché de kernels que se compila en el primer lanzamiento. El servidor acepta mensajes en formato OpenAI chat y aplica la plantilla de chat del checkpoint.

## Capacidades

- Generación de texto en formato chat (mensajes estilo OpenAI).
- Razonamiento y matemáticas heredados de Qwen3-14B (el ejemplo de la model card es `17 * 24`).
- Etiquetas think del modelo base para modo de razonamiento (según la model card de Qwen3-14B; no detallado en este repositorio).
- Servido como endpoint HTTP local en el puerto 20000 mediante `tt-model serve`.
- Verificación rápida con `tt-model check --no-tools`.
- Capacidades de tool calling, agentes, visión o multilingüismo: no disponibles en la información del repositorio.

## Casos de uso

- Inferencia local en acelerador Tenstorrent: desplegar un LLM de 14B en un único chip Blackhole P150 sin GPU NVIDIA, útil en entornos con restricciones de suministro o consumo energético.
- Servicio compatible con OpenAI en red interna: `tt-model serve` expone un endpoint de chat que clientes existentes pueden consumir sin cambios de código.
- Pruebas de cuantización BFP4: evaluar la calidad de la exportación `bfp4-packed` frente a los pesos originales de Qwen3-14B en tareas de razonamiento y matemáticas.
- Prototipado de agentes locales: usar el endpoint para pipelines de agentes que requieran un modelo de 14B en hardware propio, siempre que se validen las capacidades de tool calling del modelo base.
- Investigación en compilación de kernels: el bundle con caché de kernels permite estudiar el flujo de compilación TT-NN/SFPI en el primer arranque.
- Evaluación de plataformas QuietBox 2: comparar latencia y throughput de Qwen3-14B en Blackhole frente a despliegues en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole (P150; plataformas QuietBox 2).
- Host: x86-64 Linux.
- Software: TT-NN 0.83.0 y SFPI 7.96.0 (instalados por `install.sh`).
- VRAM en GPU: no aplica; el modelo se ejecuta en memoria del chip Blackhole con pesos BFP4.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El primer arranque incluye compilación de kernels en caché, lo que añade tiempo inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-tt-model | 14B (BFP4) | No disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-14B | 14B | No disponible en esta ficha | GPU (CUDA) | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-14B-Tenstorrent-Tensix | 14B | No disponible | Tenstorrent | Apache-2.0 | Hugging Face (exportación fuente) |

La comparativa con modelos de otros fabricantes para Blackhole no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un paquete de despliegue, no un modelo nuevo: cualquier limitación de Qwen3-14B (sesgos, alucinaciones, idiomas) se hereda.
- La cuantización BFP4 puede degradar la precisión respecto a los pesos originales en BF16/FP16; no hay benchmarks publicados que lo cuantifiquen.
- Requiere hardware Tenstorrent Blackhole y x86-64 Linux; no es ejecutable en GPU convencional ni en macOS.
- El primer arranque compila kernels, con mayor latencia inicial.
- El repositorio no documenta el soporte de tool calling ni de agentes; debe validarse antes de usarlo en producción.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-14B.
- Repositorio con 0 descargas y 0 likes: madurez y soporte de la comunidad no verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Exportación fuente: https://huggingface.co/Xylolabs/Qwen3-14B-Tenstorrent-Tensix/tree/ef29a5673ca8e1e0bf3da3e0096936c382f60d42/bfp4-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
