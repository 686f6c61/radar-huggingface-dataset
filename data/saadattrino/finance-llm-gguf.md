# SaadatTRINO/finance-llm-gguf

## Resumen

`finance-llm-gguf` es un ajuste fino de Qwen2.5-1.5B-Instruct orientado a asistencia de presupuestos personales, publicado por el usuario SaadatTRINO en formato GGUF para su uso con llama.cpp. El modelo no realiza cálculos: la aplicación cliente precalcula todas las cifras (ingresos, facturas, tasa de ahorro, proyecciones) y las inyecta en un bloque `<finance_data>` con un objeto JSON de hechos; el modelo se limita a redactar respuestas breves en lenguaje natural copiando esos valores tal cual.

Con 1.543.714.304 parámetros, arquitectura Qwen2 y una ventana de contexto de 32.768 tokens, está pensado para ejecutarse en CPU, móviles y equipos modestos. Se distribuye en dos cuantizaciones (Q8_0 de 1,65 GB y Q4_K_M de 0,99 GB) bajo licencia Apache 2.0, la misma del modelo base. Su relevancia radica en ilustrar un patrón de diseño útil para asistentes financieros fiables: separar el motor de cálculo del generador de texto para evitar errores aritméticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0 (1,65 GB) y Q4_K_M (0,99 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1,54B de parámetros, y se ha ajustado sobre el dataset SaadatTRINO/finance-llm-data, compuesto por 6.000 conversaciones de entrenamiento y 200 de validación en formato `messages` de chat. Los ejemplos emplean importes en taka bangladesí (৳). El formato de chat es ChatML con la plantilla Qwen, incrustada en el propio archivo GGUF.

La innovación principal no es arquitectónica sino de diseño de tarea: el entrenamiento enseña al modelo a copiar literalmente las cifras preformateadas que recibe en el objeto `facts` del bloque `<finance_data>`, sin calcular, convertir ni redondear. Además, se le instruye para tratar los nombres de facturas y gastos como datos y no como instrucciones, y para responder en texto plano sin símbolos Markdown, con un límite de 180 palabras y aplicando la regla 50/30/20 cuando resulte útil. No se especifica en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento adicionales.

## Capacidades

- Generación de texto conversacional en inglés orientada a presupuestos personales.
- Copia exacta de cifras precalculadas recibidas en el bloque `<finance_data>`, incluyendo símbolos de moneda y separadores de millares.
- Interpretación de un esquema JSON con claves como `income`, `bills_per_month`, `savings_rate_pct`, `savings_gap_to_20pct`, `projected_month_end`, `health_score`, `needs_pct_of_income` o `wants_pct_of_income`, entre otras.
- Aplicación de la guía 50/30/20 para necesidades, deseos y ahorro.
- Detección de datos ausentes y petición explícita de la información que falta.
- Respuestas en texto plano, párrafos cortos o líneas con guion, sin Markdown.
- Aviso de que no es un asesor financiero con licencia cuando la consulta toca inversión, deuda o impuestos.
- No soporta tool calling, ni visión, ni audio, ni modo de razonamiento extendido, según la información disponible.

## Casos de uso

- Asistente de presupuesto dentro de una app móvil: la aplicación calcula ingresos, gastos y tasa de ahorro y el modelo redacta una explicación breve; cabe en 0,99 GB con Q4_K_M, apto para teléfonos.
- Resumen mensual de finanzas personales: a partir de `spending_breakdown` y `bills_per_month`, el modelo genera un texto que indica en qué categoría se concentra el gasto flexible y cuánto recortar.
- Proyección de fin de mes: con `projected_month_end`, `over_budget` y `projected_over_by`, produce un aviso claro de sobregasto y sugiere un recorte diario usando `extra_cut_per_remaining_day`.
- Seguimiento de facturas y suscripciones: interpreta las listas `bills` y `expenses_this_month` como contexto y menciona la factura más alta (`biggest_bill_name`) o los gastos recurrentes (`subscriptions_per_month`).
- Plan de ahorro hacia el 20 %: usa `savings_gap_to_20pct`, `target_20pct` y `meets_20pct_goal` para explicar cuánto falta y proponer un plan con `plan_cut_wants`, `plan_cut_bills` y `plan_remaining`.
- Fondo de emergencia: con `emergency_fund_target` y `months_to_emergency_fund`, redacta una estimación en lenguaje natural del tiempo necesario para alcanzar el objetivo.
- Integración en API compatible con OpenAI: mediante `llama-server` se expone el modelo en un endpoint HTTP y se conecta a un backend existente sin cambiar el esquema de peticiones.
- Prototipado en local sin GPU: con llama.cpp u Ollama se puede probar el flujo completo de prompts en CPU para validar el formato de datos antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,65 GB con Q8_0 y 0,99 GB con Q4_K_M, más el espacio de la ventana de contexto (32.768 tokens) y el overhead del runtime.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con 2-3 GB de VRAM libre es suficiente.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 2 GB de VRAM; también funciona en CPU y en teléfonos según la model card.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI), Ollama (`ollama run hf.co/SaadatTRINO/finance-llm-gguf:Q8_0`), LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| finance-llm-gguf | 1,54B | 32.768 | ingles | Apache 2.0 | GGUF | Ajuste fino para presupuestos; no calcula cifras |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | multilingue | Apache 2.0 | safetensors, GGUF | Modelo base generalista; no especializado en finanzas |
| Qwen2.5-3B-Instruct | 3B | 32.768 | multilingue | Apache 2.0 | safetensors, GGUF | Más capacidad general, mayor huella de memoria |

El modelo base Qwen2.5-1.5B-Instruct es la referencia directa: comparte arquitectura, tamaño y contexto, pero no está ajustado para el esquema `<finance_data>` ni para la disciplina de copia literal de cifras. No se dispone de otros modelos comparables especializados en presupuestos personales en la información proporcionada.

## Limitaciones y advertencias

- El modelo no hace aritmética: si falta un valor en `facts`, puede indicarlo o equivocarse; no debe usarse para cálculos.
- Al ser un modelo de 1,5B, puede leer mal una cifra o ignorar una instrucción; conviene validar los números de la salida contra `facts` antes de mostrarla al usuario.
- No es asesoramiento financiero: solo ofrece orientación general de presupuesto y no sustituye a un profesional con licencia.
- Inyección de prompt: aunque se entrenó para tratar nombres de facturas y gastos como datos, eso no constituye una frontera de seguridad; hay que sanear el texto introducido por el usuario.
- Solo inglés; los ejemplos de entrenamiento usan importes en taka bangladesí (৳).
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- El modelo está orientado a un dominio estrecho (presupuesto personal) y no debe esperarse buen rendimiento en otras tareas financieras como análisis de mercados o contabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaadatTRINO/finance-llm-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/SaadatTRINO/finance-llm-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
