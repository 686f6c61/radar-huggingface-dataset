# yushengsu/Qwen3-8B-5layer-MoE-16E2A-FFN768

## Resumen

Qwen3-8B-5layer-MoE-16E2A-FFN768 es un modelo borrador (draft model) para decodificacion especulativa, no un modelo de proposito general. Lo desarrolla el usuario yushengsu y se construye como un fine-tuning ligero sobre Qwen/Qwen3-8B, del que hereda tokenizador y espacio de vocabulario. Su funcion es proponer tokens candidatos que el modelo objetivo Qwen3-8B verifica en paralelo, acelerando la generacion sin alterar la distribucion de salida. El nombre resume su diseno: 5 capas transformer en las que cada FFN es una mezcla de expertos con 16 expertos enrutados de tamano intermedio 768 y enrutamiento top-2, sin experto compartido.

El checkpoint tiene 1.126.745.424 parametros totales (unos 1,13 mil millones) y 0,47 mil millones activos por token, segun la model card. El ancho total de FFN por capa es de 12.288 (16 expertos x 768), pero solo se activan dos expertos por token. Se entrena con SpecForge dentro del flujo DSpark y esta pensado para servirse con SGLang mediante el algoritmo de decodificacion especulativa DSPARK. El repositorio ocupa 2,3 GB en safetensors.

Su relevancia es practica: permite reducir la latencia de inferencia de Qwen3-8B en despliegues de produccion con un modelo auxiliar pequeno, manteniendo el modelo objetivo intacto y sin necesidad de reentrenarlo. Es un artefacto de infraestructura, no un modelo para uso directo como chatbot o generador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas con FFN de mezcla de expertos (MoE), enrutamiento top-2, sin experto compartido |
| Parametros totales | 1.126.745.424 (1,13 B) |
| Parametros activos | 0,47 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Ancho FFN por capa | 12.288 (16 expertos x 768) |
| Herramienta de entrenamiento | SpecForge (flujo DSpark) |
| Servido recomendado | SGLang con `--speculative-algorithm DSPARK` |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de 5 capas disenado como borrador especulativo. La innovacion principal esta en sustituir el FFN denso por una capa MoE con 16 expertos enrutados de tamano intermedio 768 y enrutamiento top-2 por token. Esto da un ancho total de FFN de 12.288 por capa, pero solo se computan dos expertos por token, lo que resulta en 0,47 B parametros activos frente a 1,13 B totales. No hay experto compartido, a diferencia de otras arquitecturas MoE con expertos densos comunes.

El entrenamiento se realiza con SpecForge, una herramienta de entrenamiento de modelos borrador para decodificacion especulativa, dentro del flujo DSpark. La model card indica que este checkpoint corresponde a las filas "MoE 16E2A" del informe "MoE Draft Recipe", concretamente al barrido de granularidad iso-total con dim = 12.288 y a los benchmarks de servido en H200. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos no estan disponibles. El modelo hereda el tokenizador de Qwen3-8B y se entrena para predecir los mismos tokens que el modelo objetivo, de modo que la verificacion especulativa sea posible.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3-8B: su funcion principal es proponer secuencias que el modelo objetivo verifica en paralelo.
- Aceleracion de inferencia: reduce la latencia por token al aumentar el numero de tokens aceptados por paso de verificacion, sin modificar la distribucion de salida del modelo objetivo.
- Integracion con SGLang: soporta el algoritmo DSPARK mediante el flag `--speculative-algorithm DSPARK` y la ruta al modelo borrador.
- Compatibilidad con el tokenizador y el espacio de vocabulario de Qwen3-8B, lo que permite emparejarlo directamente sin adaptaciones.
- No esta disenado para uso autonomo: no se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking propios.
- Capacidades multilingues: no disponibles como modelo independiente; hereda el vocabulario del modelo base, pero no se documenta su comportamiento linguistico.

## Casos de uso

