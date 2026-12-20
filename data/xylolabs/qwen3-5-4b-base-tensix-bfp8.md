# Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8

## Resumen

Qwen3.5-4B-Base-Tensix-BFP8 es una version cuantizada del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (arquitecturas Blackhole y Wormhole). El modelo original es un transformer causal multimodal con arquitectura hibrida que combina Gated Delta Networks con Mixture-of-Experts disperso, disenado por Qwen (Alibaba) como base para fine-tuning, aprendizaje en contexto e investigacion.

La relevancia de esta ficha radica en que el paquete redistribuye los pesos en formatos de coma flotante por bloques propios del hardware Tensix (`bfloat4_b` y `bfloat8_b`), empaquetados en dos carpetas separadas. Esto permite ejecutar un modelo de 4B parametros sobre TT-QuietBox 2 (Blackhole p300c) con un consumo medido de entre 72 W y 228 W segun el numero de chips y el formato, algo que no es posible con los pesos BF16 originales en ese hardware.

El proyecto es una iniciativa comunitaria independiente, sin afiliacion con Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal hibrido: Gated Delta Networks + Mixture-of-Experts disperso |
| Parametros totales | 4B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4), `bfloat8_b` (BFP8), BF16 y FP32 para tensores residuales |
| Idiomas soportados | 201 idiomas y dialectos segun el modelo base; el paquete de evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Tamano del repo | 9.3 GB |
| Tamano empaquetado | 5.476 GB (`bfp4-packed/`), 7.258 GB (`bfp8-packed/`) |
| Libreria | transformers (pesos base); tensix-runner para ejecucion en Tensix |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura hibrida que combina Gated Delta Networks (un mecanismo de atencion lineal recurrente) con capas de Mixture-of-Experts disperso. Segun la documentacion del modelo base, esta combinacion busca alto throughput de inferencia con latencia y coste reducidos. Qwen3.5 introduce ademas fusion temprana de tokens multimodales (vision-lenguaje unificada), entrenamiento con RL escalado a entornos de millones de agentes y cobertura de 201 idiomas y dialectos.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card del modelo base indica que los pesos publicados son de pre-entrenamiento ("pre-trained only"), pensados para fine-tuning y experimentos de investigacion, no para interaccion directa. Los tokens de control (por ejemplo, los delimitadores de turno de chat) fueron entrenados para permitir PEFT estilo LoRA con la plantilla oficial, evitando reentrenar embeddings.

La contribucion especifica de esta ficha es la cuantizacion a coma flotante por bloques para Tensix. En `bfp4-packed/`, las capas de atencion, MLP y DeltaNet (excepto los parametros `a`/`b`) usan `bfloat4_b`, los parametros `a`/`b` de DeltaNet usan `bfloat8_b` y el resto de tensores permanecen en BF16/FP32. En `bfp8-packed/`, atencion, DeltaNet y MLP usan `bfloat8_b` y el resto queda en BF16/FP32. La divergencia KL media frente a BF16 es de 0.03398 para el formato 4 bits y de 0.00072 para el formato 8 bits, medida sobre 8.188 posiciones de texto plano en ingles y coreano. La decodificacion voraz coincide con Transformers en 32/32 casos para TP2/TP4 y 1 chip en `bfp4-packed`, y en 31+1/32 para 1 chip en `bfp8-packed`, con un PCC minimo por capa de 0.999962 o superior.

## Capacidades

- Generacion de texto autoregresiva en modo base (sin ajuste conversacional).
- Procesamiento multimodal de imagen y texto, dado el pipeline `image-text-to-text` y la fusion temprana de tokens multimodales del modelo base.
- Razonamiento, generacion de codigo y matematicas segun las capacidades declaradas del modelo base Qwen3.5.
- Capacidades de agente y razonamiento multi-paso, respaldadas por el entrenamiento con RL en entornos multi-agente del modelo base.
- Soporte multilingue amplio: 201 idiomas y dialectos declarados en el modelo base.
- Compatibilidad con plantillas de chat y tokens de control para PEFT/LoRA eficiente.
- Ejecucion en aceleradores Tenstorrent Tensix mediante `tensix-runner`, con soporte de tensor paralelo TP2 y TP4 sobre `FABRIC_1D_RING`.
- Desempaquetado de tiles a BF16 mediante `python -m tensix_bfp.packed unpack` para uso fuera de Tensix.
- No se documenta soporte de tool calling ni de modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Fine-tuning especifico de dominio sobre Qwen3.5-4B-Base: el modelo se publica como checkpoint base pre-entrenado, por lo que es adecuado como punto de partida para ajuste supervisado o LoRA en tareas verticales, aprovechando los tokens de control ya entrenados para PEFT.
- Despliegue en hardware Tenstorrent para inferencia de bajo consumo: con `bfp4-packed/` en un solo chip Blackhole p300c se miden 70,47 tokens/s en tg128 con 72,5 W, lo que encaja en escenarios de borde o centros de datos con restricciones termicas y electricas.
- Servicio de chat multimodal de baja latencia: el pipeline image-text-to-text y la fusion temprana de vision permiten atender consultas sobre imagenes acompanadas de texto en un unico modelo, sin pipeline separado de vision.
- Evaluacion comparativa de cuantizacion por bloques: los datos de divergencia KL (0.03398 frente a 0.00072) permiten a investigadores medir el impacto de BFP4 frente a BFP8 en tareas de texto en ingles y coreano.
- Razonamiento multi-paso en entornos de agentes: el modelo base fue entrenado con RL en entornos de millones de agentes, por lo que sirve como base para prototipos de orquestacion de agentes con llamadas encadenadas.
- Generacion de codigo asistida en pipelines de desarrollo: el modelo base declara paridad con Qwen3 en tareas de codigo y agentes, y puede integrarse en flujos de autocompletado o revision siempre que se ajuste antes con datos del repositorio.
- Investigacion en atencion lineal y Delta Networks: la arquitectura hibrida con Gated Delta Networks permite estudiar el comportamiento de mecanismos recurrentes frente a atencion completa en modelos de 4B.
- Despliegue en configuraciones multi-chip: con TP4 en `bfp4-packed/` se alcanzan 159,89 tokens/s en tg128 y 177,85 tokens/s en regimen estable, util para servir varios usuarios concurrentes sobre TT-QuietBox 2.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 |
| `bfp4-packed/` | 2 | 3.908,79 | 116,80 | 115,53 | 127,38 | 117,2 | 0,920 |
| `bfp4-packed/` | 4 | 5.439,18 | 159,89 | 155,81 | 177,85 | 212,4 | 1,194 |
| `bfp8-packed/` | 1 | 3.022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 |
| `bfp8-packed/` | 2 | 4.787,49 | 100,29 | 98,40 | 109,26 | 128,1 | 1,173 |
| `bfp8-packed/` | 4 | 4.614,22 | 139,96 | 135,85 | 153,21 | 227,9 | 1,488 |

