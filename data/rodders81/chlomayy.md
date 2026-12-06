# rodders81/chlomayy

## Resumen

chlomayy es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario rodders81 y publicado en Hugging Face bajo licencia Apache 2.0. El adaptador ensena al modelo base un concepto visual concreto invocado mediante el token `chlomayy`, y se ha entrenado sobre la variante Krea 2 RAW, aunque las muestras de la model card se han generado con la variante Krea 2 Turbo en 8 pasos de inferencia.

El repositorio es de reducido tamano (0,8 GB), coherente con un LoRA y no con un modelo completo, e incluye tres imagenes de ejemplo generadas con prompts que situan el concepto en distintos escenarios (interior, exterior y primer plano). No se documentan parametros de entrenamiento, dataset, numero de pasos ni hiperparametros de la LoRA, por lo que la informacion tecnica disponible es limitada.

Su relevancia es acotada: se trata de una publicacion reciente (diciembre de 2026) sin descargas ni interacciones registradas, orientada a personalizacion de un modelo base concreto. Resulta util como ejemplo de flujo DreamBooth-LoRA sobre la familia Krea 2 y como punto de partida para quien quiera replicar el proceso con sus propios conceptos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen; el modelo base Krea 2 no detalla su arquitectura interna en la informacion disponible |
| Parametros totales | no disponible (el repositorio ocupa 0,8 GB, compatible con pesos de adaptador) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen); no disponible la longitud de prompt maxima |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos compatibles con la libreria diffusers (no se detalla el formato exacto de los ficheros) |

## Arquitectura y entrenamiento

El adaptador es una LoRA entrenada mediante DreamBooth sobre el modelo base krea/Krea-2-Raw. La model card indica que el entrenamiento se realizo sobre la variante RAW y que la inferencia de las muestras se hizo sobre la variante Turbo con 8 pasos y `guidance_scale=0.0`, lo que sugiere un uso orientado a generacion rapida con pocos pasos. No se especifican el rango de la LoRA, el numero de imagenes de entrenamiento, el numero de pasos, la tasa de aprendizaje ni la composicion del dataset.

No se documenta ninguna innovacion tecnica adicional ni datos sobre el proceso de entrenamiento del modelo base Krea 2 (tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO u otras tecnicas). Toda la informacion disponible se limita a la existencia del adaptador, su token de activacion y los ejemplos de uso.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token `chlomayy`, que activa el concepto aprendido.
- Personalizacion de un concepto visual concreto sobre el modelo base Krea 2, manteniendo el resto de capacidades del modelo base.
- Compatibilidad con la libreria diffusers mediante `Krea2Pipeline` y `load_lora_weights`.
- Uso con la variante Turbo del modelo base en 8 pasos de inferencia, segun los ejemplos de la model card.
- Composicion de escenas: los prompts de ejemplo sitúan el concepto en interior, exterior y primer plano, lo que sugiere cierta capacidad de integracion contextual.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking, por tratarse de un modelo de generacion de imagenes.

## Casos de uso

- Prototipado de conceptos personalizados: usar el token `chlomayy` para generar variaciones de un concepto visual concreto y evaluar la fidelidad del adaptador antes de entrenar una LoRA propia.
- Generacion de imagenes de producto en distintos entornos: los prompts de ejemplo (mesa de madera, cesped, fondo neutro) sirven como plantilla para crear imagenes de catalogo con un objeto o concepto fijo.
- Pruebas de integracion con diffusers: el codigo de ejemplo permite validar pipelines de carga de LoRA y generacion con `Krea2Pipeline` en entornos de desarrollo.
- Experimentacion con la variante Turbo: permite medir la calidad de un adaptador entrenado en RAW cuando se infiere en Turbo con 8 pasos, util para comparar estrategias de entrenamiento e inferencia.
- Base para entrenamiento de LoRAs propias: el repositorio sirve como referencia de estructura y convenciones (token de activacion, prompts de ejemplo, licencia) para publicar adaptadores similares.
- Docencia y demostraciones: ejemplo minimalista de DreamBooth-LoRA sobre un modelo base reciente, adecuado para explicar el flujo completo de personalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Krea 2, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. La model card no indica GPU objetivo; el ejemplo usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que requiere una GPU compatible con bfloat16.
- Compatibilidad con GPU de consumo: no confirmada; el uso de bfloat16 sugiere GPUs relativamente recientes, pero no se especifica.
- Opciones de despliegue: diffusers (unica via documentada, con `Krea2Pipeline` y `load_lora_weights`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles. Solo se indica que las muestras se generaron en 8 pasos de inferencia sobre la variante Turbo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se documentan hiperparametros de entrenamiento, dataset, rango de la LoRA ni numero de pasos, lo que dificulta evaluar su calidad y reproducibilidad.
- Sin validacion externa: el repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso ni evaluacion por terceros.
- Riesgo de sobreajuste al concepto: al ser un DreamBooth-LoRA, puede reproducir sesgos o artefactos de las imagenes de entrenamiento y degradar la diversidad de las generaciones.
- Dependencia del modelo base: su comportamiento y licencia efectiva dependen de krea/Krea-2-Raw y Krea-2-Turbo; conviene revisar las condiciones del modelo base antes de un uso comercial, aunque el adaptador se publique como Apache 2.0.
- Idiomas: no se declaran idiomas soportados; los ejemplos estan en ingles y no hay evidencia de funcionamiento con prompts en castellano.
- Alucinacion visual: como todo modelo generativo de imagen, puede producir resultados incoherentes o no fieles al concepto solicitado, especialmente fuera de los escenarios de ejemplo.
- Sin garantias de produccion: no hay datos de latencia, estabilidad ni calidad medible que respalden un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodders81/chlomayy
- Modelo base (RAW): https://huggingface.co/krea/Krea-2-Raw
- Modelo base (Turbo, referenciado en el ejemplo de codigo): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
