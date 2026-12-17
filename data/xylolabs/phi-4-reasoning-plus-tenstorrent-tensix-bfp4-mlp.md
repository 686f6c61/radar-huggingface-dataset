# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP es una cuantización de los pesos de microsoft/Phi-4-reasoning-plus empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole) por Xylolabs. No es un modelo nuevo: es una conversión de formato y precisión orientada a hardware de aceleración de inferencia no-GPU, distribuida como tiles Tensix empaquetados en la carpeta `bfp4-packed/`.

La cuantización emplea block floating point: las capas MLP se almacenan en `bfloat4_b` (4 bits con exponente compartido por bloque), las capas de atención en `bfloat8_b` y el resto de pesos permanecen en `bf16`. El repo ocupa 11,0 GB en formato empaquetado y reporta una divergencia media de KL de 0,02118 frente a BF16 sobre 14.528 posiciones de texto de referencia en inglés y coreano.

Su relevancia es de nicho pero concreta: permite ejecutar un modelo de razonamiento de la familia Phi-4 en placas Tenstorrent con límites de potencia de 180 W por placa, con throughput medido de hasta 84,38 tok/s sostenidos en configuración de 4 chips y 4.210,72 tok/s de prefill pp512. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de microsoft/Phi-4-reasoning-plus); el repo solo contiene pesos cuantizados y empaquetados para Tensix |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16`; empaquetado en tiles Tensix |
| Idiomas soportados | Ingles (etiqueta `language: [en]`); la evaluacion de KL incluye tambien texto de referencia en coreano |
| Licencia | MIT |
| Formato de pesos | `safetensors` en el repo, empaquetados como tiles Tensix (`bfp4-packed/`); opcion de desempaquetado a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-reasoning-plus, es un transformer denso afinado para razonamiento de la familia Phi-4 de Microsoft. Este repositorio no incluye informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card original de Microsoft.

La contribucion tecnica de este repo es el pipeline de cuantizacion BFP-GPTQ de Xylolabs para Tenstorrent Tensix: cuantizacion de bloques con exponente compartido aplicada de forma diferenciada por tipo de capa (4 bits en MLP, 8 bits en atencion, BF16 en el resto), empaquetado en tiles Tensix y verificacion de fidelidad mediante divergencia KL (0,02118 de media frente a BF16 en 14.528 posiciones) y coincidencia greedy de 32/32 tokens con transformers, con PCC por capa >= 0,999993. El runtime es `tensix-runner` sobre TT-NN 0.83.0, con decodificacion trazada simple y MTP desactivado en las mediciones publicadas.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Phi-4-reasoning-plus, incluida la generacion de cadenas de razonamiento (etiquetas think en la model card original).
- Codigo y matematicas: capacidades del modelo base; no se publican evaluaciones especificas en este repo.
- Tool calling y function calling: no disponible en la informacion proporcionada para esta cuantizacion.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para esta cuantizacion.
- Multilingue: etiqueta oficial solo ingles; la evaluacion de KL usa tambien coreano, pero no se documenta soporte multilingue funcional.
- Inferencia en NPU Tenstorrent: ejecucion nativa en Wormhole y Blackhole mediante `tensix-runner` y `tensix-kernels`.
- Desempaquetado a BF16: permite recuperar pesos en BF16 mediante `tensix-bfp-gptq` para otros runtimes.

## Casos de uso

- Inferencia de razonamiento en placas Tenstorrent Blackhole: desplegar Phi-4-reasoning-plus en TT-QuietBox 2 con 1, 2 o 4 chips, aprovechando el throughput medido (41,10 a 84,38 tok/s de decode sostenido) en entornos con presupuesto de potencia de 180 W por placa.
- Servicio de bajo consumo energetico: con 1,951 J/tok en configuracion de 1 chip, es adecuado para despliegues donde la eficiencia energetica por token es el criterio principal frente a GPU.
- Evaluacion y prototipado de cuantizacion BFP: usar el repo como referencia reproducible para medir el impacto de `bfloat4_b` en MLP y `bfloat8_b` en atencion sobre la calidad del modelo, con la metrica KL publicada como linea base.
- Prefill de prompts largos en lote 1: los 2.360 a 4.210 tok/s de pp512 permiten procesar contextos de entrada largos con latencia de arranque reducida en NPU.
- Recuperacion de pesos BF16 para otros backends: desempaquetar `bfp4-packed/` a BF16 con `tensix-bfp-gptq` y reutilizar los pesos en transformers u otros runtimes cuando no se dispone de hardware Tensix.
- Investigacion en hardware alternativo: comparar el rendimiento de Phi-4-reasoning-plus en Tensix frente a GPU para estudiar el equilibrio throughput/potencia en inferencia de modelos de razonamiento.
- Desarrollo de kernels Tensix: servir como caso de prueba realista para `tensix-kernels` y `tensix-runner`, con verificacion greedy 32/32 y PCC por capa como criterios de correccion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W por placa, batch 1, decode trazado simple, MTP desactivado):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,02118 (14.528 posiciones, ingles y coreano) |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC por capa | >= 0,999993 |
| Tamano empaquetado | 11,040 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole; las mediciones publicadas corresponden a Blackhole p300c en TT-QuietBox 2.
- VRAM: no aplica en el sentido de GPU; el modelo se ejecuta sobre memoria de las NPU Tensix. El repo empaquetado ocupa 11,0 GB.
- Configuraciones medidas: 1, 2 y 4 chips, con escalado de throughput de 41,10 a 84,38 tok/s sostenidos.
- GPU consumer: no disponible; este repo esta empaquetado para Tensix y no es directamente ejecutable en GPU sin desempaquetar a BF16.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download`; conversion a BF16 con `tensix-bfp-gptq`.
- Potencia: 85,5 W (1 chip), 167,2 W (2 chips) y 263,4 W (4 chips), con eficiencia de 1,951 / 2,331 / 3,122 J/tok respectivamente.
- Latencia: no disponible de forma explicita; puede derivarse de los tok/s de decode para cada configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP | No disponible (cuantizacion del base) | No disponible | Tiles Tensix BFP4/BFP8, NPU Tenstorrent | MIT | Hugging Face, 127 descargas |
| microsoft/Phi-4-reasoning-plus | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | BF16, GPU/CPU | MIT | Hugging Face (modelo base) |
| Otras cuantizaciones de Phi-4-reasoning-plus (GGUF, AWQ, etc.) | No disponible | No disponible | GGUF / GPU | MIT (heredada) | No verificado en la informacion proporcionada |

La comparativa se limita al modelo base y a la naturaleza de la cuantizacion; no se dispone de datos de terceros verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits en MLP: la divergencia KL de 0,02118 frente a BF16 implica degradacion medible de la distribucion de salida, aunque la coincidencia greedy-32 sea total en la prueba publicada.
- El repo esta empaquetado exclusivamente para Tensix; no es ejecutable directamente en GPU, CPU ni en transformers sin desempaquetar a BF16.
- Solo se declara ingles como idioma; el soporte multilingue no esta garantizado pese a incluir coreano en la evaluacion de KL.
- No se publican benchmarks de calidad (razonamiento, codigo, matematicas) para esta cuantizacion; el rendimiento del modelo base no debe asumirse sin verificar.
- Las mediciones de throughput corresponden a batch 1 con decode trazado simple y MTP desactivado; cargas con batching o MTP pueden diferir.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion inherente al modelo base: no se documenta mitigacion especifica en esta cuantizacion.
- La licencia MIT permite uso comercial, pero las modificaciones deben reflejarse en el fichero NOTICE y se recomienda citar microsoft/Phi-4-reasoning-plus.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
