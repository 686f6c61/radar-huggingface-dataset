# Xylolabs/Unlimited-SVG-Tenstorrent-Tensix

## Resumen
Unlimited-SVG-Tenstorrent-Tensix es una versión cuantizada de baidu/Unlimited-SVG (revisión `b6398465`) preparada por Xylolabs para el hardware de inteligencia artificial de Tenstorrent, cuyos núcleos reciben el nombre de Tensix. Se trata de pesos en formato de bloque de punto flotante (BFP) que encajan de forma exacta en la rejilla de `ttnn.bfloat8_b`, de modo que el modelo puede ejecutarse sobre aceleradores Tenstorrent (Blackhole, Wormhole) mediante el software TT-Metal/TT-NN en lugar de sobre GPU convencionales.

El repositorio ocupa 6,7 GB y publica una única carpeta, `bfp8/`, que cuantiza a 8 bits de bloque las matrices lineales del decodificador y conserva las normalizaciones y los embeddings en bf16. La diferencia media de divergencia KL frente a los pesos BF16 originales es de 0,033672 y la coincidencia Top-1 es del 88,99 %, lo que permite trabajar con un modelo de generación de texto en silicio no-NVIDIA con una degradación acotada y medida.

Su relevancia es doble: por un lado, amplía la disponibilidad de modelos en ecosistemas alternativos a CUDA; por otro, aporta un flujo reproducible de cuantización post-entrenamiento específico para bloques Tensix, con licencia MIT y publicación abierta en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de baidu/Unlimited-SVG; la ficha no detalla el tipo de transformer) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos BFP8 (`ttnn.bfloat8_b`) en capas lineales del decodificador; normalizaciones y embeddings en bf16. El repo cita también la rejilla `ttnn.bfloat4_b` como formato de destino del pipeline |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (bf16 de contenedor con matrices cuantizadas en la rejilla bfloat8_b) |
| Tamano del repositorio | 6,7 GB (carpeta `bfp8/` empaquetada: 4,232 GB) |
| Modelo base | baidu/Unlimited-SVG (`b6398465`) |
| Relacion con el modelo base | Cuantizado |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
No hay información sobre la arquitectura interna de baidu/Unlimited-SVG en la tarjeta del modelo: ni número de capas, ni dimensión oculta, ni mecanismo de atención, ni tipo de transformer. Tampoco se documentan datos de entrenamiento, composición de corpus, número de tokens, ni procesos de ajuste (RLHF, DPO, SFT). La tarjeta lo clasifica como tarea de `text-generation`.

En cuanto al proceso técnico, lo relevante es la cuantización post-entrenamiento a formato de bloque de punto flotante. El proyecto tensix-bfp-gptq empaqueta bloques BFP4 y BFP8 en el formato de mosaicos que consume TT-NN. En la carpeta `bfp8/`, solo las matrices lineales del decodificador se almacenan en bfloat8_b; las capas normativas y los embeddings permanecen en bf16 para conservar precisión en operaciones sensibles. La cuantización fue evaluada frente a la referencia BF16: KL media de 0,033672 y Top-1 del 88,99 %.

Advertencia operativa: `tensix-runner` no incluye cargador para este modelo; la ejecución pasa por el stack TT-NN/TT-Metal a través de la guía del Model Zoo.

## Capacidades
- Generación de texto autoregresiva (pipeline declarado: text-generation).
- Ejecución de comandos de descarga selectiva por carpeta (`bfp8/*`), que consume 4,2 GB en lugar de los 6,7 GB del repositorio completo.
- Pesos bit-exactos respecto a la rejilla `ttnn.bfloat8_b`, pensados para cargarse directamente en TT-NN sin requantización.
- Modelo comunitario para el hardware Tensix de Tenstorrent (Blackhole, Wormhole).
- Integración con Hugging Face Transformers en el contenedor de pesos y con el flujo del Model Zoo de Xylolabs.
- Soporte de tool calling, razonamiento multi-paso, visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso
- Inferencia sobre aceleradores Tenstorrent: desplegar un modelo de generación de texto en tarjetas Blackhole o Wormhole usando TT-NN y los pesos BFP8 preempaquetados, evitando GPU NVIDIA y CUDA.
- Evaluación de cuantización BFP8: medir la pérdida de calidad (KL 0,0337 y Top-1 88,99 %) frente a la referencia BF16 en un modelo de generación de texto real y comparar con cuantizaciones propias.
- Pruebas comparativas de hardware: comparar latencia y throughput de este modelo con la versión BF16 sobre el mismo silicio para cuantificar el beneficio de los pesos de 8 bits de bloque.
- Investigación en formatos numéricos: usar la rejilla `ttnn.bfloat8_b` como base para estudios sobre tolerancia a la cuantización en capas lineales del decodificador frente a norm y embeddings.
- Pipelines de generación de texto con descarga acotada: integración en entornos con almacenamiento o ancho de banda limitados, aprovechando la descarga selectiva de `bfp8/` (4,232 GB empaquetados).
- Prototipado de código abierto sobre hardware alternativo: al ser licencia MIT, sirve como base para productos o servicios derivados sin restricciones de redistribución.
- Aplicaciones concretas de negocio (atención al cliente, generación de código, análisis documental): no disponible, porque la tarjeta no documenta ni las capacidades lingüísticas ni la ventana de contexto ni idiomas del modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,033672 |
| Top-1 frente a BF16 | 88,99 % |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, entre otros) ni datos de latencia o throughput.

