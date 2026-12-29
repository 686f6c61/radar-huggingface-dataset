# queve-ai/Qwen4-35B-A3B-GGUF-multilingual

## Resumen

Qwen4-35B-A3B-GGUF-multilingual es una cuantizacion GGUF en formato UD-IQ4_XS del modelo Qwen4-35B-A3B de Qwen, publicada por queve-ai (el 29 de diciembre de 2026) y dirigida a su ejecucion con llama.cpp. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros nominales y 3.000 millones activos por token, segun la nomenclatura A3B. La aportacion de esta ficha no es un modelo nuevo: es la fusion en los pesos de una LoRA de correccion multilingue de LPFchan (Qwen4-35B-A3B-Multilingual-Fix-LoRA, v3.2) sobre la cuantizacion GGUF de Unsloth, de forma que los codigos de deriva linguistica hacia chino o ingles aparecen reducidos sin necesidad de cargar la LoRA por separado.

El problema que aborda es concreto y medible: Qwen4-35B-A3B tiende a intercalar palabras de otro idioma en medio de las respuestas. Segun las mediciones del autor, en espanol y sin razonamiento la proporcion de respuestas con una palabra de otro idioma baja del 24,7 % al 5,7 %. El efecto es, sin embargo, selectivo: en ingles con razonamiento empeora del 4,5 % al 10,5 %, por lo que el autor recomienda expresamente no usar estos pesos si el uso intensivo es en ingles con razonamiento.

La relevancia practica del repo radica en la combinacion de un modelo MoE de 35B con cuantizacion de 4 bits (32,0 GB de repo) para ejecutarlo en GPUs de 24 GB, conservando el modulo de decodificacion especulativa MTP del modelo base y la capacidad de lectura de imagenes mediante el proyector multimodal mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun la nomenclatura Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (modelo de 35B nominales, 56,4 B reales en el checkpoint) |
| Parametros activos | 3B por token (nomenclatura A3B) |
| Longitud de contexto | Hasta 163.840 tokens medidos en GPU de 24 GB con text; 131.072 tokens recomendados cuando se activa la lectura de imagenes |
| Tipos de cuantizacion | UD-IQ4_XS (4 bits, imatrix); tensor de salida requantizado a Q6_K; en el base se mencionan tambien mmproj-F16.gguf para vision |
| Idiomas soportados | es, en declarados; la LoRA aplicada tiene por objeto corregir la deriva hacia chino o ingles |
| Licencia | Apache 2.0 (la del modelo Qwen original, la de la cuantizacion de Unsloth y la de la LoRA) |
| Formato de pesos | GGUF (splits unidos en un unico archivo con llama-gguf-split --merge) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer MoE de Qwen con 56,4 mil millones de parametros totales en el checkpoint y 3 mil millones activos por token. El autor no detalla tokens de entrenamiento ni composicion del dataset, y esta ficha no publica informacion sobre RLHF, DPO o fases de alineamiento; esos datos corresponden a la model card original de Qwen y no se han proporcionado.

Lo especifico de este repo es el proceso de fusion, documentado paso a paso: (1) union de los dos archivos GGUF del base de Unsloth (revision 252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c, UD-IQ4_XS) con llama-gguf-split --merge; (2) aplicacion de la LoRA de LPFchan (revision b34eb577a3a488f593a992c8f7a2f82cbf940a67, v3.2) con llama-export-lora y escala 1,0, que solo afecta a output.weight y la deja en F16 (en la version b13099 la herramienta rechaza un archivo previamente unido y requiere un parche); (3) re-cuantizacion de output.weight de vuelta a Q6_K con llama-quantize --allow-requantize, su tipo en el base. Los otros 911 de los 912 tensores son identicos a los del base. Dejar output.weight en F16 provocaba una caida de rendimiento del 40-52 % con cuatro usuarios simultaneos. El modulo MTP de decodificacion especulativa se conserva. No se emplearon datos propios: la fusion no los necesita.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, con soporte multilingue reducido en la practica a esos dos idiomas medidos.
- Razonamiento explicito (modo con razonamiento), con advertencia de que en ingles la LoRA empeora la deriva linguistica en ese regimen.
- Comprension de imagen mediante pipeline image-text-to-text, usando el proyector mmproj-F16.gguf del repo base.
- Decodificacion especulativa MTP integrada (tasa de aceptacion de 0,540 con estos pesos frente a 0,555 sin la LoRA).
- Ejecucion de tareas de agente: el autor reporta 44 de 72 tareas resueltas, frente a 47 de 72 sin la LoRA, diferencia no significativa.
- Documentos largos: se probo el checkpoint en documentos de 128K sin diferencias de calidad apreciables frente a la carga de la LoRA aparte.
- Compatibilidad con endpoints y con llama.cpp mediante plantilla Jinja (--jinja) y cuantizacion de cache KV (q8_0 en K y V, sin V de KV no cuantizada).
- No se declara soporte de tool calling ni de function calling en la informacion disponible; no disponible como capacidad verificada.

## Casos de uso

