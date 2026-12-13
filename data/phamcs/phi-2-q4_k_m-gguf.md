# phamcs/phi-2-Q4_K_M-GGUF

## Resumen

Esta ficha describe `phamcs/phi-2-Q4_K_M-GGUF`, una cuantizacion en formato GGUF del modelo `microsoft/phi-2` generada automaticamente mediante el espacio GGUF-my-repo de ggml.ai sobre llama.cpp. No se trata de un modelo nuevo, sino de una conversion del checkpoint original de Microsoft Phi-2 al formato de cuantizacion Q4_K_M (4 bits con esquema K-quant), pensada para su uso con llama.cpp y herramientas compatibles. El autor del repositorio es el usuario `phamcs`, y el modelo base es Phi-2, desarrollado por Microsoft Research.

Phi-2 es un transformer decoder-only de 2.780 millones de parametros (2,7 B) entrenado sobre un corpus curado de datos sinteticos y web filtrados, con enfasis en razonamiento, matematicas y codigo. Su relevancia radica en que ofrece capacidades de razonamiento notables para su tamano, lo que lo hace atractivo para despliegues en hardware modesto, especialmente al estar cuantizado a 4 bits (1,7 GB en disco). La cuantizacion Q4_K_M reduce el peso del modelo manteniendo, en general, una degradacion de calidad moderada respecto a los pesos originales en FP16.

Este repositorio concreto no aporta ninguna modificacion adicional sobre el modelo base: es unicamente una conversion de formato. La licencia declarada es MIT, heredada de Microsoft Phi-2, y el unico idioma declarado es el ingles. No consta que el autor haya publicado evaluaciones propias ni datos de rendimiento especificos de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-2) |
| Parametros totales | 2.779.683.840 (2,7 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso de llama-server emplea `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (4 bits, esquema K-quant) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero `phi-2-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo base Phi-2 es un transformer decoder-only denso de 2,7 B de parametros. Segun la documentacion publica de Microsoft, fue entrenado sobre un corpus curado de aproximadamente 250.000 millones de tokens, combinando datos web filtrados por calidad y datos sinteticos generados por modelos mayores, con enfasis en razonamiento, matematicas y codigo. No se dispone en la informacion proporcionada de detalles adicionales sobre la composicion exacta del dataset ni sobre fases de RLHF o DPO aplicadas al modelo base.

Esta ficha corresponde exclusivamente a la conversion a GGUF Q4_K_M realizada con llama.cpp. La conversion no altera la arquitectura ni el entrenamiento: unicamente comprime los pesos a 4 bits con el esquema K-quant medio, que aplica una cuantizacion mas cuidadosa en determinadas capas (por ejemplo, las de atencion) para preservar calidad. No se documentan en el repositorio innovaciones tecnicas adicionales ni procesos de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles con calidad razonable para su tamano.
- Razonamiento basico y de sentido comun, con enfasis declarado en tareas de logica y matematicas.
- Generacion de codigo y asistencia a la programacion (el modelo base fue entrenado con datos de codigo).
- Respuesta a preguntas y resumen de texto.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- Capacidades multilingues limitadas: el unico idioma declarado es el ingles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Prototipado local de asistentes de texto: el modelo cabe en 1,7 GB en disco y puede ejecutarse con llama.cpp en un portatil, lo que permite experimentar con generacion de texto sin infraestructura GPU dedicada.
- Generacion de codigo en entornos de desarrollo locales: util para autocompletar fragmentos, explicar funciones o sugerir correcciones en un editor, siempre con revision humana dado su tamano.
- Resumen y reescritura de documentos en ingles: adecuado para tareas de procesamiento por lotes en las que el coste por token importa mas que la calidad maxima.
- Educacion y experimentacion: sirve como modelo de referencia para comparar el impacto de la cuantizacion Q4_K_M frente a los pesos FP16 del modelo base.
- Chatbots de bajo consumo: desplegable con `llama-server` en una maquina sin GPU, con contexto reducido (el ejemplo de la model card usa 2048 tokens).
- Generacion de texto en pipelines offline: integrable via CLI de llama.cpp en scripts de automatizacion donde no se dispone de conectividad a APIs externas.
- Base para fine-tuning ligero o para pruebas de integracion con llama.cpp antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias de la cuantizacion Q4_K_M ni comparaciones con los pesos originales. Para datos de referencia del modelo base, consultese la model card de `microsoft/phi-2`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantizacion Q4_K_M (el fichero pesa 1,7 GB y hay que sumar el contexto y los buffers de llama.cpp).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: llama.cpp (CLI y servidor), y por extension cualquier herramienta compatible con GGUF como Ollama o LM Studio; no se documenta soporte nativo en vLLM o TGI para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| phamcs/phi-2-Q4_K_M-GGUF (este) | 2,7 B | no disponible | MIT | GGUF Q4_K_M | Cuantizacion de Phi-2 para llama.cpp |
| microsoft/phi-2 | 2,7 B | no disponible | MIT | safetensors (FP16) | Modelo base original, mayor precision |
| Otras cuantizaciones de Phi-2 (Q2, Q5, Q8) | 2,7 B | no disponible | MIT | GGUF | Distintos equilibrios tamano/calidad |

No se dispone en la informacion proporcionada de datos de rendimiento que permitan una comparacion cuantitativa con alternativas. La comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Es una conversion de formato, no un modelo nuevo: hereda todas las limitaciones del Phi-2 original.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos FP16, con posible degradacion en tareas de razonamiento y codigo.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; requiere validacion en produccion.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no se especifica en la informacion disponible; el ejemplo de la model card usa 2048 tokens, por lo que conviene no asumir ventanas mayores.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base en el enlace indicado por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion externa de la conversion.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines agenticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phamcs/phi-2-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-2
- Licencia del modelo base: https://huggingface.co/microsoft/phi-2/resolve/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
