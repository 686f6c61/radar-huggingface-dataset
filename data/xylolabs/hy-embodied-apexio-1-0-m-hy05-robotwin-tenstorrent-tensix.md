# Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix

## Resumen

Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix es una exportacion cuantizada del checkpoint RoboTwin de Hy-Embodied-Apexio-1.0, un modelo de vision-lenguaje-accion (VLA) para robotica desarrollado por Tencent Robotics X, Futian Laboratory y Tencent Hy Team, y cuantizado por Xylolabs para la arquitectura Tensix de Tenstorrent. El modelo base es el nucleo PerAction de la familia Hy-Embodied-Apexio-1.0 en su variante de tamano medio (`m`), con HY-Embodied-0.5 como modulo de cognicion (Cognition-Sys1), afinado en el benchmark RoboTwin 2.0 (50 tareas, manipulacion bimanual con aloha-agilex).

El repositorio publica dos exportaciones con pesos empaquetados en tiles para hardware Tenstorrent: `bfp8-packed/` (7,90 GB, formato `bfloat8_b`) y `bfp4-packed/` (4,88 GB, formato `bfloat4_b` de 4,5 bits). Ambas cubren las 845 matrices lineales empaquetables del modelo, mientras que embeddings, MLPs de AdaLN/tiempo, MLPs de vision de 4304 de anchura, proyecciones de E/S de accion, normalizaciones y estadisticas de normalizacion permanecen en BF16.

