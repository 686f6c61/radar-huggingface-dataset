# Xylolabs/Phi-4-mini-instruct-tt-model

## Resumen

Phi-4-mini-instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Phi-4-mini-instruct sobre aceleradores Tenstorrent Blackhole P150 mediante el stack tensix-runner/tensix-kernels con ttnn 0.83.0. No es un modelo nuevo: es una compilación empaquetada (bundle) que incluye manifiesto, scripts de instalación y pesos en formato bfp4-packed (4,69 GB) para servir el modelo como servidor HTTP compatible con la API de OpenAI a través de tt-model-manager.

Su relevancia inmediata radica en que traslada un transformer denso de la familia Phi-4-mini a hardware de aceleración no-GPU, con métricas de rendimiento medidas en QuietBox 2 con chips Blackhole: 114,34 tokens/s en configuración de una chip P150 y hasta 153,60 tokens/s en configuración p300x2 de cuatro chips. El bundle es un ejemplo práctico de portabilidad de inferencia open source con cuantización bfp4 (bloque de punto flotante de 4 bits) y decodificación optimizada para el sustrato Tensor Tile de Tenstorrent.

El modelo base Phi-4-mini-instruct es un transformer denso de aproximadamente 3.800 millones de parámetros con ventana de contexto de 131.072 tokens en su versión original, orientado a razonamiento en contexto largo, generación de texto, código y uso de herramientas. La licencia del bundle es MIT (con scripts Apache-2.0) y la del modelo base es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini); inferencia sobre Tenstorrent Blackhole via ttnn 0.83.0 |
| Parametros totales | ~3,8 mil millones (modelo base microsoft/Phi-4-mini-instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base; el servidor del bundle limita max_model_len a 4.224 |
| Tipos de cuantizacion | bfp4 (bfp4-packed), 4 bits |
| Idiomas soportados | no disponible (no se declara en la ficha; el modelo base soporta múltiples idiomas) |
| Licencia | MIT (bundle scripts y manifiesto Apache-2.0; pesos siguen MIT de Microsoft) |
| Formato de pesos | bfp4-packed (4,69 GB), cargados desde Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

No se proporciona información sobre el entrenamiento del bundle: es un artefacto de empaquetado y despliegue, no un modelo entrenado. La arquitectura de inferencia corresponde al transformer denso de Phi-4-mini-instruct ejecutado en kernels Tensor Tile de Tenstorrent (tensix-runner y tensix-kernels, con commits fijados en install.sh) sobre ttnn 0.83.0. Los pesos se almacenan en formato bfp4-packed y se cargan desde el repositorio Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix (commit 51fb27653719).

El modelo base Phi-4-mini-instruct de Microsoft fue entrenado por Microsoft con datos de texto y código orientados a razonamiento, con ajuste por instrucciones; los detalles de composición del dataset, número de tokens y técnicas de RLHF/DPO no se detallan en la información proporcionada y se consideran no disponibles en esta ficha. En el bundle, destacan detalles de ingeniería: compilación de kernels TT-NN por longitud de prompt en .tt-cache en el primer lanzamiento, y un servidor HTTP compatible con OpenAI con max_num_seqs = 1.

## Capacidades

- Generación de texto en modo instruct (la ficha declara pipeline text-generation con Phi-4-mini-instruct como base).
- Razonamiento y matemáticas del modelo base Phi-4-mini-instruct (capacidades heredadas; sin benchmarks propios publicados en la información disponible).
- Generación de código y soporte de instrucciones (heredado del modelo base).
- Soporte de tool tags: el changelog indica que "tool tags in answers kept", es decir, las etiquetas de herramienta se preservan en las respuestas del servidor.
- Servidor HTTP compatible con OpenAI, utilizable por clientes y agentes (la ficha incluye un prompt de arranque para agentes de codificación).
- Inferencia sobre hardware Tenstorrent Blackhole (P150, p300, p300x2) mediante tt-model-manager.
- Capacidades multilingües: no disponible en la información proporcionada (el modelo base Phi-4-mini-instruct las soporta, pero la ficha no las declara).
- Modo thinking/vision/audio: no disponible.

## Casos de uso

- Despliegue de inferencia en aceleradores Tenstorrent: utilizar el bundle para servir Phi-4-mini-instruct sobre una Blackhole P150 con el servidor HTTP compatible con OpenAI en el puerto 20000, sustituyendo a GPUs en entornos con hardware Tenstorrent disponible.
- Evaluación de hardware alternativo a GPU: medir TTFT (94,8 ms en P150, 54,8 ms en p300x2) y throughput (114,34 a 153,60 tokens/s) para decidir la configuración de chips en un rack QuietBox 2.
- Agentes de codificación locales: emplear el bundle como backend de un agente que use tool calling, gracias al servidor OpenAI-compatible y a la preservación de etiquetas de herramienta en las respuestas.
- Prototipado de asistentes conversacionales con prompts de hasta 4.224 tokens: aunque el modelo base admite 131.072 tokens, el servidor limita el contexto a 4.224, por lo que es adecuado para conversaciones cortas y consultas puntuales.
- Automatización de tareas de razonamiento y resumen de documentos cortos en entornos con hardware Tenstorrent, con una única petición concurrente (max_num_seqs = 1).
- Reproducción de entornos de desarrollo para agentes: usar el prompt de arranque del bundle ("tt-model pull ... --with-weights", "tt-model serve ...") para configurar de forma reproducible el despliegue en Linux x86_64 con TT-KMD >= 2.11.
- Investigación sobre cuantización bfp4 en inferencia: analizar la divergencia KL y la precisión de respuestas reportada en el repositorio hermano Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix.

## Benchmarks y rendimiento

La ficha no publica benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K). Publica rendimiento de inferencia medido en QuietBox 2 con 4 chips Blackhole p300c (180 W TDP) y ttnn 0.83.0:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 94,8 | 5.399,7 | 114,34 | 75,6 | 0,629 | 1 chip bfp4-packed (d4096: 95,85) |
| p300 | 512 | 128 | 1 | 68,2 | 7.505,5 | 148,35 | 123,0 | 0,796 | 2 chips bfp4-packed (d4096: 121,82) |
| p300x2 | 512 | 128 | 1 | 54,8 | 9.339,2 | 153,60 | 202,8 | 1,278 | 4 chips bfp4-packed (d4096: 132,57) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Para divergencia KL y precisión de respuestas, la ficha remite a Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix.

