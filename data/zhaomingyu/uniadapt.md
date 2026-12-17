# zhaomingyu/uniadapt

## Resumen

UniAdapt es un proyecto de investigación (scaffold de código, no un modelo listo para usar) centrado en codificación de audio universal en streaming a bajo bitrate. Lo desarrolla el usuario zhaomingyu y su propuesta es un enrutado presupuestado con conciencia semántica: un controlador causal predice la ganancia acústica y semántica de cada capa RVQ candidata y un asignador online convierte esas ganancias en una profundidad de prefijo y un identificador de experto compartido por trama.

El repositorio no contiene pesos entrenados ni datasets: es un esqueleto de investigación limpio construido a partir de tres líneas previas (backbone de códec causal a 48 kHz, asignación adaptativa de profundidad RVQ por trama y supervisión semántica consciente de bitrate). El tamaño del repo (2,3 GB) se explica por el código y artefactos auxiliares, no por un checkpoint publicado.

Su relevancia es académica: según la model card, a fecha de 24 de agosto de 2026 están completos los experimentos cuantitativos principales, el test artist-disjoint de MTG-Jamendo, la recuperación Clotho, la comparación emparejada con EnCodec y un estudio MUSHRA de tres dominios con 20 oyentes. Queda trabajo de ablaciones, estadísticas consolidadas y redacción del paper.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (scaffold de investigación sobre backbone de códec de audio causal tipo UniStream, con RVQ y controlador causal) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio no incluye checkpoints) |

## Arquitectura y entrenamiento

El diseño se articula alrededor de la "utilidad marginal bajo un presupuesto exacto de tasa". Un controlador causal acústico/semántico predice ganancias para cada capa RVQ o experto candidato; un asignador primal-dual online con histéresis y tiempo de permanencia (dwell time) traduce esas ganancias en una profundidad de prefijo y un único ID de experto compartido por trama. El bitstream real almacena los códigos activos más mapas de profundidad y experto comprimidos mediante RLE. El backbone previsto es un códec universal causal a 48 kHz, conectado a través de un adaptador estilo UniStream (`UniStreamAdapter`).

El scaffold implementa: controlador de utilidad marginal, puerta semántica consciente de tasa, asignador online primal-dual, implementación de referencia de RVQ con expertos y salida temprana por prefijo, bitstream dinámico decodificable con mapas laterales RLE, wrapper de profesor semántico congelado que preserva gradientes hacia el audio reconstruido, cargador de configuración, punto de entrada de entrenamiento del controlador y pruebas unitarias de causalidad, gradientes semánticos, equivalencia de salida temprana, ida y vuelta del bitstream y contabilidad exacta de tasa. Las etapas de entrenamiento previstas son: validar el encoder/decoder UniStream congelado, generar etiquetas de utilidad marginal offline, entrenar el controlador causal independiente de tasa, ejecutar asignación causal online con contabilidad exacta de bits y, opcionalmente, afinar el cuantizador/decoder a tasas objetivo muestreadas. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Codificación y decodificación de audio en streaming a bajo bitrate con asignación dinámica de profundidad RVQ.
- Enrutado consciente de presupuesto de tasa con contabilidad exacta de bits (índices de código, mapa de profundidad, mapa de experto, cabecera y relleno de bytes).
- Salida temprana por prefijo: las capas RVQ activas forman siempre un prefijo.
- Supervisión semántica mediante profesor congelado, ausente en la inferencia de despliegue.
- Sondas de evaluación incluidas: ASR con tokens congelados, verificación de locutor, clasificación de eventos, etiquetado musical y recuperación audio-texto.
- Streaming de forma de onda online con presupuesto exacto y medición de RTF, latencia e información lateral.
- Generación de estímulos MUSHRA en tres dominios con mapeo ciego de condiciones.
- No es un modelo de lenguaje: no hay generación de texto, razonamiento, código ni tool calling.

## Casos de uso

- Investigación en códecs neuronales de audio: el scaffold sirve como base reproducible para experimentar con asignación adaptativa de profundidad RVQ y comparar frente a códecs de tasa fija como EnCodec.
- Streaming de audio a bajo bitrate en redes con ancho de banda variable: el asignador primal-dual ajusta la profundidad por trama según el presupuesto disponible, manteniendo un bitstream decodificable.
- Evaluación perceptual controlada: la generación de estímulos MUSHRA en tres dominios con mapeo ciego permite validar calidad subjetiva con oyentes humanos.
- Recuperación audio-texto: las sondas de recuperación (Clotho) permiten medir si la supervisión semántica mejora la representación para búsqueda multimodal.
- Etiquetado musical y clasificación de eventos: las sondas congeladas evalúan la utilidad de los códigos para tareas downstream sin reentrenar el backbone.
- Verificación de locutor y ASR: las sondas de tokens congelados permiten comprobar cuánta información lingüística y de identidad sobrevive a la cuantización.
- Reproducción de experimentos: las instrucciones de reinicio en `PROJECT_PROGRESS.md` y el smoke test (`scripts/smoke_test.py --config configs/debug.yaml`) permiten retomar el estado exacto del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que los experimentos principales están completos (MTG-Jamendo artist-disjoint, Clotho, comparación emparejada con EnCodec y MUSHRA con 20 oyentes), pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada: no disponible (no hay checkpoints publicados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el proyecto se ejecuta como código Python con pruebas unitarias (`python3 -m unittest discover -s tests -v`) e instalación editable opcional (`pip install -e .`).
- Latencia y throughput: el scaffold mide RTF y latencia en el streaming online con presupuesto exacto, pero no se publican valores concretos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniAdapt | no disponible | no disponible | no disponible (experimentos completos sin cifras publicadas) | no disponible | Scaffold de código, sin pesos |
| EnCodec | no disponible en la información | no disponible | Comparación emparejada mencionada en la model card, sin cifras | no disponible | no disponible |
| UniStream | no disponible | no disponible | Checkpoint existente citado como integrable | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio es un scaffold de investigación: no incluye datasets, checkpoints ni código de experimentos heredado, por lo que no puede usarse directamente como modelo en producción.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido.
- No se especifican idiomas soportados ni dominio de audio cubierto más allá de las tareas de sonda mencionadas.
- La model card advierte de "known correctness issues" documentados en `PROJECT_PROGRESS.md`; conviene revisarlos antes de reutilizar el código.
- El profesor semántico solo existe en entrenamiento; cualquier evaluación semántica en despliegue depende de las sondas congeladas.
- Los resultados de benchmarks no están publicados en la información disponible, por lo que no es posible verificar afirmaciones de calidad.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de un LLM, pero no hay información sobre sesgos del códec ni sobre su comportamiento fuera de los dominios evaluados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhaomingyu/uniadapt
- `PROJECT_PROGRESS.md` (referenciado en la model card, dentro del repositorio): https://huggingface.co/zhaomingyu/uniadapt/blob/main/PROJECT_PROGRESS.md
