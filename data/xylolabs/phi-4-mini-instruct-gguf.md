# Xylolabs/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicadas por Xylolabs para su uso con llama.cpp y otros motores compatibles. El modelo base es un transformer denso de 3.836.021.856 parámetros (aproximadamente 3,8 mil millones) orientado a generación de texto conversacional, con licencia MIT y una longitud de contexto que, según la model card, alcanza hasta 32K tokens en la cuantización Q8_0.

La aportación principal de este repositorio no es el modelo en sí, sino el proceso de cuantización: se han generado variantes calibradas con imatrix desde Q2_K hasta Q8_0, midiendo la divergencia KL y la concordancia top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada. Esto permite a desarrolladores e investigadores elegir el punto de equilibrio entre tamaño en disco y fidelidad numérica con datos medidos, no estimados.

Es relevante ahora porque Phi-4-mini-instruct es un modelo pequeño que cabe en GPU de consumo y en Apple Silicon, y estas cuantizaciones facilitan su despliegue local en entornos con VRAM limitada (desde 1,73 GB en Q2_K hasta 4,08 GB en Q8_0), manteniendo compatibilidad con el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.856 (~3,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K tokens (según model card, con Q8_0) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-mini-instruct, es un transformer denso de aproximadamente 3,8 mil millones de parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO; estos datos corresponden a la model card del modelo base y no están incluidos en la información proporcionada.

La innovación técnica destacable de este repositorio es el proceso de cuantización: las variantes GGUF están calibradas con imatrix (matriz de importancia) para reducir la pérdida de precisión en pesos sensibles. La model card reporta métricas objetivas de fidelidad frente a la referencia BF16 en dos conjuntos: WikiText-2 y prosa reservada (held-out), midiendo divergencia KL media y concordancia top-1. Los resultados muestran una progresión clara: Q2_K alcanza 62,98% de top-1 en WikiText-2 con KL de 0,5697, mientras que Q8_0 llega a 96,18% de top-1 con KL de 0,0035. La cuantización Q4_K_M, la más habitual en despliegues, obtiene 84,31% de top-1 en WikiText-2 y 89,72% en held-out.

## Capacidades

- Generación de texto conversacional en formato instruct, según el pipeline text-generation y la etiqueta conversational.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Phi-4-mini-instruct (no se detallan métricas específicas en la información disponible).
- Generación de código: capacidad esperable del modelo base, aunque no se aportan benchmarks en la información proporcionada.
- Soporte multilingüe: no disponible (los idiomas no están listados en los metadatos).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible.
- Capacidades de visión o audio: no disponible (el pipeline es text-generation).

## Casos de uso

- Despliegue local en portátiles y equipos de sobremesa: con Q4_K_M (2,67 GB) o Q4_K_S (2,35 GB) el modelo cabe en GPU de consumo con 8 GB de VRAM o en Apple Silicon, permitiendo asistentes conversacionales offline sin conexión a la nube.
- Atención al cliente automatizada: el modelo base soporta hasta 32K tokens de contexto (según la model card con Q8_0), lo que permite gestionar conversaciones multi-turno con historial extenso y documentación de referencia en el mismo prompt.
- Generación de código asistida en IDE: al ser un modelo instruct de ~3,8B, puede integrarse en extensiones de autocompletado o chat de código con latencia baja en GPU de consumo; la cuantización Q5_K_M (2,81 GB) ofrece un buen equilibrio entre fidelidad (86,20% top-1 en WikiText-2) y tamaño.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o artículos sin fragmentación agresiva.
- Prototipado e investigación en entornos con recursos limitados: las métricas de KL y top-1 por cuantización permiten seleccionar la variante adecuada según el presupuesto de VRAM y la tolerancia a pérdida de precisión, algo útil en experimentos académicos.
- Servidores de inferencia ligeros con llama.cpp: el repositorio está diseñado para llama-cli y llama.cpp, y las cuantizaciones desde Q2_K (1,73 GB) permiten desplegar el modelo en contenedores o dispositivos edge con memoria muy restringida.
- Evaluación comparativa de cuantizaciones: los datos de divergencia KL y concordancia top-1 publicados sirven como referencia para validar pipelines de cuantización propios frente a una línea base medida.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL media y concordancia top-1 frente a la referencia BF16) en WikiText-2 y en prosa reservada:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,73 GB | 0,569702 | 62,98% | 0,597137 | 63,81% |
| Q3_K_M | 2,12 GB | 0,113649 | 82,03% | 0,114701 | 82,20% |
| IQ4_XS | 2,22 GB | 0,069340 | 85,73% | 0,061631 | 86,32% |
| Q4_K_S | 2,35 GB | 0,059689 | 86,34% | 0,048213 | 87,89% |
| Q4_K_M | 2,67 GB | 0,063527 | 84,31% | 0,037154 | 89,72% |
| Q5_K_M | 2,81 GB | 0,050209 | 86,20% | 0,025609 | 91,22% |
| Q6_K | 3,16 GB | 0,045848 | 86,25% | 0,020520 | 92,51% |
| Q8_0 | 4,08 GB | 0,003487 | 96,18% | 0,002397 | 97,36% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden únicamente la fidelidad de la cuantización respecto al modelo BF16, no la calidad absoluta del modelo en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,73 GB (Q2_K) y 4,08 GB (Q8_0) solo para los pesos; hay que añadir el espacio de la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: la model card indica que el modelo cabe en GPU de 24 GB o más y en Apple Silicon Macs con hasta 32K de contexto usando Q8_0. Para cuantizaciones menores (Q4_K_M, Q5_K_M) es viable en GPU de consumo con 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para Q4_K_M/Q5_K_M; Q8_0 requiere aproximadamente 4,1 GB de pesos más caché KV, por lo que 8 GB sigue siendo suficiente para contextos moderados.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad GGUF, motores derivados como Ollama o servidores basados en llama.cpp. La model card muestra el comando `llama-cli -hf Xylolabs/Phi-4-mini-instruct-GGUF:Q4_K_M`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-GGUF | ~3,8B | hasta 32K (Q8_0, según model card) | MIT | GGUF | Cuantizaciones imatrix con métricas KL/top-1 publicadas |
| microsoft/Phi-4-mini-instruct | ~3,8B | no disponible en la informacion | MIT | safetensors (modelo base) | Modelo original en BF16; referencia de fidelidad |
| Alternativas de ~3-4B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento de este modelo frente a alternativas de la misma categoría. La comparación directa posible es con el modelo base microsoft/Phi-4-mini-instruct, del que estas cuantizaciones derivan y frente al cual se miden las métricas de fidelidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al heredar el comportamiento del modelo base, los sesgos del original se trasladan a las cuantizaciones.
- Riesgo de alucinación: no se aportan datos específicos; como modelo de ~3,8B, la probabilidad de alucinación es mayor que en modelos de mayor tamaño, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: los idiomas soportados no están listados en los metadatos; la ventana de 32K se cita para Q8_0 en la model card y puede reducirse en cuantizaciones menores según la configuración de llama.cpp.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K_M) muestran pérdidas significativas de fidelidad (62,98% y 82,03% de top-1 en WikiText-2 respectivamente); para producción se recomienda Q4_K_M o superior. Las métricas publicadas miden fidelidad respecto a BF16, no calidad en tareas downstream, por lo que conviene validar en el caso de uso concreto antes de desplegar.
- El repositorio ocupa 37,1 GB en total porque incluye todas las variantes de cuantización; descargar solo el archivo de la cuantización deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de herramientas de cuantización de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp (motor de inferencia compatible): no se incluye enlace en la información proporcionada.