Es relevante porque demuestra un flujo de cuantizacion reproducible con verificacion de paridad en espacio de pesos frente al checkpoint BF16, y porque permite ejecutar un VLA de 3,26B parametros de accion sobre aceleradores Tensix con margen de latencia para control robotico en tiempo real. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) con expertos de Perception / Action / Prediction; nucleo PerAction de anchura 1664 x profundidad 28 (26 cabezas) mas Cognition-Sys1 HY-Embodied-0.5 (VLM MoT) |
| Parametros totales | No disponible (3,26B en el nucleo PerAction; 4B totales / 2,2B activos en Cognition-Sys1) |
| Parametros activos | 2,2B en Cognition-Sys1 (no disponible para el nucleo PerAction) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed, 7,90 GB) y `bfloat4_b` (bfp4-packed, 4,88 GB, 4,5 bits); resto de tensores en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`), con utilidades de desempaquetado a BF16 |

## Arquitectura y entrenamiento

El modelo base es un VLA organizado en dos componentes. El nucleo PerAction es un Mixture-of-Transformers de anchura 1664 y profundidad 28 con 26 cabezas de atencion, que separa expertos de percepcion, accion y prediccion; acumula 3,26B parametros y produce acciones en espacio articular bimanual con una latencia de accion de 28,1 ms segun la tabla de la familia. El modulo Cognition-Sys1 es el VLM HY-Embodied-0.5 (MoT, 4B totales, 2,2B activos, 32 register tokens), entrenado y con los tokens de objetivo cacheados por subobjetivo. El checkpoint concreto esta post-entrenado sobre RoboTwin 2.0 con el robot aloha-agilex y 50 tareas.

La exportacion de Xylolabs no altera la arquitectura: aplica cuantizacion en bloque con exponente compartido sobre 845 matrices lineales. `bfp8-packed/` usa el redondeo exacto `bfloat8_b` de TT-NN; `bfp4-packed/` usa busqueda de exponente compartido por bloque con `EXP_OFFSETS=(0, -1)`. La paridad en espacio de pesos se midio en CPU con PyTorch 2.15.0 frente al checkpoint BF16: para BFP8, PCC minimo 0,999959, PCC medio 0,999972 y rel-L2 medio 0,00754; para BFP4, PCC minimo 0,991116, PCC medio 0,993867 y rel-L2 medio 0,11055. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas en espacio articular bimanual para manipulacion de objetos (pipeline `robotics`, etiqueta `vla`).
- Percepcion visual y comprension de escena mediante el VLM Cognition-Sys1 (HY-Embodied-0.5) y los expertos de percepcion del MoT.
- Razonamiento de subobjetivos con cache de tokens de objetivo por subobjetivo, orientado a operacion continua ("always-on").
- Prediccion de estados futuros mediante el experto de prediccion del Mixture-of-Transformers.
- Ejecucion en hardware Tenstorrent Tensix (Blackhole/Wormhole) con pesos empaquetados en tiles y formatos `bfloat8_b`/`bfloat4_b`.
- Soporte de tool calling, agentes multi-paso, capacidades multilingues, modo de razonamiento explicito, vision general, audio o generacion de texto libre: no disponibles en la informacion proporcionada.

## Casos de uso

- Manipulacion bimanual en laboratorio con aloha-agilex: el checkpoint esta afinado especificamente en las 50 tareas de RoboTwin 2.0, por lo que puede desplegarse directamente como politica de accion en ese banco de pruebas sin reentrenamiento.
- Control robotico de baja latencia en el borde: con 28,1 ms de latencia de accion en el nucleo PerAction y una exportacion BFP8 de 7,90 GB, encaja en un bucle de control de decenas de hercios sobre un acelerador Tensix dedicado.
- Evaluacion de cuantizacion en robotica: las dos carpetas permiten comparar BFP8 (rel-L2 medio 0,00754) y BFP4 (rel-L2 medio 0,11055) sobre la misma politica y medir la perdida de tasa de exito en RoboTwin antes de fijar un formato de despliegue.
- Investigacion en VLA con presupuesto de memoria reducido: la variante BFP4 de 4,88 GB facilita ejecutar el modelo en tarjetas con poca memoria o en sistemas embebidos, a cambio de una fidelidad de pesos menor.
- Integracion en pipelines de robotica industrial simulada: el modelo puede conectarse a un simulador para generar trayectorias candidatas y filtrar las inviables antes de enviarlas al robot real.
- Reproducibilidad de artefactos cuantizados: el flujo `tensix_bfp.packed verify` y `unpack` permite reconstruir el checkpoint BF16 y auditar la paridad numerica, util en entornos con requisitos de trazabilidad.
- Prototipado de agentes encarnados con cache de subobjetivos: el diseno de Cognition-Sys1 con tokens de objetivo cacheados reduce el coste de replanificacion en tareas de varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (tasa de exito en RoboTwin, MMLU, HumanEval u otros) en la informacion disponible. Los unicos datos numericos son de paridad en espacio de pesos frente al checkpoint BF16:

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 `bfp8-packed/` | 7,90 GB | 845 | 0,999959 | 0,999972 | 0,00754 |
| Xylolabs BFP4 `bfp4-packed/` | 4,88 GB | 845 | 0,991116 | 0,993867 | 0,11055 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,8 GB y las carpetas cuantizadas pesan 7,90 GB (BFP8) y 4,88 GB (BFP4), a lo que hay que sumar activaciones, embeddings y tensores BF16 no empaquetados.
- GPU recomendadas: no disponible. El destino declarado es hardware Tenstorrent Tensix (Blackhole y Wormhole son marcas citadas en el aviso de trademarks), no GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. Las utilidades de verificacion y desempaquetado a BF16 se ejecutan en CPU con PyTorch 2.15.0, pero la inferencia esta orientada a Tensix.
- Opciones de despliegue: el flujo documentado usa `hf download` con `--include "bfp8-packed/*"` y las herramientas `tensix_bfp.packed verify` y `tensix_bfp.packed unpack` del repositorio `XylolabsInc/tensix-bfp-gptq`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,1 ms de latencia de accion para el tier `m` segun la tabla de la familia; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---:|---:|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | no disponible |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | HY-Embodied-0.5 (entrenado) | 1,46B | 17,5 ms | no disponible |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | no disponible |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | RynnBrain1.1 | no disponible | no disponible | no disponible |

La comparativa se limita a los miembros de la propia familia que aparecen en la model card; no hay datos en la informacion proporcionada sobre modelos VLA de otros autores (parametros, contexto, rendimiento o disponibilidad).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; al ser un modelo de accion, el riesgo se traslada a trayectorias o acciones incorrectas, no a texto.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache-2.0, con un archivo adicional `LICENSE_Tencent_HY` que reproduce la licencia del modelo base; conviene revisar ambos antes de uso comercial.
- Ambito muy restringido: el checkpoint esta afinado para RoboTwin 2.0 (aloha-agilex, 50 tareas) y no hay evidencia de generalizacion a otros robots o entornos.
- Dependencia de hardware: los pesos estan empaquetados en tiles Tensix; para usarlos fuera de Tensix hay que desempaquetar a BF16 con `tensix-bfp-gptq`, y no se documenta el rendimiento tras ese paso.
- Perdida de fidelidad en BFP4: el rel-L2 medio de 0,11055 y el PCC minimo de 0,991116 son notablemente peores que en BFP8, por lo que BFP4 requiere validacion de tarea antes de produccion.
- Aviso de marcas: proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
- Revision del modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin/tree/efcbc5d08236b7a7f205a67607323e32384b3490
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/hy-embodied-apexio-1.0-m-hy05-robotwin-tenstorrent-tensix/
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper: https://arxiv.org/abs/2612.13810
- Codigo del modelo base: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Pagina del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Coleccion de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