Fidelidad frente a BF16:

| Metrica | `bfp4-packed/` | `bfp8-packed/` |
|---|---:|---:|
| KL media a BF16 (8.188 posiciones, ingles y coreano) | 0,03398 | 0,00072 |
| Coincidencia de decodificacion voraz (TP2/TP4 y 1 chip) | 32/32 | 31+1/32 en 1 chip |
| PCC minimo por capa | >= 0,999962 | >= 0,999962 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia nativa en aceleradores Tenstorrent Tensix: Blackhole p300c (TT-QuietBox 2) con 1, 2 o 4 chips; la model card cita tambien Wormhole como arquitectura Tensix soportada.
- VRAM equivalente en GPU no aplica: los pesos estan empaquetados en tiles Tensix y requieren `tensix-runner` o el desempaquetado previo a BF16 con `python -m tensix_bfp.packed unpack`.
- Tamano en disco: 5,476 GB (`bfp4-packed/`) y 7,258 GB (`bfp8-packed/`); el repositorio completo ocupa 9,3 GB.
- Consumo medido en Blackhole p300c: 72,5 W con 1 chip en `bfp4-packed/`, hasta 227,9 W con 4 chips en `bfp8-packed/`.
- Eficiencia energetica: 0,764 J/token con 1 chip en `bfp4-packed/`, frente a 1,488 J/token con 4 chips en `bfp8-packed/`.
- Opciones de despliegue: `tensix-runner` (revision `ce67aea` o posterior), con soporte de TP2 y TP4 sobre `FABRIC_1D_RING`; para el modelo base sin cuantizar, Hugging Face Transformers, vLLM y SGLang segun la model card de Qwen.
- No hay datos de latencia o throughput en GPU consumer (RTX 4090, etc.) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8 | 4B (sin verificar) | no disponible | 70,47-159,89 tok/s en tg128 sobre Blackhole; KL 0,03398 (BFP4) y 0,00072 (BFP8) | Apache 2.0 | Hugging Face, formato Tensix |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | Modelo base de referencia; paridad con Qwen3 en razonamiento, codigo y agentes | Apache 2.0 | Hugging Face, safetensors BF16 |
| Qwen3-VL (familia) | no disponible | no disponible | Superado por Qwen3.5 en benchmarks de razonamiento, codigo, agentes y comprension visual segun Qwen | no disponible | Hugging Face |

La comparativa se limita a lo declarado en la model card: Qwen3.5 afirma paridad con Qwen3 y superioridad sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual. No se dispone de comparativas con otras cuantizaciones (GPTQ, AWQ, GGUF) para este modelo concreto.

## Limitaciones y advertencias

- Modelo base pre-entrenado: no esta ajustado para interaccion directa; requiere fine-tuning o plantilla de chat adecuada antes de usarse en produccion.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03398 frente a BF16, aproximadamente 47 veces mayor que la de BFP8 (0,00072); en tareas sensibles a precision conviene validar con BFP8 o BF16.
- La evaluacion de fidelidad cubre solo 8.188 posiciones de texto plano en ingles y coreano; no hay datos de fidelidad en otros idiomas, codigo o vision.
- El recuento de parametros de 4B procede de la denominacion del modelo y no esta verificado; no debe inferirse VRAM a partir de el.
- Los pesos estan empaquetados en formato Tensix (`bfloat4_b`/`bfloat8_b`) y no son directamente cargables por Transformers, vLLM o SGLang sin desempaquetado previo a BF16.
- El proyecto es comunitario e independiente, sin afiliacion, respaldo ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo base sin ajuste conversacional, la tendencia a generar contenido plausible pero incorrecto es mayor que en modelos instruidos.
- No se documentan sesgos conocidos, restricciones de contexto ni limites de idioma especificos mas alla de la cobertura declarada de 201 idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base declara explicitamente que sus casos de uso previstos son fine-tuning, aprendizaje en contexto e investigacion, no interaccion directa.
- Las cifras de rendimiento se midieron con MTP desactivado, batch 1 y decodificacion voraz; el throughput con muestreo, lotes mayores o MTP activado no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
