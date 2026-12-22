# TinySnowy/pocketCA-4B

## Resumen

pocketCA-4B es un ajuste fino mediante LoRA de Qwen/Qwen3.5-4B, desarrollado por TinySnowy, especializado en cálculo de nóminas y fiscalidad del trabajador asalariado en India. Cubre tres ámbitos concretos: cambio de empleo a mitad de año con retención de TDS entre dos empleadores, liquidación final al cesar (gratificación, vacaciones no disfrutadas, recuperación de preaviso) y gestión de datos faltantes sin inventar cifras. El modelo está entrenado con Adaption AutoScientist para la Adaption Adaptive Intelligence Challenge.

La propuesta de valor es sustituir el razonamiento genérico de un LLM por cálculos verificados: todos los números del conjunto de entrenamiento provienen de un motor de reglas probado, no de un modelo generativo. El autor reporta que el modelo base acierta el 1 % de las respuestas finales en 550 preguntas no vistas, frente al 96 % de pocketCA-4B, con el 94 % de los pasos intermedios correctos.

Con 4B parámetros y licencia Apache 2.0, el modelo está pensado para ejecutarse en hardware modesto, de modo que los datos salariales no abandonen el dispositivo o la empresa. El contexto y la arquitectura heredados son los del modelo base Qwen3.5-4B, no detallados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B (transformer) con adaptador LoRA; arquitectura interna del base no disponible |
| Parámetros totales | 4B (según nombre del modelo y base declarado; recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Inglés (en) e hindi (hi); el autor menciona entrada en Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 18,9 GB) |

## Arquitectura y entrenamiento

pocketCA-4B es un adaptador LoRA sobre Qwen/Qwen3.5-4B, orientado a generación de texto con capacidad image-text-to-text heredada del base. No se dispone de detalles sobre la arquitectura interna del modelo base (número de capas, atención, ventana de contexto) en la información proporcionada.

El entrenamiento se realizó con Adaption AutoScientist sobre el conjunto pocketCA-Instruct. La innovación metodológica clave es el formato "working-first": el modelo expone primero el cálculo paso a paso, con la regla nombrada en cada línea, y después la respuesta. Según las ablaciones del autor, entrenar con respuesta primero reducía la tasa de acierto final al 5 % aproximadamente, mientras que el formato working-first supera el 90 % con el mismo contenido. Los datos se generan con un motor de reglas probado, no con un LLM, y el autor reporta un rango de 90,2–95,1 % de win rate frente al base en 9 ejecuciones (mejor resultado 95,1 %; 93,3 % en la ejecución publicada).

## Capacidades

- Cálculo de nómina y fiscalidad del asalariado indio bajo el Income-tax Act 2025 y los cuatro Labour Codes (reglas a 17 de diciembre de 2026, ejercicio 2026-27).
- Cambio de empleo a mitad de año: combinación de dos salarios, deducción estándar de ₹75.000 aplicada una sola vez, rebaja de ₹12 lakh, impuesto por tramos, marginal relief, cess y cálculo de TDS mensual del nuevo empleador.
- Liquidación final al cesar: gratificación (5 años si indefinido, 1 año si temporal, redondeo de seis meses, regla del 50 % del salario del Labour Code, tope de ₹20 lakh), vacaciones no disfrutadas, recuperación de preaviso, deducción del 50 %, retrenchment, bonificación estatutaria, plazos de F&F, TDS por retirada de EPF y cláusulas de devolución de bonificaciones de incorporación.
- Gestión explícita de datos faltantes: cuando un dato cambia el resultado (régimen, TDS previo, tipo de contrato, jornada semanal, condición de trabajador), el modelo lo nombra, da la cifra para cada posibilidad y no inventa.
- Entrada tolerante a formatos reales: mensajes de WhatsApp, Hinglish, correos de RRHH, texto pegado de nóminas o Form 16/130.
- Formato de respuesta estructurado: pasos de cálculo, respuesta en negrita con formato numérico indio, tabla resumen, avisos sobre trampas o errores en las cifras del usuario, datos faltantes y acciones siguientes.
- Soporte multilingüe inglés-hindi.
- No se documenta tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Aplicaciones de declaración de la renta: el modelo genera el desglose paso a paso del cálculo de impuesto para el ejercicio 2026-27, útil como segunda opinión antes de presentar la declaración y para explicar al usuario por qué debe una cantidad concreta.
- Comparación de ofertas de trabajo por salario neto: dado un CTC y un salario actual, calcula el neto en mano tras deducciones, TDS y régimen, permitiendo comparar ofertas con criterios reales en lugar de CTC bruto.
- RRHH y software de nómina: primera pasada de triaje para liquidaciones finales, cálculo de gratificación cerca del umbral de 5 años y verificación de retenciones mensuales.
- Bot de WhatsApp para empleados: el modelo acepta entradas en Hinglish y formato conversacional, responde con el cálculo y las acciones a seguir, y puede desplegarse en hardware modesto para mantener los datos salariales en el dispositivo.
- Gestión de cambio de empleo a mitad de año: combina los ingresos de dos empleadores, aplica la deducción estándar una sola vez y determina el saldo a pagar o la devolución, incluyendo la declaración del empleador anterior (Form 12B, ahora Form 122).
- Asesoría fiscal de primera línea en despachos de CA: filtrado de consultas recurrentes (retirada frente a transferencia de EPF, bonificaciones cerca de ₹12 lakh, recuperación de preaviso) antes de la revisión humana.
- Verificación de nóminas y Form 16/130: el modelo detecta errores en las cifras aportadas por el usuario y los marca como avisos, útil para auditoría interna de RRHH.