## Requisitos de hardware
- Aceleradores objetivo: Tenstorrent con núcleos Tensix (Blackhole, Wormhole), mediante TT-Metal y TT-NN. No es un modelo pensado para GPU CUDA.
- Tamaño en disco: 6,7 GB el repositorio completo; 4,232 GB la carpeta `bfp8/` con pesos BFP8 empaquetados.
- VRAM o memoria de dispositivo: no disponible. La tarjeta no publica cifras de memoria necesaria por placa ni por reparto de tiles.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; los pesos están en la rejilla `bfloat8_b` de TT-NN y no se documenta conversión a GGUF ni a CUDA.
- Opciones de despliegue: TT-NN/TT-Metal con el flujo del Model Zoo de Xylolabs y el conversor `tensix-bfp-gptq`; también contenedor compatible con Transformers. Se señala explícitamente que `tensix-runner` no dispone de cargador para este modelo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Unlimited-SVG-Tenstorrent-Tensix | No disponible | No disponible | BFP8 (`ttnn.bfloat8_b`) + bf16 en norm/embeddings | MIT | Hugging Face, 0 descargas, 0 likes |
| baidu/Unlimited-SVG (modelo base) | No disponible | No disponible | Precisión original (no indicada) | No disponible | Hugging Face, como `base_model` de esta ficha |
| Alternativas cuantizadas en GPU (GGUF/GPTQ) | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La única comparación con datos es con el propio modelo base en precisión original: KL media 0,033672 y Top-1 88,99 % frente a BF16. No se dispone de cifras de parámetros, contexto ni rendimiento de baidu/Unlimited-SVG ni de alternativas comparables.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible. No hay información sobre datos de entrenamiento ni evaluación de sesgos.
- Riesgo de alucinación: no disponible para el modelo base; la cuantización introduce una divergencia medible (KL 0,033672) que puede amplificar errores en tareas sensibles.
- Contexto e idiomas: no disponible. La tarjeta no declara ventana de contexto ni idiomas, por lo que no se puede garantizar comportamiento multilingüe ni escenarios de contexto largo.
- Licencia MIT: uso comercial, modificación y redistribución permitidos, con atribución y aviso de copyright. Es la parte más favorable del paquete.
- Dependencia de silicio Tenstorrent: los pesos están adaptados a la rejilla `ttnn.bfloat8_b`; no se documenta cómo portarlos a GPU o CPU ni con qué pérdida adicional.
- Herramienta de ejecución: `tensix-runner` no incluye cargador para este modelo; el despliegue exige TT-NN/TT-Metal o el flujo del Model Zoo.
- Proyecto comunitario: la tarjeta indica que no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Opacidad del modelo base: sin parámetros, contexto ni benchmarks publicados, no es posible dimensionar seriamente el modelo para producción.
- Adopción nula: el repositorio registra 0 descargas y 0 likes, creado el 3 de diciembre de 2026 y actualizado el 26 de diciembre de 2026; no hay señales de validación independiente.
- Dato confuso: la tarjeta menciona tanto `ttnn.bfloat4_b` como `ttnn.bfloat8_b` en la descripción del pipeline, pero solo publica la carpeta `bfp8/`; no hay pesos BFP4 disponibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-Tenstorrent-Tensix
- Modelo base baidu/Unlimited-SVG: https://huggingface.co/baidu/Unlimited-SVG
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-svg-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Recursos gráficos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
