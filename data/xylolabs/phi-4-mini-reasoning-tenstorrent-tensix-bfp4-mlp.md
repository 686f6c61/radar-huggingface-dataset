# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP es una exportación cuantizada de microsoft/Phi-4-mini-reasoning empaquetada en tiles específicos para las NPU Tensix de Tenstorrent. La publica Xylolabs, un proyecto independiente de la comunidad no afiliado a Tenstorrent Inc., y utiliza su propio formato de punto flotante en bloques (block-floating-point) junto con el runtime tensix-runner.

El objetivo del artefacto no es ofrecer una versión genérica para GPU, sino una distribución lista para ejecutarse en hardware Tensix (Blackhole y Wormhole) con capas MLP en `bfloat4_b` y atención en `bfloat8_b`, mientras el resto de parámetros permanece en `bf16`. El repositorio ocupa 4,7 GB y se distribuye bajo licencia MIT, la misma que el modelo base.

Su relevancia radica en que demuestra cuantización agresiva a 4 bits en bloques sobre aceleradores no convencionales: en Blackhole p300c alcanza 117,64 tok/s de decodificación con un solo chip a 77,2 W y un coste energético de 0,653 J/token, con una divergencia media KL de 1,1629 frente al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base microsoft/Phi-4-mini-reasoning); empaquetado en tiles Tensix |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificada y no se debe inferir de ello) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4: MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16` (block-floating-point con tiles Tensix) |
| Idiomas soportados | Ingles (segun la model card; la evaluacion KL cubre tambien coreano, pero el tag de idioma declara solo `en`) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`), con opcion de desempaquetado a `bf16` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base microsoft/Phi-4-mini-reasoning, un transformer de razonamiento en la familia Phi-4-mini. Este repositorio no entrena el modelo: aplica una cuantizacion post-entrenamiento con punto flotante en bloques orientada a las unidades matriciales de Tensix, probablemente mediante variantes de GPTQ, a juzgar por el nombre del repositorio asociado (`tensix-bfp-gptq`). Las capas MLP se almacenan en `bfloat4_b` y las de atencion en `bfloat8_b`, manteniendo el resto en `bf16` para limitar la perdida de calidad.

Los datos de entrenamiento no se detallan en la informacion disponible; se heredan del modelo base. La evaluacion de fidelidad reportada por el autor mide la divergencia KL media sobre 16.192 posiciones en ingles y coreano (WikiText-2 y Wikipedia en coreano), con un valor de 1,1629 para el paquete BFP4. Las pruebas de paridad en Blackhole p300c indican 32/32 coincidencias greedy en un chip y un PCC minimo por capa de 0,999986 en configuraciones de 2 y 4 chips, con igualdad entre modo eager y trazado en las 32 pruebas. No se menciona RLHF, DPO ni datos de entrenamiento especificos de esta exportacion.

## Capacidades

- Generacion de texto con razonamiento paso a paso, heredada de Phi-4-mini-reasoning (que emplea etiquetas think para el modo de razonamiento).
- Resolucion de problemas matematicos y tareas de logica de varios pasos.
- Generacion y analisis de codigo.
- Razonamiento multi-turno con cadena de pensamiento.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado de forma independiente en esta exportacion).
- Ejecucion en NPU Tensix mediante tensix-runner v0.2.0 o superior, con soporte de trazado de kernels (`--kernels`) y escalado a 1, 2 y 4 chips.
- Conjunto de pesos desempaquetables a `bf16` para su uso en Transformers con `python -m tensix_bfp.packed unpack`.

## Casos de uso

- Inferencia de bajo consumo energetico en servidores con NPU Tenstorrent: el paquete BFP4 consume 0,653 J por token en un solo chip Blackhole p300c, lo que lo hace adecuado para despliegues con restricciones termicas o de presupuesto electrico.
- Razonamiento matematico y resolucion de problemas en entornos educativos: el modelo base esta orientado a cadenas de razonamiento y este artefacto permite ejecutarlo en hardware Tensix sin GPU.
- Asistencia a la programacion en entornos locales: generacion y revision de codigo con razonamiento intermedio, aprovechando la compatibilidad con tensix-runner y el empaquetado de tiles.
- Evaluacion de tecnicas de cuantizacion a 4 bits: la tabla de divergencia KL (1,1629 sobre 16.192 posiciones) y las metricas de paridad sirven como referencia para investigar block-floating-point en aceleradores no GPU.
- Escalado multi-chip para mayor throughput: con 4 chips Blackhole se alcanzan 135,20 tok/s de decodificacion (frente a 117,64 con uno), util para servicios de generacion de texto en lote pequeno.
- Prototipado de pipelines de agentes con razonamiento multi-paso en hardware de bajo TDP (180 W), donde el modo think del modelo aporta planes intermedios antes de la respuesta final.
- Investigacion sobre portabilidad de modelos fundacionales a NPU: el desempaquetado a `bf16` permite comparar la salida del formato BFP4 frente a Transformers en GPU/CPU.

