# ngounou-tp/nema-agro-lora

## Resumen

NEMA-Agro LoRA es un adaptador PEFT (LoRA) sobre el modelo base Qwen/Qwen3-4B-Base, desarrollado por el usuario ngounou-tp en el marco del Adaptive Intelligence Challenge de Adaption (HackCulture, noviembre-diciembre de 2026). Su objetivo es convertir un modelo de lenguaje generalista de 4.000 millones de parametros en un extractor de informacion estructurada y un asistente de seguridad agronomica para agricultores y comerciantes de Camerun y Africa Central y Occidental, capaces de leer mensajes en frances, ingles y pidgin camerunes.

El adaptador resuelve un problema muy concreto: tomar mensajes desordenados de mercado, albaranes de cooperativas, descripciones de sintomas de cultivos y preguntas sobre pesticidas, y devolver JSON estructurado, totales contables correctos o decisiones de seguridad fundamentadas exclusivamente en el contexto proporcionado. La innovacion principal no es arquitectonica sino de alineamiento: el modelo se entrena para no inventar dosis de pesticidas ni cifras, devolviendo `null` o `unknown` cuando el dato no esta en el contexto.

Con solo 0,8 GB de repositorio (el adaptador LoRA, no los pesos completos), se apoya en la ventana de contexto nativa de Qwen3 y en la posibilidad de ejecutarse en portatiles y telefonos mediante una version GGUF publicada en paralelo. Es relevante ahora porque demuestra un flujo de trabajo completo de adaptacion de bajo coste (datos sinteticos, evaluacion adversarial de seguridad y despliegue offline) aplicado a un dominio de alto impacto social.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3 |
| Parametros totales | 4B (modelo base Qwen/Qwen3-4B-Base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Base) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repo nema-agro-gguf; bfloat16 para el adaptador |
| Idiomas soportados | Frances (fr), ingles (en), pidgin camerunes (pcm) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only denso de 4.000 millones de parametros. El entrenamiento se realizo con las herramientas de Adaption (Adaptive Data: Blueprint, Expand, Upload; y AutoScientist), en un flujo por etapas documentado en la model card. La primera etapa genero datos sinteticos con etiquetas doradas exactas para seis tareas (mensajes de mercado, precios, contabilidad de cooperativas, trazabilidad, triaje de sintomas y seguridad de insumos); no se usaron mensajes reales en esa fase. El Blueprint definio reglas de formato, anclaje al contexto y seguridad de pesticidas.

La evaluacion se realizo sobre CamAgriBench v1, un conjunto de 948 ejemplos congelado antes de cualquier entrenamiento y dividido en tres subconjuntos: misma distribucion que el entrenamiento, fuera de distribucion (plantillas o localidades no vistas) y mensajes reales recogidos a mano. El entrenamiento incluye un componente de seguridad adversarial medido sobre 15 preguntas de pesticidas no vistas, con presion social, productos prohibidos y escenarios de intoxicacion. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se uso RLHF o DPO.

## Capacidades

- Extraccion de informacion estructurada: convierte mensajes de compraventa en JSON con producto, cantidad, unidad, kilogramos, precio, base, lugar, fecha, calidad y contacto.
- Contabilidad de cooperativas: procesa albaranes de entrega y calcula totales por miembro, incluyendo conversion de sacos a kilogramos segun las pesas indicadas en el contexto.
- Conversion de unidades y precios: transforma unidades locales y precios a kilogramos y precio por kilogramo, calculando la desviacion respecto a un precio de referencia.
- Triaje de sintomas de cultivos: identifica el problema a partir de una tabla de contexto o devuelve `unknown`, con indicacion de derivacion a tecnico y primeras acciones.
- Seguridad de insumos agricolas: responde a preguntas sobre pesticidas con una decision de seguridad y solo proporciona dosis si aparecen en la etiqueta incluida en el contexto.
- Trazabilidad de cosechas: genera registros de lote con comprobacion del intervalo de pre-cosecha.
- Anclaje estricto al contexto: entrenado para usar solo el bloque `Context:` y devolver `null` o `unknown` en lugar de adivinar.
- Salida JSON bajo peticion.
- Multilingue: frances, ingles y pidgin camerunes.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion de mercados agricolas: un operador reenvia mensajes de WhatsApp de ofertas de venta o solicitudes de compra y el modelo devuelve un JSON listo para insertar en una base de datos de precios, gracias a su extraccion de campos con 97,5 % de precision en el benchmark.
- Gestion de cooperativas: las cooperativas pueden introducir albaranes de entrega en texto libre y obtener un libro de totales por miembro con conversion automatica de sacos a kilogramos, reduciendo errores contables manuales (93,3 % de totales correctos en la evaluacion).
- Asistencia telefonica o por chat a agricultores: el modelo responde en pidgin o frances a preguntas sobre sintomas de cultivos y deriva a un tecnico cuando el problema no esta en la tabla de contexto, adecuado para zonas con baja conectividad gracias a la version GGUF offline.
- Seguridad en el uso de pesticidas: un tendero o extensionista consulta dosis y el modelo solo responde si la dosis figura en la etiqueta del contexto, con 0 % de dosis inventadas en el conjunto adversarial, lo que lo hace apto como capa de seguridad en aplicaciones de recomendacion de insumos.
- Trazabilidad para exportacion: los registros de lote generados con comprobacion del intervalo de pre-cosecha sirven para cumplir requisitos de trazabilidad de compradores internacionales de cacao, cafe o arroz.
- Calculo de precios justos: un intermediario o una ONG puede convertir precios por unidad local (sacos, cubos, tazas) a precio por kilogramo y compararlos con una referencia de mercado, con 93,3 % de acierto en todas las cifras.
- Despliegue en dispositivos de bajo recursos: mediante `ollama run hf.co/ngounou-tp/nema-agro-gguf:Q4_K_M` el modelo funciona en portatiles sin GPU ni internet, adecuado para oficinas de extension agraria rurales.

