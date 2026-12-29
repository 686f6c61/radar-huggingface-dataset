# psychometrics-ai/seedling-124m-llama-seed2026-training

## Resumen

`psychometrics-ai/seedling-124m-llama-seed2026-training` es un repositorio de punto de control (checkpoint) de entrenamiento, no un modelo listo para inferencia. Pertenece al proyecto Seedling, una serie de modelos pequenos de tipo decoder-only transformer con arquitectura Llama, de unos 124 millones de parametros, publicados por el usuario psychometrics-ai dentro de un trabajo de psicometria de la IA y estudio empirico del aprendizaje de LLMs.

El repositorio contiene el estado completo de entrenamiento en el paso 76.293 tras entrenar sobre un flujo de aproximado 40.000 millones de tokens derivado de FineWeb-mix: pesos del modelo, estado del optimizador AdamW, posicion del cargador de datos y estado del generador aleatorio, ademas de metricas de entrenamiento, evaluaciones cada 250 pasos y resumenes de atencion.

Su relevancia es metodologica: permite reproducir exactamente el entrenamiento con semillas fijadas (init-seed 2026, data-seed 1974, train-seed 1974) o reanudarlo desde el ultimo paso. Para generar texto hay que usar el repositorio del modelo final, `psychometrics-ai/seedling-124m-llama-seed2026`, no este. El tamano del repositorio es de 1,5 GB y los idiomas declarados se limitan al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (según nombre del modelo) |
| Parametros totales | Aproximadamente 124 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio en PyTorch; no incluye GGUF ni safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(..., weights_only=False)`) |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura Llama de aproximadamente 124 millones de parametros, es decir, un transformer decoder-only con atencion por cabezas multiples y normalizacion tipo RMSNorm, aunque la model card no detalla la configuracion exacta de capas, cabezas o dimension oculta. El repositorio incluye ficheros de atencion (`run/attention/`) con resumenes cada 250 pasos, lo que sugiere un estudio de patrones de atencion dentro del proyecto de psicometria.

El entrenamiento se detuvo en el paso 76.293 tras procesar un flujo de 40.000 millones de tokens construido a partir de FineWeb-mix con versiones de datasets fijadas para garantizar reproducibilidad. El optimizador es AdamW y se conserva su estado completo. La model card menciona configuracion de `schedule dense` y semillas deterministas para inicializacion, datos, entrenamiento y muestreo. No se documenta uso de RLHF, DPO ni decodificacion especulativa. Las metricas disponibles incluyen perdida de entrenamiento, tasa de aprendizaje, norma del gradiente y throughput por paso, ademas de perdida de validacion cada 250 pasos.

## Capacidades

- Generacion de texto auto-regresiva en ingles (en el modelo asociado; este repositorio es de reanudacion de entrenamiento).
- Continuacion de entrenamiento determinista desde el paso 76.293 con el estado completo del optimizador y del cargador de datos.
- Evaluacion de perdida de validacion por posicion del token y muestras de texto cada 250 pasos.
- Analisis de patrones de atencion mediante resumenes periodicos.
- Verificacion de conversion de cada checkpoint (`run/verification/`).
- Funcion calling, agentes, vision, audio y modo de razonamiento: no disponibles en la informacion.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Reproduccion academica de un entrenamiento de LLM: el repositorio aporta semillas, manifiesto de datos y metricas paso a paso necesarios para replicar el resultado de forma determinista.
- Reanudacion de entrenamiento tras una interrupcion: `latest.pt` incluye el estado del optimizador y la posicion del cargador, por lo que `python training.py --resume` continua sin desviarse del regimen original.
- Estudio de estabilidad y normas de gradiente: `metrics.jsonl` registra perdida, tasa de aprendizaje, norma de gradiente y throughput por paso, util para analizar inestabilidades.
- Analisis de atencion e interpretabilidad: los resumenes cada 250 pasos permiten estudiar la evolucion de los patrones de atencion a lo largo del entrenamiento.
- Investigacion en psicometria de LLMs: las evaluaciones periodicas con perdida por posicion y muestras de texto facilitan medir el aprendizaje por posiciones y detectar cambios cualitativos.
- Auditoria de integridad de puntos de control: el directorio `run/verification/` contiene comprobaciones de conversion de cada checkpoint, util para detectar corrupciones en pipelines de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Un modelo de 124 millones de parametros en FP16 ocupa alrededor de 250 MB de pesos; con optimizador AdamW para reanudar entrenamiento, el checkpoint `latest.pt` pesa parte de los 1,5 GB totales del repositorio.
- GPU recomendadas: no especificadas por el autor.
- GPU de consumo: no confirmado; por tamano, un modelo de 124 millones cabe teoricamente en cualquier GPU moderna de consumo, pero no hay datos de throughput publicados.
- Opciones de despliegue: el repositorio es un estado de entrenamiento en PyTorch; no incluye integracion con vLLM, llama.cpp, Ollama ni TGI. Para inferencia hay que usar el repositorio del modelo final.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| seedling-124m-llama-seed2026 | ~124M | No disponible | MIT | Modelo final (repositorio aparte) |
| seedling-124m-llama-seed2026-training | ~124M | No disponible | MIT | Checkpoint de entrenamiento |
| seedling-124m-gpt2-training | ~124M | No disponible | No disponible | Checkpoint de entrenamiento de arquitectura GPT-2 |
| GPT-2 small | 124M | 1024 tokens | MIT | Original de OpenAI |

La comparativa directa con llama-2, TinyLlama o Qwen-0.5B no procede por escala (estos van de 1.000 millones en adelante). El comparable natural es GPT-2 small, de tamano identico, pero la model card no ofrece datos de rendimiento comparativo.

## Limitaciones y advertencias

- Este repositorio NO es un modelo listo para generar texto: la propia model card indica que hay que cargar el repositorio `seedling-124m-llama-seed2026`.
- Carga no segura: el autor indica explicitamente `torch.load(path, weights_only=False)`, lo que implica ejecucion de codigo arbitrario al cargar el fichero; debe verificarse la procedencia.
- Solo ingles declarado; cualquier uso en castellano no esta soportado ni evaluado.
- No hay informacion sobre sesgos, alucinaciones ni calidad de generacion, al ser un checkpoint de entrenamiento y no un modelo publicado para uso final.
- La licencia MIT permite uso comercial y modificacion, pero el modelo es un experimento de investigacion, sin garantias de robustez.
- No se especifican datos de contexto, configuracion de tokens especiales ni plantilla de chat.
- Los benchmarks no estan disponibles; no debe asumirse un rendimiento comparable a otros modelos de 124M sin evaluacion propia.
- Descargas y likes son cero en el momento de la consulta; el repositorio es muy reciente (creado el 26 de diciembre de 2026).

## Enlaces

- Repositorio de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2026-training
- Modelo final asociado: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2026
- Repositorio de codigo: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama/seedling-124m-llama-seed2026
- Manifiesto de datos y orden de documentos (modelo GPT-2): https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
