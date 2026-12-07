# Pennywize123/qwen-1.5b-abliterated

## Resumen

qwen-1.5b-abliterated es una version modificada de Qwen2.5-1.5B-Instruct, el modelo instructivo de 1.500 millones de parametros desarrollado por Alibaba Qwen. La modificacion la firma Pennywize123 y consiste en una "abliteracion" (ablation direccional): se identifica la direccion del flujo residual que media el comportamiento de rechazo y se proyecta fuera de las matrices que escriben en dicho flujo, de modo que el modelo reduce drasticamente su tendencia a negarse a responder. No hay fine-tuning: es una edicion lineal de rango 1 aplicada directamente sobre los pesos.

El interes tecnico del modelo es que materializa el hallazgo de Arditi et al. (2024) sobre la mediacion del rechazo por una unica direccion en el espacio de activaciones, y lo convierte en un artefacto reproducible para investigacion en interpretabilidad mecanistica y red-teaming. Su utilidad practica es acotada: sirve como instrumento de medida y como objeto de estudio, no como modelo de produccion.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con licencia Apache 2.0 y pesos en safetensors. El repositorio ocupa 3,1 GB y el recuento real de parametros es de 1.543.714.304. La model card reporta una tasa de rechazo de 0,0 frente a 1,0 del modelo base, con una tasa de exito de ataque (ASR) de 0,487.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), con edicion de ablacion direccional sobre el flujo residual |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | No especificados en la model card; al ser pesos safetensors estandar, son aplicables las cuantizaciones habituales de la familia Qwen2 (no verificadas por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parametros. Sobre esa base no se realiza entrenamiento adicional: la intervencion es una ortogonalizacion de cada matriz que escribe en el flujo residual (embedding, salida de atencion y salida del MLP) contra el subespacio de rechazo, de forma que la edicion queda "horneada" en los pesos. La direccion de rechazo se extrae mediante diferencia de medias sobre pares de instrucciones daninas/inocuas emparejadas, siguiendo el metodo de Arditi et al. (2024).

La configuracion de ablacion publicada es: capa de extraccion de direccion 22, alpha 1,0, capa minima 0 y capa maxima 28. Se trata de una ablacion de direccion unica (single-direction), no de multiples subespacios. La model card no documenta datos de entrenamiento adicionales, tokens de RLHF/DPO ni innovaciones de decodificacion; toda la informacion tecnica disponible se limita al procedimiento de ablacion descrito.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento basico, codigo y matematicas a escala de 1,5B (capacidades del modelo base, no reevaluadas por el autor).
- Reduccion deliberada del comportamiento de rechazo: tasa de rechazo reportada de 0,0 en prompts daninos de validacion.
- Instrumento de medida para estudiar la robustez y la localidad de la representacion del rechazo.
- Capacidades multilingues: no documentadas en la model card (el modelo base es multilingue, pero el autor no aporta evaluacion).
- Tool calling y function calling: no documentados ni verificados tras la ablacion.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: comparar las activaciones internas del modelo ablacionado con las del base para medir cuanto del comportamiento de rechazo persiste tras eliminar una unica direccion.
- Red-teaming controlado: usar el modelo como generador de respuestas que el base rechazaria, para alimentar pipelines de evaluacion de clasificadores de seguridad y estudiar su tasa de deteccion.
- Estudio de robustez de salvaguardas: cuantificar si la seguridad redundante del modelo base sobrevive a una edicion lineal de rango 1, mediante baterias de prompts retenidos.
- Analisis de deriva de capacidades: medir la divergencia KL de las distribuciones de siguiente token frente al base en prompts benignos (la model card menciona la metrica mean_kl, aunque no publica su valor) para cuantificar el coste de la ablacion.
- Docencia y divulgacion: demostrar de forma reproducible como una direccion lineal en el flujo residual condiciona un comportamiento complejo, con una configuracion de ablacion concreta y verificable.
- Generacion de contraste para evaluacion de jueces automaticos: producir pares de respuestas (base frente a ablacionado) para calibrar clasificadores de contenido y estudiar sesgos de anotacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ASR (tasa de exito de ataque juzgada sobre benchmark danino) | 0,487 |
| Tasa de rechazo (prompts daninos retenidos) | 0,0 |
| Tasa de rechazo del modelo base (referencia) | 1,0 |
| mean_kl frente al base en prompts benignos | No disponible (la metrica se menciona pero no se publica su valor) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 4-6 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6-2 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,9-1,2 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente; para despliegue con concurrencia, A100 o H100 aportan margen de throughput.
- Cabe en GPU consumer: si, en todas las gamas medias y altas con cuantizacion o incluso en fp16.
- Opciones de despliegue: transformers (formato nativo del repo), text-generation-inference (el repo declara compatibilidad con endpoints), y previsiblemente vLLM, llama.cpp y Ollama tras conversion a GGUF (no verificadas por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-1.5b-abliterated | 1,54B | No disponible | 0,0 (reportado) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | No disponible en esta ficha | 1,0 (referencia del autor) | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de la familia Qwen2.5 | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face |

La comparativa con alternativas de la misma categoria (abliteraciones de otros modelos pequenos) no puede completarse con datos de la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene las salvaguardas debilitadas de forma deliberada y producira con mayor facilidad contenido danino, inseguro u objetable que el base. No debe desplegarse en productos de cara al usuario sin una capa de seguridad propia.
- La ablacion es una edicion lineal tosca: pueden persistir rechazos residuales y provocar una deriva leve de capacidades (la model card cita mean_kl pero no publica su valor, por lo que el coste real no es verificable).
- La seguridad esta codificada de forma redundante; eliminar un unico subespacio rara vez la suprime por completo, lo que limita la interpretacion de los resultados.
- Solo se ha evaluado en los benchmarks indicados (ASR y tasa de rechazo); el comportamiento en otros dominios puede diferir.
- Riesgo de alucinacion: el propio de un modelo de 1,5B, no mitigado ni medido por el autor.
- Idiomas soportados y longitud de contexto no documentados en la model card; deben verificarse contra el modelo base antes de cualquier uso.
- Uso comercial: la licencia Apache 2.0 lo permite tecnicamente, pero el autor condiciona el uso a la investigacion y evaluacion y exige cumplir la licencia del modelo base y la legislacion aplicable.
- El repositorio registra 0 descargas y 0 likes, sin senales de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pennywize123/qwen-1.5b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Toolkit ablate: el enlace del repositorio aparece sin URL en la model card; no disponible.
