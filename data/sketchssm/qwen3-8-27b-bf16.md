# SketchSSM/Qwen3.8-27B-BF16

## Resumen

SketchSSM/Qwen3.8-27B-BF16 es un fichero de calibración portable del proyecto SketchSSM (SNU-ARC) para el modelo base Qwen/Qwen3.8-27B, una variante de Qwen3.8 con arquitectura Gated DeltaNet (modelo de espacio de estados recurrente). El repositorio no contiene pesos: contiene `calibration.pt`, de 32.130.565 bytes, con la base de sketches compartida por grupos de cabezas, las puntuaciones de asignación Full-Gram y los índices de las 48 capas recurrentes calibradas.

Su función es habilitar la compresión de estado del modelo base en tiempo de carga: a partir de este fichero se derivan tablas de rango por cabeza y frames ordenados para un rango medio (mean rank) objetivo, lo que permite sustituir cabezas recurrentes densas por cabezas con sketch de rango reducido. Es relevante ahora porque el soporte de SketchSSM en vLLM (`--sketchssm`) permite aplicar esa asignación de rangos directamente al servir Qwen3.8 27B, sin recalibrar, siempre que se use exactamente la revisión de pesos BF16 con la que se generó.

La licencia es Apache 2.0, heredada del repositorio SketchSSM, con la advertencia explícita del autor de que, al derivarse de los pesos del modelo base, su uso queda sujeto también a la licencia de dicho modelo base. El repositorio tenía 0 descargas y 0 likes en el momento de la consulta y no declara idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Contenedor de calibración para modelo base Gated DeltaNet (state-space-model recurrente); 48 capas recurrentes entre las 62 indexadas |
| Parametros totales | No disponible (el repositorio no contiene pesos del modelo; el nombre indica 27B para el base) |
| Parametros activos | No disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos del modelo base con los que se calibro); el fichero de calibracion contiene `omega` en float32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (derivado de pesos del modelo base, sujeto adicionalmente a la licencia de este) |
| Formato de pesos | `calibration.pt` (checkpoint PyTorch, carga con `torch.load(..., weights_only=True)`); no contiene pesos en safetensors ni GGUF |

Detalles del fichero de calibracion:

| Campo | Valor |
|---|---|
| Modelo base | Qwen3.8 27B (Gated DeltaNet) |
| Revision de pesos base | `37561816e66b5b9153b1b64c10968c18c1e6f4a0` |
| Capas recurrentes | 48 (capas 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22, 24, 25, 26, 28, 29, 30, 32, 33, 34, 36, 37, 38, 40, 41, 42, 44, 45, 46, 48, 49, 50, 52, 53, 54, 56, 57, 58, 60, 61, 62) |
| Cabezas de estado por capa | 48 |
| Dimension de clave K / valor V | 128 / 128 |
| Grupos de base por capa | 16 |
| Ventana W | 16 |
| Factor de borrado (erase factor) | si |
| Tope de rango de asignacion | 60 |
| Tensor `omega` | float32, forma (48, 16, 78, 128) |
| Tamano de fichero | 32.130.565 bytes |

## Arquitectura y entrenamiento

El modelo base, Qwen3.8 27B, sigue una arquitectura Gated DeltaNet, un modelo de espacio de estados con actualizaciones delta con compuerta, no un transformer puro. Las capas recurrentes estan intercaladas con otras capas: de las 62 capas indexadas en el fichero, 48 son recurrentes, con 48 cabezas de estado por capa y dimensiones K y V de 128. SketchSSM no reentrena el modelo: aproxima el estado recurrente mediante una base de sketches compartida por grupos (16 grupos por capa) y asigna rangos por cabeza segun puntuaciones Full-Gram, con un tope de rango de 60.

La calibracion se genero con el pipeline publico del repositorio SketchSSM en la version 0.1.15, usando `collect.yaml` del propio repositorio y los pesos BF16 del modelo base en la revision indicada. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO, ya que no hay entrenamiento de un modelo nuevo. El fichero incluye `manifest.json` con los SHA-256 de `calibration.pt` y los resultados verificados para los rangos medios probados (2, 4, 8 y 16), donde las tablas derivadas coinciden exactamente con las del bundle.

## Capacidades

- No es un modelo generativo: es un fichero de calibracion, por lo que las capacidades de generacion de texto, razonamiento, codigo, matematicas o vision pertenecen al modelo base Qwen3.8 27B y no se detallan en la informacion disponible.
- Derivacion de tablas de rango por cabeza y de frames ordenados para un rango medio objetivo (verificados los rangos medios 2, 4, 8 y 16).
- Asignacion de rangos bajo demanda con el soporte de SketchSSM en vLLM (`--sketchssm` y `--sketchssm-mean-rank`).
- Exportacion de frames con el paquete SketchSSM (`python -m sketchssm.calibration export`).
- Carga segura del fichero con `torch.load(..., weights_only=True)`.
- Verificacion de integridad mediante `manifest.json` (SHA-256).
- No incluye pesos del modelo ni tokens de chat; no aplica soporte de tool calling, agentes, modo thinking, vision ni audio en este repositorio.

