# zimplex/olmo3-7b-think-sft-32k-2ep-hyp

## Resumen

Olmo3-7b-think-sft-32k-2ep-hyp es un ajuste fino supervisado (SFT) del modelo base allenai/Olmo-3-1025-7B de Ai2, publicado por el usuario zimplex. El entrenamiento se ha realizado sobre el dataset allenai/Dolci-Think-SFT-7B con una ventana de contexto de 32.768 tokens y dos epocas completas, finalizando en el paso de optimizador 43.138. El modelo conserva el backbone transformer de OLMo-3, con 7.775.858.688 parametros totales, y anade una cabeza de salida hiperbolica Lorentziana entrenada junto a un adaptador residual SwiGLU.

La particularidad tecnica del checkpoint es esa cabeza hiperbolica: el autor exporta un sidecar (hyp_head_state.pt) con los vectores de vocabulario, la proyeccion de 4.096 dimensiones, los escalares aprendidos de temperatura y curvatura (fijada en 0,05) y los pesos del adaptador de 4.096 dimensiones. La configuracion estandar del backbone no activa esa cabeza; es necesario cargar el modelo mediante el evaluador prepare_model del proyecto HypPostTraining (rama think-track) para instalar HyperbolicLMHead antes de generar.

Es relevante ahora porque explora una via poco comun en el post-entrenamiento de modelos de razonamiento: sustituir la proyeccion lineal final por geometria hiperbolica para representar jerarquias y relaciones semanticas. No obstante, se trata de un experimento de investigacion sin evaluaciones finales publicadas, con 0 descargas y 0 likes en el momento de la consulta, por lo que no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo-3) con cabeza de salida hiperbolica Lorentziana y adaptador residual SwiGLU |
| Parametros totales | 7.775.858.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + sidecar hyp_head_state.pt (cabeza hiperbolica autoritativa) |

## Arquitectura y entrenamiento

El backbone es el transformer decoder-only de OLMo-3-1025-7B de Ai2, sin modificaciones estructurales en las capas internas. Sobre el se injerta una cabeza de salida hiperbolica basada en el modelo de Lorentz, con curvatura fija de 0,05, una proyeccion de 4.096 dimensiones y un adaptador intermedio tambien de 4.096 dimensiones. El entrenamiento se realizo con el proyecto HypPostTraining (rama think-track, revision b0f3e742ed7218c7db8eecde249ca635e139b1c0), usando OpenRLHF como infraestructura, y los hashes exactos de ficheros y la receta quedan registrados en training_provenance.json.

Los datos de entrenamiento provienen exclusivamente de allenai/Dolci-Think-SFT-7B, un dataset de SFT orientado a razonamiento con trazas de pensamiento. Se aplicaron dos epocas con contexto de 32.768 tokens, lo que supone un coste computacional considerable para un modelo de 7.700 millones de parametros. No se documenta en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa; el autor indica que las evaluaciones de benchmark finales estan pendientes y no reclama resultados de precision.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de razonamiento multi-paso mediante trazas de pensamiento (etiquetas think) heredadas del dataset Dolci-Think-SFT.
- Razonamiento estructurado y descomposicion de problemas, al haber sido ajustado sobre datos de tipo thinking.
- Generacion de codigo y matematicas: capacidad esperable por el backbone OLMo-3 y el dataset de SFT, aunque no hay evaluaciones publicadas que la cuantifiquen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Capacidad especial: cabeza de salida hiperbolica Lorentziana que sustituye la proyeccion lineal estandar, pensada para representar estructura jerarquica en el espacio de embeddings.

## Casos de uso

- Investigacion en representaciones hiperbolicas: el modelo sirve como banco de pruebas para estudiar si una cabeza Lorentziana mejora la organizacion jerarquica de los embeddings de vocabulario frente a una proyeccion lineal, comparando con el OLMo-3 base.
- Reproduccion de experimentos de post-entrenamiento: gracias a training_provenance.json y a los hashes registrados, un equipo puede replicar el SFT con contexto de 32.768 tokens y dos epocas sobre Dolci-Think-SFT-7B.
- Analisis de razonamiento en ingles: útil para estudiar la calidad de las trazas de pensamiento generadas tras dos epocas de SFT, siempre con evaluacion manual dado que no hay benchmarks publicados.
- Base para ablaciones de curvatura: el sidecar permite modificar la curvatura y los escalares aprendidos, lo que facilita experimentos controlados sobre el efecto de la geometria en la generacion.
- Docencia y formacion: como ejemplo practico de integracion de una cabeza no estandar en un transformer de 7.700 millones de parametros con OpenRLHF.
- Prototipado interno de asistentes de razonamiento en ingles, solo en entornos donde se acepte un modelo sin validacion de calidad publicada y con carga no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las evaluaciones finales estan pendientes y que no se reclama ninguna precision final.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15,6 GB solo para pesos (7.775.858.688 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4 GB, aunque no se documentan cuantizaciones oficiales ni su compatibilidad con la cabeza hiperbolica.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16; RTX 3090/4090 con cuantizacion para pruebas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto moderado, y en GPUs de 16 GB solo con cuantizacion y contexto reducido.
- Opciones de despliegue: la carga requiere el proyecto HypPostTraining (rama think-track) y el evaluador prepare_model con head="hyperbolic"; no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, ya que la cabeza hiperbolica no forma parte de la configuracion estandar del backbone.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zimplex/olmo3-7b-think-sft-32k-2ep-hyp | 7,78 B | 32.768 | Apache 2.0 | Hugging Face, carga no estandar | Cabeza hiperbolica, sin benchmarks publicados |
| allenai/Olmo-3-1025-7B | ~7 B (no confirmado en la informacion) | no disponible | Apache 2.0 | Hugging Face, carga estandar | Modelo base; sin cabeza hiperbolica |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Hugging Face, amplio ecosistema | Referencia de la misma categoria con benchmarks publicados |
| Llama-3.1-8B-Instruct | 8,0 B | 128.000 | Llama 3.1 Community License | Hugging Face, amplio ecosistema | Contexto mayor, licencia con restricciones |

La comparacion con Qwen2.5-7B-Instruct y Llama-3.1-8B-Instruct se ofrece como referencia de categoria; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: el autor declara que las evaluaciones finales estan pendientes; no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni tareas de razonamiento.
- Carga no estandar: requiere el proyecto HypPostTraining, el sidecar hyp_head_state.pt y el evaluador prepare_model; no funciona con la configuracion estandar del backbone ni, previsiblemente, con servidores de inferencia convencionales.
- Solo ingles: el campo language de la model card restringe el uso a en; no se documenta soporte multilingue.
- Riesgo de alucinacion: inherente a los modelos de 7-8 B ajustados con SFT; sin evaluaciones no puede acotarse.
- Sesgos: no documentados; el dataset Dolci-Think-SFT-7B y el backbone OLMo-3 pueden arrastrar sesgos de sus fuentes, no analizados en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero obliga a preservar la atribucion de Ai2 (OLMo-3) y del dataset Dolci-Think-SFT; el autor lo indica explicitamente.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-03; es un artefacto de investigacion reciente y sin validacion comunitaria.
- Reproducibilidad: el estado completo del optimizador, scheduler, RNG por rango y StatefulDataLoader queda en archivos de reanudacion separados, no incluidos en los siete ficheros de exportacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zimplex/olmo3-7b-think-sft-32k-2ep-hyp
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Proyecto HypPostTraining (rama think-track): https://github.com/HirenMadhu/HypPostTraining/tree/think-track
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
