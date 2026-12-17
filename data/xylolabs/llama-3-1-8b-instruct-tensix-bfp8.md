# Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tensix-BFP8 es una exportación cuantizada en formato block floating point (BFP) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs para su ejecución sobre NPUs Tenstorrent Tensix (arquitectura Blackhole y Wormhole). El modelo mantiene la arquitectura transformer decoder-only de 8.000 millones de parámetros del Llama 3.1 original, pero reorganiza los pesos en "tiles" Tensix y los comprime mediante cuantización GPTQ con formatos `bfloat8_b` y `bfloat4_b`, reduciendo el tamaño del checkpoint de ~16 GB en bf16 a 9,535 GB (bfp8) o 7,163 GB (bfp4).

El objetivo es doble: por un lado, habilitar la inferencia de Llama 3.1 8B en hardware Tenstorrent con bajo consumo energético (88-92 W por chip en single-chip, frente a los cientos de vatios de una GPU convencional); por otro, ofrecer una alternativa de despliegue en entornos donde las NPUs Tensix resultan competitivas en eficiencia energética por token. El repositorio incluye dos variantes empaquetadas (`bfp8-packed/` y `bfp4-packed/`) con métricas de divergencia KL frente al modelo original y benchmarks de rendimiento en Blackhole p300c.

Es relevante ahora porque la cuantización BFP específica para aceleradores Tensix es un nicho poco cubierto: la mayoría de checkpoints cuantizados apuntan a GPU (GGUF, AWQ, GPTQ estándar) o a CPU, y este modelo demuestra que un Llama 3.1 8B puede ejecutarse en NPUs con pérdida de calidad medible y documentada (KL de 0,00085 en bfp8 y 0,02282 en bfp4 sobre 16.056 posiciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct), pesos reorganizados en tiles Tensix con cuantización block floating point |
| Parametros totales | ~8.000 millones (heredados del modelo base; no verificado en esta ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base soporta hasta 128K tokens, pero esta ficha no lo confirma para la versión Tensix) |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en tiles Tensix; resto en `bf16` |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (según metadatos del modelo base) |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/` (tile-packed Tensix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atención por grupos (GQA), RoPE y capas MLP con activación SwiGLU. Xylolabs no reentrena el modelo; aplica una cuantización post-entrenamiento basada en GPTQ con formatos block floating point específicos de Tensix, donde cada bloque de pesos comparte un exponente común y se almacena en mantisas de 8 o 4 bits (`bfloat8_b`, `bfloat4_b`). Los pesos se reorganizan en tiles Tensix para que las operaciones matriciales se ejecuten directamente sobre los núcleos Tensix sin reordenamientos en tiempo de ejecución.

La variante `bfp8-packed/` cuantiza atención y MLP a `bfloat8_b` dejando el resto en `bf16`, con una divergencia KL media de 0,00085 sobre 16.056 posiciones (WikiText-2 y Wikipedia en coreano). La variante `bfp4-packed/` baja las capas MLP gate/up a `bfloat4_b`, mantiene atención, MLP down y LM head en `bfloat8_b`, y deja el resto en `bf16`, con KL media de 0,02282. No se documenta en la información disponible si hubo fases de RLHF o DPO adicionales más allá de las del modelo base Instruct.

## Capacidades

- Generación de texto en ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Razonamiento y respuesta a instrucciones, heredados de Llama 3.1 8B Instruct.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas específicamente en la versión Tensix).
- Soporte de tool calling / function calling (heredado del modelo base Instruct).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base, no verificadas en la versión cuantizada).
- Ejecución en NPUs Tenstorrent Tensix mediante el runtime `tensix-runner`.
- Desempaquetado a `bf16` para uso con Transformers mediante `python -m tensix_bfp.packed unpack`.
- No incluye visión, audio ni modo de razonamiento explícito (etiquetas think) más allá de lo que aporta el modelo base.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo está pensado para ejecutarse en NPUs Blackhole o Wormhole con `tensix-runner`, ofreciendo una alternativa de bajo consumo (88-92 W por chip en single-chip) frente a GPU para cargas de generación de texto.
- Inferencia en entornos con restricciones energéticas: con 1,325 J/token en `bfp4-packed` single-chip y 1,568 J/token en `bfp8-packed`, es adecuado para despliegues donde el coste energético por token es un criterio de selección.
- Atención al cliente multi-turno: el modelo base soporta conversaciones multi-turno y ocho idiomas, lo que permite atender usuarios en español, inglés, alemán, francés, italiano, portugués, hindi y tailandés con un único checkpoint.
- Generación de código asistida: el modelo base Instruct soporta tool calling, por lo que puede integrarse en asistentes de programación o pipelines que requieran invocar funciones externas.
- Prototipado de aplicaciones de agentes: la combinación de instrucciones, tool calling y contexto largo del modelo base permite construir agentes de varios pasos, aunque la versión cuantizada a `bfloat4_b` introduce mayor divergencia (KL 0,02282) que conviene validar en tareas sensibles.
- Evaluación de cuantización BFP: el repositorio sirve como referencia para investigadores que quieran medir el impacto de `bfloat8_b` y `bfloat4_b` frente a `bf16` en un Llama 3.1 8B, con métricas KL ya publicadas.
- Investigación en eficiencia de NPUs: los benchmarks multi-chip (TP2, TP4) permiten estudiar escalado de throughput (de 60,67 a 114,31 tok/s en `bfp4-packed`) y su coste energético en configuraciones de 1, 2 y 4 chips.

## Benchmarks y rendimiento

Divergencia KL frente al modelo base (16.056 posiciones, WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamaño (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate/up `bfloat4_b`; atención, MLP down, LM head `bfloat8_b`; resto `bf16` | 7,163 | 0,02282 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,535 | 0,00085 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación plana, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.689 | 60,67 | 57,86 | 91,2 | 1,325 |
| `bfp4-packed/` | 2 (TP2) | 3.630 | 83,80 | 80,26 | 148,3 | 1,420 |
| `bfp4-packed/` | 4 (TP4) | 8.335 | 114,31 | 102,41 | 245,8 | 2,019 |
| `bfp8-packed/` | 1 | 3.153 | 49,35 | 49,31 | 88,7 | 1,568 |
| `bfp8-packed/` | 2 (TP2) | 3.848 | 77,30 | 66,96 | 150,6 | 1,710 |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible; solo se reportan métricas KL y rendimiento en hardware Tensix.

## Requisitos de hardware

- VRAM/NPU: el checkpoint `bfp4-packed/` ocupa 7,163 GB y `bfp8-packed/` 9,535 GB en disco; en ejecución sobre NPUs Tensix el requisito es de memoria del dispositivo, no de VRAM de GPU.
- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole). Los benchmarks se han medido en TT-QuietBox 2 con 1, 2 y 4 chips.
- GPU consumer: no aplica directamente; el modelo está empaquetado para Tensix. Para usar en GPU es necesario desempaquetar a `bf16` con `tensix_bfp.packed unpack` y ejecutar con Transformers, lo que requiere ~16 GB de VRAM en bf16 (estimación basada en el tamaño del repo de 15,6 GB).
- Opciones de despliegue: `tensix-runner` (runtime de Xylolabs, versión `e4361257` o posterior) para NPUs Tensix; Transformers tras desempaquetar a `bf16`.
- Latencia y throughput: en `bfp4-packed/` single-chip, 60,67 tok/s en tg128 d0 y 57,86 tok/s en tg128 d4096; con TP4 sube a 114,31 tok/s en d0. En `bfp8-packed/` single-chip, 49,35 tok/s. El prefill (pp512) va de 3.153 a 8.335 tok/s según configuración.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8 | ~8B | No disponible | BFP8 / BFP4 (tiles Tensix) | Llama 3.1 Community | NPUs Tenstorrent Tensix |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (modelo base) | bf16 | Llama 3.1 Community | GPU / CPU |
| Llama-3.1-8B-Instruct cuantizado en GGUF (p. ej. Q4_K_M) | ~8B | 128K (modelo base) | GGUF 4-8 bits | Llama 3.1 Community | CPU / GPU consumer |
| Llama-3.1-8B-Instruct cuantizado en AWQ/GPTQ estándar | ~8B | 128K (modelo base) | 4-8 bits | Llama 3.1 Community | GPU |

La diferencia principal frente a las alternativas no está en parámetros ni licencia (comparten el modelo base), sino en el formato de cuantización y el hardware objetivo: Tensix-BFP8 está optimizado para NPUs Tenstorrent, mientras que GGUF, AWQ y GPTQ estándar apuntan a CPU o GPU.

## Limitaciones y advertencias

- La cuantización `bfloat4_b` en `bfp4-packed/` introduce una divergencia KL media de 0,02282, notablemente superior a la de `bfp8-packed/` (0,00085); en tareas sensibles a la precisión conviene usar la variante bfp8 o validar el impacto.
- El modelo requiere `tensix-runner` `e4361257` o posterior para ejecutarse en Tensix; versiones anteriores no son compatibles.
- El modelo está empaquetado en tiles Tensix; no es directamente cargable en Transformers sin desempaquetar a `bf16`, lo que anula la ventaja de tamaño.
- La licencia Llama 3.1 Community impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy; es necesario revisar ambos documentos antes de un despliegue en producción.
- El modelo base hereda sesgos y riesgo de alucinación de Llama 3.1 8B Instruct; la cuantización puede amplificarlos en la variante bfp4.
- Los benchmarks publicados se limitan a KL y rendimiento en Blackhole p300c; no hay datos de MMLU, HumanEval ni GSM8K en la información disponible, por lo que la calidad en tareas específicas no está verificada.
- El contexto máximo no está documentado para esta versión; no se debe asumir que mantiene los 128K del modelo base sin verificación.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc., según indica la propia model card.
- El repositorio tiene un tamaño de 15,6 GB porque contiene ambas carpetas empaquetadas; el despliegue real solo necesita una de ellas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: ./BENCHMARKS.md (referenciada en la model card del repositorio)
