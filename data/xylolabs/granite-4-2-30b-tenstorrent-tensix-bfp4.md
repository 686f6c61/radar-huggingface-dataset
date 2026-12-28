# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4

## Resumen

Granite-4.2-30b-Tenstorrent-Tensix-BFP4 es una cuantización de precisión reducida del modelo base ibm-granite/granite-4.2-30b publicada por Xylolabs. Está pensada específicamente para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack de software tt-metal, ttnn y tt-forge, con pesos empaquetados en formato block floating point de 4 bits (`bfloat4_b`) para capas de atención y MLP, manteniendo el resto en BF16.

El repositorio ocupa 17,658 GB empaquetado y conserva la fidelidad numérica del modelo original con un error KL medio de 0,09391 frente a BF16 sobre 16.216 posiciones de texto en inglés y coreano. Su utilidad principal es permitir la inferencia del modelo Granite 4.2 de 30B parámetros en hardware Tensix de bajo consumo, con cifras de rendimiento publicadas para configuraciones de 1, 2 y 4 chips.

El modelo hereda la licencia Apache 2.0 del modelo base y soporta 12 idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino). Es relevante ahora porque demuestra un flujo de cuantización específico para NPUs Tensix, un nicho alternativo a las GPU que está ganando tracción en despliegues de inferencia en el borde y centros de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (depende del modelo base granite-4.2-30b) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | block floating point 4 bits (`bfloat4_b`) en atención y MLP; resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` |

## Arquitectura y entrenamiento

Esta versión es una cuantización post-entrenamiento del modelo ibm-granite/granite-4.2-30b. Los pesos de las capas de atención y de las capas MLP se almacenan en block floating point de 4 bits (`bfloat4_b`), mientras que el resto de los parámetros permanecen en BF16. El proceso de cuantización se realiza con la herramienta tensix-bfp-gptq y los pesos empaquetados se descomprimen a BF16 con `python -m tensix_bfp.packed unpack`.

No se publican datos sobre el entrenamiento del modelo base en la información disponible. La única métrica de calidad de la cuantización es la divergencia KL media frente a BF16, de 0,09391, medida sobre 16.216 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat).

## Capacidades

- Generación de texto en 12 idiomas, heredadas del modelo base Granite 4.2.
- Perfil de chat con plantilla de conversación (la evaluación de calidad incluye prompts con plantilla de chat).
- Inferencia sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner y oTensix.
- Despliegue multi-chip con tensor parallelism TP2 y TP4, con paridad de trazado eager/traced (32/32, y TP4 usando `FABRIC_1D_RING`).
- Decodificación trazada en modo plano (plain traced decode) y opción de MTP desactivada en las mediciones publicadas.
- Empaquetado y desempaquetado de pesos controlado por script.
- Otras capacidades específicas del modelo base (tool calling, razonamiento, código, etc.) no están detalladas en la información disponible.

## Casos de uso

- Inferencia de un LLM de 30B sobre un único chip Tensix Blackhole: la configuración de 1 chip p300c alcanza 1.338 tok/s en prefill (pp512) y 10,20 tok/s en decode con contexto 0, con un consumo de 65,2 W y 6,41 J/token, adecuado para cargas de baja concurrencia donde priman eficiencia energética y ausencia de GPU.
- Servicios de chat en producción con oTensix: el modelo se expone como `granite4.2:30b` en Blackhole, permitiendo reutilizar una API tipo servidor de inferencia sobre hardware Tensix sin depender de CUDA.
- Despliegue multi-chip con tensor parallelism: en configuraciones TP2 (13,38 tok/s, 103,4 W) y TP4 (14,16 tok/s, 183,7 W) el modelo escala en throughput de decodificación manteniendo la misma huella de memoria BF16 por chip en las capas no cuantizadas.
- Evaluación y experimentación en investigación sobre cuantización block floating point: el repositorio permite reproducir el pipeline tensix-bfp-gptq, validar la métrica KL frente a BF16 y comparar configuraciones de empaquetado.
- Integración en pipelines de inferencia en el borde con restricciones térmicas y de consumo: el perfil de 65,2 W por chip en single-chip facilita despliegues en entornos con presupuesto energético ajustado.
- Pruebas de fidelidad multilingüe: la evaluación de KL cubre inglés y coreano en modo plano y con plantilla de chat, lo que permite verificar el comportamiento del modelo cuantizado en ambos idiomas antes de exponerlo a otros de los 12 soportados.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (batch 1, decodificación trazada plana, MTP desactivado, ttnn 0.83.0; TP2/TP4 en `tensix-runner` del 2026-12-19 a 180 W TDP; 1 chip a 125 W TDP):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.338,00 | 10,20 | 9,80 | 10,17 | 65,2 | 6,410 |
| `bfp4-packed/` | 2 | 1.905,20 | 13,38 | 12,73 | 13,31 | 103,4 | 7,772 |
| `bfp4-packed/` | 4 | 1.924,94 | 14,16 | 13,44 | 14,09 | 183,7 | 13,030 |

Calidad de la cuantización: KL media de 0,09391 frente a BF16 sobre 16.216 posiciones de texto en inglés y coreano.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Wormhole y Blackhole), no GPU convencionales.
- Tamaño empaquetado del repositorio: 17,658 GB en `bfp4-packed/`; al descomprimir a BF16 el peso en memoria es superior (no se especifica la cifra exacta).
- Configuraciones medidas: 1 chip (65,2 W, 10,17 tok/s sostenidos), 2 chips (103,4 W, 13,31 tok/s), 4 chips (183,7 W, 14,09 tok/s) sobre Blackhole p300c.
- Software requerido: tensix-runner v0.2.0 o superior, ttnn 0.83.0 (para las cifras publicadas), tt-metal y tt-forge como stack de bajo nivel.
- Opciones de despliegue: `tensix-runner run géneros` sobre la carpeta `bfp4-packed/`; oTensix en Blackhole sirviendo `granite4.2:30b`; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack`.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- No se indica si cabe en GPU de consumo (no es el objetivo del repositorio).
- Latencia y throughput: los valores de pp512 y tg128 por número de chips se detallan en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4 | no disponible (base 30B) | no disponible | KL 0,09391 vs BF16; hasta 14,16 tok/s en 4 chips Blackhole | Apache 2.0 | Hugging Face (20 descargas, 0 likes) |
| ibm-granite/granite-4.2-30b (modelo base) | 30B | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Granite 4.2-30b | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de 30B en formato GGUF para GPU/CPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos rivales publicados en la información proporcionada (la model card menciona un `BENCHMARKS.md` con "rivals", pero su contenido no está incluido).

## Limitaciones y advertencias

- El modelo está cuantizado específicamente para NPUs Tensix; no es portable a GPU sin un proceso de conversión no documentado.
- La cuantización introduce una divergencia media de KL de 0,09391 frente a BF16, lo que implica pérdida de calidad medible en generación.
- La evaluación de calidad de la cuantización solo cubre inglés y coreano, pese a que el modelo declara 12 idiomas; el comportamiento en el resto no está verificado.
- No se publican datos del modelo base (arquitectura, contexto, benchmarks) en la información disponible; hay que consultar la model card de ibm-granite/granite-4.2-30b.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; son los heredados del modelo base.
- Licencia Apache 2.0, compatible con uso comercial; los scripts `pack_tensix.py` y `verify_grid.py` son de Xylolabs bajo la misma licencia, con cambios documentados en `NOTICE`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las cifras de rendimiento dependen de versiones concretas del stack (ttnn 0.83.0, tensix-runner del 2026-12-19) y de la configuración de chips; pueden variar con otras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/granite-4.2-30b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks de la model card: ./BENCHMARKS.md (relativo al repositorio de Hugging Face)
