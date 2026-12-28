# reaperdoesntknow/DualMind-GGUF

## Resumen

DualMind-GGUF es la version cuantizada en formato GGUF del modelo DualMind, desarrollado por Convergent Intelligence LLC (Research Division) y publicado bajo el usuario de Hugging Face reaperdoesntknow. Se trata de un modelo de 1,7B parametros (2.031.739.904 parametros segun los metadatos del Hub) disenado para inferencia local en CPU y GPU de gama media mediante llama.cpp, Ollama, LM Studio u otros runtimes compatibles con GGUF.

Su propuesta tecnica es una arquitectura de "doble cognicion": el modelo genera una fase de exploracion libre, una fase de autocritica adversarial y una fase de sintesis final, delimitadas por etiquetas think y etiquetas de respuesta. El objetivo es mejorar el razonamiento en tareas logicas y matematicas sin aumentar el tamano del modelo, incorporando la dialectica entre varios "maestros" en unos unicos pesos compartidos.

El modelo deriva de la cadena Qwen3-1.7B, pasa por variantes destiladas (DistilQwen3, Disctil) y por destilacion de conocimiento desde Qwen3-30B-A3B-Thinking, con un ajuste supervisado final sobre el dataset LogicInference_OA. Es relevante ahora porque ofrece razonamiento multi-fase en un paquete de aproximadamente 1,1 GB en Q4_K_M, apto para despliegues en el borde con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B, con esquema de razonamiento en tres fases (exploracion, autocritica y respuesta) |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub); la model card lo describe como modelo de 1,7B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (~3,4 GB), Q8_0 (~1,8 GB), Q5_K_M (~1,3 GB), Q4_K_M (~1,1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en SafeTensors, BF16) |

## Arquitectura y entrenamiento

DualMind-GGUF es una cuantizacion del modelo base DualMind, que a su vez se construye sobre Qwen3-1.7B. La arquitectura subyacente es un transformer denso de 1,7B parametros, pero con un esquema de prompting y entrenamiento que estructura la generacion en tres etiquetas: una fase de exploracion sin restricciones para derivar y especular, una fase de examen con autocritica adversarial para detectar errores, y una fase de respuesta que sintetiza de forma limpia el dialogo interno.

La cadena de entrenamiento documentada por el autor es: Qwen3-1.7B, seguido de DistilQwen3 (sin censura), luego Disctil (refinado con DISC), despues destilacion de conocimiento desde Qwen3-30B-A3B-Thinking (TKD) y finalmente un ajuste supervisado (SFT) sobre el dataset LogicInference_OA. El autor menciona fundamentos matematicos como el "Discrepancy Calculus" y la "Topological Knowledge Distillation", documentados en la model card del modelo base y en publicaciones con DOI. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de la referencia a LogicInference_OA.

## Capacidades

- Generacion de texto y razonamiento estructurado mediante el bucle exploracion, autocritica y respuesta.
- Razonamiento logico y matematico, con especial enfasis en demostraciones y derivaciones (el ejemplo de la model card es una prueba de que toda sucesion convergente es de Cauchy).
- Autocritica adversarial: el modelo revisa su propio razonamiento antes de dar la respuesta final.
- Capacidad conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.
- Soporte multilingue limitado al ingles.
- No se documenta modo de pensamiento extendido fuera del esquema de etiquetas think descrito.

## Casos de uso

- Demostraciones matematicas asistidas: el modelo puede generar una derivacion en la fase de exploracion, detectar errores en la fase de examen y entregar una prueba limpia en la fase de respuesta, util en herramientas educativas de matematicas.
- Correccion y revision de argumentos logicos: la fase de autocritica permite señalar falacias o saltos de razonamiento en textos proporcionados por el usuario, con un coste de inferencia bajo en CPU.
- Prototipado de asistentes de razonamiento en el borde: con Q4_K_M (~1,1 GB) puede ejecutarse en dispositivos con recursos limitados, en escenarios sin conectividad o con requisitos de privacidad.
- Generacion de explicaciones paso a paso para documentacion tecnica: la salida final en la fase de respuesta produce textos sinteticos a partir del dialogo interno, adecuados para guias y tutoriales.
- Evaluacion comparativa de metodos de destilacion: investigadores pueden usar el modelo en GPU de 6 GB para reproducir experimentos de destilacion y autocritica en un entorno controlado.
- Integracion en pipelines de razonamiento verificable: el esquema de etiquetas permite separar la fase de exploracion de la de respuesta y auditar por separado el proceso de razonamiento.
- Chat local en Ollama: el modelo esta publicado como `reaperdoesntrun/DualMinded-1.7B` en Ollama, lo que facilita su uso en flujos de trabajo personales de razonamiento y generacion de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en Q4_K_M, 1,3 GB en Q5_K_M, 1,8 GB en Q8_0 y 3,4 GB en F16, mas el overhead de la ventana de contexto y el runtime.
- GPU recomendadas: segun la model card, el modelo esta pensado para CPU y GPU de 6 GB; Q8_0 se recomienda para GPU de forma generica. No se enumeran modelos de GPU concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en Q4_K_M o Q5_K_M; en Q8_0 requiere en torno a 2 GB libres de VRAM.
- Opciones de despliegue: llama.cpp, Ollama (perfil `reaperdoesntrun/DualMinded-1.7B`), LM Studio y otros runtimes compatibles con GGUF.
- Parametros de muestreo recomendados por el autor: temperatura 0.6, top_p 0.9, repeat_penalty 1.3 y num_predict entre 512 y 1024.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-GGUF | ~2,03B (descrito como 1,7B) | GGUF | no disponible | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-1.7B (modelo base de la cadena) | 1,7B | SafeTensors / GGUF | no disponible | Apache 2.0 (Qwen3) | Hugging Face |
| DualMind (modelo base) | ~2,03B | SafeTensors | no disponible | Apache 2.0 | Hugging Face |
| DualMinded-Qwen3-1.7B | ~1,7B | BF16 / GGUF | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia; no se dispone de datos de benchmarks que permitan contrastar el rendimiento frente a modelos de terceros de tamano equivalente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado principalmente en ingles y sobre un dataset logico (LogicInference_OA), puede presentar sesgos derivados de esos datos.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,7B; el esquema de autocritica reduce pero no elimina el riesgo. El autor recomienda repeat_penalty 1.3 para evitar bucles de enumeracion.
- Limitacion de idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- Longitud de contexto: no disponible; no se garantiza el rendimiento en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no se han documentado restricciones adicionales.
- Caveat de produccion: la model card combina afirmaciones matematicas (Discrepancy Calculus, Topological Knowledge Distillation) que deben tratarse con cautela hasta verificarse en los papers referenciados; los datos de benchmarks son inexistentes.
- Formato GGUF: la cuantizacion introduce perdida de calidad frente a BF16; Q4_K_M es la opcion mas agresiva y la de menor fidelidad.

## Enlaces

- Modelo GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMind
- Variante Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- GGUF de la variante Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Metodologia: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper "Three Teachers to Dual Cognition": DOI 10.57967/hf/8184 (https://doi.org/10.57967/hf/8184)
- Paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
