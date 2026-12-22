# rasheq/qwen3.5-router-0.8b

## Resumen

`rasheq/qwen3.5-router-0.8b` es un modelo de enrutamiento de intenciones (intent routing) construido mediante un ajuste fino completo (*full fine-tune*) sobre el modelo base `Qwen/Qwen3.5-0.8B`. Su tarea no es generar texto libre, sino clasificar la intencion del usuario en una de las rutas definidas dinamicamente en cada peticion: el desarrollador envia una lista de rutas con nombre y descripcion, junto con la conversacion completa, y el modelo devuelve un JSON con la ruta seleccionada (`{"route": "nombre"}`) o `{"route": "other"}` si ninguna encaja.

La relevancia de este modelo radica en que las rutas no estan fijas en los pesos: se pueden modificar en produccion sin reentrenar, lo que lo convierte en una alternativa ligera (852,98 M de parametros, ~55 ms por decision en vLLM con una A100) a soluciones basadas en embeddings o en modelos generalistas mas grandes. Ademas, lee la conversacion completa, de modo que mantiene la ruta de una tarea en curso ante confirmaciones o agradecimientos intermedios, y cambia de ruta cuando el usuario cambia de tema.

El modelo esta publicado bajo licencia Apache 2.0, solo soporta ingles y se distribuye en formatos safetensors y ONNX (con una copia cuantizada a 4 bits de ~620 MB para ejecucion en navegador via ONNX Runtime Web).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B, ajuste fino completo) |
| Parametros totales | 852.985.920 (~0.85 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (copia ONNX en el directorio `onnx/`, ~620 MB); pesos completos en safetensors |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` y se somete a un ajuste fino completo (*full fine-tune*), no a un adaptador LoRA. La arquitectura subyacente es la del transformer de Qwen3.5 en su variante de 0,8 B de parametros, con el pipeline de `text-generation` y la clase `AutoModelForImageTextToText` de `transformers` (segun el ejemplo de uso de la model card).

El entrenamiento se orienta a una tarea concreta: dado un prompt con una lista variable de rutas (nombre y descripcion de una linea) y el historial de la conversacion, predecir la ruta que corresponde a lo que el usuario quiere *ahora*. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esos datos figuran como no disponibles. Si se documenta que las descripciones de ruta para CLINC150, BANKING77 y HWU64 se redactaron una sola vez y se congelaron, y que SGD utiliza sus propias descripciones de esquema. Los conjuntos de evaluacion empleados (CLINC150, BANKING77, HWU64, SGD y un test multi-turno propio) son splits de test nunca usados en entrenamiento.

La innovacion tecnica principal es el diseno "route-agnostic": las rutas se inyectan en el prompt en cada peticion, lo que permite anadir, eliminar o renombrar rutas sin reentrenar. El modelo espera un prompt exacto con un mensaje de sistema que instruye a actuar como router y a responder solo con JSON; siempre debe incluirse una ruta `other` al final de la lista.

## Capacidades

- Clasificacion de intencion y enrutamiento sobre listas de rutas definidas dinamicamente en cada peticion (nombre + descripcion).
- Comprension de conversaciones multi-turno: mantiene la ruta de la tarea en curso ante respuestas como "yes" o "thanks" y cambia de ruta cuando el usuario cambia de tema.
- Deteccion de peticiones fuera de catalogo: devuelve `{"route": "other"}` cuando ninguna ruta encaja (recall de `other` del 98,5 % en CLINC150).
- Salida estructurada en JSON (`{"route": "nombre"}`), compatible con decodificacion restringida (*constrained decoding*) para forzar que la respuesta sea uno de los nombres listados.
- Soporte de decodificacion especulativa no documentado; el rendimiento declarado es de ~55 ms por decision en vLLM con una A100 y una peticion a la vez.
- Capacidad multilingue: no disponible; el modelo es solo en ingles.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- **Atencion al cliente automatizada**: el modelo recibe la lista de rutas del bot (por ejemplo `track_order`, `return_item`, `change_address`, `other`) y el historial completo de la conversacion, y devuelve la intencion actual. Es adecuado porque mantiene la ruta ante confirmaciones intermedias ("sure, it's 48213") y porque las rutas se pueden modificar sin reentrenar.
- **Enrutamiento de consultas en asistentes virtuales multi-turno**: en un chat con cambio de tema frecuente, el modelo decide si el usuario sigue en la tarea anterior o ha iniciado una nueva, con una precision del 97,1 % en el test multi-turno propio y 74,1 % en cambios de tema de SGD.
- **Triaje de tickets de soporte**: clasificar cada mensaje entrante en categorias como facturacion, envios o devoluciones antes de asignarlo a un agente o a un flujo automatico. La latencia de ~55 ms permite procesar en tiempo real.
- **Pre-filtrado en pipelines RAG o de agentes**: usar el router como primera etapa para decidir que herramienta o subflujo activar, y reservar el modelo grande para la generacion final. Su coste (0,85 B de parametros) lo hace viable en CPU o en GPU de consumo.
- **Deteccion de peticiones fuera de alcance**: con un recall de `other` del 98,5 %, sirve para derivar a un humano o a un mensaje de fallback las consultas que no corresponden a ninguna ruta del catalogo.
- **Demo interactiva en navegador**: la copia ONNX de 4 bits (~620 MB) permite ejecutar el router en el cliente con ONNX Runtime Web, util para prototipos y validacion de catalogos de rutas antes de desplegar.
- **Enrutamiento de comandos en aplicaciones de voz o chat**: dado un catalogo de acciones (por ejemplo en un asistente de banca o de comercio electronico), traducir la intencion del usuario a una accion concreta con salida JSON directamente consumible por el backend.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con el Qwen3.5-0.8B sin entrenar, versiones mayores sin entrenar de Qwen3.5 (2B, 4B, 9B) y un baseline de embeddings (Qwen3-Embedding-0.6B). La columna "forced" indica decodificacion restringida a los nombres de la lista. La precision se expresa en porcentaje y el tiempo en milisegundos por decision.

| Modelo | CLINC150 | BANKING77 | HWU64 | SGD turn | SGD switch | SGD chat | other P | other R | Test multi-turno propio | ms |
|---|---|---|---|---|---|---|---|---|---|---|
| **qwen3.5-router-0.8b** (forced) | **88.1** | 57.9 | **68.8** | **76.6** | 74.1 | **28.0** | 70.9 | **98.5** | **97.1** | 55.3 |
| Qwen3.5-0.8B sin entrenar (forced) | 74.4 | 59.5 | 63.2 | 71.4 | 76.5 | 27.7 | 95.8 | 34.0 | 64.8 | 48.8 |
| Qwen3.5-2B sin entrenar (forced) | 89.0 | 66.0 | 75.2 | 80.2 | 83.7 | 33.8 | 90.7 | 88.1 | 77.2 | 57.3 |
| Qwen3.5-4B sin entrenar | 91.5 | 72.2 | 78.6 | 86.7 | 90.7 | 44.3 | 76.8 | 98.5 | 91.8 | 93.0 |
| Qwen3.5-9B sin entrenar | 94.5 | 75.9 | 83.8 | 80.8 | 90.9 | 26.5 | 87.0 | 98.5 | 97.3 | 132.0 |
| Qwen3-Embedding-0.6B (descripcion mas cercana) | 81.5 | 68.5 | 72.1 | 75.1 | 73.4 | 23.5 | 92.1 | 63.2 | 54.2 | 42.6 |

Lectura de los datos segun la propia model card:

- Frente al modelo base sin entrenar (Qwen3.5-0.8B), gana +13,7 puntos en CLINC150, +5,6 en HWU64, +5,2 en turnos de SGD y +32,3 en el test multi-turno propio; ademas eleva el recall de `other` del 34 % al 98,5 %.
- En el test multi-turno propio obtiene 97,1, a la par que el 9B sin entrenar (97,3) con una velocidad 2,4 veces mayor.
- En CLINC150 queda practicamente al nivel del 2B sin entrenar (88,1 frente a 89,0).
- Puntos debiles declarados: BANKING77 (77 rutas muy parecidas, como `verify_my_identity` frente a `unable_to_verify_identity`), donde rinde algo peor que el 0.8B sin entrenar y el baseline de embeddings es mejor a este tamano; exceso de respuestas `other` cuando una peticion general si encaja con una ruta (precision de `other` de 70,9 en CLINC150); y cambios de tema en SGD (74,1 frente a 76,5 del 0.8B sin entrenar).
- Las filas de 4B y 9B se ejecutaron sin forzado, ya que casi nunca escriben un nombre desconocido (0,1 % de las respuestas).

Conjuntos de evaluacion (solo splits de test): CLINC150 con 5.500 items (1.000 fuera de alcance → `other`) y 15 rutas de un dominio + `other`; BANKING77 con 3.080 items y las 77 rutas + `other`; HWU64 con 1.076 items y las 64 rutas + `other`; SGD con 4.974 turnos y los servicios del chat + 2 no relacionados + `other`; test multi-turno propio con 1.910 turnos de 624 chats reservados y entre 3 y 60 rutas + `other`.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita en la model card. Con 852,98 M de parametros, los pesos completos en safetensors ocupan del orden de 1,7 GB en fp16/bf16; la copia ONNX de 4 bits ocupa ~620 MB. El tamano total del repositorio es de 2,4 GB.
- **GPU recomendadas**: la medicion de latencia declarada (~55 ms por decision) se realizo con vLLM sobre una unica A100, con una peticion a la vez. No se documentan pruebas en otras GPU.
- **GPU de consumo**: por tamano de pesos, el modelo (0,85 B) es compatible con GPU de consumo como RTX 4090 o inferiores, aunque no se publican mediciones concretas en esas tarjetas.
- **Opciones de despliegue**: vLLM (medicion oficial), `transformers` con `AutoModelForImageTextToText` y `AutoTokenizer`, y ONNX Runtime Web para la copia cuantizada a 4 bits en navegador. No se documenta soporte explicito de llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: ~55,3 ms por decision en vLLM con A100 y una peticion simultanea. El modelo base sin entrenar tarda 48,8 ms en las mismas condiciones; el 2B, 57,3 ms; el 4B, 93,0 ms; el 9B, 132,0 ms. No se publican datos de throughput con lotes grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento destacado |
|---|---|---|---|---|---|
| rasheq/qwen3.5-router-0.8b | 0,85 B | no disponible | Apache 2.0 | Router de intenciones con rutas dinamicas | 97,1 en test multi-turno propio; 88,1 en CLINC150; 55,3 ms |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | Apache 2.0 | Modelo generativo generalista | 74,4 en CLINC150; 64,8 en multi-turno; 48,8 ms |
| Qwen3.5-2B (sin entrenar) | 2 B | no disponible | no disponible | Modelo generativo generalista | 89,0 en CLINC150; 77,2 en multi-turno; 57,3 ms |
| Qwen3-Embedding-0.6B | 0,6 B | no disponible | no disponible | Baseline de embeddings por similitud de descripcion | 81,5 en CLINC150; 68,5 en BANKING77; 42,6 ms |

El router supera al modelo base del que deriva en la mayoria de tareas de enrutamiento, especialmente en multi-turno (+32,3 puntos) y en deteccion de `other` (recall 98,5 % frente a 34 %). Frente al 2B sin entrenar, queda a la par en CLINC150 pero por debajo en BANKING77, HWU64 y SGD turn, y por encima en el test multi-turno propio. Frente al baseline de embeddings, gana en CLINC150, HWU64, SGD y multi-turno, pero pierde en BANKING77 (57,9 frente a 68,5), donde la similitud de descripciones resulta mas efectiva con 77 rutas muy parecidas.

## Limitaciones y advertencias

- **Solo ingles**: el modelo no soporta otros idiomas; cualquier uso en castellano u otras lenguas requerira adaptacion o un modelo distinto.
- **BANKING77**: rinde peor que el 0.8B sin entrenar y que el baseline de embeddings cuando el catalogo tiene muchas rutas muy similares (77 rutas de una misma app bancaria).
- **Exceso de `other`**: precision de `other` de 70,9 en CLINC150, es decir, dice `other` mas veces de lo debido cuando una peticion general si encaja con una ruta listada.
- **Cambios de tema**: en SGD, la precision en cambios de tema (74,1) es inferior a la del 0.8B sin entrenar (76,5).
- **Dependencia del prompt**: el modelo espera exactamente el formato documentado (mensaje de sistema con las instrucciones de router, lista de rutas y conversacion etiquetada por rol). Desviarse del formato puede degradar la salida. Siempre debe incluirse una ruta `other` al final.
- **Riesgo de alucinacion de nombres de ruta**: sin decodificacion restringida, el modelo podria escribir un nombre no listado; la model card indica que los modelos de 4B y 9B casi nunca lo hacen (0,1 %) y recomienda forzar la salida cuando la precision importa.
- **Copia ONNX de 4 bits**: en 100 items de benchmark coincidio con el modelo completo en 95, por lo que se recomienda usar los pesos completos cuando la precision sea critica.
- **Test multi-turno propio**: los chats de ese conjunto comparten estilo con los datos de entrenamiento, por lo que esa columna debe leerse junto a los benchmarks publicos y no de forma aislada.
- **Licencia**: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- **Datos no disponibles**: no se documentan longitud de contexto, datos de entrenamiento (tokens, composicion, RLHF/DPO), sesgos conocidos ni requisitos de hardware fuera de la medicion en A100.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasheq/qwen3.5-router-0.8b
- Demo Space en navegador: https://huggingface.co/spaces/rasheq/qwen3.5-router
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
