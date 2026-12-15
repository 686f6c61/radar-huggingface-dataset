# Srija9632/adaption_indian_civil_case_extraction

## Resumen

PARISIMA Limitation Reader 4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Srija9632 (proyecto PARISIMA), orientado a la extraccion de informacion estructurada en disputas civiles indias. El modelo lee la narracion de un cliente (en ingles, hindi, marathi, tamil, telugu, kannada o bengali) y produce un expediente en JSON con el procedimiento, el articulo del Schedule de la Limitation Act de 1963, los eventos que inician, pausan o reinician el plazo, las fechas de presentacion y los hechos faltantes.

El modelo no calcula plazos: esa tarea la realiza el PARISIMA Reckoner, un motor determinista que cubre 16 articulos del Schedule, las secciones 3 a 19 y la orden COVID-19 del Tribunal Supremo de la India. Un "grounding guard" verifica que las fechas y el tribunal mencionados aparezcan realmente en las palabras del cliente. Es relevante porque combina un modelo pequeno (4B) con un motor simbolico para reducir errores peligrosos (plazos posteriores a los que permite la ley), algo critico en un dominio legal.

El adaptador se entreno con Adaption AutoScientist sobre 1.390 casos sinteticos generados "structure first", con LoRA r=64 y alpha=128. El autor recomienda una version posterior de 1.927 filas (Srija9632/adaption_indian_civil_dispute_extract) que alcanza un 99,7% de acierto exacto en el ultimo dia frente al 94,3% de esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen3.5-4B, clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | No disponible (adaptador LoRA r=64, alpha=128; tamano del repo 0,4 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; se menciona una version GGUF de 4 bits en el benchmark de 49 casos |
| Idiomas soportados | Ingles, hindi, marathi, tamil, telugu, kannada, bengali |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=64, alpha=128) montado sobre Qwen/Qwen3.5-4B, con instruction tuning realizado mediante Adaption AutoScientist. El entrenamiento se hizo con 1.390 casos sinteticos construidos "structure first": el Reckoner generaba el expediente y su etiqueta, y Qwen3.5-397B en Adaption redactaba la narracion del cliente a partir de el, verificando caracter a caracter cada fecha. No se usaron personas reales.

Las reescrituras de Adaptive Data de Adaption se descartaron porque modificaban o borraban el articulo legal en el 34% de las filas (473 de 1.390). Se realizo una auditoria completa de descontaminacion de las 3.317 filas publicadas frente a los 299 casos de test, sin coincidencias identicas ni solapamiento superior al 20% de 8-gramas.

## Capacidades

- Extraccion de informacion legal estructurada en JSON a partir de texto libre en siete idiomas.
- Identificacion del procedimiento, articulo del Schedule de la Limitation Act, evento que inicia el plazo y eventos que lo pausan o reinician (reconocimientos firmados, pagos parciales, tiempo en tribunal incorrecto, copia certificada, discapacidad legal).
- Deteccion de fechas de presentacion, fecha de referencia y hechos faltantes.
- Generacion de texto conversacional (pipeline text-generation).
- No calcula plazos: delega en el PARISIMA Reckoner.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Evaluacion inicial de plazos de prescripcion en despachos: el modelo extrae los hechos y fechas relevantes de la narracion del cliente para que el Reckoner determine si la accion esta dentro de plazo.
- Atencion al cliente legal multilingue: al cubrir ingles, hindi, marathi, tamil, telugu, kannada y bengali, permite atender consultas en la lengua del usuario sin traduccion previa.
- Clasificacion de articulos del Schedule: identifica el articulo aplicable (por ejemplo 116(a) frente a 116(b)) para derivar el caso al abogado correspondiente.
- Deteccion de hechos faltantes: si falta una fecha necesaria, el sistema pregunta al cliente en lugar de inventarla.
- Generacion de expedientes estructurados para integracion con sistemas de gestion de casos: salida JSON validada al 100% en los benchmarks publicados.
- Auditoria de calidad en pipelines legales: el grounding guard verifica que las fechas y el tribunal citados esten en el texto original, reduciendo alucinaciones.
- Despliegue en entornos con recursos limitados: la version GGUF de 4 bits funciona en CPU de 4 hilos con un 95,9% de acierto exacto en 49 casos.

## Benchmarks y rendimiento

Resultados en los 299 casos de PARISIMA-Bench (Kaggle T4, decodificacion greedy):

