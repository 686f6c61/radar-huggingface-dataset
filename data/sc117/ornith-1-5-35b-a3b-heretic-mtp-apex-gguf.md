# SC117/Ornith-1.5-35B-A3B-Heretic-MTP-APEX-GGUF

## Resumen

Ornith-1.5-35B-A3B-Heretic-MTP-APEX-GGUF es una distribucion cuantizada en formato GGUF de un derivado experimental del modelo Ornith-1.5-35B-A3B, desarrollado originalmente por DeepReinforce (publicado bajo el identificador ornith-ai). El autor de esta ficha, SC117, ha aplicado sobre los pesos BF16 originales una fusion del LoRA correspondiente al Trial 62 del proyecto Heretic 1.4.0, una tecnica de ablacion de rechazos que modifica el comportamiento del modelo ante peticiones que el modelo base declinaria.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con arquitectura Qwen3.5, 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, distribuidos en 256 expertos con 8 activos por paso. Incluye 40 capas transformer mas una capa MTP (Multi-Token Prediction) fusionada que actua como cabecera de decodificacion especulativa. La ventana de contexto alcanza los 262.144 tokens.

La relevancia de esta publicacion reside en tres factores: la licencia MIT, que permite uso comercial sin restricciones adicionales; el empaquetado en GGUF con multiples niveles de cuantizacion, que facilita el despliegue en hardware consumer; y la sustitucion de la cabecera MTP nativa (sin entrenar en el modelo base) por una cabecera fusionada de 19 tensores procedente de shisa-ai/Ornith-1.5-35B-A3B-MTP-ONLY, entrenada con destilacion KL de 12.000 pasos sobre un injerto de Qwen3.6. El resultado es un modelo orientado a generacion de codigo agentico con aceleracion por decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE multimodal (transformer con mezcla de expertos) |
| Parametros totales | 35B (nominal); 446.571.248 en el fichero safetensors del repo |
| Parametros activos | ~3B por token (256 expertos, 8 activos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF APEX (multiples niveles; cabecera MTP en Q8_0); incluye mmproj |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts de tipo Qwen3.5 con 40 capas transformer y una capa MTP adicional. La capa MTP fusionada contiene 19 tensores y se almacena en Q8_0 dentro de los ficheros APEX; su funcion es predecir multiples tokens por paso de decodificacion, lo que reduce la latencia en inferencia autoregresiva. El modelo es multimodal, con un proyector mmproj incluido en el repositorio para el procesamiento de entradas visuales.

Sobre los pesos BF16 originales se ha aplicado la fusion del LoRA del Trial 62 (de 80) del pipeline Heretic 1.4.0, que modifica la distribucion de rechazos del modelo. La cabecera MTP nativa del modelo base presentaba estadisticas propias de una inicializacion sin entrenar; en esta version se sustituye por la cabecera fusionada de shisa-ai/Ornith-1.5-35B-A3B-MTP-ONLY, derivada de un injerto de Qwen3.6 y afinada mediante destilacion KL durante 12.000 pasos. No se dispone de informacion sobre el volumen total de tokens de entrenamiento del modelo base ni sobre la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de pensamiento (etiquetas think) segun los tags del modelo.
- Codigo agentico: el tag agentic-coding indica optimizacion para tareas de programacion con uso de herramientas y planificacion.
- Capacidades multimodales: el repositorio incluye proyector mmproj, lo que habilita entrada de imagenes ademas de texto.
- Decodificacion especulativa mediante cabecera MTP fusionada, orientada a reducir latencia.
- Soporte de tool calling y function calling, coherente con el pipeline de agentes del modelo base.
- Contexto largo de 262.144 tokens para conversaciones multi-turno y documentos extensos.
- Comportamiento de rechazo modificado por Heretic, con menor tendencia a declinar peticiones que el modelo original.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar y refactorizar codigo, con tool calling para invocar linters o ejecutar tests dentro del flujo agentico.
- Asistentes de programacion en IDE: con 262.144 tokens de contexto puede mantener el estado de un repositorio completo en memoria y responder sobre multiples ficheros sin truncar.
- Agentes autonomos multi-paso: la combinacion de razonamiento, tool calling y cabecera MTP permite construir agentes que planifican, ejecutan herramientas y verifican resultados con latencia reducida.
- Analisis de documentos tecnicos extensos: la ventana de contexto admite manuales, especificaciones o bases de codigo de gran tamano en una sola pasada.
- Procesamiento de capturas y diagramas: gracias al proyector mmproj, puede interpretar imagenes de interfaces, diagramas de arquitectura o capturas de errores junto a texto.
- Despliegue local en hardware consumer: los GGUF APEX con 3B parametros activos permiten ejecutar el modelo en GPU de gama alta consumer o en configuraciones CPU/GPU mixtas mediante llama.cpp u Ollama.
- Investigacion sobre alineacion y rechazos: el derivado Heretic sirve como caso de estudio para analizar como la ablacion de rechazos afecta al comportamiento del modelo en dominios sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 35B parametros totales, una cuantizacion Q4 requiere aproximadamente 20-22 GB de VRAM; Q8 se aproxima a 37-40 GB. El repo completo ocupa 82,1 GB, lo que sugiere la presencia de multiples niveles de cuantizacion.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para BF16 o cuantizaciones altas; RTX 4090 (24 GB) para Q4 con posible offload parcial.
- Cabe en GPU consumer: si, en RTX 4090 o RTX 3090 con cuantizaciones Q4/Q5, y en GPUs de 16 GB con offload a RAM o cuantizaciones mas agresivas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (el tag endpoints_compatible lo indica); vLLM y TGI no estan confirmados para este formato GGUF.
- Latencia y throughput: no disponibles; la cabecera MTP deberia mejorar la latencia frente a decodificacion autoregresiva estandar, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Heretic-MTP-APEX | 35B | ~3B | 262.144 | MIT | GGUF, safetensors |
| Ornith-1.5-35B-A3B (base) | 35B | ~3B | 262.144 | MIT | safetensors |
| shisa-ai/Ornith-1.5-35B-A3B-MTP-ONLY | 35B | ~3B | no disponible | no disponible | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado experimental: la fusion Heretic modifica el comportamiento de rechazo, por lo que puede responder de forma distinta al original en dominios sensibles; el autor recomienda evaluar antes de desplegar.
- La cabecera MTP nativa del modelo base no estaba entrenada; la sustitucion por la de shisa-ai introduce dependencia de un tercer modelo y de su proceso de destilacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para este derivado.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue uniforme.
- El dato de parametros totales del safetensors (446 millones) no concuerda con los 35B nominales, lo que sugiere que el fichero safetensors del repo corresponde a un componente parcial (posiblemente el proyector multimodal); conviene verificar los pesos antes de usarlos.
- Aunque la licencia es MIT, el modelo base y la cabecera MTP proceden de terceros; conviene revisar las condiciones de los repositorios de origen.
- No hay benchmarks publicados que permitan validar las afirmaciones de rendimiento del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SC117/Ornith-1.5-35B-A3B-Heretic-MTP-APEX-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
- Cabecera MTP de origen: https://huggingface.co/shisa-ai/Ornith-1.5-35B-A3B-MTP-ONLY
- Proyecto Heretic: https://github.com/p-e-w/heretic
- Documentacion en chino: https://huggingface.co/SC117/Ornith-1.5-35B-A3B-Heretic-MTP-APEX-GGUF/blob/main/README_zh.md
