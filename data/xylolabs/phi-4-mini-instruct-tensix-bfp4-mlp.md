# Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP

## Resumen
Phi-4-mini-instruct-Tensix-BFP4-MLP es una version cuantizada de microsoft/Phi-4-mini-instruct creada por Xylolabs, pensada especificamente para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole) mediante la pila tt-metal/ttnn. El modelo aplica cuantizacion de punto flotante por bloques (block floating point) del tipo bfloat4_b en las capas MLP y bfloat8_b en la atencion, mientras que el resto de tensores permanecen en BF16, todo almacenado como tiles nativos de Tensix.

El problema que resuelve es la falta de pesos optimizados para hardware no-GPU de Tenstorrent: los pesos estandar en safetensors/GGUF no explotan el formato de bloque de los nucleos Tensix ni las rutinas de tt-metal. Este repo ofrece un paquete listo para cargar con tensix-runner y para desplegar en placas TT-QuietBox 2.

Su relevancia actual es que demuestra inferencia practica en hardware alternativo a NVIDIA: sobre 1 chip Blackhole p300c alcanza ~114 tok/s en decode (batch 1) y ~5.400 tok/s en prefill pp512, con un consumo de 75,6 W, y con 4 chips llega a ~158 tok/s sostenidos. La licencia MIT del modelo base facilita la adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Phi-4-mini-instruct (arquitectura base, no disponible detalle de capas/atencion en la informacion disponible) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado en la informacion) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: MLP en bfloat4_b, atencion en bfloat8_b, resto en BF16; pesos almacenados como tiles Tensix |
| Idiomas soportados | Ingles (tag language: en); la evaluacion KL cubre posiciones en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/`; des-empaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura y el entrenamiento de microsoft/Phi-4-mini-instruct; en la informacion disponible no se detallan datos de preentrenamiento, composicion del dataset, numero de tokens ni uso de RLHF/DPO. Lo que si se documenta es el proceso de cuantizacion post-entrenamiento realizado por Xylolabs: las capas MLP se cuantizan a `bfloat4_b`, las capas de atencion a `bfloat8_b`, y el resto de tensores se mantienen en BF16. Todo se empaqueta en tiles Tensix (block floating point) para su ejecucion en Nucleos Tensix via tt-metal/ttnn.

La innovacion principal es el propio esquema BFP (block floating point) adaptado al formato de bloque de Tensix: cada tile comparte exponente y almacena mantisa reducida, lo que permite bfloat4_b y bfloat8_b con un coste minimo de calidad. La fidelidad frente al modelo BF16 se mide con divergence KL media: 0,050273 sobre 16.312 posiciones en ingles y coreano. En las capas 0, 16 y 31 se alcanza una correlacion de Pearson (PCC) >= 0,999988 y la decodificacion greedy coincide con Transformers en 32/32 tokens, lo que respalda que la cuantizacion introduce una degradacion acotada.

## Capacidades
- Generacion de texto en ingles, con capacidades de razonamiento propias de Phi-4-mini-instruct.
- Inferencia afin a Transformers en greedy decoding (32/32 coincidencias verificadas en las pruebas del autor).
- Soporte de tool calling / function calling: no se documenta explicitamente en la informacion disponible (depende de la arquitectura base, no confirmado aqui).
- Modo "thinking" o etiquetas think: no mencionado en la informacion disponible.
- Multilingue: soporte declarado solo en ingles; la evaluacion KL incluye coreano pero no se declara como idioma soportado oficialmente.
- Vision y audio: no disponibles (modelo de texto).
- Optimizacion para tensix-runner con prefill trazado (traced decode), MTP desactivado y kernels especificos.

## Casos de uso
- Inferencia en placas Tenstorrent Blackhole / TT-QuietBox 2: despliegue directo con tensix-runner en 1, 2 o 4 chips, aprovechando los pesos BFP ya empaquetados y sin reconvertir a GGUF/BF16. Es el caso principal del repo.
- Servicio de generacion de texto en entornos con presupuesto energetico restringido: 1 chip rinde 114 tok/s con 75,6 W, util para despliegues perimetrales donde importa el consumo (J/tok = 0,629 en el caso de 1 chip).
- Evaluacion comparativa de hardware: los datos de pp512/tg128 y J/tok permiten medir eficiencia de Blackhole frente a GPU en tareas de decode batch 1.
- Investigacion sobre cuantizacion BFP: el repositorio expone el proceso de empaquetado y el KL frente a BF16, util para estudiar el impacto de bfloat4_b/bfloat8_b en calidad.
- Prototipado rapido en un entorno con agente de codigo: el README proporciona un prompt para que un agente ejecute la descarga y el arranque en tensix-runner.
- Integracion como base de un pipeline de generacion en ingles en un framework transformers compatible, dado que el modelo se declara en la libreria transformers y puede des-empaquetarse a BF16.

## Benchmarks y rendimiento

| Folder | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| bfp4-packed/ | 1 | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| bfp4-packed/ | 2 | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| bfp4-packed/ | 4 | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

Contexto de medicion: Tenstorrent Blackhole p300c (180 W TDP), clocks de fabrica, batch 1, decode trazado, MTP desactivado, ttnn 0.83.0, tensix-runner de 2026-12-15/16, kernels del 2026-12-14. El KL medio frente a BF16 es 0,050273 sobre 16.312 posiciones en ingles y coreano. No se publican otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Requiere aceleradores Tenstorrent Tensix (Blackhole; Wormhole aparecen como marcas del fabricante en el aviso legal). No esta pensado para ejecucion en GPU.
- Medido en chip Blackhole p300c con 180 W TDP; el consumo real va de 75,6 W (1 chip) a 202,8 W (4 chips).
- Placa de referencia: TT-QuietBox 2 (conjunto de 4 chips en las pruebas).
- Software: ttnn 0.83.0, tensix-runner >= v0.2.0, tensix-bfp-gptq para des-empaquetar (python -m tensix_bfp.packed unpack).
- Tamano del paquete: 4,689 GB en `bfp4-packed/` (repo total 4,7 GB).
- No se proporcionan requisitos para GPU consumer (RTX, A100, H100); no disponibles en la informacion.
- Latencia/throughput: ver tabla de benchmarks (pp512 ~5.400 tok/s y decode sostenido ~120 tok/s en 1 chip).

## Comparativa con modelos similares

| Modelo | Formato / hardware | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP | BFP Tensix (bfloat4_b/bfloat8_b), Blackhole | no disponible | 114-158 tok/s decode; KL 0,0503 vs BF16 | MIT | Aberto en HF, 27 descargas |
| microsoft/Phi-4-mini-instruct (base) | safetensors BF16, GPU | no disponible | base de referencia | MIT | HF oficial |
| Otras cuantizaciones genericas de Phi-4-mini (GGUF/AWQ/GPTQ) para GPU | GGUF / INT4 / FP8 | no disponible | no disponible | MIT | habituales en HF |

Nota: en la informacion disponible no se documentan cifras de modelos comparables ni especificaciones de contexto para la base; se ofrece la relacion con el modelo base y las alternativas genericas de cuantizacion.

## Limitaciones y advertencias
- Sesgos y alucinaciones: heredados de microsoft/Phi-4-mini-instruct; no se analiza en la informacion proporcionada.
- Idioma: solo se declara ingles; el coreano aparece solo en la evaluacion KL, por lo que el soporte real fuera del ingles no esta garantizado.
- Contexto: la longitud de contexto no se documenta en esta ficha; no se debe asumir un contexto largo sin consultar la model card del modelo base.
- La cuantizacion bfloat4_b en MLP introduce divergencia frente a BF16 (KL medio 0,0503); puede degradar tareas sensibles en las que Phi-4-mini-instruct BF16 fuera fiable.
- Hardware restringido: los pesos estan empaquetados como tiles Tensix y no se cargan en GPU; es necesario des-empaquetar a BF16 para usarlos en otro backend.
- Restriccion de licencia: MIT del modelo base; el repo incluye LICENSE, NOTICE (cambios) y CODE_LICENSE. Uso comercial permitido en principio, con atribucion.
- Aviso de marcas: proyecto comunitario independiente no afiliado a Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Uso en produccion: 27 descargas y 0 likes a fecha de la informacion; ausencia de benchmarks externos (MMLU, HumanEval) y de tests de robustez.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: disponible en el repositorio de Hugging Face del modelo