- Asistentes conversacionales en espanol: es el escenario donde la LoRA aporta mas, al reducir la proporcion de respuestas con palabras de otro idioma del 24,7 % al 5,7 %, con presencia de penalizacion a 0.
- Procesamiento de documentos largos en espanol: el modelo soporta contextos de hasta 163.840 tokens en 24 GB, adecuado para resumen y preguntas sobre contratos, informes o expedientes extensos.
- Analisis de capturas y documentos escaneados: activando mmproj-F16.gguf con contexto de 131.072 tokens, el modelo acepta entrada de imagen para extraccion de informacion estructurada.
- Despliegue on-premise en una unica GPU de 24 GB: la cuantizacion UD-IQ4_XS y el MTP permiten servir un MoE de 56,4 B en hardware de gama profesional, con cuatro usuarios concurrentes por instancia.
- Automatizacion de tareas de agente con calidad comparable al base: los 44 de 72 tareas resueltas frente a 47 de 72 del original hacen aceptable el uso en agentes donde la deriva linguistica penaliza menos que la capacidad bruta.
- Evaluacion comparativa de deriva linguistica: el repo documenta metodologia, revisiones exactas y detector de idioma, lo que sirve a investigadores para replicar la medicion en otras combinaciones LoRA/cuantizacion.
- Generacion asistida en entornos de desarrollo con llama.cpp: la integracion con llama-server, Jinja y cache KV cuantizada encaja en pipelines locales sin dependencia de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos cuantitativos del autor son mediciones propias de deriva linguistica y de tareas de agente:

| Metrica | Sin LoRA | Con esta ficha |
|---|---|---|
| Espanol, sin razonamiento (respuestas con palabra de otro idioma) | 24,7 % | 5,7 % |
| Ingles, sin razonamiento | 2,3 % | 2,4 % |
| Ingles, con razonamiento | 4,5 % | 10,5 % |
| Tareas de agente resueltas | 47 de 72 | 44 de 72 (no significativa) |
| Aceptacion de decodificacion especulativa MTP | 0,555 | 0,540 |

Notas metodologicas: 470 y 705 respuestas en espanol y 705 en ingles en una RTX PRO 4000 Blackwell con llama.cpp b13099; las respuestas en ingles se revisaron a mano para eliminar falsos positivos; las cifras en espanol proceden del detector. El espanol con razonamiento no se midio con este archivo (con la LoRA cargada aparte: 7,2 % de 235 respuestas).

## Requisitos de hardware

- VRAM: el archivo UD-IQ4_XS ocupa 32,0 GB de repo y el autor lo ejecuta con exito en una GPU de 24 GB con cache KV cuantizada a q8_0 en K y V.
- Contexto y VRAM: 163.840 tokens caben en 24 GB en modo texto; con el proyector multimodal activo es necesario bajar a 131.072 tokens.
- GPU recomendadas: RTX PRO 4000 Blackwell (entorno de medida del autor, 24 GB); cualquier GPU de 24 GB o superior con soporte de llama.cpp. No se han publicado tiempos para A100, H100 ni RTX 4090.
- GPU de consumo: si cabe en tarjetas de 24 GB de gama consumer, como la RTX 4090, aunque el autor no lo ha verificado explicitamente.
- Opciones de despliegue: llama.cpp (version b13099 de referencia) con llama-server; el repo base ofrece variantes GGUF adicionales para otros niveles de cuantizacion.
- Concurrencia y latencia: con cuatro usuarios simultaneos, mantener output.weight en F16 producia respuestas entre un 40 % y un 52 % mas lentas; con la re-cuantizacion a Q6_K ese efecto desaparece. El autor no publica throughput en tokens por segundo.
- Parametro critico de generacion: presencia de penalizacion a 0; las cifras no cubren el comportamiento con 1,5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deriva linguistica (es) | Licencia | Formato |
|---|---|---|---|---|---|
| Esta ficha (Qwen4-35B-A3B-GGUF-multilingual) | 56,4 B totales / 3B activos | 163.840 tokens en texto, 131.072 con vision | 5,7 % | Apache 2.0 | GGUF UD-IQ4_XS |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 56,4 B totales / 3B activos | No disponible en la informacion proporcionada | 24,7 % | Apache 2.0 | GGUF |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (LoRA sobre el base) | LoRA, solo actua sobre output.weight | Mismo que el base | 7,2 % (con razonamiento) | Apache 2.0 | LoRA separada |

No disponible informacion sobre alternativas de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- En ingles con razonamiento la LoRA empeora la deriva linguistica (10,5 % frente a 4,5 %); el autor recomienda el modelo original en ese caso.
- La correccion es parcial: reduce la deriva, no la elimina; en espanol sigue habiendo un 5,7 % de respuestas afectadas.
- Solo se han medido espanol e ingles; lo que la LoRA haga en otros idiomas es afirmacion de su autora y no se ha verificado en este repo.
- Las cifras dependen de presencia de penalizacion igual a 0; con otros valores no se ha medido.
- La calidad no se ha evaluado con este archivo en terminos de benchmarks; las pruebas de calidad y de documentos de 128K se hicieron con la LoRA cargada aparte.
- El rendimiento en tareas de agente baja de 47 a 44 de 72 tareas resueltas, en un rango no significativo.
- La lectura de imagenes no se ha medido con este archivo, solo con el modelo base.
- Requiere llama.cpp b13099 o posterior; la version b13099 de llama-export-lora necesita parche para archivos previamente unidos.
- Los metadatos del GGUF siguen atribuyendo la cuantizacion a Unsloth, cierta en todos los tensores salvo output.weight.
- Riesgo de alucinacion, sesgos y restricciones adicionales: no disponible en la informacion proporcionada; la licencia Apache 2.0 permite uso comercial sin restricciones declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queve-ai/Qwen4-35B-A3B-GGUF-multilingual
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizacion GGUF de Unsloth (base): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
