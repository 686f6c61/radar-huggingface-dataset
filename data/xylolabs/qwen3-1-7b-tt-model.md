# Xylolabs/Qwen3-1.7B-tt-model

## Resumen

Qwen3-1.7B-tt-model es un paquete de despliegue publicado por Xylolabs que adapta el modelo Qwen3-1.7B de Alibaba (familia Qwen3) para su ejecución en aceleradores Tenstorrent Blackhole. No se trata de un modelo nuevo, sino de un bundle de pesos cuantizados en formato bfp8 (bloque de punto flotante de 8 bits, nativo de la arquitectura Tensix) acompañado de los scripts y la configuración necesarios para servirlo como servidor de chat de texto sobre un único chip Blackhole.

El interés práctico reside en que permite ejecutar un transformer de 1.700 millones de parámetros en hardware de inferencia alternativo a GPU (Blackhole p150 y p300c, cajas TT-QuietBox 2) con un rendimiento medido de 162,8 tokens/s en decodificación trazada y 11.003 tokens/s en prefill, con un consumo medio de 63 W. Todo ello bajo licencia Apache-2.0 y con una interfaz compatible con el gestor tt-model.

El bundle se apoya en el checkpoint cuantizado publicado por el mismo autor en el repositorio Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix, y en los proyectos tensix-runner y tensix-kernels, con dependencias fijadas a TT-NN 0.83.0 y SFPI 7.96.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ejecutado en acelerador Tenstorrent Blackhole con kernel Tensix |
| Parametros totales | 1.700 millones (heredados de Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3 soporta ventanas mayores, pero la model card no lo explicita para este bundle) |
| Tipos de cuantizacion | bfp8 (bloque de punto flotante de 8 bits, formato nativo Tenstorrent); pesos empaquetados en `bfp8-packed/` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | bfp8-packed (formato específico de Tenstorrent); el checkpoint incluye tokenizer y plantilla de chat |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros de la familia Qwen3 de Alibaba. Xylolabs no entrena el modelo: lo adapta cuantizando sus pesos a bfp8 (bloque de punto flotante de 8 bits, formato nativo de la arquitectura Tensix de Tenstorrent) y empaquetándolos para su carga desde el bundle. La ejecución se delega a tensix-runner y tensix-kernels (versión v0.4.0), con TT-NN 0.83.0 y SFPI 7.96.0 como dependencias.

El bundle incluye una plantilla de chat que permite al cliente enviar mensajes en texto plano, y soporta el modo de razonamiento de Qwen3 mediante la clave chat_template_kwargs con enable_thinking=true en la petición. Por defecto el razonamiento está desactivado. La model card no detalla la composición del dataset de entrenamiento original ni si hubo RLHF o DPO; esos datos son responsabilidad del modelo base Qwen3-1.7B.

## Capacidades

- Generación de texto en formato chat multi-turno, servido como API HTTP mediante tt-model serve.
- Modo de razonamiento (thinking) activable por petición mediante la clave enable_thinking; desactivado por defecto.
- Aritmética básica y razonamiento simbólico de nivel 1.7B (la model card incluye un ejemplo de comprobación con "What is 17 * 24?").
- Servido sobre un único chip Blackhole con el servidor de chat integrado de tt-model-manager.
- Interoperabilidad con las herramientas de gestión de catálogo tt-model (tt-model pull, tt-model serve, tt-model check, tt-model-manager).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada para este bundle.

## Casos de uso

- Despliegue de un servidor de chat de baja potencia en un Blackhole p150 o p300c: el bundle sirve texto vía tt-model con 63 W medios, útil en entornos con restricción eléctrica o enfriamiento limitado.
- Sustitución de GPU para inferencia de frontera: empresas que quieran evaluar hardware Tenstorrent como alternativa a GPU en tareas de generación de texto y atención conversacional.
- Prototipado de agentes ligeros: la plantilla de chat y el modo thinking permiten construir asistentes de un solo nivel de razonamiento sobre el servidor local expuesto en el puerto 20000.
- Validación de pipelines de cuantización bfp8: útil para quien quiera comparar calidad y rendimiento de un mismo modelo en bfp8 frente a fp16/int8 en otras plataformas.
- Educación e investigación en aceleradores: el stack completo (tensix-runner, tensix-kernels, TT-NN) es reproducible y permite estudiar la ejecución de un transformer sobre Tensix.
- Servicio interno de bajo volumen: 162,8 tokens/s en decodificación y 11.003 tokens/s en prefill para un único usuario son suficientes para uso interactivo interno, aunque no para alta concurrencia.
- Benchmarking de rendimiento de Tenstorrent: la model card publica métricas pormenorizadas (trazas de decodificación, consumo por token) que permiten comparar con GPU en condiciones equivalentes.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de velocidad:

