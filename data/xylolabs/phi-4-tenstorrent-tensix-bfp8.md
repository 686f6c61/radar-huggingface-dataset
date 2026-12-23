# Xylolabs/phi-4-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/phi-4-Tenstorrent-Tensix-BFP8 es una cuantizacion empaquetada del modelo microsoft/phi-4, adaptada especificamente para su ejecucion sobre aceleradores Tenstorrent Tensix (familias Wormhole y Blackhole). El autor, Xylolabs, publica los pesos en formato block floating point (bfloat8_b y bfloat4_b) junto con kernels y un runner propio (tensix-runner) para ejecutar la inferencia sobre hardware NPU de Tenstorrent mediante tt-metal, tt-nn y tt-forge.

El repositorio incluye dos variantes empaquetadas: BFP8 (16,544 GB, atencion y MLP en bfloat8_b, resto en bf16, con una divergencia KL media de 0,00071 frente al modelo base) y BFP4 (11,563 GB, atencion y gate/up en bfloat4_b, down en bfloat8_b, KL media de 0,02224). El modelo hereda las capacidades de phi-4 (generacion de texto en ingles, razonamiento y codigo) y se distribuye bajo licencia MIT, lo que lo hace relevante para quienes despliegan modelos en NPUs de Tenstorrent sin depender de GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de microsoft/phi-4 (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de phi-4, no especificada en la model card) |
| Tipos de cuantizacion | Block floating point: bfloat8_b y bfloat4_b (formato empaquetado Tensix); pesos residuales en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | Empaquetado Tensix (carpetas bfp8-packed/ y bfp4-packed/); desempacable a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ-style, segun el repositorio tensix-bfp-gptq) del checkpoint microsoft/phi-4, no un modelo entrenado desde cero. La cuantizacion emplea block floating point con formatos bfloat8_b y bfloat4_b, disenados para los bloques de calculo Tensix de las NPUs Tenstorrent, y mantiene en bf16 las capas no cuantizadas. En la variante BFP8, atencion y MLP usan bfloat8_b; en la BFP4, atencion y las proyecciones gate/up del MLP usan bfloat4_b mientras que la proyeccion down usa bfloat8_b.

La evaluacion de la cuantizacion se realizo midiendo la divergencia KL frente al modelo base en 16.280 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat). Los resultados reportados son KL media de 0,00071 para BFP8 y 0,02224 para BFP4. No se proporcionan datos sobre el entrenamiento original de phi-4 (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles heredada de microsoft/phi-4.
- Razonamiento y resolucion de problemas de matematicas y codigo (capacidades del modelo base, no verificadas de forma independiente en esta cuantizacion).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner y kernels Tensix.
- Decodificacion trazada (traced decode) con coincidencia greedy-32 frente a transformers (31+1/32 o 32/32, PCC minimo por capa >= 0,999992).
- Soporte de plantilla de chat (evaluado con texto con y sin plantilla de chat).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent Blackhole (TT-QuietBox 2): el modelo esta empaquetado para ejecutarse directamente sobre 1, 2 o 4 chips Blackhole p300c con tensix-runner, con throughput medido de 30,12 a 65,97 tokens/s en tg128 segun variante y numero de chips.
- Despliegue con restricciones de memoria en NPU: la variante BFP4 ocupa 11,563 GB empaquetados frente a 16,544 GB de BFP8, lo que permite ejecutar phi-4 en configuraciones de un solo chip con menor huella.
- Evaluacion de cuantizacion block floating point: util para investigadores que comparan el impacto de bfloat8_b y bfloat4_b en calidad (KL de 0,00071 frente a 0,02224) y rendimiento (pp512 de 1.916,99 a 4.381,77 segun variante y chips).
- Generacion de texto en ingles con requisitos de eficiencia energetica: el modelo reporta entre 2,115 y 3,884 J/tok en Blackhole p300c, relevante para despliegues con presupuesto termico ajustado (180 W TDP).
- Integracion en pipelines de investigacion sobre hardware abierto: al ser MIT y basarse en phi-4, puede servir como punto de partida para experimentos de cuantizacion o para portar modelos a la pila tt-metal/tt-nn.
- Desempacado y reutilizacion en GPU: los pesos pueden desempacarse a BF16 con tensix-bfp-gptq y usarse con transformers en entornos convencionales cuando no se dispone de NPU Tenstorrent.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), p300c a 180 W TDP, batch 1, decodificacion trazada sin MTP, tensix-runner y tensix-kernels de diciembre de 2026 sobre TT-NN 0.83.0:

