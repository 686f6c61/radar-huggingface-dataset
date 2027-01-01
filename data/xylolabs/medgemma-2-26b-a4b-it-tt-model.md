# Xylolabs/medgemma-2-26B-A4B-it-tt-model

## Resumen

medgemma-2-26B-A4B-it-tt-model es una exportación del modelo médico google/medgemma-2-26B-A4B-it, adaptada por Xylolabs para ejecutarse en hardware Tenstorrent Blackhole (chip P150). Se trata de una versión cuantizada en bfp4-packed del modelo base, distribuida como bundle listo para servir mediante tt-model-manager y un servidor HTTP compatible con OpenAI sobre ttnn 0.83.0.

El modelo es un transformer de tipo mixture-of-experts (MoE) orientado a tareas médicas: el sufijo A4B indica aproximadamente 4.000 millones de parámetros activos sobre un total de 26.000 millones. Su relevancia radica en que permite ejecutar un modelo médico de gran tamaño en aceleradores Tenstorrent de una sola tarjeta (32 GB GDDR6) con inferencia de texto a texto, evitando depender de GPUs tradicionales en despliegues sanitarios.

La ficha cubre únicamente los datos disponibles en la model card y los metadatos de Hugging Face; los detalles no documentados por el autor se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), heredada de gemma4/medgemma |
| Parámetros totales | 26B (aproximado, según el nombre del modelo) |
| Parámetros activos | ~4B (A4B en el nombre del modelo) |
| Longitud de contexto | 4.352 tokens por defecto en el despliegue Tenstorrent (single-user, max_num_seqs: 1) |
| Tipos de cuantización | bfp4-packed (formato Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (código del bundle: Apache-2.0) |
| Formato de pesos | bfp4-packed (tenstorrent/ttnn); pesos en Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-26B-A4B-it es un transformer con arquitectura MoE de 26.000 millones de parámetros totales y unos 4.000 millones activos por token. La versión aquí publicada no altera la arquitectura: aplica cuantización bfp4-packed (formato nativo de Tenstorrent) para ejecutar el modelo sobre un chip Blackhole mediante tensix-runner, tensix-kernels y ttnn 0.83.0. El despliegue expone un servidor HTTP compatible con OpenAI y soporta tool calling.

No se han publicado datos en la model card sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO ni innovaciones técnicas del modelo base. Tampoco se documentan técnicas como decodificación especulativa o MTP: la model card indica explícitamente que las mediciones se hicieron con decodificación trazada sin MTP.

## Capacidades

- Generación de texto de dominio médico y sanitario (texto a texto).
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Integración con servidor HTTP compatible con OpenAI.
- Ejecución en hardware Tenstorrent Blackhole (P150 de una tarjeta o p300 con TP2).
- Capacidades de agentes: la model card incluye un prompt orientado a agentes de código para lanzar el bundle.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Vision, audio u otras modalidades: no disponibles en esta exportación (solo texto).

## Casos de uso

- Asistente clínico de texto en entornos sanitarios con requisitos de soberanía de hardware: permite ejecutar un modelo médico de 26B en un acelerador Tenstorrent local, sin depender de GPUs NVIDIA.
- Documentación clínica asistida: resumen y estructuración de notas clínicas en texto plano con una ventana de 4.352 tokens, suficiente para informes medios.
- Triage de consultas médicas mediante tool calling: el modelo puede invocar funciones para consultar bases de conocimiento o sistemas de registro, gracias al soporte de tool calling expuesto por `tt-model check --tools`.
- Integración con pipelines OpenAI-compatible: sustituye a un endpoint OpenAI en aplicaciones existentes sin cambiar el cliente, mediante el servidor HTTP compatible incluido.
- Evaluación e investigación en IA médica sobre hardware alternativo: el bundle permite medir throughput (hasta 112,92 tokens/s en p300) y comparar el comportamiento del modelo cuantizado a bfp4 frente al modelo original en BF16.
- Prototipado de agentes con Prompts de código: la model card proporciona un prompt listo para agentes de código que automatiza la instalación y ejecución del bundle mediante tt-model-manager.
- Despliegue en borde sanitario con TT-QuietBox 2: el perfil p300 consume 113,9 W y ofrece 156,6 s de TTFT a ISL 512, OSL 128, adecuado para entornos con restricciones térmicas y energéticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, MedQA, etc.) en la información disponible. Los únicos datos numéricos son de rendimiento hardware:

