# SeonghuJeon/fermata-gate

## Resumen

Fermata-gate es un clasificador binario de compuerta (gate) desarrollado por SeonghuJeon en el contexto del benchmark CollaParte, un entorno bimanual en el que una política "ego" controla el brazo izquierdo mientras un compañero no controlado reproduce un movimiento grabado en el brazo derecho. El modelo resuelve un problema concreto de robótica colaborativa: detectar cuándo el compañero se detiene antes de su señal, de modo que la política pueda mantener la pose en espera en lugar de ejecutar movimientos prematuros. No es un modelo generativo ni un VLA completo, sino un componente auxiliar de 2,3 MB que se acopla a políticas de acción ya existentes.

El modelo se apoya en características DINO extraídas de la cámara de cabeza (head camera) con un historial de 4 fotogramas, y predice si el brazo ego debe esperar al compañero. Forma parte de la familia de métodos Fermata descritos en el paper *Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners*, junto con Fermata-hold (entrenamiento sobre la pose mantenida durante las esperas) y Fermata-mask (eliminación de la partida de la función de pérdida). La compuerta se reutiliza sin cambios sobre cuatro políticas base distintas (pi0.5, DP, FastWAM y VPP2), lo que sugiere que su diseño es independiente de la arquitectura de la política.

Su relevancia radica en que aborda un fallo específico de los sistemas de control por chunks (VLA y world-action policies): la desincronización temporal con agentes no controlados. En lugar de reentrenar la política completa, Fermata-gate añade una capa de decisión ligera que decide cuándo congelar la acción, reduciendo el coste computacional y facilitando su integración en pipelines existentes. El checkpoint liberado corresponde a la época 5 / actualización 5390, seleccionado por balanced accuracy en el conjunto de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador binario sobre características DINO (backbone no incluido) con historial de 4 fotogramas |
| Parametros totales | no disponible (checkpoint de 2,3 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (historial de 4 fotogramas de cámara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de percepción visual, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`selected.pt`), acompañado de `config.json`, `metrics.jsonl`, `TEST.json` y `gate-selection.json` |

## Arquitectura y entrenamiento

Fermata-gate es un clasificador binario que opera sobre características visuales extraídas por un backbone DINO de la cámara de cabeza, con una ventana de historial de 4 observaciones. El backbone DINO no se distribuye con el checkpoint: debe obtenerse de la release upstream de DINO y respetar sus propios términos de uso. La salida del gate es una decisión binaria (esperar o no esperar) que condiciona la ejecución de la política base subyacente.

El entrenamiento se realizó sobre el corpus `T` del dataset `SeonghuJeon/collaparte-corpora`, que incluye etiquetas, la partición de datos y los episodios con compañero lento y rápido. El checkpoint liberado corresponde a la época 5 / actualización 5390, seleccionado por balanced accuracy según `gate-selection.json`. El hash sha256 del archivo `selected.pt` es `e4f4250ae20c0a8624bafbc0a8e406e86db21458cef4a830ca9f54b217d1b732`. La reproducibilidad está cubierta por los scripts `scripts/gate_features.py` y `scripts/train_gate.py` del repositorio de código. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable dado que no es un modelo de lenguaje.

## Capacidades

- Clasificación binaria de espera: predice si el brazo ego debe mantenerse en espera ante una pausa del compañero no controlado.
- Detección de desincronización temporal: diseñado para pausas de 1, 2, 8 y 16 segundos y para velocidades del compañero de 0,5x y 1,5x.
- Percepción visual basada en DINO: utiliza características de la cámara de cabeza con historial de 4 fotogramas.
- Independencia de la política base: la misma compuerta se reutiliza sobre pi0.5, DP, FastWAM y VPP2 sin reentrenamiento.
- Integración con métodos Fermata: complementa a Fermata-hold y Fermata-mask en el pipeline de control.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, código, matemáticas, visión general, audio ni modo thinking.

## Casos de uso

- Robótica colaborativa bimanual: el gate detecta cuándo el compañero humano o automático se detiene antes de su señal y congela la política ego, evitando movimientos prematuros en tareas de ensamblaje o manipulación conjunta.
- Benchmarking de políticas VLA: se utiliza como componente estándar en CollaParte para evaluar la robustez temporal de políticas como pi0.5 o VPP2 bajo pausas y cambios de velocidad del compañero.
- Producción industrial con compañeros no controlados: en celdas donde un operario o un robot externo introduce variabilidad temporal, el gate actúa como capa de seguridad que mantiene la pose hasta que el compañero reanuda su movimiento.
- Investigación en sincronización temporal: permite aislar el efecto de la compuerta frente a otros métodos Fermata (hold, mask) en experimentos controlados con el corpus `T`.
- Reutilización sobre políticas existentes: al no depender de la arquitectura de la política, se puede acoplar a un sistema ya desplegado con pi0.5 o DP sin reentrenar el modelo principal.
- Evaluación de robustez ante cambios de ritmo: sirve para medir la degradación de políticas de acción ante velocidades de compañero de 0,5x y 1,5x, un escenario habitual en líneas de producción con cadencias variables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint fue seleccionado por balanced accuracy en `gate-selection.json` y que existe un `TEST.json`, pero no se proporcionan los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint pesa 2,3 MB y el coste principal proviene del backbone DINO, que debe cargarse por separado.
- GPU recomendadas: cualquier GPU con suficiente memoria para el backbone DINO; una RTX 4090 o superior es adecuada, y también GPU de datacenter como A100 o H100 si se comparte con la política base.
- Cabe en GPU de consumo: sí, siempre que el backbone DINO y la política base quepan en memoria; el gate en sí es negligible.
- Opciones de despliegue: PyTorch nativo con los scripts del repositorio de código; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; dependen fundamentalmente del backbone DINO y de la frecuencia de la cámara de cabeza.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de compuertas binarias de espera para políticas robóticas; Fermata-gate se presenta como componente específico del benchmark CollaParte y no como una categoría con alternativas publicadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un VLA completo: solo emite una decisión binaria de espera y requiere una política base y un backbone DINO externos.
- El backbone DINO no se incluye y está sujeto a los términos de la release upstream, que pueden diferir de Apache-2.0.
- El rendimiento depende de la cámara de cabeza y de la calidad de las características DINO; no se documentan resultados fuera del benchmark CollaParte.
- El gate fue entrenado y validado sobre el corpus `T` de CollaParte; su generalización a otros entornos, cámaras o morfologías robóticas no está demostrada.
- Riesgo de falsos positivos y negativos en la detección de espera: una compuerta mal calibrada puede congelar la política innecesariamente o ejecutar movimientos prematuros.
- No se documentan sesgos demográficos ni de otro tipo, pero al operar sobre imágenes de cámara puede heredar sesgos del backbone DINO y del dataset de entrenamiento.
- Licencia Apache-2.0 para los pesos del gate, con la salvedad del backbone DINO y de los datos de entrenamiento alojados en `SeonghuJeon/collaparte-corpora`.
- No se especifican limitaciones de contexto o idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/SeonghuJeon/fermata-gate
- Dataset de entrenamiento: https://huggingface.co/datasets/SeonghuJeon/collaparte-corpora
- Código (GitHub): https://github.com/worv-ai/collaparte
- Página del proyecto: https://worv-ai.github.io/collaparte/
- Paper: *Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners* (referenciado en la model card, sin URL directa en la información disponible)
