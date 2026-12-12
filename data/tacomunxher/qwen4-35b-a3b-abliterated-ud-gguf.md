# Tacomunxher/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, modificada mediante una tecnica de "abliteration" (ablacion de direcciones de rechazo en el espacio residual) para eliminar los mecanismos de rechazo del modelo base. La publica el usuario Tacomunxher (identificado en la model card como SC117) partiendo de la cuantizacion oficial de Unsloth. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con unos 3.000 millones activos por token, mas un modulo de prediccion de n-gramas por capa (PLE) de 20.500 millones de parametros y capacidades de vision y decodificacion especulativa multi-token (MTP).

El interes tecnico reside en el metodo de modificacion: se abliteran exactamente 78 proyecciones de escritura del flujo residual en las capas L8-L33 a partir de pesos BF16 sin perdida, y se recuantizan con la matriz de importancia (imatrix) oficial de Unsloth a los mismos tipos GGML por capa. Los otros 834 de 912 tensores permanecen identicos byte a byte al modelo oficial, y el autor audita la integridad con hashes blake2b. La model card indica ademas una sincronizacion in situ de los pesos MTP oficiales de Qwen4 (commit `e45bb952`).

El resultado es un modelo "sin censura" orientado a red-teaming y evaluacion de robustez, con licencia Apache 2.0 y soporte de entrada imagen-texto. Al estar publicado en diciembre de 2026 y con cero descargas en el momento de la consulta, no hay evidencia de uso en produccion ni benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con vision, modulo PLE de n-gramas por capa y decodificacion especulativa MTP |
| Parametros totales | 35B (MoE); 20,5B adicionales en el modulo PLE; el campo safetensors del repo indica 34.531.328 |
| Parametros activos | ~3B por token (segun la model card, "35B MoE / 3B active") |
| Longitud de contexto | no disponible (la etiqueta "long-context" aparece en los tags, sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinamico Unsloth (UD) en 9 niveles/tiers; tipos GGML por capa identicos a la cuantizacion oficial; variantes adicionales GSQ-RCO (12-16 GB) y Basalt NVFP4 en repos separados |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama-cpp); el modelo base se distribuye en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, complementado por un modulo de prediccion de n-gramas por capa (PLE) de 20.500 millones de parametros que actua como memoria de n-gramas. Incorpora ademas un cabezal de vision (pipeline image-text-to-text) y decodificacion especulativa multi-token (MTP), cuyos pesos se sincronizaron con la actualizacion oficial de Qwen4 publicada el 2026-12-07. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo original.

La innovacion de esta ficha concreta es el proceso de abliteracion: se identifican 78 proyecciones de escritura del flujo residual (26 capas, L8-L33, con 3 escritores por capa) y se modifican directamente sobre pesos BF16 sin perdida, tras lo cual se recuantizan con la imatrix oficial de Unsloth manteniendo el tipo GGML original de cada capa. El resto de tensores (834 de 912) se conserva byte a byte, y el autor verifica la integridad con hashes blake2b, reportando un delta de tamano de 0 bytes y cabecera y tipos identicos. Tambien se menciona una LoRA de rango 2 activa, sin mas detalles sobre su contenido o funcion.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento (etiquetas think) segun los tags del repositorio.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas visuales junto a texto.
- Generacion de codigo y matematicas (heredadas del modelo base Qwen4; sin benchmarks publicados en esta ficha).
- Contexto largo (etiqueta "long-context"), aunque sin cifra concreta disponible.
- Capacidad multilingue limitada a ingles y chino.
- Comportamiento "sin censura" (abliterated/uncensored): el modelo no aplica los rechazos del modelo base, lo que lo hace util para red-teaming.
- Decodificacion especulativa multi-token (MTP) para acelerar la inferencia.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo base rechazaria, lo que facilita construir conjuntos de pruebas adversarios y medir la robustez de filtros y clasificadores de contenido en pipelines de moderacion.
- Investigacion sobre alineacion y abliteration: al conservar 834 de 912 tensores identicos al original, sirve para estudiar el efecto aislado de las 78 proyecciones modificadas sobre el comportamiento de rechazo, comparando respuestas contra el modelo oficial.
- Pruebas de robustez de sistemas de moderacion: se puede usar como generador controlado de contenido sensible en entornos de laboratorio para validar detectores antes de desplegarlos en produccion.
- Inferencia local con llama.cpp: al estar en GGUF con 9 niveles de cuantizacion, permite ejecutar un MoE de 35B en hardware de consumo ajustando el tier de cuantizacion a la VRAM disponible.
- Experimentos con vision y contexto largo: la combinacion de entrada imagen-texto y etiqueta long-context permite probar tareas de descripcion de documentos o imagenes con historiales extensos, siempre que se valide la ventana real de contexto.
- Evaluacion comparativa de cuantizaciones: los distintos tiers UD y las variantes GSQ-RCO (12-16 GB) y Basalt NVFP4 permiten medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras oficiales. Como referencia orientativa, un MoE de 35B en GGUF ocupa aproximadamente el tamano del archivo segun el tier; la variante GSQ-RCO se anuncia en el rango de 12-16 GB, y el repo completo ocupa 272,4 GB (suma de todos los tiers y shards).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, los tiers bajos podrian caber en GPUs de consumo con 16-24 GB de VRAM, y los tiers altos requeririan A100/H100 o configuraciones multi-GPU; esta estimacion no esta confirmada por el autor.
- Cabe en GPU de consumo: probablemente en los tiers mas bajos y en la variante GSQ-RCO (12-16 GB), sujeto a validacion empirica.
- Opciones de despliegue: llama.cpp (libreria declarada) y, por compatibilidad GGUF, teoricamente Ollama y otros runners GGUF; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP deberia reducir la latencia por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B MoE, ~3B activos + 20,5B PLE | no disponible | Apache 2.0 | GGUF | Abliterado, 78/912 tensores modificados |
| Qwen4-35B-A3B (oficial) | 35B MoE, ~3B activos + 20,5B PLE | no disponible | Apache 2.0 | safetensors | Modelo base sin modificar, con rechazos intactos |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE, ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion oficial de referencia, sin abliterar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o sensible sin filtros, lo que lo hace inadecuado para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion y de respuestas inseguras, especialmente en dominios regulados; no hay evaluaciones de calidad publicadas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta verificado.
- No hay cifra oficial de contexto maxima pese a la etiqueta "long-context"; conviene validar empiricamente la ventana real.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue comercial de un modelo abliterado exige revision legal y de cumplimiento normativo propia.
- El repositorio tiene cero descargas y cero likes en la fecha de consulta, sin evidencia de validacion por terceros; los hashes blake2b y la auditoria de integridad son autodeclarados por el autor.
- El campo de parametros safetensors del repo (34.531.328) no coincide con la cifra de 35B de la model card; tratar las cifras de tamano con cautela.
- No se confirma soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tacomunxher/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base cuantizado (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
- Variante GSQ-RCO (12-16 GB): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
