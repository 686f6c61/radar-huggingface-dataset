# nvidia/Halos-Safety-Reasoner

## Resumen

Halos Safety Reasoner es un modelo vision-lenguaje desarrollado por NVIDIA, obtenido mediante un fine-tuning completo de Qwen/Qwen3.5-9B (9.409.813.744 parámetros). Su tarea es revisar simulaciones de conducción autónoma ya registradas (rollouts de AlpaSim) y responder a dos preguntas concretas: si el vehículo ego causó una colisión y si se salió de la carretera. Para cada evento emite un veredicto, explica la evidencia y cita las observaciones que un revisor humano puede inspeccionar.

El modelo resuelve un problema de evaluación y auditoría en pipelines de simulación: ayuda a priorizar rollouts que requieren revisión manual y a detectar discrepancias entre lo que marcan los indicadores del simulador y lo que realmente muestran las imágenes. Recibe pares de imágenes por instante (cámara frontal a 576 × 320 y vista cenital o BEV a 640 × 640) más un contexto de escena en JSON estructurado.

Es relevante ahora porque NVIDIA lo publica como modelo listo para uso comercial o no comercial bajo licencia OpenMDW-1.1, integrado con el repositorio NVIDIA Halos SAFE para evaluar rollouts completos de AlpaSim. La arquitectura es un Transformer multimodal con codificador visual de 27 capas y decodificador de lenguaje de 32 capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration): codificador visual de 27 capas y decodificador de lenguaje de 32 capas con atención lineal y completa |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (pesos); Apache-2.0 para el codigo de ejemplo de NVIDIA y para los ficheros de Qwen derivados |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-9B y conserva su arquitectura multimodal: un codificador visual de 27 capas procesa las imagenes de entrada y un decodificador de lenguaje de 32 capas, con combinacion de atencion lineal y atencion completa, genera el informe. El procesador tokeniza las instrucciones y el texto de la escena como una secuencia unidimensional, mientras que cada vista (camara frontal y BEV) se trata como imagen bidimensional. La camara frontal se redimensiona manteniendo la relacion de aspecto y se rellena (letterbox) hasta 576 × 320 pixeles; la vista BEV debe ser un PNG de 640 × 640.

La model card indica que los pesos publicados son un fine-tuning completo derivado de Qwen3.5-9B. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. Tampoco se especifica ningun mecanismo de decodificacion especulativa. El autor incluye un script `example/qwen35_fused_norm.py`, lo que sugiere una implementacion fusionada de normalizacion para la inferencia, aunque su funcionamiento interno no se describe.

## Capacidades

- Revision de simulaciones de conduccion: emite veredictos sobre si el vehiculo ego causo una colision y si salio de la carretera.
- Explicacion basada en evidencia: acompania cada veredicto con una justificacion y cita observaciones inspeccionables (IDs de evidencia).
- Comprension multimodal: procesa simultaneamente imagenes de camara frontal y mapas BEV junto a texto estructurado en JSON.
- Razonamiento sobre series temporales: trabaja con varios timestamps ordenados en `context.json` y `frames`.
- Capacidad conversacional (tag `conversational` en el Hub).
- Integracion con tooling de simulacion: pensado para ejecutarse tras simulaciones en lazo cerrado de AlpaSim.
- Soporte de function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Revision posterior de rollouts de simulacion: tras finalizar una simulacion cerrada, el modelo evalua los registros y genera un informe con veredicto y evidencia, permitiendo priorizar que rollouts requieren inspeccion humana.
- Deteccion de falsos positivos del simulador: compara la bandera que levanta el simulador con lo que muestran las imagenes (por ejemplo, un acercamiento peligroso al final de un clip) para identificar discrepancias.
- Auditoria de seguridad en conduccion autonoma: ingenieros de seguridad revisan colisiones y salidas de carretera con una explicacion citable que acelera la trazabilidad.
- Generacion de informes reproducibles: el modelo cita IDs de evidencia concretos, lo que facilita que un revisor verifique manualmente cada conclusion.
- Analisis de casos de ciclistas y actores cercanos: con pares de camara frontal y BEV puede documentar maniobras de actores (el ejemplo de la model card es un ciclista que se incorpora por delante).
- Evaluacion offline integrada en pipelines: el repositorio NVIDIA Halos SAFE proporciona codigo para ejecutar el modelo sobre los registros de rollout completos y revisar los veredictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo de 9,4 mil millones de parametros en FP16 ocupa aproximadamente 19 GB, pero no es un dato publicado por el autor.
- GPU recomendadas: no disponible. El modelo se distribuye via transformers y no se detalla hardware oficial.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Tamano del repositorio: 37,7 GB en el Hub.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. El modelo base Qwen/Qwen3.5-9B es el punto de partida del fine-tuning, pero no se ofrecen sus especificaciones publicadas en los datos disponibles para comparar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- El modelo esta entrenado y publicado unicamente en ingles; no se documenta soporte multilingue.
- No se han publicado datos de benchmark ni evaluaciones cuantitativas de rendimiento en la informacion disponible, por lo que la fiabilidad no esta respaldada por metricas.
- Riesgo de alucinacion: como modelo generativo multimodal, puede citar evidencia inexistente o mal referenciada; las citas deben verificarse manualmente.
- Uso previsto limitado a revision offline de rollouts de simulacion de conduccion; no debe emplearse como sistema de seguridad en tiempo real.
- La ventana de contexto no esta documentada, lo que limita la planificacion de secuencias largas de timestamps.
- Licencia OpenMDW-1.1 para los pesos: es necesario revisar sus terminos para el uso comercial, aunque la model card indica que el modelo esta listo para uso comercial o no comercial.
- El codigo de ejemplo (`example/run.py`, `example/qwen35_fused_norm.py`) usa Apache-2.0, con copyright de NVIDIA; los ficheros de Qwen conservan Apache-2.0 con copyright de Alibaba Cloud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Halos-Safety-Reasoner
- Repositorio NVIDIA Halos SAFE: https://github.com/NVIDIA/halos-safe
- Tutorial de Halos Safety Reasoner: https://github.com/NVIDIA/halos-safe/blob/main/docs/safety-reasoner.md
