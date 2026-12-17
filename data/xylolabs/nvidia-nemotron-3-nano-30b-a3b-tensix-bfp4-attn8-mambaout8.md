# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8

## Resumen

Exportación cuantizada en block-floating-point del modelo NVIDIA Nemotron-3-Nano-30B-A3B (BF16) para hardware Tenstorrent Tensix, publicada por Xylolabs. Se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., que adapta el modelo base de NVIDIA a la pila de software `tt-metal`/`ttnn`/`tt-forge` mediante formatos numéricos propietarios del acelerador Tensix: `bfloat4_b` y `bfloat8_b`.

El modelo base es un transformer MoE de 30B parámetros totales con 3B activos (de ahí el sufijo "A3B"), orientado a generación de texto en seis idiomas (inglés, español, francés, alemán, japonés e italiano). La versión de Xylolabs aplica cuantización selectiva: los pesos de entrada de Mamba-2 y los expertos (routed y shared) en `bfloat4_b`, la atención y las salidas de Mamba-2 en `bfloat8_b`, y el resto en `bf16`/`fp32`. El paquete empaquetado ocupa 19,006 GB.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos MoE de 30B en aceleradores Tenstorrent Blackhole p300c con un consumo medido de 61,8 W a 132,84 tok/s en batch 1, con una divergencia KL media de 0,0543 frente al modelo BF16 en 8.188 posiciones de texto inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Mamba-2 y atención (base: NVIDIA Nemotron-3-Nano-30B-A3B) |
| Parametros totales | 30B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (Mamba-2 in, expertos routed y shared up/down), `bfloat8_b` (atención y Mamba-2 out), `bf16`/`fp32` (resto) |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (empaquetado en `bfp4-packed/`), formatos Tensix BFP |

## Arquitectura y entrenamiento

El modelo base NVIDIA Nemotron-3-Nano-30B-A3B combina bloques de atención con capas Mamba-2 (arquitectura de espacio de estados) y una estructura de mezcla de expertos con 30B parámetros totales y 3B activos por token. La model card de la exportación no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base de NVIDIA y no se reproducen aquí.

La innovación técnica de esta ficha es la cuantización block-floating-point específica para Tenstorrent Tensix: los tensores se almacenan en formatos `bfloat4_b` y `bfloat8_b` que el hardware Tensix procesa de forma nativa. La verificación reportada incluye una PCC por capa de 0,999989 y paridad greedy en 31 de 32 casos frente al modelo BF16, con una KL media de 0,0543 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generación de texto en seis idiomas (en, es, fr, de, ja, it).
- Razonamiento y respuesta a instrucciones heredados del modelo base Nemotron-3-Nano.
- Ejecución en aceleradores Tenstorrent Blackhole mediante `tensix-runner` y la pila `ttnn`/`tt-metal`/`tt-forge`.
- Soporte de tensor parallelism (TP2 y TP4) para escalado multi-chip.
- Decodificación trazada (`--kernels`) con `ttnn 0.83.0`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Inferencia de bajo consumo en edge: el modelo ejecuta generación de texto a 132,84 tok/s con 61,8 W en un solo chip Blackhole p300c, adecuado para despliegues con restricciones energéticas estrictas.
- Servicio multi-chip con tensor parallelism: con TP2 se alcanzan 185,60 tok/s (d0) y 182,76 tok/s (d4096), útil para servir varios usuarios concurrentes en un TT-QuietBox 2.
- Evaluación de cuantización BFP: investigadores que comparan la fidelidad de `bfloat4_b`/`bfloat8_b` frente a BF16 pueden reproducir la KL media de 0,0543 y la PCC por capa de 0,999989.
- Prototipado en hardware no-NVIDIA: equipos que desarrollan sobre Tenstorrent pueden validar pipelines de generación de texto sin depender de GPUs CUDA.
- Generación multilingüe en europeo y japonés: el soporte de es, fr, de, it y ja permite aplicaciones de traducción o resumen en esos idiomas, aunque sin benchmarks publicados por idioma.
- Investigación en arquitecturas híbridas SSM+atención: el modelo base combina Mamba-2 y atención, lo que lo hace útil para estudiar el comportamiento de modelos híbridos bajo cuantización agresiva.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| bfp4-packed | 2 (TP2) | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| bfp4-packed | 4 (TP4) | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

Fidelidad de cuantización: KL media de 0,0543 sobre 8.188 posiciones de texto inglés y coreano (WikiText-2, Wikipedia en coreano); PCC por capa de 0,999989; paridad greedy en 31 de 32 casos. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole p300c (TT-QuietBox 2). No se documenta soporte para GPUs NVIDIA, AMD ni CPU.
- Tamaño empaquetado: 19,006 GB en `bfp4-packed/`; el repositorio completo ocupa 19,0 GB.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4).
- Consumo medido: 61,8 W (1 chip), 111,1 W (TP2), 177,8 W (TP4).
- Despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`), con descarga vía `hf download`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 365 tok/s en prefill pp512 (1 chip); 132,84 tok/s en decode tg128 d0 (1 chip); 185,60 tok/s con TP2.
- Eficiencia energética: 0,459 J/tok con 1 chip, 0,599 J/tok con TP2, 1,398 J/tok con TP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-30B-A3B Tensix BFP4 | 30B (3B activos) | no disponible | nvidia-nemotron-open-model-license | Tenstorrent Blackhole | 132,84 tok/s (1 chip), KL 0,0543 |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B (3B activos) | no disponible | nvidia-nemotron-open-model-license | GPU (BF16) | no disponible en esta ficha |
| Modelos MoE 30B cuantizados en GGUF/AWQ | ~30B | variable | variable | GPU consumer/prosumer | no disponible |

La comparativa se limita al modelo base BF16 del que deriva esta exportación; no se dispone de datos de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce divergencia: KL media de 0,0543 y 1 de 32 casos sin paridad greedy frente al BF16.
- La licencia `nvidia-nemotron-open-model-license` impone condiciones específicas de uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en producción.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. ni por NVIDIA.
- Solo funciona en hardware Tenstorrent Tensix; no hay soporte documentado para GPUs convencionales.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- La longitud de contexto no está especificada en la información disponible.
- El rendimiento con TP4 es inferior al de TP2 en decode (127,17 vs 185,60 tok/s) y consume más energía por token (1,398 vs 0,599 J/tok), lo que desaconseja TP4 salvo por requisitos de memoria.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de seguridad ni de sesgo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, sin URL directa en la información disponible)
