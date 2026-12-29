# Xylolabs/Qwen-AgentWorld-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen-AgentWorld-35B-A3B es un modelo de lenguaje de tipo Mezcla de Expertos (MoE) desarrollado por Qwen (Alibaba) que actúa como entorno de simulación para agentes: dado un historial de acciones, predice la respuesta que daría una terminal, un sitio web, un teléfono o una herramienta. Xylolabs publica aquí una exportación cuantizada y empaquetada en mosaicos (`tile-packed`) de ese modelo base, destinada específicamente al silicio Tensix de Tenstorrent mediante su runtime `tensix-runner`.

La pieza clave de esta publicación es la cuantización `bfloat4_b` (formato de coma flotante por bloques, block-floating-point) aplicada con GPTQ a la atención, la capa DeltaNet y los expertos enrutados y compartidos, mientras el resto de pesos se mantiene en `bf16` sobre mosaicos Tensix. El resultado es un repositorio de 21,0 GB que incluye la carpeta `bfp4-packed/` lista para ejecutarse en hardware Blackhole de Tenstorrent.

Es relevante ahora porque demuestra que un modelo MoE de 35B totales (con 3B activos según la nomenclatura A3B) puede desplegarse en un acelerador no-GPU con una degradación mínima: KL media de 0,0376 y top-1 del 90,87 % sobre 16.312 posiciones en inglés y coreano, con 108 tok/s de generación en un único chip Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet (según model card del modelo base); exportación empaquetada en mosaicos Tensix |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` por bloques (GPTQ) en atención, DeltaNet y expertos enrutados y compartidos; `bf16` en el resto |
| Idiomas soportados | No disponible (la evaluación KL/top-1 cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en mosaicos Tensix (`bfp4-packed/`); descompresión a `bf16` para Transformers mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es Qwen-AgentWorld-35B-A3B, un MoE de 35B parámetros totales con 3B activos por token y capas DeltaNet (linear attention) junto a atención estándar, según la información disponible en la model card. La variante de Xylolabs no modifica la arquitectura: reempaqueta los pesos en bloques `bfloat4_b` compatibles con los mosaicos Tensix de Tenstorrent y aplica cuantización GPTQ selectiva a las matrices de atención, DeltaNet y a los expertos (tanto enrutados como compartidos), dejando el resto en `bf16`.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones de decodificación (por ejemplo, decodificación especulativa) más allá del modo de decode trazado que usa el runtime `tensix-runner`. Como referencia de calidad de la cuantización, la model card publica KL media de 0,0376 y top-1 del 90,87 % frente al modelo original sobre 16.312 posiciones en inglés y coreano, la mitad en formato chat.

## Capacidades

- Generación de texto orientada a simulación de entorno: predice la respuesta de una terminal, sitio web, teléfono o herramienta a partir de las acciones previas.
- Simulación de terminal Linux: la propia model card incluye un ejemplo con el comando `ls -la /home/user/project/`.
- Razonamiento multi-paso y soporte para agentes: el modelo está diseñado para encadenarse en bucles de agente (acción → observación simulada → nueva acción).
- Soporte multilingüe: la evaluación KL/top-1 cubre inglés y coreano; el listado completo de idiomas no está disponible.
- Salida en formato chat como opción (la evaluación incluye posiciones en formato chat).
- Capacidades específicas del modelo base (código, matemáticas, tool calling nativo) no se detallan en la información proporcionada para esta variante.

## Casos de uso

- **Entrenamiento y evaluación de agentes en entornos simulados**: el modelo actúa como oráculo de transiciones, permitiendo generar trayectorias sintéticas de agentes sin depender de infraestructura real de terminales, navegadores o APIs. Es adecuado porque su diseño objetivo es precisamente predecir la siguiente observación.
- **Simulación de terminal para agentes de código**: integrar el modelo como el entorno contra el que se evalúa un agente que emite comandos shell, obteniendo salidas plausibles de `ls`, `cat`, `git status`, etc., lo que reduce el riesgo de ejecutar comandos reales durante el desarrollo.
- **Simulación de navegación web para agentes**: predecir el HTML o el estado de una página tras una acción (clic, formulario, scroll), útil para entrenar agentes de automatización web sin tráfico real.
- **Replay y depuración de agentes en producción**: dado el log de acciones de un agente real, usar el modelo para contrastar la observación esperada frente a la real y detectar desviaciones o precondiciones rotas.
- **Investigación sobre el hardware Tensix de Tenstorrent**: este repositorio sirve como referencia para ejecutar modelos MoE cuantizados a `bfloat4_b` en Blackhole/Wormhole con `tensix-runner`, con un chip único a 108 tok/s y 0,49 J/token.
- **Portabilidad de modelos a infraestructura sin GPU**: despliegue en QuietBox 2 u otros equipos con chip Blackhole p300c cuando no se dispone de GPUs NVIDIA y se prioriza eficiencia energética (58,7 W medidos en generación).

## Benchmarks y rendimiento

Calidad de la cuantización frente al modelo base (según la model card):

| Carpeta | Precisión | Tamaño (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | `bfloat4_b` (GPTQ) en atención, DeltaNet y expertos; `bf16` en el resto | 20,991 | 0,0376 | 90,87 |

Rendimiento en hardware Blackhole p300c (QuietBox 2, un chip, `tensix-runner` v0.4.1, `tensix-kernels` v0.4.0, decode trazado, un usuario, mediana de tres ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.960 | 108,0 | 103,6 | 58,7 | 0,49 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta variante. Las cifras de KL y top-1 cubren 16.312 posiciones en inglés y coreano, la mitad en formato chat.

## Requisitos de hardware

- **Hardware objetivo**: chip Tenstorrent Blackhole p300c (por ejemplo, QuietBox 2 con un solo chip); la model card menciona también la familia Wormhole en las marcas registradas, pero las mediciones publicadas corresponden a Blackhole p300c.
- **VRAM equivalente**: no disponible en el sentido de memoria GPU; el paquete `bfp4-packed/` ocupa 20,991 GB en disco y necesita un directorio de caché de expertos de unos 20 GB libres (`TENSIX_MOE_CACHE_DIR`), uno por modelo.
- **¿Cabe en GPU de consumo?**: este repositorio está empaquetado para Tensix y no se describe despliegue en GPU; el modelo base en `bf16` (35B) requeriría aproximadamente 70 GB de pesos, por lo que no cabe en una GPU de consumo de 24 GB sin cuantización adicional. No se detallan opciones de cuantización GGUF en la información disponible.
- **Tiempo de arranque**: cada primer arranque reempaqueta los pesos de expertos durante unos 11 minutos; con `TENSIX_MOE_CACHE_DIR` configurado, los arranques posteriores tardan alrededor de medio minuto.
- **Opciones de despliegue**: `tensix-runner` v0.4.1 o posterior, `tensix-kernels` v0.4.0, y descomposición a `bf16` para Transformers con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`. No se describen despliegues con vLLM, llama.cpp, Ollama ni TGI.
- **Rendimiento medido**: 1.960 tok/s en prefill (pp512) y 103,6-108,0 tok/s en generación según profundidad de contexto (d4096 y d0), con 58,7 W y 0,49 J/token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen-AgentWorld-35B-A3B-Tenstorrent-Tensix (esta ficha) | 35B totales / 3B activos | No disponible | KL 0,0376 y top-1 90,87 % vs base; 108 tok/s tg128 d0 en 1 chip Blackhole p300c | Apache 2.0 | Hugging Face, `tensix-runner` v0.4.1+ |
| Qwen/Qwen-AgentWorld-35B-A3B (modelo base) | 35B totales / 3B activos | No disponible | No disponible en esta información | Apache 2.0 (según el repositorio derivado) | Hugging Face |
| Otras alternativas MoE de ~35B | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye modelos comparables adicionales con datos verificables; la única comparación directa es con el modelo base, cuyas métricas de calidad se usan como referencia para medir la degradación introducida por `bfloat4_b`.

