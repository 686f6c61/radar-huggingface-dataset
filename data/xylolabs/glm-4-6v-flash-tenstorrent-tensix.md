# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix es una redistribución cuantizada del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs y empaquetada específicamente para el hardware de aceleración de IA de Tenstorrent (arquitecturas Tensix, chips Blackhole y Wormhole). El repositorio no contiene un modelo nuevo, sino los pesos del decodificador de texto y la cabeza LM del modelo base, reorganizados en "tiles" de Tensix y cuantizados en bloque con formatos de punto flotante de bloque (`bfloat4_b` y `bfloat8_b`) para ejecutarse con `tensix-runner` (v0.2.0 o superior).

El objetivo es doble: por un lado, permitir la inferencia de un modelo visión-lenguaje sobre aceleradores Tenstorrent, que no ejecutan el stack CUDA habitual; por otro, reducir el tamaño de los pesos a aproximadamente 9,4 GB mediante cuantización mixta, manteniendo una fidelidad alta respecto al modelo original (KL medio de 0,02167 y 92,8 % de coincidencia top-1 sobre posiciones de texto en inglés y coreano). Es relevante ahora porque demuestra que los modelos GLM-4V pueden desplegarse en alternativas no-NVIDIA con consumo energético contenido (50 W medidos en un Blackhole p300c).

La información disponible no detalla el número de parámetros del modelo base ni su longitud de contexto; la ficha se limita a los datos verificables del repositorio y de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), base GLM-4V; pesos empaquetados en tiles Tensix |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Block floating point: `bfloat4_b`, `bfloat8_b`, `bf16` (cuantización mixta) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (carpeta `bfp4-mix-packed/`) |
| Modelo base | zai-org/GLM-4.6V-Flash |
| Tamaño del repositorio | 9,4 GB |
| Modalidad de entrada | Imagen y texto (pipeline `image-text-to-text`) |
| Runtime requerido | `tensix-runner` >= v0.2.0, `ttnn 0.83.0` |

## Arquitectura y entrenamiento

El modelo base, GLM-4.6V-Flash, es un modelo multimodal de la familia GLM-4V de Zhipu AI (zai-org) que procesa entradas de imagen y texto y genera texto. Esta distribución de Xylolabs no reentrena el modelo: toma los pesos del decodificador de texto y de la cabeza LM, los reorganiza en tiles compatibles con la matriz de cómputo Tensix y aplica una cuantización de punto flotante de bloque.

