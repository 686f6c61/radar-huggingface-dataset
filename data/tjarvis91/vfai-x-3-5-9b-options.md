# tjarvis91/vfai-x-3.5-9b-options

## Resumen

VFAi-X 3.5-9B Options es un ajuste fino (finetune) de investigación sobre los pesos de Qwen/Qwen3.5-9B, publicado por el usuario tjarvis91 (JE Horizon LLC). El modelo se presenta como un vision-language model orientado a clasificación de contexto de mercado y gráficos bursátiles, derivado de la arquitectura multimodal Qwen3_5ForConditionalGeneration. Cuenta con 9.409.813.744 parámetros y una ventana de contexto que no se especifica en la información disponible.

El checkpoint se publica explícitamente como material histórico y archivado. La propia model card indica que la línea de trading de opciones está "permanentemente en pausa" tras no demostrar ninguna ventaja estadística fiable sobre cadenas de opciones reales de fin de día, y que las etiquetas de salida (BUY, SELL, HOLD, NO_TRADE) son convenciones de formato de prompt, no señales de inversión validadas. La evaluación declarada es n = 0 pruebas de rentabilidad neta sobre cadenas reales.

Por tanto, su relevancia actual es limitada: sirve como referencia histórica de un experimento de clasificación multimodal aplicado a finanzas, no como modelo listo para producción ni como base para sistemas de trading. El repositorio ocupa 99,8 GB, lo que refleja los shards de safetensors más los ficheros de configuración, tokenizer y processor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3_5 (clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors sin cuantizar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (sharded), con configuration, tokenizer y processor |
| Tamano del repo | 99,8 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (requiere version con soporte qwen3_5 multimodal) |

## Arquitectura y entrenamiento

El modelo parte de los pesos fundacionales de Qwen/Qwen3.5-9B, una arquitectura transformer multimodal de la familia Qwen3_5, y se ha ajustado mediante finetune para tareas de clasificación de contexto de gráficos y mercado. La model card describe la línea como "vision-language research weights" procedentes de experimentos de clasificación de principios de 2026, con ramas heredadas (v3.7, vfai-x-sniper-options) conservadas únicamente como instantáneas históricas.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La model card aclara que esta línea utiliza pesos fundacionales de terceros (Qwen) y es distinta de las bases Qovaryx inicializadas desde cero.

## Capacidades

- Generación de texto y clasificación multimodal imagen-texto: el pipeline declarado es image-text-to-text, orientado a interpretar gráficos y contexto de mercado.
- Clasificación mediante etiquetas de prompt: produce tokens de formato como BUY, SELL, HOLD, NO_TRADE y etiquetas de régimen o patrón, que son convenciones de formato, no señales validadas.
- Procesamiento de imágenes junto con texto (vision-language) gracias a la base Qwen3.5-9B.
- Soporte multilingüe limitado: la model card declara únicamente inglés (en).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Investigación histórica de clasificación multimodal: usar el checkpoint como referencia para estudiar cómo se comportaba un finetune de Qwen3.5-9B en tareas de etiquetado de gráficos y contexto de mercado, sin expectativa de señal operativa.
- Reproducción de experimentos académicos: cargar los pesos con una versión de transformers compatible con qwen3_5 para replicar las comprobaciones de coincidencia de prompts descritas en la model card (evaluación de formato y acuerdo interno de etiquetas).
- Análisis de sesgos en modelos financieros: examinar las salidas del modelo sobre prompts estáticos para documentar cómo un finetune financiero puede sobreajustarse a formatos de etiqueta sin ventaja predictiva real.
- Docencia sobre límites de la IA en finanzas: emplear el caso (con su aviso de "no trading edge demostrado") como ejemplo práctico de por qué la clasificación no equivale a señal de inversión.
- Pruebas de integración de pipelines image-text-to-text: validar flujos de carga de safetensors sharded, processor y tokenizer en entornos de investigación con transformers.
- Archivado y trazabilidad de linaje de modelos: conservar las ramas heredadas (v3.7, vfai-x-sniper-options) como instantáneas para auditoría de linaje de modelos derivados de Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente n = 0 pruebas de rentabilidad neta sobre cadenas de opciones reales y aclara que las comprobaciones históricas de coincidencia de prompts evaluaban formato y acuerdo interno de etiquetas sobre prompts estáticos, sin sobrevivir a spreads bid-ask reales, compresión de volatilidad implícita, comisiones ni restricciones de tamaño de lote de contratos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para 9,4 mil millones de parámetros en safetensors sin cuantizar, se requeriría del orden de 18-20 GB en fp16/bf16 solo para pesos, más overhead de activaciones y del procesador de visión; no es un dato confirmado por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar GPUs de 24 GB o superiores (A100, H100, RTX 4090) para fp16, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? No confirmado. Con cuantización a 8 o 4 bits podría caber en GPUs de 16-24 GB, pero no se ofrecen pesos cuantizados en el repo.
- Opciones de despliegue: la model card indica que las rutas de carga y de servicio con vLLM "no se volvieron a probar" en la actualización de diciembre de 2026; se requiere una versión de transformers con soporte qwen3_5 multimodal. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VFAi-X 3.5-9B Options | 9,41 B | no disponible | apache-2.0 | Hugging Face (37 descargas) | Finetune de investigación archivado, sin benchmarks |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | no disponible en la información | Hugging Face | Modelo fundacional del que deriva; referencia de capacidades originales |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sin ventaja de trading demostrada: la model card declara que el trading autónomo y asistido por IA está permanentemente en pausa al no cumplir el listón de preparación predeclarado; no hay prueba de rentabilidad neta sobre cadenas reales (n = 0).
- Clasificación no equivale a señal: las etiquetas BUY, SELL, HOLD, NO_TRADE y las de régimen o patrón son convenciones de formato de prompt, nunca señales validadas, prueba de expectativa positiva ni recomendación de inversión.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de lenguaje, puede generar salidas plausibles pero incorrectas, especialmente en contextos financieros.
- Limitación de idioma: solo se declara inglés (en), lo que limita su uso en castellano u otros idiomas.
- Limitaciones de contexto: la longitud de contexto no se especifica, por lo que no puede planificarse su uso en conversaciones o documentos largos sin verificación.
- Restricciones de licencia: apache-2.0 según los metadatos, con obligación de conservar los avisos y la atribución de Qwen upstream.
- Estado de mantenimiento: documentación actualizada en diciembre de 2026 sin reprobar las rutas de carga ni de servicio con vLLM; las ramas heredadas no llevan ninguna afirmación de rendimiento.
- Caveat de producción: no debe desplegarse en sistemas de decisión financiera; el propio autor lo presenta como material histórico de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/vfai-x-3.5-9b-options
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Registro de estado y autoridad del proyecto: https://jehorizon.com/status/
- Listón de preparación para IA de trading: https://jehorizon.com/research/trading-readiness-bar/
- Aplicación Qovaryx (rebalanceador ETF, no relacionada con estos pesos): https://jehorizon.com/qovaryx/
- Metodología de Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Información de la empresa JE Horizon: https://jehorizon.com/llms.txt
- Discord de la comunidad (sin soporte oficial): https://discord.gg/PtuHZDv5ju
- Soporte oficial: support@jehorizon.com
