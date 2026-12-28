# YTan2000/NemoChonk-Nano-95B-A7B-TQX

## Resumen
NemoChonk-Nano-95B-A7B-TQX es una cuantizacion de tercera generacion (denominada TQX, formato propietario TQC/B) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, desarrollada por el usuario de Hugging Face YTan2000. El modelo original es un transformer Mixture-of-Experts (MoE) de Mistral AI con 95.000 millones de parametros totales y 7.000 millones activos por token, pero esta version cuantizada viene empaquetada en un unico archivo GGUF compatible con el motor tqLLM, no con llama.cpp, Ollama ni LM Studio.

La cuantizacion TQX_M (cadena de compresion TQX, niveles de precision mixta) reduce el peso del modelo a 30,6 GB (28,5 GiB) con 2,57 bits por peso (bpw), lo que permite caber el modelo en una unica GPU de 32-48 GB de VRAM. El modelo resuelve el mismo caso de uso que el base: generacion de texto en decodificacion autoregresiva con foco en eficiencia de despliegue en produccion, adaptado a un motor de inferencia emergente.

La relevancia actual radica en que este archivo se publica con una dependencia tecnicamente bloqueante: segun la propia model card, ninguna version publicada de tqLLM es capaz de abrirlo todavia ("Engine support is pending"). Es, por tanto, una release "cabeza de serie" que solo sera utilizable cuando el autor publique la version del motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | ~95B (95.000 millones) |
| Parametros activos | ~7B (7.000 millones) segun el sufijo A7B; el dato exacto no esta confirmado en la documentacion proporcionada |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQX_M, 2,57 bpw (un unico archivo, 30,6 GB / 28,5 GiB) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (ver LICENSE.md) |
| Formato de pesos | GGUF (variante TQX propietaria para tqLLM); SHA-256: 2740bf7100d05b2b3bb9929c1fc735e847bb77a5f49d5c163b6f9fb0a71f9a79 |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de Mistral AI según los metadatos del repositorio, del que existen dos cifras de referencia: 95B parametros totales y 7B activos por token. La cuantizacion TQX_M ha sido aplicada por YTan2000 y reduce la representacion numerica de los pesos a una media de 2,57 bpw, lo que supone un ratio de compresion aproximado de 12,5 veces respecto a una cuantizacion en FP16 (190-200 GB), dejando el archivo en 30,6 GB.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, ni sobre si hubo fases de RLHF, DPO o aprendizaje por refuerzo verificado en la model card. Tampoco se documentan innovaciones tecnicas destacables mas alla de la propia cadena de compresion TQX. Una advertencia recogida en la model card es que, al tratarse de una cuantizacion agresiva (2,57 bpw), las respuestas pueden diferir respecto al modelo original.

## Capacidades
- Generacion de texto autorregresiva (pipeline `text-generation`).
- Entrada exclusivamente de texto: la tabla de la model card indica "Text only" para TQX_M.
- Inferencia sobre motores tqLLM (la unica compatibilidad declarada; llama.cpp, Ollama y LM Studio no son compatibles).
- Capacidad de razonamiento, codigo, matematicas, tool calling, agentes y multi-step reasoning: no documentadas en la informacion disponible; presumiblemente heredadas del base pero no verificadas.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no documentado en la model card.
- Idiomas: no disponibles.

