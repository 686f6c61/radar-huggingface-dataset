# Xylolabs/Qwen-AgentWorld-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen-AgentWorld-35B-A3B-Tenstorrent-Tensix es una exportación cuantizada del modelo base Qwen/Qwen-AgentWorld-35B-A3B, publicada por Xylolabs (proyecto comunitario independiente) en formato específico para el acelerador Tensix de Tenstorrent. El modelo está diseñado para actuar como entorno de un agente: dados los comandos o acciones ejecutadas hasta el momento, predice la respuesta que devolvería una terminal, un sitio web, un teléfono o una herramienta, lo que permite simular entornos interactivos para evaluar y entrenar agentes.

La versión publicada utiliza cuantización de bloques en coma flotante (block-floating-point) con formato `bfloat4_b` y `bfloat8_b`, empaquetada en tiles compatibles con `tt-metal`/`ttnn` y se ejecuta mediante `tensix-runner` (v0.5.0 o superior) sobre chips Blackhole p300c en placas QuietBox 2. El repositorio ocupa 56,8 GB e incluye dos carpetas (`bfp8-packed/` y `bfp4-packed/`) con distinto compromiso de tamaño, fidelidad y número de chips.

Es relevante porque demuestra la viabilidad de ejecutar un modelo MoE de 35B parámetros totales con un subconjunto activo reducido sobre hardware no-GPU de Tenstorrent, con tasas de decodificación superiores a 100 tok/s por usuario y un consumo energético de 0,49 a 0,93 J/token, métricas competitivas frente a GPUs en la misma clase de servicio. La licencia Apache 2.0 facilita su uso comercial e integración en infraestructuras de cómputo alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen-AgentWorld-35B-A3B; mezcla de expertos según la nomenclatura A3B, estructura interna no detallada en la model card) |
| Parametros totales | 35B (estimado de la nomenclatura del modelo base) |
| Parametros activos | 3B (estimado de la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: `bfloat8_b` (mayoría de pesos) y `bfloat4_b` con GPTQ (para el paquete BFP4); el resto en `bf16`; tiles Tensix empaquetados |
| Idiomas soportados | No disponibles (los benchmarks documentan posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/`; alternativa descomprimida a bf16 para Transformers |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura del modelo base Qwen-AgentWorld-35B-A3B en la model card: no se especifica si se trata de un transformer Mixture-of-Experts clásico o de una arquitectura híbrida con capas DeltaNet (la model card menciona explícitamente "DeltaNet" entre los módulos cuantizados junto con atención y expertos enrutados y compartidos, lo que sugiere una arquitectura híbrida o con mecanismos de atención eficiente). Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni el pipeline de alineamiento (RLHF, DPO).

Las innovaciones técnicas destacables son a nivel de cuantización y formato: Xylolabs emplea cuantización block-floating-point (BFP), que preserva el campo de exponente por bloque reduciendo la pérdida frente a cuantización uniforme, combinada con GPTQ para `bfloat4_b`. La exportación empaqueta los tensores en tiles Tensix y define dos variantes con distinta precisión y número de chips, con métricas declaradas de fidelidad: BFP8 alcanza un KL medio de 0,0038 y top-1 del 96,98 % sobre 16.312 posiciones (mitad en formato chat), mientras que BFP4 obtiene un KL de 0,0376 y top-1 del 90,87 %.

## Capacidades

- Generación de texto orientada a simulación de entorno: predice salidas de terminal, sitios web, teléfonos y respuestas de herramientas.
- Modelado de entornos interactivos para agentes (multi-turno, razonamiento de varios pasos a través de entornos simulados).
- Soporte de formatos conversacionales (parte de la evaluación se realiza en formato chat).
- Capacidad multilingüe limitada a inglés y coreano según la información de evaluación disponible; otros idiomas no disponibles.
- No se documentan capacidades de visión, audio ni tool calling explícito en la model card; el caso de uso principal es la simulación de acciones de herramientas, no el uso directo de APIs externas.
- Capacidad de razonamiento y código indirecta: al predecir salidas de terminal y respuestas de herramientas, modela comportamiento de shells y resultados de comandos.

## Casos de uso

- Simulación de terminales para entrenamiento de agentes: el modelo recibe una secuencia de comandos y devuelve una salida simulada coherente (`ls -la`, edición de ficheros, salida de scripts), permitiendo construir bucles de RL o evaluación sin un sandbox real y acelerando la generación de trayectorias sintéticas.
- Entornos web sintéticos: dados los clics o formularios rellenados por un agente, el modelo predice el HTML o la respuesta de la página, útil para entrenar agentes de navegación web que interactúan con miles de páginas generadas en paralelo.
- Simulación de APIs y herramientas (tool-environment): al predecir respuestas de herramientas a partir de las llamadas, se puede evaluar la planificación multi-paso de agentes en pipelines de herramientas sin depender de servicios externos.
- Evaluación de agentes en producción offline: como simulador de entorno reproducible, permite regresiones controladas de agentes de código antes de pasar a pruebas con sandbox real, reduciendo costes de infraestructura.
- Investigación de planificación jerárquica: investigadores que estudian agentes con memoria y razonamiento de varios pasos pueden usar este simulador para generar recompensas de entorno sin necesidad de GPUs al ejecutarse en Blackhole p300c con >100 tok/s.
- Agentes de automatización de escritorio o móvil: la model card menciona explícitamente que puede simular teléfonos, útil para entrenar agentes que manejan interfaces móviles mediante trayectorias generadas.
- Despliegue en servidores de bajo consumo energético: al ejecutarse sobre Blackhole con 0,49 J/token en BFP4, encaja en entornos de cómputo donde el coste energético es crítico y la latencia de ~100 tok/s por usuario es suficiente para tareas de simulación por lotes.

## Benchmarks y rendimiento

| Metrica | BFP8 (`bfp8-packed/`) | BFP4 (`bfp4-packed/`) |
|---|---:|---:|
| Tamano (GB) | 37,814 | 20,991 |
| KL medio | 0,0038 | 0,0376 |
| Top-1 (%) | 96,98 | 90,87 |
| Confianza de evaluacion | 16.312 posiciones (ingles y coreano, mitad chat) | igual |

| Metrica (Blackhole p300c, QuietBox 2, 29/12/2026) | BFP4, 1 chip | BFP8, 2 chips |
|---|---:|---:|
| pp512 (tok/s) | 1.960 | 2.233 |
| tg128 d0 (tok/s) | 108,0 | 102,9 |
| tg128 d4096 (tok/s) | 103,6 | 101,3 |
| Consumo (W) | 58,7 | 105,9 |
| Energia (J/token) | 0,49 | 0,93 |
| Fuente de potencia | 512 tokens nuevos a 119,2 tok/s (1 chip) y 114,2 tok/s (2 chips) | igual |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM/espacio de carpeta: BFP8 pesa 37,814 GB y BFP4 20,991 GB; el repositorio completo ocupa 56,8 GB.
- GPU recomendadas: no disponibles para este formato; la inferencia documentada es exclusivamente sobre aceleradores Tenstorrent, no sobre GPU.
- Hardware Tenstorrent: Blackhole p300c (placa QuietBox 2). BFP4 funciona con 1 chip; BFP8 requiere 2 chips (`--chips 2`). No se documentan requisitos para Wormhole.
- Cabe en GPU consumer: no disponible; los tensores están empaquetados en tiles Tensix y no son directamente cargables en GPU sin descomprimir a bf16 (requiere herramienta `tensix_bfp.packed unpack`).
- Opciones de despliegue: `tensix-runner` v0.5.0+ con `tensix-kernels` v0.5.0; también disponible en oTensix con el nombre corto `qwen-agentworld:35b-a3b` y la opción `--kernels`; conversión a bf16 para Transformers mediante `python -m tensix_bfp.packed unpack` del repo `tensix-bfp-gptq`.
- Latencia y throughput: en Blackhole p300c, decodificación mediana trazada de un usuario a d0: 108,0 tok/s (BFP4, 1 chip) y 102,9 tok/s (BFP8, 2 chips); a d4096: 103,6 y 101,3 tok/s respectivamente; prefill pp512 de 1.960 y 2.233 tok/s. El primer arranque compila kernels y tarda más; en cargas posteriores BFP4 tarda unos 2,5 minutos y BFP8 unos 1,5 minutos (punteo informado en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad/fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-AgentWorld-35B-A3B (base) | 35B (3B activos aprox.) | no disponible | referencia | no indicada | Hugging Face (Qwen) |
| Xylolabs BFP8 | 35B (3B activos aprox.) | no disponible | KL 0,0038, top-1 96,98 % | Apache 2.0 | Blackhole p300c, 2 chips |
| Xylolabs BFP4 | 35B (3B activos aprox.) | no disponible | KL 0,0376, top-1 90,87 % | Apache 2.0 | Blackhole p300c, 1 chip |
| Otros modelos de simulacion de entorno | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables de la misma tarea (simulacion de entorno de agentes) con los que comparar métricas de calidad. La principal comparativa interna es entre BFP4 y BFP8: BFP8 ofrece ~6 puntos porcentuales más de top-1 y un KL ~10 veces menor, a cambio de casi el doble de tamaño y de requerir dos chips, mientras que BFP4 ofrece 0,49 J/token frente a 0,93 J/token.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; al ser una cuantización del modelo base, hereda los sesgos de este, que no se detallan.
- Alucinación: el modelo simula entornos, por lo que puede generar salidas plausibles pero incorrectas para comandos o páginas reales; no se ha validado contra oráculos reales en la información disponible.
- Contexto: la longitud de ventana no se especifica; los benchmarks usan profundidades de hasta 4096 tokens para d4096, pero el máximo no está publicado.
- Idiomas: los benchmarks solo cubren inglés y coreano; el resto de idiomas no está certificado.
- Restricciones de uso: Apache 2.0 en la model card y en el modelo base; no se documentan restricciones adicionales.
- Compatibilidad: los pesos solo son utilizables en formato Tensix; para GPU/CPU es necesario descomprimir a bf16 con `tensix_bfp.packed unpack`, con el coste de perder la ventaja de tamaño y precisión.
- Requisitos de software: `tensix-runner` v0.5.0 o superior y `tensix-kernels` v0.5.0; la primera ejecución compila kernels y es lenta.
- Descargas y adopción: 0 descargas y 1 "like" en el momento de la consulta; el proyecto se declara independiente y no está afiliado ni respaldado por Tenstorrent Inc.
- Marcas: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; la model card lo hace constar expresamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen-AgentWorld-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen-agentworld-35b-a3b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels (rama v0.5.0): https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (herramienta de desempaquetado): https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Fichero de benchmarks citado en la card: `/Xylolabs/Qwen-AgentWorld-35B-A3B-Tenstorrent-Tensix/BENCHMARKS.md`
- Licencia y avisos: `LICENSE` y `NOTICE` en el repositorio