| Variante | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.484,35 | 40,36 | 37,10 | 41,12 | 87,0 | 2,115 |
| bfp4-packed | 2 | 3.433,64 | 61,64 | 58,84 | 67,15 | 159,2 | 2,371 |
| bfp4-packed | 4 | 4.381,77 | 65,25 | 54,18 | 64,36 | 234,2 | 3,639 |
| bfp8-packed | 1 | 1.916,99 | 30,12 | 27,82 | 29,52 | 88,8 | 3,007 |
| bfp8-packed | 2 | 3.185,27 | 51,14 | 47,16 | 52,57 | 162,2 | 3,086 |
| bfp8-packed | 4 | 4.063,34 | 65,97 | 56,17 | 69,77 | 271,0 | 3,884 |

Calidad de cuantizacion (KL media en 16.280 posiciones, ingles y coreano):

| Variante | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| BFP4 | 11,563 | 0,02224 |
| BFP8 | 16,544 | 0,00071 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (probado en Blackhole p300c, TT-QuietBox 2 con 1, 2 y 4 chips).
- VRAM/VRAM equivalente: no aplica en el sentido convencional; el peso empaquetado ocupa 16,544 GB (BFP8) o 11,563 GB (BFP4) en el repositorio, y el despliegue se realiza sobre memoria de la NPU Tensix.
- GPU recomendadas: no aplica para la ejecucion nativa; para ejecutar la version desempacada en BF16 se requiere hardware compatible con transformers (no se especifican requisitos).
- Cabe en GPU consumer: no disponible para la variante empaquetada; la version BF16 desempacada de phi-4 requiere hardware de mayor capacidad (no cuantificado en la informacion).
- Opciones de despliegue: tensix-runner con tensix-kernels sobre tt-metal/tt-nn/tt-forge; desempacado a BF16 con tensix-bfp-gptq para su uso con transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (tg128 de 30,12 a 65,97 tokens/s; pp512 de 1.916,99 a 4.381,77; consumo de 87,0 a 271,0 W).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-Tenstorrent-Tensix-BFP8 | no disponible | no disponible | Tenstorrent Wormhole/Blackhole | MIT | Hugging Face (33 descargas, 0 likes) |
| microsoft/phi-4 | no disponible en la informacion | no disponible | GPU/CPU convencionales | MIT | Hugging Face (modelo base) |
| Xylolabs/phi-4-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | Tenstorrent Wormhole/Blackhole | MIT | Variante incluida en el mismo repositorio |

No se dispone de datos de benchmarks comparativos frente a otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card, aunque la evaluacion de KL incluyo texto en coreano.
- La variante BFP4 introduce una divergencia KL media de 0,02224, notablemente mayor que la de BFP8 (0,00071); puede degradar la calidad en tareas sensibles.
- El modelo esta empaquetado para hardware Tenstorrent; no es ejecutable directamente con transformers sin desempacar a BF16.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; se heredan los del modelo base phi-4.
- La licencia MIT permite uso comercial, pero se recomienda citar microsoft/phi-4 y revisar el archivo NOTICE por las modificaciones.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los benchmarks corresponden a versiones concretas de tensix-runner y tensix-kernels (diciembre de 2026) y a TT-NN 0.83.0; el rendimiento puede variar con otras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempacado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