| Modelo | Ultimo dia exacto | Intervalo 95% | JSON valido | Articulo correcto | Errores peligrosos | Segundos por caso |
|---|---|---|---|---|---|---|
| Qwen3.5-4B base (sin entrenar) | 0,0% | 0,0 a 1,3 | 96,7% | 1,7% | 0 | 12,53 |
| PARISIMA 4B, 1.390 filas | 94,3% | 91,1 a 96,4 | 100,0% | 93,3% | 0 | 7,15 |
| PARISIMA 4B, 1.927 filas | 99,7% | 98,2 a 100,0 | 100,0% | 99,3% | 0 | 7,11 |
| Ablacion: reescrituras Adaptive Data | 50,2% | 44,6 a 55,8 | 100,0% | 50,5% | 1 | 11,03 |

Resultados adicionales:

| Medida | Resultado |
|---|---|
| Ultimo dia exacto, 49 casos (7 por idioma), GGUF 4 bits en CPU de 4 hilos | 95,9% (mejor de 9 modelos grandes alojados en los mismos 49: 59,2%) |
| Articulo correcto / JSON valido (mismos 49) | 91,8% / 100% |
| Errores peligrosos | 0 |
| Con grounding guard | 46 de 46 respuestas correctas, 3 retenidas para abogado (116(a) vs 116(b)) |
| Tasa de victoria de AutoScientist frente al base | 68,6% (59 victorias, 13 derrotas, 52 empates en 124 filas) |

Prueba de McNemar exacta base frente a entrenado en los 299 casos: el modelo de 1.927 filas corrigio 298 y rompio 0 (p = 3,9e-90); el de 1.390 filas corrigio 282 y rompio 0 (p = 2,6e-85). El mejor de 9 modelos grandes alojados en los mismos 299 casos fue DeepSeek V4 Flash con un 58,2%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 0,4 GB y el modelo base Qwen3.5-4B en bfloat16 requiere aproximadamente 8 GB de VRAM.
- GPU recomendadas: no disponible; los benchmarks se ejecutaron en Kaggle T4.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (por ejemplo RTX 3070, RTX 4060 Ti) en bfloat16, o menos con cuantizacion.
- Opciones de despliegue: transformers con PEFT (PeftModel), y version GGUF para llama.cpp u Ollama (existe Srija9632/parisima-reader-4b-GGUF).
- Latencia y throughput: 7,15 segundos por caso en Kaggle T4 con decodificacion greedy; 95,9% de acierto con GGUF 4 bits en CPU de 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ultimo dia exacto (299 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARISIMA 4B (1.390 filas) | 4B (base) + LoRA | No disponible | 94,3% | Apache 2.0 | Hugging Face |
| PARISIMA 4B (1.927 filas) | 4B (base) + LoRA | No disponible | 99,7% | No disponible | Hugging Face |
| Qwen3.5-4B base | 4B | No disponible | 0,0% | No disponible | Hugging Face |
| DeepSeek V4 Flash | No disponible | No disponible | 58,2% | No disponible | Alojado |

## Limitaciones y advertencias

- El autor recomienda usar la version posterior de 1.927 filas (adaption_indian_civil_dispute_extract), con 99,7% frente al 94,3% de esta.
- Los datos de entrenamiento son sinteticos; no se han validado con casos reales de personas.
- El modelo no calcula plazos: depende del PARISIMA Reckoner y del grounding guard para evitar errores peligrosos.
- Riesgo de alucinacion en fechas y articulos si se usa sin el grounding guard; el modelo base sin entrenar obtiene un 0,0% de acierto exacto.
- La version con reescrituras Adaptive Data cae al 50,2% de acierto exacto y produce 1 error peligroso.
- El modelo puede retener casos ambiguos (por ejemplo 116(a) frente a 116(b)) para revision de un abogado.
- La model card no documenta sesgos conocidos ni restricciones de uso comercial mas alla de la licencia Apache 2.0.
- Longitud de contexto no documentada; no se recomienda para narraciones muy extensas sin verificar el limite del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Srija9632/adaption_indian_civil_case_extraction
- Demo en vivo: https://srijamalhar.github.io/PARISIMA/
- GitHub: https://github.com/SrijaMalhar/PARISIMA
- GGUF offline: https://huggingface.co/Srija9632/parisima-reader-4b-GGUF
- Dataset PARISIMA-Bench: https://huggingface.co/datasets/Srija9632/parisima-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/Srija9632/adaption-indian-civil-case-extraction
- Version posterior (1.927 filas): https://huggingface.co/Srija9632/adaption_indian_civil_dispute_extract
- Resultados completos: https://github.com/SrijaMalhar/PARISIMA/blob/main/results/headtohead_summary.md
- Notebook de benchmark: https://www.kaggle.com/code/srijamalhar/parisima-headtohead-benchmark
- Auditoria de descontaminacion: https://github.com/SrijaMalhar/PARISIMA/blob/main/results/decontamination_audit.md
