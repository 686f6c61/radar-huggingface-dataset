# Xylolabs/openpilot-QCS6490

## Resumen

**openpilot-QCS6490** es un paquete de binarios de contexto QNN cuantizados para el Hexagon HTP v68 de Qualcomm, publicado por Xylolabs, que cubre 61 grafos de la pila de conduccion asistida `commaai/openpilot` (35 grafos de conduccion y 26 de monitorizacion del conductor, desde la version `v0.8.0` hasta `Scarab` y `Super Leicht 2`). No es un modelo de lenguaje generativo, sino una coleccion de redes neuronales de percepcion y control compiladas para ejecutarse sobre la NPU Hexagon del SoC QCS6490 (plataforma DragonWing).

El paquete resuelve un problema de despliegue en el borde: llevar los modelos de openpilot a la NPU del QCS6490 con cuantizacion `W8A16` y `W8A8` y un formato de ejecucion especifico (`onnxruntime-qnn`, `soc_model=93`, `vtcm_mb=2`). La relevancia actual es que permite ejecutar inferencia de conduccion a alta frecuencia (hasta 287,99 FPS en los grafos ligeros y 157,50 FPS en los grafos principales en modo `burst`) con una perdida de paridad minima frente a FP32 (coseno de 0,9996 en `W8A16`).

El repositorio ocupa 2,1 GB y se distribuye bajo licencia MIT heredada de `commaai/openpilot`. El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de percepcion/control de openpilot compiladas a binarios de contexto QNN Hexagon HTP v68 (no es un transformer de lenguaje) |
| Parametros totales | No disponible (se publican tamanos de binario, no recuentos de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de vision/control) |
| Tipos de cuantizacion | W8A16 y W8A8 |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT (de commaai/openpilot; scripts de empaquetado y exportacion QNN con copyright de Jiyong Youn y Xylolabs Inc.) |
| Formato de pesos | Binarios de contexto QNN Hexagon HTP v68, ejecutados via `onnxruntime-qnn` |
| SoC objetivo | QCS6490 (DragonWing), `soc_model=93`, `vtcm_mb=2` |
| Cobertura | 61 grafos (35 de conduccion + 26 de monitorizacion del conductor) |
| Tamano del repo | 2,1 GB |

## Arquitectura y entrenamiento

El paquete no entrena modelos propios: toma los grafos de `commaai/openpilot` (redes de vision para percepcion de carretera y redes de monitorizacion del conductor) y los exporta y compila a binarios de contexto QNN para el Hexagon Tensor Processor v68 del QCS6490. La cuantizacion se aplica en dos variantes: `W8A16` (pesos en 8 bits, activaciones en 16 bits), que preserva mejor la fidelidad numerica, y `W8A8` (pesos y activaciones en 8 bits), que maximiza el rendimiento a costa de una mayor deriva numerica.

La innovacion tecnica destacable es la compilacion de contexto HTP v68 con configuracion fija de `soc_model=93` y `vtcm_mb=2`, junto con la evaluacion de paridad cuantizada mediante coseno frente a FP32 sobre 30 fotogramas retenidos de un Kia EV6. Los grafos principales (`Springbock`/`Crumbly Cheddar`, `Scarab`, `Cheddar`) ocupan alrededor de 40-43 MB por binario, mientras que los grafos ligeros (`Super Leicht 2`) ocupan entre 5,7 y 6,0 MB. No se documentan datos de entrenamiento, composicion del dataset ni procesos de RLHF/DPO, al no ser modelos entrenados por este autor.

## Capacidades

- Inferencia de percepcion de conduccion: 35 grafos de conduccion de openpilot (deteccion de carril, objetos, trayectoria, etc.).
- Monitorizacion del conductor: 26 grafos de driver monitoring (seguimiento ocular, estado del conductor).
- Ejecucion acelerada en NPU: compilacion especifica para Hexagon HTP v68 con `onnxruntime-qnn`.
- Doble precision cuantizada: variantes `W8A16` (alta fidelidad) y `W8A8` (alto rendimiento).
- Compatibilidad de versiones: cobertura desde openpilot `v0.8.0` hasta `Scarab` y `Super Leicht 2`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- **Despliegue de openpilot en hardware QCS6490**: ejecutar los grafos de conduccion directamente en la NPU Hexagon del DragonWing, con `onnxruntime-qnn`, para reducir la carga de CPU y la latencia en el bucle de control.
- **Monitorizacion del conductor en vehiculo**: los 26 grafos de driver monitoring permiten detectar distraccion o somnolencia en tiempo real con latencias de 3,47-5,93 ms en los grafos ligeros `Super Leicht 2`.
- **Prototipado y evaluacion de cuantizacion**: comparar `W8A16` frente a `W8A8` con la metrica de paridad coseno publicada (0,9996 frente a 0,9762 en `Springbock`) para decidir el compromiso fidelidad/rendimiento en produccion.
- **Benchmarking de NPU**: usar el paquete junto con `XylolabsInc/npu-benchmarks` para medir throughput y latencia en modo `burst` sobre el QCS6490.
- **Integracion en pipelines de conduccion asistida**: sustituir la ejecucion en CPU por binarios HTP v68 para alcanzar 114,25-157,50 FPS en los grafos principales y 168,73-287,99 FPS en los ligeros.
- **Validacion de paridad numerica**: emplear los valores de coseno frente a FP32 de `BENCHMARKS.md` para auditar la deriva introducida por la cuantizacion antes de desplegar en vehiculo.
- **Investigacion en edge AI automotriz**: servir como referencia reproducible de exportacion QNN (`soc_model=93`, `vtcm_mb=2`) para otros modelos de percepcion.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) sobre 30 fotogramas retenidos de un Kia EV6:

