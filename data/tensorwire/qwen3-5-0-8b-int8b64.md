# tensorwire/Qwen3.5-0.8B-int8b64

## Resumen

`tensorwire/Qwen3.5-0.8B-int8b64` es una cuantizacion en 8 bits del modelo multimodal Qwen3.5-0.8B de Qwen (Alibaba Cloud), realizada por el proyecto Tensorwire. El modelo base es un modelo de 0,8 mil millones de parametros con torre de vision, orientado a tareas de image-text-to-text y conversacion, y distribuido bajo licencia Apache-2.0. Esta variante cambia unicamente el formato numerico de las matrices y la organizacion de los ficheros.

El resultado es un artefacto de 2,5 GB que empaqueta los 24 tensores de capas de texto, el embedding y la cabeza de salida, la torre de vision y una capa propia de prediccion multi-token (MTP) para decodificacion especulativa. La cuantizacion aplica int8 con bloques de 64 pesos por fila y una escala FP16 por bloque, manteniendo en FP16 el embedding, las normas de atencion y MLP y toda la torre de vision.

Su relevancia es practica: reduce el espacio de almacenamiento y los requisitos de memoria del modelo original, pero el precio es una dependencia estricta del motor Tensorwire. Los tensores cuantizados usan un layout propietario de bloques que transformers y vLLM no pueden cargar, de modo que el modelo no es un sustituto directo del original ni un GGUF para llama.cpp. Para cualquier flujo estandar conviene usar el repositorio original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de vision y capa MTP (multi-token prediction) para decodificacion especulativa; capas de atencion lineal presentes segun la model card |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8b64 (bloques de 64 pesos, entero con signo de 8 bits, una escala FP16 por bloque); embedding, normas y torre de vision en FP16; cuatro tensores por capa de atencion lineal en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propietario int8b64 (requiere el motor Tensorwire) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer multimodal de 0,8B de parametros con torre de vision, que procesa imagen y texto de forma conjunta en la pipeline `image-text-to-text`. La variante de Tensorwire conserva la arquitectura y redistribuye los pesos: 24 ficheros `L00000.safetensors` a `L00023.safetensors` (uno por capa de texto), un `skeleton.safetensors` con embedding, cabeza de salida y norma final, un `vision.safetensors` con la torre de vision y un directorio `mtp-draft-head/` con la capa de prediccion multi-token, el embedding y la cabeza que esta lee. El motor usa esa capa MTP para decodificacion especulativa.

Los cambios respecto al original son tres y estan documentados por el autor: cuantizacion de las capas lineales, la cabeza de salida y la capa draft al formato int8b64 (escala derivada del mayor peso de cada bloque); truncado de BF16 a FP16 en los tensores que se mantienen sin cuantizar, con perdida de bits en valores muy pequenos; y separacion en dos copias de la matriz compartida de embedding y cabeza de salida. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto multimodales: la pipeline declarada es `image-text-to-text`, por lo que el modelo acepta imagen y texto como entrada.
- Conversacion multi-turno: la etiqueta `conversational` y el `chat_template.jinja` de Qwen (sin cambios) confirman soporte de plantillas de chat.
- Decodificacion especulativa mediante la capa MTP incluida en `mtp-draft-head/`, que el motor Tensorwire explota para acelerar la generacion.
- Razonamiento y codigo: no disponible (no hay informacion especifica de la model card).
- Tool calling y function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Despliegue en el motor Tensorwire: el caso principal, ya que los ficheros solo son cargables por esa libreria. Un equipo que ya use Tensorwire puede ejecutar el modelo sin descargar el original en BF16 y con menor huella de disco.
- Servicio local de image-text-to-text en entornos con memoria limitada: el modelo base de 0,8B es pequeno y la cuantizacion reduce el espacio a 2,5 GB, lo que lo hace viable en estaciones de trabajo sin GPUs de gran formato.
- Decodificacion especulativa: la capa MTP incluida permite al motor generar varios tokens por paso de verificacion, util en aplicaciones de chat interactivo donde importa la latencia por token.
- Experimentacion con cuantizacion int8 por bloques: el formato int8b64 (bloques de 64, escala FP16) sirve como caso de estudio para evaluar la perdida de calidad frente a BF16 antes de adoptar este esquema en modelos mayores.
- Verificacion de integridad de artefactos: el repositorio incluye `MANIFEST.md5` en la raiz y en `mtp-draft-head/`, lo que permite validar copias distribuidas en un pipeline de despliegue interno.
- Benchmarking comparativo de formatos: el propio autor prueba el modelo en sumas de dos numeros (59 aciertos de 100 frente a 62 del original en BF16 con llama.cpp), de modo que sirve para cuantificar la deriva de calidad de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte ademas de que las puntuaciones del modelo original no son aplicables a esta variante. El unico dato empirico publicado es la prueba del autor: en un test de 100 sumas, esta version int8b64 dio 59 respuestas correctas frente a 62 del original en BF16 con llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el autor indica que no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros. Como referencia de almacenamiento, el repositorio ocupa 2,5 GB.
- GPU recomendadas: no disponible. No hay recomendaciones de A100, H100 ni similares en la documentacion.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente el motor Tensorwire. Los `.safetensors` se pueden abrir con cualquier lector de safetensors, pero los tensores cuantizados usan un layout de bloques propio que transformers y vLLM no cargan; el autor remite al repositorio original para esos programas. No hay version GGUF para llama.cpp.
- Latencia y throughput estimados: no disponible. La capa MTP habilita decodificacion especulativa, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-int8b64 (este) | 0,8B | No disponible | Si (include torre de vision) | Apache-2.0 | safetensors int8b64; solo motor Tensorwire |
| Qwen/Qwen3.5-0.8B (original) | 0,8B | No disponible | Si | Apache-2.0 | BF16; transformers, vLLM, llama.cpp, etc. |
| Alternativas de 0,8B a 1B | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable identificable en la informacion es el modelo base original. Su diferencia practica es directa: el original es mas grande en disco pero compatible con todo el ecosistema; esta variante ocupa menos pero queda restringida al motor Tensorwire.

## Limitaciones y advertencias

- Dependencia total del motor Tensorwire: transformers y vLLM no pueden cargar los tensores cuantizados. No es intercambiable con el original.
- Deriva de calidad: los pesos int8 no son identicos a los BF16 originales y las respuestas pueden diferir. En la prueba de sumas cae de 62 a 59 aciertos sobre 100, y el propio autor desaconseja usar el modelo como calculadora.
- Perdida de precision en el truncado BF16 a FP16 de los tensores no cuantizados, especialmente en valores muy pequenos.
- Duplicacion de la matriz de embedding y cabeza de salida respecto al original, que aumenta el espacio del repositorio.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible como medicion; aplican las advertencias del modelo base Qwen3.5-0.8B.
- Idiomas soportados: no disponible.
- Licencia Apache-2.0, igual que el original, con copyright 2026 de Alibaba Cloud; los cambios son trabajo de Tensorwire y no han sido revisados por Qwen ni por Alibaba Cloud, por lo que no existe validacion oficial de esta variante.
- Artefacto recien creado (0 descargas, 0 likes en Hugging Face), sin uso comunitario comprobado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/Qwen3.5-0.8B-int8b64
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/2fc06364715b967f1860aea9cf38778875588b17/LICENSE
- Revision del modelo base usada: `2fc06364715b967f1860aea9cf38778875588b17`
- Papers, blogs, repos adicionales o demos: no disponible en la informacion proporcionada