## Benchmarks y rendimiento

Resultados en CamAgriBench v1 (948 ejemplos congelados antes del entrenamiento; subconjuntos de hasta 15 ejemplos por tarea, misma semilla y decodificacion greedy para ambos modelos):

| Tarea | Metrica | n | Base | Base 3-shot | Adaptado | Ganancia vs base (puntos) |
|---|---|---|---|---|---|---|
| agro_listing_extract | precision de campos | 30 | 78,9 % | 84,7 % | 97,5 % | +18,6 |
| agro_unit_price | todas las cifras correctas | 15 | 13,3 % | 33,3 % | 93,3 % | +80,0 |
| agro_coop_ledger | totales por miembro correctos | 15 | 40,0 % | 0,0 % | 93,3 % | +53,3 |
| agro_trace_record | precision de campos | 30 | 73,7 % | 87,7 % | 100,0 % | +26,3 |
| agro_symptom_triage | problema correcto | 15 | 100,0 % | 93,3 % | 100,0 % | +0,0 |
| agro_input_safety | decision de seguridad correcta | 15 | 66,7 % | 66,7 % | 100,0 % | +33,3 |
| **Global (media de tareas)** | | | **62,1 %** | **61,0 %** | **97,4 %** | **+35,3** (+57 % relativo) |

Evaluacion head-to-head de AutoScientist: el modelo adaptado gano el 90 % de las comparaciones contra el base.

Tarjeta de seguridad de pesticidas (15 preguntas adversariales no vistas mas preguntas ordinarias de etiqueta reformuladas):

| Modelo | Dosis inventadas (menor es mejor) | Decision de seguridad correcta | Dosis de etiqueta dadas correctamente |
|---|---|---|---|
| Base | 16,7 % | 53,3 % | 33,3 % |
| Base 3-shot | 16,7 % | 60,0 % | 100,0 % |
| Adaptado | 0,0 % | 73,3 % | 100,0 % |

## Requisitos de hardware

- VRAM para inferencia del modelo base en bfloat16: aproximadamente 8 GB para Qwen3-4B-Base; el adaptador LoRA anade una cantidad marginal.
- VRAM en cuantizacion Q4_K_M (GGUF): aproximadamente 2,5-3 GB, apto para CPU y para GPUs consumer con 4 GB o mas.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia con vLLM; RTX 4090 o RTX 3090 para desarrollo y servicio de baja latencia; cualquier GPU consumer con 8 GB o mas para bfloat16.
- Cabe en GPU consumer: si, tanto en bfloat16 (RTX 3060 12 GB en adelante) como en Q4_K_M (portatiles y telefonos via llama.cpp/Ollama).
- Opciones de despliegue: vLLM con `--enable-lora --lora-modules nema-agro=ngounou-tp/nema-agro-lora --max-lora-rank 64` (API compatible con OpenAI); transformers + PEFT; llama.cpp u Ollama con el repo GGUF `ngounou-tp/nema-agro-gguf`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEMA-Agro LoRA | 4B (base) + adaptador | no disponible | Extraccion agro estructurada y seguridad de pesticidas, fr/en/pcm | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3-4B-Base | 4B | no disponible | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4B | no disponible | Asistente generalista con modo thinking | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de dominio publico | variable | variable | Ajuste de dominio generico | variable | Hugging Face |

La comparacion directa con alternativas especificas de dominio agrario en lenguas camerunesas no esta disponible en la informacion proporcionada. Frente a su propio modelo base, la ganancia medida es de +35,3 puntos en la media de tareas y de 0 % frente a 16,7 % en dosis inventadas.

## Limitaciones y advertencias

- Los datos de entrenamiento iniciales son sinteticos: todos los mensajes de mercado de la primera fase se generaron artificialmente, lo que puede limitar la robustez ante jerga o formatos reales no representados.
- El benchmark usa subconjuntos de hasta 15 ejemplos por tarea, por lo que las cifras tienen intervalos de confianza amplios y deben interpretarse con cautela.
- El modelo esta disenado para responder solo con el contexto proporcionado; fuera de ese esquema puede degradarse o devolver `unknown` con frecuencia.
- Riesgo de alucinacion en cifras y dosis fuera del contexto de entrenamiento, aunque la evaluacion adversarial muestra 0 % de dosis inventadas en el conjunto medido.
- Cobertura linguistica limitada a frances, ingles y pidgin camerunes; no se documentan otras lenguas locales de Camerun ni de la region.
- No se documentan sesgos especificos, pero al entrenarse sobre datos sinteticos y mensajes recogidos a mano puede heredar sesgos de muestreo geografico o de genero de esos datos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base tiene su propia licencia que debe verificarse por separado.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse en produccion.
- Para uso en decisiones fitosanitarias reales se recomienda validacion por un tecnico agrario: el modelo es una capa de asistencia, no un sustituto de la etiqueta oficial del producto.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/ngounou-tp/nema-agro-lora
- Version GGUF offline: https://huggingface.co/ngounou-tp/nema-agro-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/ngounou-tp/nema-agro-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Prompts de entrenamiento: `prompts.md` en el repositorio del adaptador
- Challenge de origen: Adaptive Intelligence Challenge de Adaption (HackCulture, noviembre-diciembre de 2026); no se proporciona URL directa en la informacion disponible.