## Casos de uso

- Servir Qwen3.8 27B con estado recurrente comprimido: pasar `--sketchssm SketchSSM/Qwen3.8-27B-BF16 --sketchssm-mean-rank 8` a vLLM y `--mamba-ssm-cache-dtype float32` permite cargar el modelo con las cabezas recurrentes asignadas al rango medio elegido, reduciendo el estado por cabeza (con rango medio 8 se obtienen 3 cabezas densas y 2301 con sketch sobre 2304 totales).
- Ajuste de la relacion calidad/memoria en despliegue: para un rango medio 16 se asignan 61 cabezas densas y 2243 con sketch, frente a 0 y 2304 con rango medio 2; permite elegir el punto de compromiso segun la VRAM disponible.
- Exportacion offline de frames para integraciones propias: descargar `calibration.pt` con `hf download` y ejecutar `python -m sketchssm.calibration export --mean-rank N --out frames.pt` para obtener frames consumibles fuera de vLLM.
- Investigacion en modelos de espacio de estados: el fichero documenta la base de sketches, los grupos y las puntuaciones Full-Gram de un modelo de 27B, util como referencia para estudiar aproximaciones de bajo rango del estado recurrente.
- Verificacion de reproducibilidad: comparar la carga de `calibration.pt` y el manifiesto frente a las tablas de rango conocidas (2, 4, 8, 16) para validar que los pesos base usados son exactamente la revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`.
- Evaluacion de sensibilidad a precision: el propio autor indica que la base y las puntuaciones dependen de los pesos, por lo que este fichero sirve como punto de partida para calibrar en paralelo otros checkpoints o precisiones y comparar el efecto en los rangos asignados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta resultados de verificacion interna: para rangos medios 2, 4, 8 y 16 las tablas derivadas coinciden con las tablas del bundle y los frames exportados coinciden con los de la ruta de exportacion del bundle.

| Rango medio | Cabezas densas | Cabezas con sketch | Total |
|---|---|---|---|
| 2 | 0 | 2304 | 2304 |
| 4 | 1 | 2303 | 2304 |
| 8 | 3 | 2301 | 2304 |
| 16 | 61 | 2243 | 2304 |

## Requisitos de hardware

- El repositorio de calibracion ocupa 0,0 GB y el fichero `calibration.pt` mide 32.130.565 bytes: los requisitos de memoria de la calibracion son despreciables frente a los de los pesos (el tensor `omega` es float32 de forma (48, 16, 78, 128), unos 30,6 millones de elementos).
- VRAM para inferencia: no disponible en la informacion proporcionada; depende de los pesos BF16 del modelo base Qwen3.8 27B, que no se detallan.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se aportan datos de memoria de los pesos).
- Opciones de despliegue: vLLM con soporte SketchSSM (`vllm serve ... --sketchssm ... --sketchssm-mean-rank N --mamba-ssm-cache-dtype float32`) y el paquete Python `sketchssm` (version 0.1.15 documentada) para exportar frames. No hay informacion sobre llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que el rango en uso se asigna dinamicamente al cargar el modelo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros ficheros de calibracion de SketchSSM para este u otros modelos base, ni mediciones de rendimiento que permitan comparar.

| Modelo | Contenido | Licencia | Disponibilidad |
|---|---|---|---|
| SketchSSM/Qwen3.8-27B-BF16 | Calibracion (sketch + puntuaciones Full-Gram), 32.130.565 bytes | Apache 2.0 (sujeta tambien a la del base) | Repositorio HF publico |
| Qwen/Qwen3.8-27B (base) | Pesos BF16 del modelo Gated DeltaNet | No disponible en la informacion | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No contiene pesos del modelo: no sirve por si solo para inferencia; requiere Qwen/Qwen3.8-27B en BF16.
- Dependencia estricta de la revision: los pesos base deben ser exactamente `37561816e66b5b9153b1b64c10968c18c1e6f4a0`; para otra precision o checkpoint hay que recalibrar.
- Solo se verifican los rangos medios 2, 4, 8 y 16; otros rangos se asignan con la misma regla pero no estan validados en la documentacion.
- Restricciones de licencia: aunque el fichero es Apache 2.0, el autor indica que, al derivarse de los pesos del modelo base, debe usarse respetando tambien la licencia del modelo base, no detallada en la informacion.
- Repositorio sin senal de adopcion (0 descargas, 0 likes) y creado y actualizado el mismo dia, lo que reduce la evidencia externa sobre su fiabilidad en produccion.
- No se documentan sesgos del modelo base, riesgo de alucinacion, limites de idioma ni longitud de contexto; estas evaluaciones deben obtenerse de la documentacion del modelo base.
- Soporte limitado de herramientas: la unica ruta de despliegue documentada es vLLM con `--sketchssm` y el paquete `sketchssm`; no hay informacion sobre otros runners.
- La guia de calibracion y los detalles de claves del fichero estan en el repositorio de GitHub, no en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SketchSSM/Qwen3.8-27B-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guia de calibracion (fichero portable): https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
