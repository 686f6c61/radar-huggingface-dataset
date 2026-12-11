# TICO0112/vlm-ocr-r02

## Resumen

TICO0112/vlm-ocr-r02 es un adaptador LoRA (PEFT) publicado por el usuario TICO0112 sobre el modelo base unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit, una version cuantizada en 4 bits del modelo vision-lenguaje Qwen2-VL de 2 mil millones de parametros de Alibaba. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con las librerias TRL y Unsloth, segun las etiquetas del repositorio. El nombre del modelo sugiere un ajuste orientado a tareas de OCR (reconocimiento optico de caracteres) sobre imagenes, aunque la model card no lo documenta explicitamente.

El interes de esta publicacion es limitado: se trata de un adaptador de caracter experimental, con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva (la mayoria de campos aparecen como "[More Information Needed]") y sin licencia declarada. No hay informacion publicada sobre el dataset de entrenamiento, los hiperparametros, la evaluacion ni los idiomas soportados. Su relevancia practica es, por tanto, la de un ejemplo de fine-tuning de un VLM pequeno con Unsloth y PEFT, no la de un modelo listo para produccion.

La ficha que sigue se ha elaborado exclusivamente a partir de los metadatos del repositorio y de las caracteristicas conocidas del modelo base Qwen2-VL-2B-Instruct, indicando de forma explicita cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje (Qwen2-VL) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2-VL-2B-Instruct tiene aproximadamente 2.200 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador; el modelo base Qwen2-VL soporta contexto largo (hasta 32K tokens segun la documentacion de Qwen) |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0 |
| Modelo base | unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |
| Etiquetas | peft, lora, sft, transformers, trl, unsloth, conversational |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. La arquitectura subyacente es la del modelo base Qwen2-VL-2B-Instruct: un transformer con encoder de vision (procesamiento de imagenes con atencion a resoluciones variables, incluyendo mecanismo de atencion multimodal para imagenes de distinta resolucion) y un decodificador de lenguaje de aproximadamente 2.200 millones de parametros. El adaptador modifica un subconjunto de las matrices de pesos del decodificador (y posiblemente del proyector vision-lenguaje) mediante descomposicion de bajo rango.

Segun las etiquetas del repositorio, el entrenamiento se realizo con SFT (supervised fine-tuning) usando TRL y Unsloth, lo que sugiere un pipeline de fine-tuning supervisado con respuestas objetivo, probablemente sobre pares imagen-texto orientados a OCR dado el nombre del modelo. Sin embargo, la model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, el rango y alpha del LoRA, la tasa de aprendizaje, el numero de epochs ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica propia del adaptador.

## Capacidades

- Generacion de texto condicionada por imagen, heredada del modelo base Qwen2-VL-2B-Instruct.
- Procesamiento de imagenes de resolucion variable gracias al encoder de vision del modelo base.
- Presunta especializacion en OCR (extraccion de texto de imagenes), inferida del nombre del repositorio; no confirmada en la model card.
- Conversacion multi-turno (etiqueta "conversational").
- Soporte de tool calling y function calling: no documentado en el adaptador; el modelo base Qwen2-VL-Instruct soporta function calling, pero no hay evidencia de que el adaptador lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles; el modelo base Qwen2-VL soporta varios idiomas (ingles, chino y otros), pero el adaptador no declara idiomas.
- Modo thinking, vision avanzada o audio: no documentados.

## Casos de uso

- Extraccion de texto de documentos escaneados en prototipos: el adaptador podria emplearse para convertir imagenes de facturas o formularios en texto estructurado, aprovechando la componente vision-lenguaje del modelo base; requiere validacion propia al no haber evaluacion publicada.
- Digitalizacion de tickets y recibos en proyectos personales: con 2B parametros y cuantizacion 4 bits, el modelo puede ejecutarse en GPU de consumo, lo que lo hace adecuado para pruebas de concepto de OCR domestico.
- Preprocesamiento de imagenes en pipelines de datos: uso del adaptador para generar descripciones o transcripciones preliminares de imagenes antes de un paso de limpieza manual.
- Fine-tuning adicional como punto de partida: al ser un adaptador LoRA ligero (0,1 GB), puede servir como inicializacion para experimentos de ajuste sobre dominios OCR especificos.
- Investigacion sobre eficiencia de fine-tuning: util como caso de estudio de entrenamiento con Unsloth y PEFT sobre un VLM pequeno, comparando tecnicas de bajo rango.
- Demostraciones educativas de VLMs: adecuado para talleres o cursos donde se muestre el flujo completo de carga de un adaptador PEFT sobre un modelo cuantizado en 4 bits.
- Atencion al cliente con imagenes: no recomendado sin evaluacion previa, dado que no hay datos de calidad ni de sesgos del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo base de 2B en 4 bits, la huella de pesos ronda los 1,5-2 GB; con overhead de activaciones y cache KV, se estima un uso total de 3-5 GB para contextos moderados (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo base cuantizado; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM, siempre que se use la version cuantizada del modelo base.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), vLLM (soporte de adaptadores LoRA), llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF; TGI con soporte de adaptadores.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TICO0112/vlm-ocr-r02 | Adaptador sobre 2B | No disponible | No disponible | Hugging Face, 0 descargas | Experimental, sin evaluacion |
| Qwen2-VL-2B-Instruct | ~2,2B | Hasta 32K (segun Qwen) | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado | Modelo base oficial, con evaluacion publicada |
| Qwen2-VL-7B-Instruct | ~8,3B | Hasta 32K (segun Qwen) | Apache 2.0 (segun Qwen) | Hugging Face | Mayor capacidad, requiere mas VRAM |
| PaliGemma-3B | ~3B | 8K (segun Google) | Gemma license | Hugging Face | Alternativa vision-lenguaje de Google |

La comparativa se limita a caracteristicas estructurales; no hay datos de rendimiento del adaptador que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Model card practicamente vacia: todos los campos sustantivos (datos, hiperparametros, evaluacion, licencia) aparecen como "[More Information Needed]", lo que impide auditar el modelo.
- Licencia no declarada: no se puede garantizar el uso comercial; ademas, la licencia del adaptador debe ser compatible con la del modelo base Qwen2-VL.
- Sin evaluacion publicada: no hay evidencia de que el adaptador mejore al modelo base en OCR ni de que no degrade otras capacidades.
- Riesgo de alucinacion: inherente a los VLM de 2B parametros; el adaptador no documenta mitigaciones.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de fine-tuning, desconocido.
- Idiomas: no declarados; el comportamiento en castellano no esta verificado.
- Contexto: no documentado para el adaptador; depende de la configuracion del modelo base.
- Repositorio con cero descargas y sin mantenimiento aparente: riesgo de abandono y de incompatibilidades con versiones futuras de PEFT o transformers.
- Para produccion se recomienda validar el adaptador contra el modelo base en el dominio objetivo antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TICO0112/vlm-ocr-r02
- Modelo base: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