| Modelo | Precision | Binario | Throughput | Mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| Springbock / Crumbly Cheddar | W8A16 | 42,7 MB | 114,25 FPS | 8,753 ms | 0,999612 |
| Springbock / Crumbly Cheddar | W8A8 | 42,5 MB | 157,50 FPS | 6,349 ms | 0,976225 |
| Super Leicht 2 | W8A16 | 6,0 MB | 168,73 FPS | 5,927 ms | 0,999370 |
| Super Leicht 2 | W8A8 | 5,7 MB | 287,99 FPS | 3,472 ms | 0,977452 |
| Scarab (2026-12-14) | W8A16 | 40,7 MB | Pendiente de placa | - | 0,999661 |
| Scarab (2026-12-14) | W8A8 | 40,5 MB | Pendiente de placa | - | 0,971217 |
| Cheddar (2026-11-17) | W8A16 | 40,7 MB | Pendiente de placa | - | 0,999699 |
| Super Leicht (v0.11.2 DM) | W8A16 | 5,7 MB | Pendiente de placa | - | 0,999622 |

El indice completo de los 61 grafos, tamanos de binario y paridad coseno esta en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- **Hardware objetivo**: SoC Qualcomm QCS6490 (plataforma DragonWing) con Hexagon HTP v68; no es ejecutable en GPU de escritorio ni en CPU generica como destino previsto.
- **VRAM/ memoria**: no aplica VRAM de GPU; se ejecuta en la NPU Hexagon con `vtcm_mb=2` (2 MB de memoria VTCM configurada) y los binarios ocupan entre 5,7 y 42,7 MB.
- **GPU recomendadas**: no aplica; el destino es la NPU Hexagon. No se documentan requisitos para A100, H100 o RTX 4090.
- **Consumer GPU**: no procede; el paquete esta compilado para HTP v68, no para CUDA.
- **Despliegue**: `onnxruntime` + `onnxruntime-qnn`, con `huggingface-hub` para descarga y el script `run_openpilot_qc.py` incluido.
- **Latencia y throughput**: 3,472-8,753 ms de mediana y 114,25-287,99 FPS en modo `burst` segun grafo y precision (ver tabla de benchmarks).

## Comparativa con modelos similares

No disponible. El paquete es especifico de openpilot sobre QCS6490 y no se han proporcionado datos de alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- **Vinculacion a hardware**: los binarios son especificos de Hexagon HTP v68 con `soc_model=93` y `vtcm_mb=2`; no son portables a otras NPU o GPU sin recompilacion.
- **Deriva de cuantizacion**: `W8A8` reduce la paridad coseno hasta 0,971217-0,977452 frente a FP32, lo que puede afectar a la precision de percepcion en escenarios criticos; `W8A16` mantiene valores de 0,9994-0,9997.
- **Estado de algunos checkpoints**: `Scarab`, `Cheddar` y checkpoints historicos figuran como "Pending board", sin mediciones en silicio QCS6490 real.
- **Sin datos de sesgo o alucinacion**: al no ser un modelo de lenguaje, no aplican sesgos linguisticos ni alucinacion textual, pero no se documentan evaluaciones de robustez en condiciones de conduccion adversas.
- **Licencia**: MIT heredada de commaai/openpilot; los scripts de empaquetado y exportacion QNN tienen copyright de Jiyong Youn y Xylolabs Inc. Se debe revisar `NOTICE` para atribuciones.
- **Marcas registradas**: proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- **Sin soporte linguistico ni de agentes**: no es un modelo de proposito general; no debe evaluarse como LLM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-QCS6490
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-qc/
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de scripts de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Proyecto openpilot: https://github.com/commaai/openpilot
