# Sapna-vk/ticket-sorter-lora

## Resumen

Ticket sorter (LoRA) es un adaptador PEFT de tipo LoRA desarrollado por el usuario Sapna-vk que se monta sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su funcion es convertir un mensaje de cliente de una tienda online en un objeto JSON con dos campos: una categoria (`billing`, `technical`, `delivery`, `account` u `other`) y un nivel de urgencia (`low`, `medium` o `high`). El adaptador se distribuye como pesos safetensors con licencia Apache 2.0 y esta etiquetado para ingles e hindi (los datos de entrenamiento incluyen mensajes en Hinglish).

Se trata de un proyecto de aprendizaje, no de un producto terminado: el autor indica explicitamente que no debe usarse para tomar decisiones sobre clientes reales sin revision humana. Aun asi resulta relevante como ejemplo de especializacion de un modelo de 1.500 millones de parametros mediante LoRA de rango 16, entrenado en apenas dos minutos sobre una GPU T4 gratuita de Colab. La model card reporta mejoras notables frente al modelo base en un conjunto de prueba de 40 mensajes, aunque con un tamano de muestra muy reducido.

El adaptador requiere el modelo base para funcionar y no puede emplearse de forma autonoma. El repositorio tiene un tamano de 0,0 GB y cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen2.5-1.5B-Instruct, transformer decoder-only |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 1.500 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el autor menciona tambien una version QLoRA entrenada; no se documenta cuantizacion de inferencia) |
| Idiomas soportados | Ingles (en) e hindi (hi); datos de entrenamiento en ingles y Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA configurado con rango 16, alpha 32 y dropout 0,05, aplicado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de instrucciones. El entrenamiento se realizo durante 3 epocas con una tasa de aprendizaje de 2e-4, batch size 4 y semilla 42, sobre un conjunto de 160 mensajes cortos en ingles y Hinglish. El coste total fue de aproximadamente 2 minutos en una T4 gratuita de Colab. El autor menciona tambien una variante entrenada con QLoRA que consumio 1,58 GB de VRAM frente a los 3,32 GB del entrenamiento LoRA estandar.

La tarea se formula como generacion de texto condicionada por un prompt de sistema extenso (incluido en la model card) que define las categorias, las reglas de desempate entre categorias y los criterios de urgencia. El adapter aprendio a emitir un unico objeto JSON con los campos `category` y `urgency`. No se documentan datos de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal; las innovaciones destacables se limitan al propio ajuste LoRA y al diseno del prompt de anotacion.

## Capacidades

- Generacion de texto condicionada y clasificacion en formato JSON estricto con dos campos (`category` y `urgency`).
- Clasificacion de mensajes de soporte al cliente en cinco categorias: `billing`, `technical`, `delivery`, `account` y `other`.
- Asignacion de niveles de urgencia en tres grados: `low`, `medium` y `high`, segun reglas explicitas.
- Aplicacion de reglas de desempate cuando un mensaje encaja en dos categorias (cuenta comprometida, peticion concreta, causa raiz, primer problema mencionado).
- Manejo de mensajes en ingles y Hinglish (mezcla de hindi e ingles), segun los datos de entrenamiento.
- Generacion determinista recomendada (`do_sample=False`) para reducir variabilidad en la salida.
- No incluye tool calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Triaje automatico de tickets en una tienda online: el adaptador convierte cada mensaje entrante en un JSON con categoria y urgencia, lo que permite enrutar el ticket a la cola de facturacion, soporte tecnico, logistica o cuentas sin lectura manual inicial. Es adecuado para mensajes cortos en ingles o Hinglish.
- Priorizacion de incidencias urgentes: la etiqueta `high` se activa con reglas explicitas (cobros erroneos, perdida de acceso, riesgo de seguridad, paquetes marcados como entregados pero ausentes), permitiendo que el equipo de soporte atienda primero los casos criticos.
- Clasificacion en pipelines de atencion al cliente: al emitir solo un objeto JSON de dos campos, la salida es facil de validar y consumir por sistemas de ticketing o bases de datos, sin necesidad de parseo complejo.
- Prototipado academico o de aprendizaje: sirve como ejemplo reproducible de fine-tuning eficiente (LoRA y QLoRA) sobre un modelo de 1.5B con un dataset diminuto y un coste de computo minimo.
- Filtrado previo de bandejas de correo de soporte: permite separar mensajes de queja, sugerencia o elogio (`low` frente a `medium` o `high`) para decidir cuales requieren respuesta humana inmediata.
- Evaluacion comparativa de adaptadores: el codigo de ejemplo de la model card permite contrastar el rendimiento del adaptador frente al modelo base en un mismo conjunto de prueba para medir el efecto del fine-tuning.

