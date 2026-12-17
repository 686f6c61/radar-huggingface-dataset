# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 es una version cuantizada del modelo ornith-ai/Ornith-1.5-9B, publicada por Xylolabs, orientada especificamente a la ejecucion en aceleradores Tenstorrent (arquitectura Tensix, generacion Blackhole). El modelo aplica cuantizacion en bloque de coma flotante (block floating point, BFP) sobre los pesos del modelo base: entradas de DeltaNet, proyecciones Q/K/V de atencion y capas MLP en `bfloat4_b`, salidas de DeltaNet y atencion en `bfloat8_b`, y el resto de tensores en BF16, todo almacenado como tiles Tensix.

La relevancia de esta publicacion es que ofrece un formato empaquetado listo para cargar en hardware Tenstorrent via `tensix-runner`, con metricas de rendimiento medidas en Blackhole p300c (hasta 130,67 tok/s de decodificacion sostenida con 4 chips en TP4) y una divergencia de 0,0545 de KL media respecto a BF16. El repo ocupa 9,6 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (hibrido lineal/atencion), etiqueta `qwen3_5` |
| Parametros totales | No disponible (el nombre indica 9B; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` sobre tiles Tensix, resto BF16 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | MIT (componentes heredados de Qwen3.5 bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B emplea una arquitectura hibrida que combina capas DeltaNet (mecanismo de atencion lineal con estado recurrente) con capas de atencion tradicional, e incluye componentes heredados de Qwen3.5 (etiqueta `qwen3_5`). Esta version no ha sido reentrenada: es una cuantizacion post-entrenamiento realizada por Xylolabs sobre los pesos del modelo base, aplicando cuantizacion en bloque de coma flotante especifica para los tiles de la arquitectura Tensix.

La cuantizacion asigna `bfloat4_b` a las entradas de DeltaNet, las proyecciones Q/K/V de atencion y las capas MLP, y `bfloat8_b` a las salidas de DeltaNet y atencion, manteniendo el resto en BF16. La divergencia media medida frente a BF16 es de 0,0545 de KL. En Blackhole p300c, las capas 0, 16 y 31 alcanzan una PCC de al menos 0,999974, y la decodificacion greedy coincide con Transformers en 30+2/32 (1 chip), 30+2/32 (2 chips) y 31+1/32 (4 chips). No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base; no se detallan en la model card).
- Ejecucion optimizada en hardware Tenstorrent Tensix (Blackhole) mediante tiles empaquetados.
- Compatibilidad con decodificacion greedy verificada frente a Transformers.
- Soporte de ejecucion multi-chip en paralelo de tensor (TP2 y TP4).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia de produccion en aceleradores Tenstorrent: el modelo esta empaquetado en tiles Tensix listos para `tensix-runner`, lo que permite desplegar generacion de texto en Blackhole sin conversion manual de pesos.
- Servicio de chat en ingles y coreano: el modelo soporta ambos idiomas y puede atender conversaciones multi-turno, aunque no se documenta la longitud de contexto.
- Despliegue multi-chip de alto rendimiento: con TP4 en Blackhole se alcanzan 130,67 tok/s de decodificacion sostenida y 5.554 tok/s de prefill (pp512), adecuado para cargas concurrentes.
- Evaluacion de cuantizacion BFP: util como referencia para medir el impacto de block floating point (KL 0,0545) frente a BF16 en pipelines de investigacion.
- Prototipado en entornos de bajo consumo: con 1 chip Blackhole p300c el consumo es de 77,7 W y 1,246 J/tok, apto para despliegues con restricciones energeticas.
- Integracion en pipelines de generacion de codigo o texto tecnico: el modelo base es de proposito general y puede alimentar herramientas de autocompletado o resumen, siempre que se valide la calidad tras la cuantizacion.
- Conversion a BF16 para otros backends: mediante `python -m tensix_bfp.packed unpack` se pueden desempaquetar los tiles y reutilizar los pesos en entornos estándar.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.999,09 | 58,05 | 55,41 | 62,42 | 77,7 | 1,246 |
| `bfp4-packed/` | 2 | 2.920,03 | 77,74 | 77,68 | 88,70 | 131,7 | 1,485 |
| `bfp4-packed/` | 4 | 5.554,28 | 119,62 | 118,19 | 130,67 | 236,2 | 1,807 |

Calidad de cuantizacion: KL media frente a BF16 de 0,0545; PCC >= 0,999974 en capas 0, 16 y 31; coincidencia de decodificacion greedy con Transformers en 30+2/32 (1c/2c) y 31+1/32 (4c). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/VRAM equivalente: no disponible; el repo empaquetado ocupa 9,6 GB.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones de 1, 2 y 4 chips.
- No esta pensado para GPU consumer (RTX 4090, etc.) en su formato empaquetado; para GPU habria que desempaquetar a BF16 y usar el modelo base.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `tensix-bfp-gptq` para desempaquetar tiles a BF16.
- Throughput: 62,42 tok/s sostenidos con 1 chip, 88,70 tok/s con 2 chips y 130,67 tok/s con 4 chips (TP4).
- Eficiencia energetica: 1,246 J/tok con 1 chip; 1,807 J/tok con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 | ~9B (no verificado) | No disponible | Tiles Tensix BFP4/BFP8 | MIT | Tenstorrent Blackhole |
| ornith-ai/Ornith-1.5-9B (base) | ~9B (no verificado) | No disponible | safetensors BF16 | MIT | GPU/CPU generico |
| Modelos Qwen3.5 de tamano similar | No disponible | No disponible | safetensors | Apache 2.0 | GPU/CPU generico |

La comparativa se limita al modelo base y a los componentes Qwen3.5 heredados; no se dispone de datos de benchmarks de tareas para comparar rendimiento frente a alternativas.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia de 0,0545 de KL respecto a BF16; puede degradar tareas sensibles a precision.
- Solo soporta ingles y coreano; no se documenta cobertura de otros idiomas.
- No se dispone de longitud de contexto, datos de entrenamiento ni resultados de benchmarks de tareas.
- El formato empaquetado es especifico de Tenstorrent Tensix; no es portable a GPU sin desempaquetar a BF16.
- La licencia MIT del modelo base convive con componentes Qwen3.5 bajo Apache 2.0; revisar `UPSTREAM_QWEN_LICENSE` y `NOTICE` antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
