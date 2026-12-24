# saksornr/Qwen3.5-4B-LawFirm-Study-Merged

## Resumen

Qwen3.5-4B-LawFirm-Study-Merged es un artefacto de investigación publicado por el usuario saksornr que fusiona, mediante media aritmética de pesos, el modelo base Qwen/Qwen3.5-4B sin entrenar con el modelo Study-Med (Qwen3.5-4B-LawFirm-Study-240steps) tras aplicar su adaptador "evidence-reader". Se trata, por tanto, de un merge de pesos de un modelo de 4.539.265.536 parámetros sobre una arquitectura Qwen3.5 de la familia multimodal image-text-to-text, orientado a tareas de búsqueda y verificación documental en un dominio legal sintético.

El modelo resuelve un problema de nicho: servir como pieza de un pipeline de agentes que responde consultas legales sobre un corpus de un despacho ficticio (Calderwood & Harkness, del proyecto Harvey LAB). Junto con complementos externos como el adaptador `evidence-verifier` y un reparador de citas, el autor reporta mejoras en criterios aprobados de 32,1% a 44,8% en 80 tareas de evaluación frente al 4B sin entrenar con un bucle de agente.

Su relevancia es acotada: la etiqueta `research` y la licencia Apache 2.0 lo hacen usable para experimentación, pero el propio autor advierte explícitamente de que es un artefacto de investigación que no debe emplearse en trabajo legal real. El contexto máximo no está documentado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5, multimodal image-text-to-text |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors con `dtype="bfloat16"` en el ejemplo de carga) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,1 GB) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos: media aritmetica simple entre Qwen3.5-4B sin entrenar y Study-Med (Qwen3.5-4B-LawFirm-Study-240steps) con su adaptador "evidence-reader" aplicado. El autor lo describe como una mezcla de modelos de 4,5 B de parametros sobre la arquitectura Qwen3.5 (etiquetada en el Hub como `qwen3_5` y clasificada en el pipeline `image-text-to-text`, es decir, con capacidad multimodal de entrada).

No se documentan en la model card datos de preentrenamiento del base (numero de tokens, composicion del corpus ni proceso de RLHF/DPO). La parte de ajuste propia del autor consistio en 240 pasos sobre un corpus legal sintetico asociado al despacho ficticio Calderwood & Harkness (Harvey LAB), aunque el detalle exacto de los datos no se publica en la informacion disponible. La evaluacion reportada corresponde a pipelines completos y no aislados: incluye un adaptador `evidence-verifier` para seleccionar asuntos, una wiki y frases fuente preparadas de antemano por modelos 4B (con un coste previo de unos 7,7 millones de tokens no contabilizados), y en una variante un paso de reparacion de citas.

## Capacidades

- Generacion de texto y respuesta conversacional en ingles sobre un corpus legal sintetico.
- Razonamiento multi-paso mediante bucles de agente con una o dos rondas de busqueda (`one search`, `two searches`).
- Entrada multimodal de tipo image-text-to-text segun el pipeline declarado en el Hub.
- Integracion con adaptadores y complementos externos: `evidence-reader`, `evidence-verifier` y reparacion de citas.
- Trabajo sobre wiki y frases fuente preconstruidas por modelos 4B.
- Compatible con `AutoModelForImageTextToText` y `AutoTokenizer` de transformers.
- No se documenta soporte de tool calling o function calling nativo.
- Cobertura multilingue limitada al ingles (`language: en`).

## Casos de uso

- Reproduccion de experimentos de agentes legales: el modelo sirve para replicar el pipeline publicado en el repositorio del autor (reproduce-engram), que compara un 4B con y sin entrenamiento en 80 tareas de criterios legales.
- Evaluacion de fusion de pesos: util como caso practico de merge aritmetico entre un modelo base y un checkpoint afinado con adaptador, para estudiar el efecto de la mezcla sobre el rendimiento en tareas de recuperacion y citacion.
- Investigacion sobre citacion verificable: el pipeline reporta mejoras de 42,3% a 44,8% en criterios aprobados al anadir reparacion de citas con dos busquedas, por lo que resulta adecuado para estudiar mecanismos de grounding documental.
- Comparacion de coste en tokens: las cifras de 26.031, 65.633 y 76.100 tokens por consulta segun la variante permiten analizar el equilibrio entre calidad y presupuesto de contexto en sistemas de busqueda agentica.
- Pruebas de adaptadores sobre un modelo 4B multimodal: el ejemplo de carga con `bfloat16` y `AutoModelForImageTextToText` sirve de plantilla para probar adaptadores modulares en un entorno local con transformers.
- Docencia e investigacion en NLP juridico sintetico: al usar un despacho ficticio y datos sinteticos, es apto para ejercicios academicos sin exponer informacion real de clientes.