- Aceleracion de servido de Qwen3-8B en produccion: desplegar el modelo objetivo con este borrador en SGLang para reducir la latencia de generacion en APIs de chat, manteniendo la calidad del modelo grande gracias a la verificacion especulativa.
- Reduccion de coste por token en infraestructura GPU: al aumentar los tokens aceptados por paso, se reduce el tiempo de GPU por peticion, lo que baja el coste en despliegues con alta concurrencia.
- Servicio de baja latencia para asistentes conversacionales: usar el borrador para acelerar respuestas en aplicaciones interactivas donde el tiempo hasta el primer token y el throughput son criticos.
- Investigacion en decodificacion especulativa: servir como checkpoint de referencia para reproducir los resultados del informe "MoE Draft Recipe" y comparar recetas de borradores MoE frente a densos.
- Evaluacion de recetas MoE para borradores: estudiar el compromiso entre granularidad de expertos, parametros activos y tasa de aceptacion en el barrido iso-total con dim = 12.288.
- Benchmarking en hardware H200: reproducir los benchmarks de servido publicados por el autor y medir throughput y latencia con SGLang en ese entorno.
- Integracion en pipelines de generacion de codigo o texto largo: acelerar tareas de generacion extensa donde el coste dominante es la decodificacion autoregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint se uso para las filas "MoE 16E2A" del informe "MoE Draft Recipe" y para benchmarks de servido en H200, pero no se incluyen cifras de tasa de aceptacion, speedup ni latencia en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,3 GB en safetensors, por lo que en precision original requiere al menos unos 2,5-3 GB solo para los pesos del borrador, mas el espacio del modelo objetivo Qwen3-8B (aproximadamente 16 GB en bf16) y las cache KV.
- GPU recomendadas: el autor documenta benchmarks en H200; para produccion con el modelo objetivo en bf16 se recomienda A100 80 GB, H100 80 GB o H200.
- Cabe en GPU consumer: el borrador por si solo cabe en GPUs consumer con 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090), pero el modelo objetivo Qwen3-8B en bf16 requiere alrededor de 16 GB, por lo que una RTX 4090 de 24 GB puede alojar ambos con cuantizacion o con margen ajustado.
- Opciones de despliegue: SGLang es la opcion documentada por el autor con el algoritmo DSPARK. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware, del modelo objetivo y de la tasa de aceptacion del borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-5layer-MoE-16E2A-FFN768 | 1,13 B totales / 0,47 B activos | no disponible | Borrador especulativo para Qwen3-8B | no disponible | Hugging Face (yushengsu) |
| Qwen/Qwen3-8B | 8 B | no disponible en la informacion | Modelo objetivo de proposito general | no disponible en la informacion | Hugging Face (Qwen) |
| Borradores densos de la familia EAGLE/SpecForge | no disponible | no disponible | Borradores especulativos | no disponible | no disponible |

La comparacion con alternativas concretas de la misma categoria (borradores MoE para decodificacion especulativa) no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo objetivo Qwen3-8B, que este borrador acelera pero no sustituye.

## Limitaciones y advertencias

- No es un modelo de proposito general: no debe usarse de forma autonoma para generar respuestas, codigo o razonamiento; su salida solo es valida tras la verificacion del modelo objetivo.
- Dependencia estricta de Qwen3-8B: el tokenizador, el vocabulario y el emparejamiento con el modelo objetivo estan fijados; no es reutilizable con otros modelos sin reentrenamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base Qwen3-8B y la del propio checkpoint antes de desplegarlo en produccion.
- Idiomas no documentados: al ser un borrador, su comportamiento linguistico depende del modelo objetivo y no se ha caracterizado por separado.
- Riesgo de alucinacion: aunque la verificacion especulativa preserva la distribucion del modelo objetivo, una tasa de aceptacion baja degrada el speedup y puede anadir sobrecarga; conviene medirla en el hardware y carga reales.
- Contexto no documentado: se desconoce la longitud de contexto con la que se entreno el borrador, lo que puede limitar su eficacia en generaciones muy largas.
- Soporte de servido limitado: solo se documenta SGLang con DSPARK; otras pilas de inferencia pueden no soportar este checkpoint.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yushengsu/Qwen3-8B-5layer-MoE-16E2A-FFN768
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- SpecForge (herramienta de entrenamiento citada): no disponible en la informacion proporcionada
- Informe "MoE Draft Recipe" (citado en la model card): no disponible en la informacion proporcionada
- Documentacion de SGLang sobre decodificacion especulativa DSPARK: no disponible en la informacion proporcionada