## Requisitos de hardware

- Hardware objetivo: acelerador Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) o p300x2 (4 chips). Requiere Linux x86_64 y TT-KMD >= 2.11.
- Los pesos en bfp4-packed ocupan 4,69 GB.
- Consumo medido: 75,6 W en P150, 123,0 W en p300 y 202,8 W en p300x2 (QuietBox 2 con 4 chips de 180 W TDP).
- No es un modelo para GPU consumer (RTX 4090, etc.); no se documenta soporte CUDA.
- Opciones de despliegue: tt-model-manager (tt-model pull/serve/check/stop) con servidor HTTP compatible con OpenAI; también se mencionan vllm en las etiquetas del repositorio.
- Rendimiento: 114,34 tokens/s (P150), 148,35 tokens/s (p300) y 153,60 tokens/s (p300x2), con TTFT de 94,8 / 68,2 / 54,8 ms para ISL=512 y OSL=128.
- Primer arranque: compila kernels TT-NN por longitud de prompt en .tt-cache; la primera petición es más lenta.

## Comparativa con modelos similares

La información disponible no incluye comparativas con otros modelos. Como referencia de la misma categoría, se puede comparar con el modelo base y con otros modelos pequeños de instrucciones, pero los datos de rendimiento de esos modelos en Blackhole no están disponibles:

| Modelo | Parámetros | Contexto | Rendimiento en Blackhole | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-tt-model (este bundle) | ~3,8 mM | 131.072 en base; 4.224 en servidor | 114,34-153,60 tokens/s segun chips | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct | ~3,8 mM | 131.072 | no aplica (GPU/CPU) | MIT | Hugging Face |
| Otros modelos pequeños de instrucciones de 3-4 mM | no disponibles | no disponibles | no disponible | no disponible | no disponible |

Para modelos comparables de la misma categoría (Phi-3-mini, Llama 3.2 3B Instruct, Qwen2.5-3B-Instruct), no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente: max_num_seqs = 1 y max_model_len = 4.224. No está pensado para cargas multiusuario ni contextos largos, pese a que el modelo base soporta 131.072 tokens.
- La cuantización bfp4 puede degradar la calidad frente al modelo en punto flotante; la ficha remite a métricas de divergencia KL y precisión de respuestas en el repositorio hermano, pero no las muestra.
- El primer lanzamiento compila kernels TT-NN por longitud de prompt en .tt-cache; los tiempos de arranque dependen de las longitudes de prompt usadas.
- Requiere hardware Tenstorrent Blackhole específico (P150, p300, p300x2), Linux x86_64 y TT-KMD >= 2.11; no funciona en GPUs convencionales.
- Riesgo de alucinación del modelo base Phi-4-mini-instruct: no se documenta en esta ficha; se debe evaluar en el caso de uso.
- Sesgos: no disponibles en la información proporcionada; heredados del modelo base.
- Idiomas: no declarados en la ficha; se debe verificar el soporte multilingüe en el modelo base.
- Licencia: el bundle es MIT en los pesos (Apache-2.0 para scripts y manifiesto), pero cualquier uso debe respetar la licencia MIT de microsoft/Phi-4-mini-instruct.
- El proyecto es una comunidad independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El changelog indica correcciones para errores de solicitudes mal formadas (2026-12-27); conviene actualizar el bundle.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-tt-model
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Pesos cuantizados: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- repositorio tensix-bfp-gptq (assets y documentación): https://github.com/XylolabsInc/tensix-bfp-gptq