## Benchmarks y rendimiento

Los resultados publicados corresponden a pipelines completos evaluados sobre 80 tareas, con un juez local (Qwen4-35B-A3B) y mayoritariamente ejecuciones simples. No son mediciones del modelo aislado.

| Sistema | Criterios aprobados | Tareas totalmente aprobadas | Tokens por consulta |
|---|---|---|---|
| 4B sin entrenar, un bucle de agente | 32,1% | 3/80 | 33.147 |
| Este modelo, una busqueda | 34,3% | 3/80 | 26.031 |
| Este modelo, dos busquedas | 42,3% | 5/80 | 65.633 |
| Este modelo, dos busquedas y reparacion de citas | 44,8% | 5/80 | 76.100 |
| 35B sin entrenar | 61,6% | 23/80 | 52.472 |

Los tres pipelines emplean ademas el adaptador `evidence-verifier` para elegir asuntos y leen una wiki y frases fuente preparadas con antelacion por modelos 4B (unos 7,7 millones de tokens no incluidos en el recuento). El 4B sin entrenar no se ejecuto a traves de esos mismos pipelines, por lo que el autor advierte de que la mejora no puede atribuirse integramente al entrenamiento. En 45 tareas adicionales, la reparacion de citas no aporto mejora.

## Requisitos de hardware

- VRAM estimada: con 4,54 B de parametros, la carga en bfloat16 requiere aproximadamente 9 GB solo de pesos; en cuantizacion int8 rondaria los 4,5 GB y en 4 bits los 2,5 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: no disponible; por capacidades de los pesos en bfloat16 se necesitan GPU con al menos 12-16 GB (por ejemplo RTX 3090, RTX 4090, A10, L40S) para inferencia con margen de contexto.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bfloat16, y en tarjetas de 8-12 GB si se genera cuantizacion propia.
- Opciones de despliegue: el autor solo documenta carga con `transformers` (`AutoModelForImageTextToText`, `AutoTokenizer`, `dtype="bfloat16"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el repo no publica GGUF.
- Latencia y throughput: no disponible.
- Tamano del repositorio en el Hub: 9,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-LawFirm-Study-Merged | 4,54 B | no disponible | 32,1%-44,8% criterios aprobados en pipelines de 80 tareas | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B | 4 B | no disponible | base sin entrenar citado en la evaluacion del autor | no disponible en la informacion | Hugging Face |
| Qwen3.5-4B-LawFirm-Study-240steps | 4 B | no disponible | checkpoint afinado previo al merge, sin cifras propias publicadas aqui | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B (juez de evaluacion) | 35 B (A3B MoE) | no disponible | 61,6% criterios aprobados, 23/80 tareas completas | no disponible en la informacion | usado como juez local |

La comparacion con otros modelos de la misma categoria (por ejemplo, modelos legales afinados de 4 B de otros autores) no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que no debe usarse para trabajo legal real.
- Dominio sintetico: los datos describen un despacho ficticio (Calderwood & Harkness) con personas, empresas y asuntos inventados, por lo que el modelo no debe aplicarse a derecho real sin validacion.
- Resultados fragiles: las puntuaciones provienen de un unico juez local (Qwen4-35B-A3B) y de mayoritariamente una sola ejecucion por tarea.
- Confundidores en la evaluacion: los pipelines incluyen adaptadores externos y preparacion previa de datos con modelos 4B, y el 4B sin entrenar no se ejecuto en los mismos pipelines, por lo que la atribucion de la mejora al entrenamiento es cuestionable.
- Rendimiento inferior a escala: frente al 35B sin entrenar (61,6% de criterios y 23/80 tareas), este 4B obtiene 44,8% y 5/80, con un coste en tokens incluso mayor en la variante con reparacion de citas (76.100 frente a 52.472).
- Reparacion de citas sin efecto en 45 tareas adicionales.
- Idioma: solo ingles; el uso en castellano no esta soportado segun los metadatos.
- Contexto maximo y regimen de cuantizacion no documentados, lo que dificulta planificar el despliegue.
- Modelo sin traccion en el Hub (0 descargas, 0 likes) y creado y actualizado el mismo dia, lo que reduce la evidencia de estabilidad.
- No afiliado a Engram, Harvey ni Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saksornr/Qwen3.5-4B-LawFirm-Study-Merged
- Checkpoint previo al merge: https://huggingface.co/saksornr/Qwen3.5-4B-LawFirm-Study-240steps
- Post del autor: https://saksornr.github.io/reproduce-engram/
- Codigo y puntuaciones por tarea: https://github.com/saksornr/reproduce-engram
- Repositorio Harvey LAB: https://github.com/harveyai/harvey-labs