## Benchmarks y rendimiento

Los unicos resultados publicados proceden de la model card y corresponden a un conjunto de prueba de 40 mensajes no vistos durante el entrenamiento:

| Metrica | Modelo base | Adaptador LoRA |
|---|---|---|
| Categoria correcta | 72,5% | 92,5% |
| Urgencia correcta | 67,5% | 97,5% |
| Ambas correctas | 50,0% (20 de 40) | 90,0% (36 de 40) |

La variante entrenada con QLoRA obtuvo 34 de 40 mensajes correctos (85,0%) y consumio 1,58 GB de VRAM en entrenamiento frente a 3,32 GB de la version LoRA estandar. El autor senala que una diferencia de dos mensajes es demasiado pequena para concluir cual de las dos es mas precisa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor reporta 3,32 GB de VRAM para el entrenamiento LoRA y 1,58 GB para el QLoRA, y la inferencia con el modelo base en `torch.float16` sobre un modelo de 1.5B requiere aproximadamente 3 GB de VRAM mas el overhead del adaptador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se completo en una T4 gratuita de Colab, por lo que tambien cabe en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas en precision float16; con cuantizacion del modelo base (no documentada para este adaptador) cabria en GPUs aun mas pequenas.
- Opciones de despliegue: el codigo de la model card usa `transformers` con `PeftModel` y `device_map="auto"`; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un adaptador PEFT podria combinarse con las herramientas que soporten el base.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. El unico punto de referencia es el modelo base Qwen/Qwen2.5-1.5B-Instruct sin adaptador, frente al que el LoRA mejora de forma sustancial en la tarea especifica:

| Modelo | Parametros | Contexto | Resultado en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (base) | 1.500 millones | No disponible en la informacion | 20/40 ambas correctas | Apache 2.0 (modelo base) | Hugging Face |
| Sapna-vk/ticket-sorter-lora | Adaptador LoRA sobre 1.5B | No disponible | 36/40 ambas correctas | Apache 2.0 | Hugging Face (0 descargas) |

## Limitaciones y advertencias

- Los 200 mensajes utilizados (160 de entrenamiento y 40 de prueba) son ficticios y generados por IA, etiquetas incluidas; cabe esperar puntuaciones menores con mensajes reales de clientes.
- El conjunto de prueba tiene solo 40 mensajes, de modo que cada acierto o fallo vale 2,5 puntos porcentuales; las metricas tienen una incertidumbre elevada.
- El entrenamiento se realizo una unica vez con una sola semilla, sin validacion cruzada.
- Se documenta al menos un error de urgencia: el mensaje "Kal se parcel ka status update nahi hua, kahan hai mera order?" (sin actualizacion del paquete desde ayer) fue clasificado como `high` cuando las reglas de etiquetado indican `medium`.
- El adaptador depende del modelo base y de un prompt de sistema largo y muy especifico; usar instrucciones distintas a las de entrenamiento puede degradar la calidad de la salida.
- El autor advierte explicitamente de que no debe usarse para tomar decisiones sobre clientes reales sin revision humana.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de calidad y de datos de entrenamiento hacen desaconsejable su uso en produccion sin validacion previa sobre datos reales.
- No se documentan sesgos especificos del adaptador; al heredar el modelo base, puede arrastrar los sesgos del mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapna-vk/ticket-sorter-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
