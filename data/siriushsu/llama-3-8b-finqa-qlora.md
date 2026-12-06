# SiriusHsu/Llama-3-8B-FinQA-QLoRA

## Resumen

Llama-3-8B-FinQA-QLoRA es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base meta-llama/Meta-Llama-3-8B, publicado por el usuario SiriusHsu en Hugging Face. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de aproximadamente 13,6 millones de parametros entrenables que se cargan junto al modelo base mediante la libreria PEFT. Su proposito concreto es responder preguntas financieras a partir de evidencia documental suministrada en la entrada, devolviendo una linea de respuesta y una linea de calculo con un programa FinQA.

El modelo aborda la tarea de razonamiento numerico sobre informes financieros, conocida como FinQA (Chen et al., 2021), en la que el sistema debe localizar cifras en el texto de evidencia y ejecutar operaciones aritmeticas para obtener la respuesta. El adaptador se ha entrenado con un conjunto muy reducido de ejemplos (500 de entrenamiento, 50 de validacion y 10 de prueba), lo que limita su alcance a un experimento de ajuste fino mas que a un sistema listo para produccion.

Es relevante ahora como ejemplo de especializacion barata de un modelo abierto de 8.000 millones de parametros mediante QLoRA, una tecnica que permite ajustar modelos grandes en hardware de consumo. No obstante, su tamano de dataset, la ausencia de benchmarks publicados y el hecho de que solo se distribuyan los pesos del adaptador lo convierten en una pieza de investigacion reproducible mas que en una solucion desplegable de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador LoRA sobre proyecciones q/k/v/o |
| Parametros totales | No disponible (adaptador de 13.631.488 parametros entrenables; modelo base de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento (el modelo base Llama 3 soporta 8192; no confirmado para el adaptador) |
| Tipos de cuantizacion | Entrenamiento con QLoRA NF4 de doble cuantizacion y computo FP16; pesos del adaptador en safetensors (no se especifican otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3 (llama3) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Meta-Llama-3-8B, un transformer decoder-only de 8.000 millones de parametros con atencion causal estandar. El ajuste se realiza con QLoRA: el modelo base se cuantiza en NF4 con doble cuantizacion, el computo se hace en FP16 y solo se entrenan los pesos LoRA de rango 16 y alpha 32 insertados en las proyecciones q, k, v y o, con dropout de 0,05. Esto da lugar a 13.631.488 parametros entrenables, lo que explica el reducido tamano del repositorio (0,1 GB).

Los datos provienen de FinQA (Chen et al., 2021), version 0f16e2867befa6840783e58be38c9efb9229d742, con licencia CC BY 4.0 segun el sitio del proyecto. El experimento usa 500 ejemplos de entrenamiento, 50 de validacion y 10 de prueba, tomados de particiones originales separadas y equilibrados entre preguntas de un paso y de varios pasos. La evidencia de apoyo se incluye en la entrada. El entrenamiento dura tres epocas, con tasa de aprendizaje 0,0002, tamano de lote 2 y acumulacion de gradiente 4, longitud maxima de secuencia 1024 y perdida calculada solo sobre los tokens de completado. La perdida final de entrenamiento fue 0,1668 y la de validacion 0,2573. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto especializada en responder preguntas financieras a partir de evidencia suministrada en la entrada.
- Razonamiento numerico de un paso y de varios pasos sobre cifras, unidades y operaciones aritmeticas.
- Produccion de un programa de calculo en el formato FinQA, ademas de la respuesta final.
- Salida estructurada en dos lineas: "Answer:" y "Calculation:", lo que facilita el parseo automatico.
- Seguimiento de instrucciones segun el formato Alpaca (instruccion, entrada, respuesta).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-turno.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Extraccion de respuestas financieras en un pipeline de analisis documental: dado un fragmento de informe y una pregunta, el adaptador devuelve la respuesta y el programa de calculo, que puede validarse o ejecutarse en un motor aritmetico externo.
- Prototipado de asistentes de analisis de estados financieros: util para experimentar con la tarea FinQA antes de invertir en un ajuste con un dataset mayor.
- Verificacion asistida de calculos contables: el programa FinQA generado sirve como traza auditable que un revisor humano puede comprobar frente a la evidencia original.
- Investigacion academica sobre QLoRA en dominios especializados: el adaptador es un ejemplo reproducible de ajuste con 500 ejemplos y permite comparar hiperparametros y estrategias de datos.
- Generacion de pares pregunta-respuesta financieros para aumentar datasets: puede usarse como generador de candidatos que luego se filtran manualmente, dado su caracter experimental.
- Educacion y formacion en razonamiento financiero: sirve para mostrar como un modelo descompone una pregunta en operaciones sobre cifras de un informe, siempre con supervision humana.
- No se recomienda su uso directo en atencion al cliente ni en produccion sin un ajuste adicional y una evaluacion exhaustiva, dada la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida final de entrenamiento de 0,1668, perdida de validacion de 0,2573 y 13.631.488 parametros entrenables. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de la metrica oficial de FinQA (exactitud de respuesta o de programa).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa muy poco (0,1 GB), pero requiere cargar el modelo base de 8B. En FP16 el modelo base necesita aproximadamente 16 GB de VRAM; en cuantizacion de 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100 o H100 para inferencia en FP16 con holgura; RTX 4090 (24 GB) para FP16; RTX 3090 (24 GB) tambien viable en FP16.
- Cabe en GPU de consumo: si, en RTX 4090 o 3090 en FP16, y en GPUs de 8-12 GB si se cuantiza el modelo base a 4 bits.
- Opciones de despliegue: carga mediante PEFT y Transformers (obligatorio para el adaptador LoRA); el modelo base fusionado con el adaptador puede servirse con vLLM, TGI o llama.cpp tras convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion. La decodificacion es greedy con un maximo de 128 tokens nuevos, lo que acota la latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-FinQA-QLoRA | Adaptador de 13,6 M sobre base de 8B | 1024 en entrenamiento | FinQA con QLoRA | Llama 3 | Hugging Face (adaptador) |
| Meta-Llama-3-8B (base) | 8B | 8192 | Generacion general | Llama 3 | Hugging Face |
| Modelos especializados en FinQA publicados en la literatura | No disponible | No disponible | FinQA supervisado | Variable | Variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (500 ejemplos), lo que limita la generalizacion y aumenta el riesgo de sobreajuste; la perdida de validacion (0,2573) es notablemente superior a la de entrenamiento (0,1668).
- Solo se distribuye el adaptador, no los pesos completos; es imprescindible descargar el modelo base de Meta y aceptar su licencia.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion en cifras, unidades y programas de calculo; la propia model card advierte de que los resultados financieros requieren revision humana.
- La longitud de contexto usada en entrenamiento es de 1024 tokens, muy inferior a la ventana nativa del modelo base; entradas mas largas pueden degradar el rendimiento.
- Licencia Llama 3: el uso comercial esta sujeto a los terminos de Meta, incluida la politica de uso aceptable y las obligaciones de atribucion.
- Ausencia total de benchmarks publicados, lo que impide evaluar su calidad frente a alternativas.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso o validacion por parte de la comunidad.
- No se documentan mecanismos de seguridad, filtrado ni evaluacion de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SiriusHsu/Llama-3-8B-FinQA-QLoRA
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Dataset FinQA (Chen et al., 2021): https://github.com/czyssrs/FinQA
- Paper FinQA: https://arxiv.org/abs/2109.00122
- Licencia Llama 3: https://llama.meta.com/llama3/license/
