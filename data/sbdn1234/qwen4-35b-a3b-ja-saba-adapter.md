# sbdn1234/Qwen4-35B-A3B-JA-Saba-Adapter

## Resumen

GemDistill es un ajuste fino supervisado (SFT) en japones del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, que a su vez deriva de `Qwen/Qwen4-35B-A3B` (Apache-2.0). Lo publica el usuario `sbdn1234` en Hugging Face y se distribuye como un adaptador LoRA que debe aplicarse sobre el modelo base, no como pesos completos. El objetivo declarado es triple: eliminar la fuga de caracteres chinos simplificados en respuestas en japones, hacer que la traza de razonamiento se ejecute en japones y mejorar la precision en llamadas a herramientas.

El entrenamiento se realizo en tres etapas sobre aproximadamente 30.000 ejemplos en japones generados de forma sintetica con Gemma 4 31B como modelo profesor, sin reutilizar conjuntos de datos publicos. El repositorio ocupa 0,1 GB y contiene unicamente el adaptador final (rango 16) en safetensors, ademas de referenciar builds GGUF fusionados publicados en otro repositorio.

Su relevancia radica en que documenta un problema concreto y poco tratado en modelos multilingues: la contaminacion cruzada de caracteres entre variantes del chino y el japones, y la deriva del idioma del razonamiento cuando la arquitectura base mezcla idiomas. El autor publica metricas internas de antes y despues del ajuste, aunque no benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4`, arquitectura GGUF `qwen4exp`), con atencion lineal y expertos enrutados |
| Parametros totales | 35B (heredados del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en BF16/safetensors; GGUF F16 publicado aparte; Q4_K_M y Q8_0 desaconsejados por el autor |
| Idiomas soportados | Japones (ja) y ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF F16 en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La model card menciona modulos de atencion lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`), un `shared_expert` con proyecciones gate/up/down y una tabla n-gram, lo que indica una arquitectura hibrida con componentes de atencion lineal y mecanismos auxiliares. No se especifica la longitud de contexto del modelo base.

El ajuste se aplico como LoRA de rango 16, alpha 32 y dropout 0, sobre las proyecciones q/k/v/o, las proyecciones de atencion lineal y el `shared_expert`; los expertos enrutados, el router y la tabla n-gram permanecieron congelados. Los pesos de los expertos se mantuvieron en una cuantizacion INT4 propia (grupo 128, simetrica) durante el entrenamiento, con el resto en BF16. El proceso consta de tres etapas: la primera (29.994 ejemplos de japones basico: conversacion, turnos multiples, keigo, redaccion, lectura, resumen y traduccion) con tasa 2e-5, 1.855 pasos y longitud maxima 1024; la segunda (5.427 ejemplos de razonamiento y llamadas a herramientas, con trazas de pensamiento generadas por racionalizacion retroactiva al estilo STaR) con tasa 1e-5 y 339 pasos; y la tercera (5.752 ejemplos de correccion de defectos, regenerando las trazas con la misma configuracion de inferencia usada en evaluacion) con tasa 1e-5 y 359 pasos. El adaptador final se fusiono en los pesos BF16.

## Capacidades

- Generacion de texto en japones e ingles, con enfasis en calidad del japones: eliminacion de caracteres simplificados y mantenimiento del idioma en la respuesta.
- Razonamiento con traza de pensamiento en japones (etiquetas think), incluida la capacidad de razonar en japones cuando el contexto es en ingles.
- Redaccion, resumen, lectura comprensiva, traduccion y conversacion multiturno con registro formal (keigo).
- Llamada a herramientas (tool calling) con precision mejorada respecto al modelo base; la evaluacion interna reporta 9/10 llamadas validas.
- Razonamiento de varios pasos y uso de herramientas dentro de un bucle de agente, aunque con limitaciones documentadas en cuanto a robustez.
- Capacidad multilingue limitada a japones e ingles; no se declaran otras lenguas.
- El modelo hereda el caracter sin censura del modelo base `OpenUncensored`, por lo que no incorpora filtros de seguridad de serie.

## Casos de uso

- Atencion al cliente en japones: el modelo maneja conversaciones multiturno y registro formal (keigo) gracias a los casi 30.000 ejemplos de la primera etapa; requiere fijar en el prompt de sistema que la respuesta sea unicamente en japones para reducir la mezcla de palabras en ingles.
- Generacion de correo y documentacion empresarial en japones: la etapa de redaccion y resumen cubre composicion de correos y textos largos; conviene activar repetition penalty para evitar bucles observados en correos formales.
- Asistentes con llamadas a herramientas en entornos japoneses: la tercera etapa corrige errores sistematicos como confundir una peticion de envio de correo con una consulta de calendario, lo que hace al modelo adecuado para agentes que despachan funciones concretas.
- Traduccion y localizacion EN-JA: el modelo fue entrenado para razonar en japones incluso con contexto en ingles, lo que resulta util en pipelines de traduccion donde la traza intermedia debe quedar en japones.
- Razonamiento con traza auditable en japones: para aplicaciones que necesitan mostrar el proceso de razonamiento al usuario final en japones, el ajuste de la tercera etapa consolida trazas en japones (59/60 bloques completos en la comprobacion interna).
- Analisis de documentos y resumen en japones: lectura y resumen forman parte del conjunto de la primera etapa; el modelo puede procesar textos largos siempre que el contexto disponible del base lo permita (dato no publicado).
- Investigacion sobre contaminacion de variantes del chino: el modelo y su evaluacion sirven como referencia metodologica para estudiar la fuga de caracteres simplificados en modelos entrenados con datos mixtos CJK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica evaluaciones internas sobre un conjunto de retencion de 299 ejemplos y una comprobacion puntual de razonamiento de 60 ejemplos:

