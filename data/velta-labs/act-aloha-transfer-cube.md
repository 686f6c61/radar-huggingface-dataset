# velta-labs/act-aloha-transfer-cube

## Resumen

`velta-labs/act-aloha-transfer-cube` es un export en fichero unico (formato `.velta`) del modelo de politica robotica `lerobot/act_aloha_sim_transfer_cube_human`, un ACT (Action Chunking Transformer) entrenado en el simulador ALOHA para la tarea de transferencia de cubos. Lo publica velta-labs, autor de la libreria de inferencia Velta, y su proposito es permitir el despliegue en el borde (edge) sin dependencias de PyTorch ni de LeRobot.

El artefacto compila en un solo fichero autodescriptivo de 33,4 MiB (frente a los 207 MB de los safetensors originales en PyTorch) con aritmetica mixta `bf16-int8`, e incluye el backbone de vision ResNet-18, el encoder/decoder transformer, la normalizacion de imagen ImageNet, la normalizacion de estado y la desnormalizacion de acciones. La interfaz es la de una politica de imitacion: recibe una imagen de camara superior de 480x640 y un vector de estado de 14 dimensiones, y devuelve un chunk de 100 acciones de 14 dimensiones.

Su relevancia actual es de infraestructura mas que de investigacion: demuestra un flujo de exportacion reproducible desde LeRobot a un runtime C11/NumPy con latencias de milisegundos en CPU y GPU, lo que facilita llevar politicas de manipulacion a hardware de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer): backbone ResNet-18 + encoder/decoder transformer |
| Parametros totales | no disponible (fichero de 33,4 MiB en bf16-int8; el original PyTorch ocupa 207 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion `n_obs_steps=1` y chunk de accion `chunk_size=100`, `n_action_steps=100` |
| Tipos de cuantizacion | `bf16-int8` (aritmetica mixta bfloat16 / int8) |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.velta` (fichero unico autodescriptivo, 35.021.756 bytes); origen en safetensors PyTorch |
| Entrada 0 | `observation.images.top`, `float32[1, 3, 480, 640]` |
| Entrada 1 | `observation.state`, `float32[1, 14]` |
| Salida 0 | `action`, `float32[1, 100, 14]` |
| Grafo de inferencia | 277 pasos, arena de activaciones de 14,1 MB |
| Metadatos embebidos | `velta.lerobot.v1` |
| SHA-256 del fichero | `3b6111ebd1391fd9c5f83deba31f1e738c3ecfee59a88e12ef641de6fad4f345` |
| Revision base | `27aff44aa5fd` de `lerobot/act_aloha_sim_transfer_cube_human` |

## Arquitectura y entrenamiento

El modelo subyacente es un ACT, una politica de imitacion que combina un backbone convolucional ResNet-18 para procesar la imagen de la camara superior con un transformer encoder/decoder que fusiona la representacion visual con el estado del robot (14 dimensiones) y predice un chunk de 100 acciones consecutivas de 14 dimensiones. La prediccion por chunks reduce el error de acumulacion tipico de las politicas paso a paso y permite ejecutar `n_action_steps=100` acciones por inferencia.

El export de velta-labs no reentrena el modelo: convierte los pesos del checkpoint `lerobot/act_aloha_sim_transfer_cube_human` (revision `27aff44aa5fd`) a aritmetica `bf16-int8` y los empaqueta junto con el grafo (277 pasos), la normalizacion de imagen ImageNet, la normalizacion de estado y la desnormalizacion de acciones. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de episodios, el numero de tokens ni si se aplico RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la informacion proporcionada.

La innovacion tecnica destacable es la portabilidad: el fichero `.velta` es autodescriptivo y se ejecuta con un runtime C11 independiente (`velta-run`) o con un wheel de Python que solo requiere NumPy, sin PyTorch ni LeRobot en tiempo de despliegue.

## Capacidades

- Generacion de acciones de manipulacion robotica: predice chunks de 100 acciones de 14 grados de libertad a partir de una imagen y un estado.
- Politica de imitacion visuomotora para la tarea simulada de transferencia de cubos en ALOHA.
- Procesamiento de vision integrado: ResNet-18 con normalizacion ImageNet embebida, sin preprocesado externo.
- Normalizacion y desnormalizacion de estado/acciones incluidas en el fichero.
- Ejecucion determinista y reproducible: `cpu exact` y `cuda exact` coinciden bit a bit (0 ULP de diferencia).
- Dos modos de ejecucion: `exact` (mayor fidelidad numerica) y `fast` (menor latencia).
- Inferencia en CPU y en GPU con el mismo artefacto.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision general, audio ni modo de pensamiento; es exclusivamente una politica de control.

## Casos de uso

- Control de un brazo ALOHA en simulacion: el modelo se usa como politica cerrada en bucle dentro del simulador, alimentando `observation.images.top` y `observation.state` y ejecutando las acciones del chunk devuelto. Es adecuado porque reproduce la interfaz exacta de LeRobot (`chunk_size=100`) sin cargar el stack de entrenamiento.
- Despliegue en robot de bajo coste: al requerir solo NumPy o el binario C11, puede ejecutarse en una CPU x86-64 de 8 hilos con 28,5 ms por chunk en modo `fast`, lo que permite montar la politica en un PC industrial sin GPU dedicada.
- Integracion en pipelines de evaluacion offline: el CLI `velta-run bench` permite medir latencia y comparar exportaciones de forma reproducible en CI, sin instalar PyTorch.
- Prototipado de politicas de imitacion: sirve como referencia para exportar otros checkpoints de LeRobot al formato `.velta` con el comando `velta export lerobot ... --arithmetic bf16-int8`.
- Validacion numerica de cuantizacion: el error maximo absoluto de 0,0181 y medio de 0,0036 frente a LeRobot en float32 permite estudiar el impacto de `bf16-int8` en la salida de acciones antes de desplegar.
- Inferencia en GPU de consumo: en una RTX 3090 el chunk se resuelve en 2,4 ms en modo `fast`, adecuado para bucles de control de alta frecuencia en laboratorio.
- Empaquetado de modelos para distribucion: el fichero unico de 33,4 MiB con SHA-256 publicado simplifica la distribucion y verificacion de integridad de la politica en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (tasa de exito en el simulador) en la informacion disponible. Los unicos datos numericos son de fidelidad y latencia del export:

| Metrica | Valor |
|---|---|
| Error maximo absoluto de accion vs. LeRobot eager float32 | 0,0181 |
| Error medio absoluto de accion vs. LeRobot eager float32 | 0,0036 |
| Diferencia `cpu exact` vs. `cuda exact` | 0 ULP (bit a bit) |
| Latencia `cpu exact` (x86-64, 8 hilos) | 55,5 ms por chunk de 100 pasos |
| Latencia `cpu fast` (x86-64, 8 hilos) | 28,5 ms por chunk de 100 pasos |
| Latencia `cuda exact` (RTX 3090) | 8,2 ms por chunk de 100 pasos |
| Latencia `cuda fast` (RTX 3090) | 2,4 ms por chunk de 100 pasos |

Las latencias se midieron con 15 ejecuciones en caliente por chunk de 100 pasos. La comparacion numerica se hizo sobre una observacion sintetica de humo; no se reevaluo el exito de rollout simulado o fisico en este export.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero pesa 33,4 MiB y la arena de activaciones es de 14,1 MB, por lo que el consumo es del orden de decenas de MB, muy por debajo de cualquier GPU de consumo.
- GPU recomendadas: NVIDIA RTX 3090 medida en la documentacion (2,4 ms en `fast`, 8,2 ms en `exact`); cualquier GPU con soporte CUDA deberia ser suficiente dado el tamano.
- CPU: x86-64 con 8 hilos ejecuta el chunk en 28,5 ms (`fast`) y 55,5 ms (`exact`); cabe en CPU de escritorio sin GPU.
- GPU de consumo: si, cabe holgadamente en cualquier RTX o equivalente; no se publican medidas para modelos concretos distintos de la RTX 3090.
- Opciones de despliegue: runtime Velta (wheel de Python con NumPy o CLI C11 `velta-run`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput estimado: aproximadamente 35 chunks/s en CPU `fast` y 417 chunks/s en RTX 3090 `fast` (calculado a partir de las latencias publicadas; no reportado directamente por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `velta-labs/act-aloha-transfer-cube` | no disponible (33,4 MiB bf16-int8) | `chunk_size=100`, `n_obs_steps=1` | Apache-2.0 | `.velta` | Export single-file, runtime NumPy/C11, latencias publicadas |
| `lerobot/act_aloha_sim_transfer_cube_human` | no disponible (207 MB PyTorch) | `chunk_size=100`, `n_obs_steps=1` | Apache-2.0 | safetensors | Modelo base; requiere PyTorch y LeRobot |
| Otras politicas ACT de LeRobot | no disponible | no disponible | Apache-2.0 (segun repo) | safetensors | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de benchmarks de tarea para establecer una comparativa de rendimiento frente a alternativas como Diffusion Policy o VQ-BeT; la comparativa se limita a formato, licencia y requisitos de despliegue.

## Limitaciones y advertencias

- El modelo esta entrenado para una unica tarea simulada (transferencia de cubos en ALOHA); no generaliza a otras tareas ni a robots distintos sin reentrenamiento.
- No se ha reevaluado la tasa de exito del rollout simulado o fisico tras la cuantizacion `bf16-int8`; solo se verifico la fidelidad numerica de las acciones (error maximo 0,0181).
- La cuantizacion int8 introduce desviaciones en las acciones que pueden acumularse en rollouts largos; el modo `exact` reduce la latencia pero no elimina el error de cuantizacion.
- Depende de la camara superior (`observation.images.top`) a resolucion fija 480x640 y de un vector de estado de 14 dimensiones; no admite otras entradas sin reexportar.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre la composicion demografica o de escenarios del simulador.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de acciones fuera de distribucion ante observaciones no vistas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el export deben conservar la atribucion a LeRobot y a velta-labs.
- El proyecto Velta esta en version v0.1.0; la estabilidad de la API y del formato `.velta` no esta garantizada a largo plazo.
- No se publican datos de parametros totales ni de arquitectura interna detallada mas alla de ResNet-18 + transformer encoder/decoder.

## Enlaces

- Hugging Face: https://huggingface.co/velta-labs/act-aloha-transfer-cube
- Modelo base: https://huggingface.co/lerobot/act_aloha_sim_transfer_cube_human
- Repositorio Velta: https://github.com/velta-labs/velta
- Releases Velta v0.1.0: https://github.com/velta-labs/velta/releases/tag/v0.1.0