| Perfil | ISL | OSL | Usuarios | TTFT | Prefill (tok/s) | Generación (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip) | 512 | 128 | 1 | 205,5 | 2.491 | 83,82 | 55,4 | 0,642 |
| p300 (2 chips, TP2) | 512 | 128 | 1 | 156,6 | 3.269 | 112,92 | 113,9 | 0,903 |

Medido sobre Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decodificación trazada sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz). Entre paréntesis de la tabla original se citan d4096: 76,93 (p150) y 105,30 (p300).

## Requisitos de hardware

- VRAM: no aplica; requiere un chip Tenstorrent Blackhole con 32 GB GDDR6 (perfil P150) o dos chips con TP2 en perfil p300/p300c (TT-QuietBox 2).
- GPU recomendadas: no aplica; el bundle está orientado exclusivamente a placas Tenstorrent Blackhole.
- Compatibilidad con GPU de consumo: no disponible; el bundle no está pensado para GPUs NVIDIA/AMD de consumo.
- Sistema operativo y stack: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 (provisionado por install.sh), tt-model-manager.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con servidor HTTP compatible con OpenAI en el puerto 20000.
- Latencia y throughput: TTFT de 205,5 s (p150) y 156,6 s (p300) con ISL 512/OSL 128; generación de 83,82 y 112,92 tok/s respectivamente; consumo de 55,4 W y 113,9 W.
- Primer arranque: empaqueta cachés de MoE y compila kernels TT-NN por longitud de prompt, lo que añade latencia inicial.

## Comparativa con modelos similares

No se han documentado benchmarks de calidad ni comparativas con otros modelos en la información disponible. A continuación se comparan características estructurales con el modelo base y con alternativas plausibles de la misma categoría (los datos de terceros no están verificados en la fuente):

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it-tt-model (este) | 26B MoE (~4B activos) | 4.352 tok por defecto | bfp4-packed | Health AI Developer Foundations | Tenstorrent Blackhole P150/p300 |
| google/medgemma-2-26B-A4B-it (base) | 26B MoE (~4B activos) | no disponible | BF16 (original) | Health AI Developer Foundations | GPU NVIDIA/AMD |
| MedGemma 27B (versión densa de la familia, si existe) | no disponible | no disponible | no disponible | Health AI Developer Foundations | GPU |
| Alternativas médicas de tamaño 20-30B (p. ej. variantes de Llama o Qwen afinadas) | no disponible | no disponible | no disponible | no disponible | GPU |

## Limitaciones y advertencias

- El campo de idiomas no está informado; no se garantiza soporte multilingüe ni en español.
- El modelo es de dominio médico y su uso está sujeto a las restricciones de la sección 3.2 de los Health AI Developer Foundations Terms of Use, incluida la Prohibited Use Policy; no es un uso libre comercial sin revisar dichos términos.
- La cuantización bfp4-packed puede degradar la precisión respecto al modelo base en BF16; no se han publicado evaluaciones comparativas de calidad.
- El contexto por defecto en este despliegue es de 4.352 tokens y single-user (max_num_seqs: 1), lo que limita el uso concurrente.
- El TTFT es alto (156-205 s con ISL 512), lo que lo descarta para aplicaciones interactivas de baja latencia en su configuración actual.
- El primer arranque empaqueta cachés MoE y compila kernels por longitud de prompt, añadiendo tiempo y uso de disco.
- El bundle exige Linux x86_64, TT-KMD >= 2.11 y placas Tenstorrent Blackhole; no es portable a GPUs convencionales.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación inherente a los modelos de lenguaje; en dominio clínico requiere supervisión humana y validación regulatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Pesos cuantizados: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de referencia bfp/gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Términos Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
