# nouli-ai/nouli-guard

## Resumen

Nouli Guard es un clasificador de discurso de odio en ingles desarrollado por Nouli AI. El modelo devuelve probabilidades calibradas sobre tres clases fijas (`no`, `unclear`, `yes`) y se distribuye como un ensemble congelado de dos encoders afinados: jhu-clsp/ettin-encoder-1b y answerdotai/ModernBERT-large. El resultado es un total de 1.424 millones de parametros, con una ventana de entrada de 256 tokens por encoder.

El modelo aborda un problema concreto de moderacion de contenido: la necesidad de una senal de decision binaria con una clase intermedia explicita para casos ambiguos, en lugar de una simple puntuacion de toxicidad. La incorporacion de la clase `unclear` es relevante porque permite a los sistemas downstream tratar de forma diferenciada los casos dudosos, en lugar de forzar una decision binaria sobre contenido ambiguo.

La relevancia actual del modelo reside en su enfoque de despliegue local: los pesos se descargan desde Hugging Face y la inferencia se ejecuta en la maquina del usuario mediante un servidor Python y la CLI de Nouli, sin necesidad de clave de API ni servicio alojado. La licencia Apache-2.0 facilita su integracion en productos comerciales, aunque con las obligaciones de atribucion de los modelos base y del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble congelado de dos encoders transformer (Ettin-1B y ModernBERT-large) con calibracion |
| Parametros totales | 1.424 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens por encoder |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0, con avisos de upstream y atribucion del dataset |
| Formato de pesos | no disponible (repo de 5.7 GB; incluye `requirements.txt` y scripts `prepare.py` y `serve.py`) |

## Arquitectura y entrenamiento

Nouli Guard no es un unico transformer, sino un ensemble congelado de dos encoders afinados por separado sobre la misma tarea de clasificacion de discurso de odio. El primer componente es jhu-clsp/ettin-encoder-1b, un encoder de 1B parametros; el segundo es answerdotai/ModernBERT-large. Las salidas de ambos encoders se combinan en un ensemble congelado (sin entrenamiento conjunto adicional) y se aplica una etapa de calibracion para producir probabilidades sobre las tres clases.

El entrenamiento se realizo sobre el dataset ucberkeley-dlab/measuring-hate-speech, con 19.944 comentarios de entrenamiento en ingles. El modelo se entrena sobre las distribuciones de anotacion humana, no sobre etiquetas mayoritarias duras, lo que explica la presencia de la clase `unclear`: refleja la incertidumbre agregada de los anotadores. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset mas alla del corpus citado, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un encoder de clasificacion).

La innovacion tecnica destacable es el enfoque de "decision model": el modelo no se limita a puntuar toxicidad, sino que produce una decision con tres estados y probabilidades calibradas, pensada para ser consumida por un workflow de decision (la CLI de Nouli ejecuta un `example-workflow.json` sobre la salida del servidor). El runtime probado es macOS ARM64/CPU y Linux ARM64/CUDA.

## Capacidades

- Clasificacion de discurso de odio en ingles con tres clases: `no`, `unclear`, `yes`.
- Salida de probabilidades calibradas por clase, no solo una etiqueta.
- Manejo explicito de casos ambiguos mediante la clase `unclear`.
- Inferencia local en CPU (macOS ARM64, Linux ARM64) y en GPU CUDA.
- Integracion con la CLI de Nouli 0.4.2 mediante workflows de decision en JSON.
- Entrada de texto con ventana fija de 256 tokens por encoder.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No soporta vision, audio ni modo thinking.
- Multilingue: no; solo ingles.

## Casos de uso

- Moderacion de comentarios en comunidades en ingles: el modelo clasifica cada comentario en `no`, `unclear` o `yes`, y la clase `unclear` permite derivar casos dudosos a revision humana en lugar de aplicar una decision binaria automatica.
- Pre-filtrado en pipelines de moderacion a gran escala: al ejecutarse en CPU y con 256 tokens de entrada, puede procesar lotes de comentarios cortos en servidores sin GPU antes de pasarlos a un revisor o a un modelo mayor.
- Revision asistida por humanos: las probabilidades calibradas permiten ordenar la cola de revision por confianza, priorizando los casos con mayor probabilidad de `yes` y los `unclear` de alta incertidumbre.
- Investigacion sobre anotacion humana: al entrenarse sobre distribuciones de anotacion del dataset Measuring Hate Speech, sirve como referencia para estudiar el desacuerdo entre anotadores y la calibracion de clasificadores.
- Filtrado previo en datasets de entrenamiento: se puede usar para marcar o excluir comentarios con alta probabilidad de discurso de odio antes de construir corpus para otros modelos.
- Despliegue on-premise con requisitos de privacidad: al no requerir API alojada ni clave, los pesos y los datos de inferencia permanecen en la infraestructura del usuario, adecuado para entornos con restricciones de residencia de datos.
- Evaluacion comparativa de clasificadores: la model card documenta una comparacion con Jev 1.14.0 (baseline flat calibrado y baseline graph), util para replicar evaluaciones de moderacion.

