# turion-ai/turion-jev-0.8b-MLX-4bit

## Resumen

Turion Jev 0.8B MLX 4-bit es la version cuantizada a 4 bits del modelo de decision Turion Jev 0.8B de Turion AI, empaquetada en formato MLX para su ejecucion en Apple silicon. No es un modelo generativo: dado un estado (un texto libre) y un conjunto de preguntas tipadas (opcion multiple, si/no, puntuacion de 0 a 5), devuelve una probabilidad para cada opcion en un unico forward pass. El modelo no produce texto; lee los logits de los codigos de opcion tras un prompt fijo y los escala con una temperatura por tipo de pregunta.

La relevancia de esta ficha esta en su proposito: sustituir llamadas a un LLM generativo por un clasificador pequeno y determinista cuando la tarea es enrutar, etiquetar o decidir entre alternativas discretas. Con 752 millones de parametros y un peso de 0,42 GB, el modelo cabe en cualquier Mac moderna y responde en torno a 167 ms por peticion (mediana, una peticion a la vez en un MacBook Air M4 de 24 GB), lo que lo hace viable para enrutamiento en linea dentro de un pipeline de agentes.

La arquitectura declarada es qwen3_5 (familia Qwen 3.5), con licencia Apache-2.0 heredada del modelo base. El autor publica una metrica propia, Proxy Full, que combina el rendimiento en dominios vistos y nuevos sobre conjuntos de 600 preguntas por conjunto, corregida por azar: 67,19 para esta cuantizacion frente a 67,78 del BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5), modelo de decision no generativo |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona textos de ~1.300 tokens en el ejemplo de cache) |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base esta en BF16 y existe una variante GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `prompt_config.json` y `calibration.json` adjuntos |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia qwen3_5 con 752 millones de parametros, especializado como clasificador de decision. En lugar de generar texto, el sistema construye un prompt fijo a partir del estado y de las preguntas tipadas, ejecuta un forward pass y lee los logits correspondientes a los codigos de cada opcion. Esos logits se escalan con una temperatura especifica por tipo de pregunta, calibrada en `calibration.json`. El paquete `turion_jev` incluido en `code/` se encarga de construir el prompt y leer los logits; un chat completion convencional muestrearia un unico token y perderia la distribucion de probabilidad sobre las opciones.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion se remite a la ficha del modelo base BF16. La innovacion tecnica destacable es la reutilizacion de cache: en una peticion con varias preguntas, la parte inicial del prompt compartida se procesa una sola vez y su cache se copia para cada pregunta. En una peticion de ocho preguntas sobre un texto de 1.300 tokens, el modelo tarda 3,8 s en lugar de 6,7 s.

## Capacidades

- Clasificacion de decision: devuelve una probabilidad por opcion para preguntas de tipo opcion multiple, si/no (noul) y puntuacion de 0 a 5.
- Enrutamiento: asignacion de un estado a una categoria discreta (por ejemplo, equipo de atencion al cliente).
- Puntuacion calibrada: las probabilidades por opcion permiten umbrales y decisiones con margen, no solo la etiqueta ganadora.
- Multiples preguntas por peticion: soporta varias preguntas tipadas sobre el mismo estado en una sola llamada, con cache compartida.
- No genera texto: no es adecuado para redaccion, resumen ni dialogos.
- Tool calling y agentes: no es una capacidad del modelo en si; se usa como componente de enrutamiento dentro de sistemas de agentes.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una reclamacion, el modelo devuelve la probabilidad de que corresponda a facturacion, tecnologia, ventas u otro equipo, y si es urgente. La latencia de ~167 ms permite hacerlo en linea antes de invocar un LLM mayor.
- Triaje de correo entrante: clasificacion de mensajes en categorias y prioridades con preguntas tipadas, usando la probabilidad para derivar los casos dudosos a revision humana.
- Moderacion y etiquetado de contenido: preguntas de si/no sobre politicas concretas, con umbral de probabilidad configurable para reducir falsos positivos.
- Puntuacion de calidad o riesgo: preguntas de escala 0-5 para valorar la gravedad de una incidencia o la calidad de una respuesta, integradas en un pipeline de evaluacion.
- Enrutamiento dentro de agentes: seleccion de la herramienta o subagente adecuado a partir del estado de la conversacion, sustituyendo una llamada generativa por una clasificacion determinista y barata.
- Clasificacion en local en Mac: despliegue en portatiles Apple silicon para procesar datos sensibles sin salir del dispositivo, gracias al formato MLX y al peso de 0,42 GB.
- Prefiltrado antes de un LLM grande: descartar o etiquetar casos triviales con este modelo y reservar el modelo grande para los casos que requieren generacion.