## Benchmarks y rendimiento

Metricas medidas por el autor en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple, kernels trazados, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Fidelidad y paridad reportadas por el autor:

| Metrica | Valor |
|---|---|
| KL media (16.192 posiciones, WikiText-2 + Wikipedia coreana) | 1,1629 |
| Paridad greedy 1 chip | 32/32 |
| Coincidencia eager vs trazado (2 y 4 chips) | 32/32 |
| PCC minimo por capa (2 y 4 chips) | 0,999986 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c y, segun los tags, tambien Wormhole). No es un artefacto para GPU NVIDIA o AMD en su formato nativo.
- Tamano del repositorio: 4,7 GB en `bfp4-packed/`; el desempaquetado a `bf16` aumenta considerablemente el espacio en disco (el tamano exacto no esta disponible).
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c; el maximo throughput de decodificacion se obtiene con 4 chips (135,20 tok/s), mientras que 1 chip minimiza el consumo (77,2 W, 0,653 J/tok).
- GPU de consumo: el formato BFP4 empaquetado no se ejecuta en GPU consumer; solo tras desempaquetar a `bf16` podria cargarse en Transformers sobre hardware convencional, con requisitos de VRAM no disponibles en la informacion proporcionada.
- Despliegue: tensix-runner `v0.2.0` o superior; para Transformers, desempaquetado con `tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5.876 tok/s de prefill (pp512) y 117,64 tok/s de decodificacion (tg128) con 1 chip; 2.732 tok/s y 123,62 tok/s con 2 chips; 5.149 tok/s y 135,20 tok/s con 4 chips.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP | Exportacion BFP4 para Tensix | No disponible | 117,64-135,20 tok/s en decodificacion (Blackhole) | MIT | Hugging Face, 20 descargas, 0 likes |
| microsoft/Phi-4-mini-reasoning | Base en bf16 para GPU/CPU | No disponible | No disponible en la informacion proporcionada | MIT (heredada) | Hugging Face |
| Otras exportaciones para Tensix de Xylolabs | No disponibles en la informacion consultada | No disponible | No disponible | No disponible | No disponible |
| Cuantizaciones GGUF/AWQ de Phi-4-mini-reasoning | No disponibles en la informacion consultada | No disponible | No disponible | No disponible | No disponible |

El unico comparable documentado es el modelo base, del que este artefacto es una cuantizacion post-entrenamiento; no hay datos de benchmarks estandar que permitan comparar rendimiento de tareas (MMLU, HumanEval, GSM8K) entre ambos.

## Limitaciones y advertencias

- La cuantizacion a 4 bits en las capas MLP introduce perdida de calidad: la KL media reportada es 1,1629, valor relativamente alto que puede traducirse en mayor probabilidad de errores en tareas sensibles.
- El tag de idioma declara solo ingles, pese a que la evaluacion KL incluye coreano; no hay datos sobre rendimiento en espanol u otros idiomas.
- La longitud de contexto, el numero exacto de parametros y los requisitos de VRAM no estan disponibles en la informacion proporcionada; no deben inferirse.
- No es un artefacto ejecutable en GPU convencional sin desempaquetado previo a `bf16`, y ese paso puede requerir un espacio en disco considerable.
- El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a esa compania.
- Requiere tensix-runner v0.2.0 o superior; versiones anteriores no pueden cargar el formato empaquetado.
- El rendimiento multi-chip no escala linealmente: con 2 chips la decodificacion apenas mejora (123,62 tok/s) y con 4 el coste energetico por token casi se duplica (1,242 J/tok).
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor pide citar el modelo base microsoft/Phi-4-mini-reasoning; las modificaciones se recogen en `NOTICE`.
- La popularidad del artefacto es muy baja (20 descargas, 0 likes), por lo que la validacion de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: BENCHMARKS.md, incluido en el repositorio del modelo
- Archivo de licencia: LICENSE, incluido en el repositorio del modelo
- Aviso de cambios: NOTICE, incluido en el repositorio del modelo