| Metrica (retencion, 299 ejemplos, sin razonamiento) | Base | Etapa 1 | Etapa 2 | Etapa 3 (final) |
|---|---|---|---|---|
| Caracteres simplificados totales | 70 | 1 | 0 | 1 |
| Respuestas con simplificados | 12/299 | 1/299 | 0/299 | 1/299 |
| Respuestas tipo rechazo | 0 | 0 | 0 | 0 |
| Bucles de repeticion | 0 | 3 | 2 | 3 |
| Caracteres totales generados | 72.308 | 92.935 | 80.836 | 99.717 |

| Metrica (60 ejemplos con razonamiento) | Etapa 1 | Etapa 2 | Etapa 3 (final) |
|---|---|---|---|
| Bloque de razonamiento abierto y cerrado | 58/60 | 58/60 | 59/60 |
| Respuesta alcanzada (tarea de prosa) | 49/50 | 50/50 | 50/50 |
| Bucles o cortes | 4/60 | 3/60 | 1/60 |
| Razonamiento predominantemente en ingles | 49 | 49 | 4 (no japones) |
| Acierto en tarea de capacidad (con/sin razonamiento) | 30/30 y 28/30 | 30/30 y 28/30 | 28/30 y 28/30 |
| Llamada a herramienta valida | 8/10 | 8/10 | 9/10 |
| Respuesta en japones con valores clave | 9/10 | 10/10 | 10/10 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el adaptador LoRA en si ocupa 0,1 GB, pero la inferencia exige cargar el modelo base de 35B parametros (3B activos). El autor indica que la build GGUF F16 pesa aproximadamente 113 GB.
- GPU recomendadas: no disponible. Con 35B parametros totales, la carga completa en BF16 o F16 supera ampliamente la memoria de GPUs de consumo; el autor sugiere para 16 GB de memoria un motor con streaming desde SSD.
- GPU de consumo: el adaptador por si solo no permite inferencia en GPU de consumo; el modelo base en cuantizacion agresiva podria caber en GPUs de 24 GB o mas, pero el autor desaconseja Q4_K_M y Q8_0 por la regresion del idioma de razonamiento.
- Opciones de despliegue: llama.cpp con arquitectura `qwen4exp` para la version GGUF F16 (verificado con llama-cli); el adaptador se aplica sobre el modelo base mediante el flujo estandar de PEFT/LoRA. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GemDistill (este) | 35B totales / 3B activos (MoE) | no disponible | SFT en japones sobre Qwen4-35B-A3B sin censura | Apache-2.0 | Adaptador LoRA en HF; GGUF F16 en repo aparte |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | Modelo base multilingue | Apache-2.0 | Pesos completos en HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos (MoE) | no disponible | Version sin censura del base | Apache-2.0 (heredada) | Pesos completos en HF |
| Gemma 4 31B (profesor) | 31B (no MoE) | no disponible | Modelo denso usado como profesor en la generacion de datos | Apache-2.0 | Pesos completos en HF |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparativos con otros modelos japoneses de tamano similar.

## Limitaciones y advertencias

- Bucles de repeticion: 3 de 299 respuestas en el conjunto de retencion repiten una misma expresion hasta el limite de generacion (dos casos con "towards" en correos formales y uno con "もし"). El autor recomienda repetition penalty entre 1,05 y 1,1, sin que se elimine por completo.
- Persiste un caracter simplificado aislado ("过") en una de las respuestas de conversacion.
- Deriva de idioma en el razonamiento: aunque la traza es predominantemente en japones, contextos con muchas definiciones de herramientas o registros en ingles pueden arrastrar el razonamiento al ingles.
- Sensibilidad a la cuantizacion: Q4_K_M y Q8_0 provocan que el razonamiento vuelva al ingles, aunque la exactitud de la respuesta se mantenga. Para trazas en japones es necesario usar la build F16.
- Evaluacion limitada: las metricas provienen de 299 ejemplos de retencion y 60 comprobaciones de razonamiento, sin benchmarks publicos ni evaluacion humana de fluidez.
- Hereda del modelo base su caracter sin censura; no hay garantia de exactitud ni de seguridad de las salidas.
- No se documenta la longitud de contexto soportada ni el comportamiento en contextos largos.
- El modelo solo cubre japones e ingles; no hay soporte declarado para castellano ni otras lenguas.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base y de la version sin censura deben verificarse por separado antes de desplegar en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-JA-Saba-Adapter
- Build GGUF fusionada: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-GemDistill-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
