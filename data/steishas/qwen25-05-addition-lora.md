# steishas/qwen25-05-addition-lora

## Resumen

`steishas/qwen25-05-addition-lora` es un adaptador LoRA publicado por el usuario steishas sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen. Su proposito es muy concreto: ensenar a un transformer pequeno a sumar dos enteros decimales no negativos de hasta 16 digitos cada uno, mediante una representacion invertida de los digitos (de la cifra menos significativa a la mas significativa) que convierte la suma en una tarea de generacion alineada de izquierda a derecha.

El adaptador tiene 8.650.752 parametros entrenables sobre un modelo base de 494.032.768 parametros, lo que da un total de 502.683.520 parametros. Se trata de un LoRA con rango 64, alpha 64 y dropout 0,05 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`. La relevancia de este tipo de adaptadores es metodologica: demuestran que un modelo de 0,5B puede alcanzar exactitud del 100% en aritmetica de varios digitos si se le presenta el problema en el formato adecuado, sin necesidad de escalar el numero de parametros.

El repositorio se publica bajo licencia Apache 2.0, la misma del modelo base, y esta pensado como pieza de investigacion reproducible mas que como componente listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 502.683.520 (494.032.768 base + 8.650.752 del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la secuencia de entrenamiento mas larga fue de 151 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles de forma oficial; el prompt de sistema de entrenamiento esta en ruso y los datos son numericos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El LoRA utiliza rango 64, alpha 64 y dropout 0,05 sobre las cuatro proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), con 8.650.752 parametros entrenables. La innovacion principal no esta en la arquitectura sino en la representacion de la tarea: los operandos se rellenan con ceros a la izquierda hasta una anchura `max(len(a), len(b)) + 1` (el digito extra absorbe el acarreo), se invierten y se presenta la igualdad completa en orden invertido. Por ejemplo, `19 + 1 = 20` se escribe como `910 + 100 = 020`. Este enfoque sigue la idea de digitos invertidos de Lee et al. (arXiv:2307.03381).

El entrenamiento tuvo dos fases. La fase piloto entreno durante una epoca sobre 94.391 pares con operandos de hasta 6 digitos. La fase final continuo desde el adaptador piloto durante una epoca sobre 178.436 pares (178.283 unicos) con operandos de hasta 16 digitos. La fase final uso batch size 16, acumulacion de gradiente 2, learning rate 5e-5, 100 pasos de warmup, gradient clipping en 1,0 y autocast en float16. Los datos son sinteticos y la distribucion de longitudes sigue el generador del proyecto GOAT. El prompt de sistema es fijo, esta en ruso y debe mantenerse en inferencia.

## Capacidades

- Suma exacta de dos enteros decimales no negativos con operandos de 1 a 16 digitos, siempre que se use el formato invertido y el prompt de sistema en ruso.
- Generacion de la igualdad completa en orden invertido, no solo del resultado.
- Decodificacion greedy determinista, que es la configuracion con la que se reporta la evaluacion.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento extendido ni de vision o audio.
- Capacidad multilingue: no documentada; el unico idioma presente en el entrenamiento es el ruso del prompt de sistema.
- Capacidad aritmetica fuera de la suma de enteros no negativos de hasta 16 digitos: no soportada.

## Casos de uso

- Validacion de sumas en pipelines de datos financieros o contables: el adaptador puede actuar como verificador de sumas de hasta 16 digitos en procesos batch donde se requiera una comprobacion independiente de la logica de negocio, siempre que los operandos se transformen al formato invertido.
- Generacion de datasets sinteticos de aritmetica para entrenar o evaluar otros modelos: al tener exactitud del 100% en el rango entrenado, puede etiquetar pares de operandos y sumas de forma automatica en la construccion de corpus de razonamiento numerico.
- Investigacion sobre representacion de digitos en transformers pequenos: sirve como referencia reproducible para estudiar por que la inversion de digitos facilita el aprendizaje de la suma en modelos de 0,5B.
- Pruebas de PEFT y despliegue de adaptadores LoRA: el repositorio es un ejemplo minimo y funcional de carga con `peft` y `transformers` que puede usarse como plantilla en formacion interna sobre adaptadores.
- Benchmark de exactitud aritmetica en modelos pequenos: permite comparar el efecto de distintas representaciones (directa frente a invertida) sobre la misma arquitectura base.
- Prototipos educativos de ensenanza de aritmetica a modelos de lenguaje: el codigo de inferencia incluido en la model card muestra el flujo completo de normalizacion, inversion, generacion y postprocesado, util como material didactico.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Tamano | Metrica | Resultado |
|---|---|---|---|
| Test final (longitudes maximas 1 a 16) | 7.555 pares | Exact match | 100% |
| Subconjunto de longitudes maximas 1 a 9 | 4.055 pares | Exact match | 100% |
| Validacion completa | 3.055 pares | Exact match | 100% |

La metrica es exact match: se extrae el ultimo numero generado, se invierte y se compara con la suma entera exacta. Para longitudes maximas mayores que 1, los pares de test son disjuntos de los conjuntos de entrenamiento y validacion, tanto del piloto como del final. Para longitud 1, el test contiene los 55 pares no ordenados de digitos, todos presentes en la validacion completa y 35 vistos durante el entrenamiento piloto, por lo que ese resultado no es una estimacion independiente. La validacion se uso durante el desarrollo y tampoco es un conjunto de test reservado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en float16 ocupa aproximadamente 1 GB de pesos, mas el adaptador (unos 17 MB en float16) y el overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: no requiere hardware de datacenter; cualquier GPU consumer moderna es suficiente. Funciona en CPU, aunque con mayor latencia.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con memoria unificada suficiente.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor), y en principio vLLM, TGI u Ollama si se fusiona el adaptador con el modelo base y se exporta a safetensors o GGUF; el autor solo documenta el flujo con `peft`.
- Latencia y throughput estimados: no disponibles. La generacion es corta (la secuencia de entrenamiento mas larga fue de 151 tokens y se usan como maximo 96 tokens nuevos), por lo que la latencia por peticion sera baja en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| steishas/qwen25-05-addition-lora | 502,7M (base + LoRA) | No disponible (entrenado con secuencias de hasta 151 tokens) | 100% exact match en sumas de hasta 16 digitos con formato invertido | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base sin adaptador) | 494,0M | 32.768 tokens (segun la documentacion de Qwen2.5) | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Modelos especializados en aritmetica tipo GOAT | No disponible | No disponible | No disponible | No disponible | Repositorio GOAT |

La comparativa se limita al modelo base y a la referencia metodologica citada por el autor, ya que no se han proporcionado datos de benchmarks de terceros en la informacion disponible.

## Limitaciones y advertencias

- Solo esta entrenado para enteros decimales no negativos de hasta 16 digitos; negativos, decimales, fracciones y otros formatos quedan fuera del alcance.
- La exactitud con operandos de mas de 16 digitos no se ha medido.
- El prompt de sistema en ruso y el formato de digitos invertidos son obligatorios en inferencia; usarlo con otro prompt o sin invertir los operandos produce resultados no validados.
- El resultado de longitud 1 no es una estimacion independiente (los 55 pares estaban en validacion y 35 en entrenamiento piloto), y la validacion se uso durante el desarrollo.
- No se documentan sesgos, pero al ser un adaptador muy especializado no debe usarse como modelo conversacional general.
- Riesgo de alucinacion: fuera del dominio entrenado el modelo puede generar igualdades plausibles pero incorrectas; el postprocesado debe validar el formato de la respuesta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador hereda las condiciones y limitaciones del modelo base Qwen2.5-0.5B-Instruct, que deben revisarse antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de uso en produccion.
- La model card aparece truncada en la seccion de limitaciones, por lo que puede haber advertencias adicionales no recogidas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steishas/qwen25-05-addition-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paper de referencia (Lee et al., Teaching Arithmetic to Small Transformers): https://arxiv.org/abs/2307.03381
- Paper de LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Repositorio GOAT: https://github.com/liutiedong/goat