## Limitaciones y advertencias

- **Alcance de la evaluación de calidad**: los valores de KL (0,0376) y top-1 (90,87 %) se miden sobre 16.312 posiciones en inglés y coreano, la mitad en chat; no hay datos de degradación en otros idiomas, dominios de código o entornos fuera de esos formatos.
- **Riesgo de alucinación**: al ser un modelo cuyo objetivo es predecir resultados de entornos, puede generar salidas de terminal o de herramientas plausibles pero incorrectas; no debe usarse como oráculo sin verificación en producción.
- **Sesgos**: no se publican análisis de sesgos en la información disponible, ni del modelo base ni de la cuantización.
- **Limitaciones de contexto e idioma**: la longitud de contexto no está documentada en esta variante; la lista completa de idiomas no está disponible.
- **Restricciones de licencia**: Apache 2.0, heredada del modelo base; los cambios de la cuantización se listan en `NOTICE`. Se permite uso comercial bajo los términos de esa licencia.
- **Dependencia de hardware y versión**: el paquete `bfp4-packed/` está atado a Tensix; requiere `tensix-runner` v0.4.1 o posterior y `tensix-kernels` v0.4.0, y el primer arranque implica ~11 minutos de empaquetado de expertos.
- **Marca y afiliación**: proyecto comunitario independiente, sin afiliación, respaldo ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- **Sin datos de benchmarks estándar**: no hay MMLU, HumanEval ni GSM8K publicados para esta variante en la información disponible.
- **Formato para Transformers**: para usar con la librería Transformers es necesario desempaquetar a `bf16`, lo que multiplica el espacio en disco respecto a los 20,991 GB del paquete `bfp4-packed/` y no cuenta con cuantizaciones GGUF documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen-AgentWorld-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks (referenciada en la model card): `./BENCHMARKS.md` dentro del repositorio del modelo