La cuantización es mixta: las proyecciones de atención y la proyección `down` del MLP usan `bfloat4_b` (con `bfloat8_b` en las capas 0 a 2), las proyecciones `gate` y `up` del MLP usan `bfloat8_b`, y el resto de tensores permanecen en `bf16`. Esta combinación reduce el tamaño a 9,43 GB. Los pesos pueden desempaquetarse a `bf16` para su uso con Transformers mediante la herramienta `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (pipeline `image-text-to-text`).
- Comprensión de imágenes combinada con instrucciones en lenguaje natural.
- Conversación multi-turno en inglés y chino.
- Razonamiento y descripción visual (según capacidades heredadas del modelo base GLM-4.6V-Flash; no se detallan en la model card).
- Ejecución sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante `tensix-runner`.
- Soporte de tool calling, modo thinking o agentes: no disponible en la información proporcionada.
- Capacidades de audio o vídeo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de visión-lenguaje en hardware Tenstorrent: el modelo se ejecuta con `tensix-runner` sobre un chip Blackhole p300c, ofreciendo una alternativa no-NVIDIA para entornos con restricciones de suministro o de consumo energético (50 W medidos en carga).
- Descripción y etiquetado automático de imágenes en inglés o chino: el pipeline `image-text-to-text` permite generar captions o metadatos para catálogos de producto o bases de datos visuales.
- Asistentes de atención al cliente con soporte de capturas de pantalla: el modelo acepta imágenes junto con texto, útil para diagnosticar errores mostrados en pantallas o interfaces.
- Documentación accesible: transcripción y descripción de figuras, diagramas o gráficos para usuarios con discapacidad visual, en inglés y chino.
- Prototipado en investigación de hardware: el repositorio sirve como referencia para evaluar cuantización de bloque (`bfloat4_b`/`bfloat8_b`) sobre silicio Tensix, con métricas de paridad (32/32 en decodificación greedy) y KL documentadas.
- Despliegue en entornos de bajo presupuesto energético: con 50 W de consumo en un Blackhole p300c y 3,93 J/token, es adecuado para nodos edge o dispositivos con límites térmicos estrictos.
- Verificación de calidad de cuantización: los datos de KL (0,02167) y top-1 (92,8 %) permiten comparar esta distribución frente a otras cuantizaciones del mismo modelo base antes de adoptarla en producción.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización (carpeta `bfp4-mix-packed/`):

| Métrica | Valor |
|---|---|
| Tamaño | 9,430 GB |
| KL medio | 0,02167 |
| Top-1 (%) | 92,8 |
| Cobertura KL | 16.256 posiciones en inglés y coreano (WikiText-2, Wikipedia en coreano) |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación eager, `ttnn 0.83.0`, paridad greedy 32/32, ruta de texto):

| Métrica | Valor |
|---|---|
| Chips | 1 |
| pp512 (tok/s) | 3.934 |
| tg128 d0 (tok/s) | 11,57 |
| tg128 d4096 (tok/s) | 11,58 |
| Consumo (W) | 50,0 |
| Energía (J/token) | 3,931 |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, Wormhole). No está diseñado para GPU NVIDIA, AMD ni CPU.
- VRAM equivalente: no aplica; el modelo reside en la memoria del chip Tensix. El repositorio ocupa 9,4 GB.
- GPU recomendadas: no aplica (no es un formato CUDA). Para ejecutarlo en GPU sería necesario desempaquetar a `bf16` y usar el modelo base zai-org/GLM-4.6V-Flash con Transformers.
- Consumo medido: 50,0 W en Blackhole p300c durante la inferencia.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) con `ttnn 0.83.0`; desempaquetado a `bf16` mediante `tensix_bfp.packed unpack` para Transformers.
- Latencia y throughput: 3.934 tok/s en prefill (pp512) y 11,57 tok/s en generación (tg128) con batch 1 en un único chip Blackhole p300c.
- No cabe en GPU de consumo: el formato de pesos es específico de Tensix.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix (este) | No disponible | No disponible | MIT | Tenstorrent Tensix (Blackhole/Wormhole) | Hugging Face, 9,4 GB |
| zai-org/GLM-4.6V-Flash (base) | No disponible | No disponible | MIT | GPU NVIDIA/AMD (Transformers, vLLM) | Hugging Face |
| Otras cuantizaciones GGUF/AWQ del modelo base | No disponible | No disponible | MIT | CPU/GPU | No disponible en la información proporcionada |

La comparativa con alternativas cuantizadas del mismo modelo base no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene los pesos del decodificador de texto y la cabeza LM empaquetados para Tensix; no es un modelo autónomo ejecutable fuera de `tensix-runner`.
- No es compatible con GPU NVIDIA, AMD ni CPU sin desempaquetar a `bf16` y volver al modelo base.
- La cuantización `bfloat4_b`/`bfloat8_b` introduce pérdida de fidelidad (KL medio 0,02167, top-1 92,8 %); puede degradar tareas sensibles a precisión numérica.
- Idiomas soportados limitados a chino e inglés; el resto de idiomas no están garantizados.
- No se dispone de datos sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base.
- La model card indica que es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- La licencia MIT se hereda del modelo base; los cambios respecto al original están documentados en el archivo `NOTICE`.
- El modelo base es de noviembre de 2026 según la fecha de creación del repositorio; conviene verificar actualizaciones antes de fijar una versión en producción.
- Requiere `tensix-runner` >= v0.2.0 y `ttnn 0.83.0`; versiones anteriores pueden no ser compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.6v-flash-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face