## Benchmarks y rendimiento

| Métrica | Base Qwen3.5-4B | pocketCA-4B |
|---|---|---|
| Win rate vs base en tarea AutoScientist (juez Gemini 3.1 Pro, 200 prompts retenidos) | 7 % | 93,3 % (mejor ejecución 95,1 %; rango 90,2–95,1 % en 9 ejecuciones) |
| Respuesta final correcta en 550 preguntas no vistas (evaluación por código) | 1 % | 96 % (IC 95 %: 94–97 %) |
| Todos los números del desarrollo correctos (evaluación por código) | 0 % | 94 % |
| Win rate en dominio "Personal Finance" (gráfico oficial de Adaption) | 100 % | 0 % |

El autor señala que el modelo está optimizado para cálculo y que su rendimiento en preguntas generales de finanzas personales es inferior al del base, porque el entrenamiento se centró en precisión de cálculo frente a respuestas generales.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El autor indica únicamente que "a 4B se ejecuta en hardware modesto" y que los datos salariales pueden permanecer en el dispositivo.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño de 4B sugiere que podría caber en GPU de consumo, pero no hay datos de VRAM ni cuantizaciones publicadas.
- Opciones de despliegue: la librería declarada es transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El repositorio incluye una demo en vídeo y un enlace a un chat en vivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketCA-4B | 4B (LoRA sobre Qwen3.5-4B) | No disponible | Nómina y fiscalidad india, cálculo working-first | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo generalista base | No disponible en la información | Hugging Face |
| Modelos generalistas de 4B (p. ej. familia Llama/Qwen) | 4B | Variable | Propósito general | Variable | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La única comparación cuantitativa disponible es frente al propio modelo base Qwen3.5-4B, reflejada en la sección de benchmarks.

## Limitaciones y advertencias

- No es asesoramiento fiscal ni legal: el propio autor lo declara explícitamente. Las reglas reflejan el estado a 17 de diciembre de 2026 (ejercicio 2026-27, Income-tax Act 2025 y cuatro Labour Codes); las normas estatales y los contratos individuales pueden diferir.
- Riesgo de alucinación en datos faltantes: aunque el modelo está entrenado para pedir los datos que faltan, no hay garantía de que siempre lo haga en entradas ambiguas.
- Sesgo de dominio: el modelo está optimizado para cálculo y su rendimiento en preguntas generales de finanzas personales es inferior al del base (0 % frente a 100 % en el win rate del dominio "Personal Finance" del gráfico oficial).
- Alcance geográfico y lingüístico limitado: India, inglés e hindi/Hinglish; no cubre otros países ni otros idiomas.
- Contexto: no se ha publicado la longitud de contexto del modelo base, lo que impide garantizar el manejo de documentos largos (nóminas extensas, Form 16 completos).
- Cuantizaciones: no hay versiones GGUF ni AWQ publicadas, lo que limita el despliegue en entornos sin GPU o con VRAM reducida.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Repositorio de 18,9 GB: el tamaño es notablemente superior al esperado para un adaptador LoRA de 4B, lo que sugiere que el repositorio puede incluir pesos completos o artefactos adicionales; conviene verificar antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TinySnowy/pocketCA-4B
- Código: https://github.com/TinySnowy/pocketCA
- Dataset: https://huggingface.co/datasets/TinySnowy/pocketCA-Instruct
- Vídeo de recorrido de la solución: https://youtu.be/1_G7MMd2UUc
- Demo en vivo del chat: https://youtu.be/RjR39Ke4Lfk
- Demo en vídeo (repositorio): https://huggingface.co/TinySnowy/pocketCA-4B/resolve/main/demo/pocketCA-demo.mp4