## Benchmarks y rendimiento

| Metrica | 4-bit MLX (este repo) | BF16 (referencia) |
|---|---:|---:|
| Proxy Full | 67,19 | 67,78 |
| Tamano de pesos | 0,42 GB | no disponible |
| Tiempo por peticion (mediana, MacBook Air M4 24 GB) | 167 ms | no disponible |

Proxy Full es una metrica propia del autor: 0,6 x dominios vistos + 0,4 x dominios nuevos sobre conjuntos de validacion de 600 preguntas por conjunto, corregida por azar. No es el Decision Index ni un benchmark estandar (MMLU, HumanEval, GSM8K); no se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en disco: 0,42 GB de pesos en 4 bits; el modelo completo cabe holgadamente en memoria unificada de cualquier Mac con 8 GB o mas.
- GPU recomendadas: Apple silicon (M1 en adelante) mediante MLX; el ejemplo de referencia usa un MacBook Air M4 de 24 GB. Para otras plataformas, usar la variante GGUF con llama.cpp en CPU o GPU.
- GPU de consumo: si, cabe en cualquier Mac moderna; para NVIDIA/AMD, la variante GGUF corre en CPU o GPU de gama baja.
- Opciones de despliegue: servidor incluido `python -m turion_jev.serve --backend mlx` (endpoint `POST /v1/systemone`), paquete Python `turion_jev.predictor`; la variante BF16 del modelo base soporta transformers y vLLM; la variante GGUF soporta llama.cpp.
- Latencia y throughput: 167 ms de mediana por peticion en un MacBook Air M4; 3,8 s para una peticion de ocho preguntas sobre un texto de 1.300 tokens (frente a 6,7 s sin la reutilizacion de cache).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Turion Jev 0.8B MLX 4-bit | 752 M | no disponible | Clasificacion de decision por logits | Apache-2.0 | MLX (Apple silicon) |
| Turion Jev 0.8B (BF16) | 752 M | no disponible | Clasificacion de decision por logits | Apache-2.0 | transformers, vLLM |
| Turion Jev 0.8B GGUF | 752 M | no disponible | Clasificacion de decision por logits | Apache-2.0 | llama.cpp (CPU/GPU) |
| LLM generativo pequeno (p. ej. Qwen3 0.6B) | ~600 M | varios miles de tokens | Generacion de texto | Apache-2.0 | Multiples formatos |

Frente a un LLM generativo pequeno, la diferencia clave es que Turion Jev devuelve una distribucion de probabilidad calibrada sobre opciones discretas en un unico forward pass, sin muestreo ni generacion, lo que reduce latencia y variabilidad en tareas de enrutamiento. No se dispone de comparaciones con clasificadores dedicados de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No genera texto: cualquier caso de uso que requiera redaccion, resumen o dialogo queda fuera de su alcance.
- Ambito restringido: solo responde a preguntas tipadas (opcion multiple, si/no, escala 0-5); no admite instrucciones libres.
- Idiomas: no se especifican los idiomas soportados; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Metricas propias: Proxy Full es una medida del autor, no un benchmark estandar ni el Decision Index; no es directamente comparable con resultados publicados de otros modelos.
- Riesgo de calibracion: las probabilidades dependen de `calibration.json` y de la temperatura por tipo de pregunta; un uso fuera de dominio puede degradar la calibracion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al derivar de un modelo base, puede heredar sesgos de sus datos de entrenamiento.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE`.
- Dependencia de tooling: requiere el paquete `turion_jev` y los ficheros de configuracion adjuntos; una carga con `mlx_lm.load` no produce directamente la respuesta esperada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turion-ai/turion-jev-0.8b-MLX-4bit
- Modelo base BF16: https://huggingface.co/turion-ai/turion-jev-0.8b
- Variante GGUF: https://huggingface.co/turion-ai/turion-jev-0.8b-GGUF
- Coleccion con todos los tamanos: https://huggingface.co/collections/turion-ai/turion-jev
