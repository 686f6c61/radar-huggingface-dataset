# reaperdoesntknow/MoA-155M

## Resumen

MoA-155M es un modelo de generacion de texto en ingles publicado por el usuario reaperdoesntknow en Hugging Face, dentro del portafolio que el autor denomina Convergent Intelligence LLC: Research Division. El identificador y las etiquetas del repositorio (moa, moa_metric, convergentintel) apuntan a un modelo de aproximadamente 155 millones de parametros basado en el paradigma Mixture of Agents (MoA), aunque la model card no detalla la arquitectura concreta ni el procedimiento de entrenamiento.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato transformers/PyTorch y un tamano de repositorio de 0,4 GB, lo que es coherente con un modelo de 155M de parametros en precision de 16 bits. Los datasets declarados en los metadatos son TIGER-Lab/MathInstruct y yahma/alpaca-cleaned, lo que sugiere un ajuste orientado a instrucciones y matematicas.

Su relevancia practica es limitada pero clara: se trata de un modelo pequeno, ligero y de licencia permisiva, adecuado para experimentacion, prototipado en hardware modesto y estudio de tecnicas de agregacion de agentes o metricas de discrepancia. La model card esta practicamente sin completar (plantilla automatica de Hugging Face), por lo que la mayor parte de los detalles tecnicos no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante; etiquetas moa / moa_metric) |
| Parametros totales | ~155M (segun el identificador del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en transformers/PyTorch; cuantizacion a 8 y 4 bits factible con herramientas estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | transformers / PyTorch (tamano de repo 0,4 GB) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna. El nombre del modelo (MoA-155M) y las etiquetas moa y moa_metric sugieren el uso del enfoque Mixture of Agents, en el que varios modelos o capas "agente" generan propuestas que se agregan para producir la salida final. Sin embargo, la model card no confirma si se trata de un MoA real, de un transformer destilado o de una variante experimental.

Los unicos datos de entrenamiento declarados son los datasets TIGER-Lab/MathInstruct y yahma/alpaca-cleaned, ambos en ingles y orientados a instrucciones y razonamiento matematico. No se indica el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se detallan hiperparametros, regimen de precision ni infraestructura de computo.

El autor menciona un marco propio denominado Discrepancy Calculus (DISC), descrito como un enfoque de teoria de la medida para medir la brecha entre el comportamiento esperado y el observado durante el entrenamiento, con conceptos como operador de discrepancia, conjuntos de salto y "ghost imprinting". Se trata de material teorico del autor, no de una innovacion verificada en el modelo.

## Capacidades

- Generacion de texto en ingles a partir de instrucciones.
- Ajuste orientado a instrucciones y matematicas segun los datasets declarados (MathInstruct y alpaca-cleaned).
- Razonamiento basico de un solo turno; no hay evidencia de modo de razonamiento extendido ni etiquetas think.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el nombre sugiere agregacion de agentes, pero no hay documentacion.
- Capacidades multilingues: limitadas al ingles.
- Vision, audio u otras modalidades: no disponible.
- Compatibilidad con endpoints de Hugging Face (etiqueta endpoints_compatible).

## Casos de uso

- Prototipado de pipelines de generacion de texto en ingles: por su tamano (155M) y licencia Apache 2.0, sirve para validar rapidamente integraciones con la libreria transformers antes de escalar a modelos mayores.
- Experimentacion academica con tecnicas de agregacion de agentes: el nombre y las etiquetas moa permiten usarlo como banco de pruebas para estudiar como se combinan salidas de multiples componentes en modelos pequenos.
- Generacion de respuestas a instrucciones simples en entornos con recursos limitados: cabe en CPU o en GPU de gama baja, lo que facilita despliegues de bajo coste para tareas de formato, resumen corto o clasificacion auxiliar.
- Educacion y docencia: util para demostrar el ciclo completo de carga de un modelo transformers, inferencia y evaluacion sin requerir hardware de datacenter.
- Ajuste fino (fine-tuning) como punto de partida: al ser pequeno y permisivo, es un candidato razonable para experimentos de SFT o LoRA en dominios especificos en ingles.
- Evaluacion de metricas de discrepancia: el autor publica un marco DISC y una metrica moa_metric; el modelo puede emplearse como sujeto de prueba para reproducir o criticar dichas metricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,4 GB en FP16 (155M de parametros), alrededor de 0,15-0,2 GB en cuantizacion de 8 bits y 0,1 GB en 4 bits, mas el overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU. No requiere A100, H100 ni similares.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), y en CPU con RAM moderada.
- Opciones de despliegue: transformers (libreria declarada), y conversion a GGUF para llama.cpp u Ollama si se dispone de la arquitectura compatible; vLLM y TGI son viables pero sobredimensionados para este tamano.
- Latencia y throughput estimados: no disponibles; en GPU consumer se espera una latencia de milisegundos por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoA-155M | ~155M | no disponible | Apache 2.0 | Hugging Face | Model card incompleta; etiquetas moa |
| GPT-2 (124M) | 124M | 1024 | MIT | Hugging Face | Referencia clasica de texto en ingles |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Hugging Face | Modelo pequeno moderno con documentacion completa |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | Hugging Face | Mayor tamano pero mucho mejor documentado |

No hay datos de rendimiento publicados para MoA-155M, por lo que la comparacion se limita a parametros, licencia y disponibilidad. Frente a GPT-2 o SmolLM-135M, MoA-155M tiene un tamano comparable y licencia igualmente permisiva, pero carece de documentacion tecnica y de evaluaciones, lo que reduce su fiabilidad para uso en produccion.

## Limitaciones y advertencias

- Model card practicamente vacia: la mayoria de campos estan como "[More Information Needed]", lo que impide verificar arquitectura, datos de entrenamiento y procedimiento.
- Sesgos conocidos: no documentados; al entrenarse solo en ingles y con datasets de instrucciones, es probable que herede sesgos de esas fuentes.
- Riesgo de alucinacion: alto en relacion con modelos mayores, dado el tamano de 155M y la ausencia de evaluaciones.
- Limitaciones de idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveat para produccion: no se recomienda su uso en produccion sin evaluacion propia; el marco DISC y las afirmaciones teoricas del autor no cuentan con validacion independiente en la informacion disponible.
- El modelo forma parte de un portafolio experimental del autor; conviene tratar las etiquetas moa y moa_metric como indicios, no como especificaciones verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-155M
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento del marco DISC: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Paper de referencia sobre emisiones (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