| Métrica | Valor (mediana, rango entre paréntesis) |
|---|---|
| Prefill, 512 tokens | 11.003 tok/s (10.820 – 11.018) |
| Decode, 128 tokens desde inicio | 162,8 tok/s (162,1 – 162,8) |
| Decode, 128 tokens tras 4.096 tokens | 130,0 tok/s (129,6 – 130,1) |
| Consumo medio | 63 W durante 512 tokens de decode |
| Energía por token | 0,36 J/token |

Medido el 2026-12-28 sobre un chip Blackhole p300c de un TT-QuietBox 2 con límite de 180 W, tensix-runner y tensix-kernels v0.4.0, TT-NN 0.83.0, un usuario, decode trazado y CPU boost desactivado. Mediana de tres ejecuciones sobre tres textos en prosa.

## Requisitos de hardware

- Hardwares compatibles: chip Tenstorrent Blackhole p150 y p300c, cajas TT-QuietBox 2.
- Sistema operativo: Linux x86-64.
- Dependencias de software: TT-NN 0.83.0, SFPI 7.96.0, tensix-runner y tensix-kernels v0.4.0 (commit fijado en install.sh).
- No cabe en GPU de consumo: el bundle está diseñado explícitamente para Tenstorrent; no se distribuyen pesos GGUF ni safetensors de este repo para GPU convencional.
- Opciones de despliegue: tt-model-manager (tt-model pull, tt-model serve, tt-model check) es el único camino documentado.
- Latencia y throughput: los indicados en la sección de benchmarks (162,8 tok/s en decodificación, 11.003 tok/s en prefill, 0,36 J/token).
- Concurrencia: las mediciones son con un único usuario; no hay datos de batching ni de múltiples usuarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-tt-model (este bundle) | 1.700 M | No disponible | bfp8-packed / Tenstorrent Blackhole | Apache-2.0 | Hugging Face, vía tt-model |
| Qwen/Qwen3-1.7B (modelo base) | 1.700 M | El del modelo base Qwen3 | safetensors / GPU, CPU | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix | 1.700 M | No disponible | bfp8-packed / Tenstorrent | Apache-2.0 | Hugging Face |

La comparativa frente a alternativas de la misma categoría (modelos de ~1,7B) no está disponible en la información proporcionada más allá del propio modelo base.

## Limitaciones y advertencias

- Es un bundle de despliegue, no un modelo nuevo: sus sesgos y calidad de generación son los del Qwen3-1.7B original, no reentrenado.
- Riesgo de alucinación propio de un modelo de 1,7B: es adecuado para tareas acotadas, pero no para razonamiento complejo o generación factual sensible sin verificación.
- Restricción de hardware importante: solo funciona en Blackhole; no hay pesos GGUF ni safetensors publicados en este repositorio para ejecutar en GPU o CPU.
- La ventana de contexto no está documentada en la model card para este bundle; la medición de decode a 4.096 tokens sugiere que al menos ese horizonte funciona en el chip, pero no confirma el máximo.
- Las mediciones de velocidad son de un único usuario y de un único chip; no hay datos de throughput con lotes ni de latencia bajo concurrencia.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3-1.7B.
- Proyecto comunitario independiente de Tenstorrent Inc.: las marcas Tenstorrent, Tensix, Blackhole y Wormhole se usan como referencias y no implican afiliación ni respaldo.
- La fecha de actualización (2026-12-28) es la del bundle; el modelo base Qwen3-1.7B es de 2025, por lo que puede estar desactualizado frente a modelos más recientes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint cuantizado bfp8: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix/tree/4d6f8cd2b813f8089ac8fafd140822ba0315c554/bfp8-packed
- Model Zoo (guía de ejecución): https://modelzoo.xylolabs.com/m/qwen3-1.7b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Assets de marca: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