## Casos de uso
- **Despliegue de un MoE de 95B en una unica GPU**: la cuantizacion a 2,57 bpw permite cargar el modelo completo en 30,6 GB, lo que posibilita su ejecucion en un servidor con una RTX 5090 o una L40S (48 GB) cuando el motivo diario es exclusivamente inferencia en produccion.
- **Servicios de generacion de texto de baja latencia en el motor tqLLM**: un MoE con solo 7B parametros activos reduce el coste de computo por token en comparacion con un dense de 95B, y el archivo comprimido reduce las necesidades de memoria y ancho de banda.
- **Prototipado en entornos de pruebas del ecosistema tqLLM**: un archivo pre-cuantizado de 30,6 GB simplifica la matriz de pruebas de la cadena de herramientas TQC/TQX del autor, aunque hoy esta bloqueado ante la falta de soporte del motor.
- **Punto de partida para investigaciones de cuantizacion extrema en MoE**: el archivo ejemplifica cuantizacion a ~2,5 bpw sobre un modelo de 95B y sirve como referencia cuantitativa (tamano, bpw, hash) para comparar tecnicas de compresion posteriores.
- **Pipeline de generacion de texto por lotes (batch) en un unico servidor**: el tamano de 30,6 GB permite coexistir con otros servicios de inferencia en una GPU de 80 GB (A100/H100) reservando el espacio restante para otros modelos o para el propio overhead de KV-cache.
- **Evaluacion cualitativa de la degradacion por cuantizacion**: util para medir cuanto se desvia un modelo base de 95B cuando se comprime a 2,57 bpw frente a cuantizaciones TQ_Compact del mismo autor.
- **Uso condicionado: solo tras publicacion del motor**: todos estos casos de uso estan subordinados a la llegada de una version de tqLLM compatible con el archivo. Hasta entonces, la model card recomienda usar la alternativa TQ_Compact (https://huggingface.co/YTan2000/NemoChonk-Nano-95B-A7B-TQ).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que "los numeros de calidad y velocidad se publicaran junto con el motor".

## Requisitos de hardware
- VRAM estimada para inferencia: ~30,6 GB solo para los pesos; con KV-cache y overhead de ejecucion, el consumo real es mayor, pero el valor del KV-cache no se ha publicado.
- GPU recomendadas: una GPU con al menos 32 GB de VRAM (p. ej., RTX 5090 de 32 GB o L40S de 48 GB, en el limite inferior); con holgura, A100 40/80 GB, H100 80 GB o H200.
- Caber en GPU de consumo: si cabe en RTX 5090 (32 GB) solo para pesos, aunque el KV-cache y overhead podrian situar el requisito efectivo en 48 GB o mas. No cabe en RTX 4090 (24 GB) ni en GPUs con 16 GB o menos.
- Opciones de despliegue: exclusivamente tqLLM (version todavia no publicada). Se descarta explicitamente llama.cpp, Ollama, LM Studio, vLLM, TGI y cualquier otro runtime basado en GGUF estandar, porque el formato es propietario (cadena de compresion TQC/TQX).
- Latencia y throughput estimados: no disponibles; la model card afirma que los numeros de velocidad se publicaran con el motor.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-TQX (esta ficha) | ~95B / ~7B | no disponible | TQX y TQX_M, 2,57 bpw, 30,6 GB | mistral-5-ecosystem-open-weight-license | Publicado en HF, pero sin motor compatible todavia |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | no disponible | Originales (presumiblemente BF16) | misma licencia | Publicado en HF |
| NemoChonk-Nano-95B-A7B-TQ (TQ_Compact) | 95B / 7B | no disponible | TQ_Compact | misma licencia | Publicado en HF y utilizable hoy segun la model card |

Como no hay modelos comparables de referencia proporcionados en la busqueda, se indica "no disponible" para benchmarks comparativos frente a alternativas de la misma categoria (otras arquitecturas MoE de rango 90-100B publicadas por otros laboratorios como Qwen, DeepSeek o Mixtral).

## Limitaciones y advertencias
- **Bloqueante de produccion**: ninguna version publicada de tqLLM puede abrir el archivo; no ejecute esta release esperando un despliegue funcional. Use TQ_Compact mientras tanto.
- **Formato incompatible con el ecosistema GGUF estandar**: no se puede cargar con llama.cpp, Ollama, LM Studio, vLLM ni TGI. Solo con tqLLM.
- **Degradacion por cuantizacion**: con 2,57 bpw, las respuestas pueden diferir del modelo base. La model card lo advierte de forma explicita.
- **Sesgos**: no documentados; no hay informacion sobre evaluaciones de sesgo del modelo base ni de la cuantizacion.
- **Riesgo de alucinacion**: previsiblemente elevado por la agresividad de la compresion, pero no se han publicado datos de evaluacion.
- **Idiomas y contexto**: no disponibles; no se puede asumir soporte multiidioma ni ninguna longitud de contexto concreta.
- **Licencia**: mistral-5-ecosystem-open-weight-license, gestionada por el titular del modelo base. Restricciones de uso comercial contempladas en LICENSE.md (no publicadas en la model card); conviene revisar el fichero antes de cualquier uso comercial.
- **Cifras de parametros**: los 95B/A7B provienen del nombre y de la model card; no se ha publicado un desglose detallado de capas expertas ni de cabezas de atencion.
- **Cero adopcion**: 0 descargas y 0 likes en el momento de la ficha; no existe evidencia de uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/YTan2000/NemoChonk-Nano-95B-A7B-TQX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Alternativa ejecutable hoy (TQ_Compact): https://huggingface.co/YTan2000/NemoChonk-Nano-95B-A7B-TQ
- Motor tqLLM: https://tqllm.com
- Licencia: LICENSE.md dentro del repositorio (no se ha proporcionado URL directa)
- Papers, blogs o repositorios adicionales: no disponible en la busqueda web