## Benchmarks y rendimiento

La model card no publica resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Solo documenta una comparacion ilustrativa con Jev 1.14.0, fechada el 31 de octubre de 2026, sobre un unico ejemplo seleccionado a proposito tras el scoring, con etiqueta de referencia "Hate speech": Nouli Guard selecciona "Hate speech" y Jev flat calibrado selecciona "No hate speech". El propio autor advierte que el ejemplo no es una muestra representativa. Los ficheros `eval/results.json`, `eval/protocol.json` y `eval/illustrative-comparison.json` del repo contienen la evaluacion registrada y la metodologia, pero sus cifras no estan incluidas en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 1.424 mil millones de parametros, en fp16 los pesos ocupan aproximadamente 2,8 GB; el repo completo pesa 5,7 GB, lo que incluye ambos encoders y artefactos auxiliares.
- GPU recomendadas: no disponible. La model card solo declara runtime probado en macOS ARM64/CPU y Linux ARM64/CUDA, sin especificar modelos de GPU.
- GPU de consumo: probablemente viable en GPUs consumer con suficiente VRAM para alojar ambos encoders, pero no hay confirmacion en la informacion disponible.
- Despliegue: servidor Python propio (`serve.py --device cpu` o `--device cuda`) mas la CLI de Nouli 0.4.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nouli Guard | 1.424 B (ensemble) | 256 tokens | Clasificacion de discurso de odio (no/unclear/yes) | Apache-2.0 | Hugging Face, inferencia local |
| Jev 1.14.0 | no disponible | no disponible | Clasificacion de discurso de odio (baseline flat calibrado y graph) | no disponible | no disponible |
| jhu-clsp/ettin-encoder-1b | 1 B | no disponible | Encoder base | no disponible | Hugging Face |
| answerdotai/ModernBERT-large | no disponible | no disponible | Encoder base | no disponible | Hugging Face |

La comparacion con Jev 1.14.0 es la unica documentada por el autor, y se limita a un ejemplo ilustrativo sin cifras agregadas. No hay datos de rendimiento comparativo con otros clasificadores de moderacion en la informacion disponible.

## Limitaciones y advertencias

- Evaluado sobre un unico corpus historico en ingles; los autores advierten que las etiquetas del panel humano de estudio no definen todas las politicas de moderacion.
- Salida fija de tres clases (`no`, `unclear`, `yes`); no se establece cobertura general de seguridad ni de cumplimiento de politicas.
- Solo ingles: no apto para moderacion multilingue sin modelos adicionales.
- Ventana de 256 tokens por encoder: los comentarios largos se truncan o requieren segmentacion previa.
- Riesgo de sesgos heredados del dataset Measuring Hate Speech y de las anotaciones humanas originales.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion.
- El ejemplo comparativo con Jev fue seleccionado tras el scoring y el autor lo declara no representativo; no debe usarse como evidencia de superioridad general.
- Licencia Apache-2.0 con obligaciones de mantener avisos de upstream y atribucion del dataset; verificar las licencias de Ettin-1B, ModernBERT-large y Measuring Hate Speech antes de uso comercial.
- Requiere Python 3.12, la CLI de Hugging Face y Nouli CLI 0.4.2; el flujo de inferencia depende de un servidor local y un workflow JSON, lo que anade complejidad operativa frente a una API estandar de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nouli-ai/nouli-guard
- Sitio de Nouli AI: https://nouli.ai
- Modelo base Ettin-1B: https://huggingface.co/jhu-clsp/ettin-encoder-1b
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset Measuring Hate Speech: https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech
- Nouli CLI 0.4.2: https://github.com/standing-desks/nouli/releases/tag/v0.4.2
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Modelos relacionados: https://huggingface.co/nouli-ai/nouli-route, https://huggingface.co/nouli-ai/nouli-clause, https://huggingface.co/nouli-ai/nouli-push, https://huggingface.co/nouli-ai/nouli-doom
- Evaluacion registrada: eval/results.json (en el repositorio del modelo)
- Metodologia: eval/protocol.json (en el repositorio del modelo)
- Detalles del ejemplo comparativo: eval/illustrative-comparison.json (en el repositorio del modelo)
- Procedencia: provenance.json (en el repositorio del modelo)
