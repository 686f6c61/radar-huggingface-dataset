# TinySnowy/pocketCA-4B

## Resumen

pocketCA-4B es un modelo de lenguaje de 4.000 millones de parametros, derivado de Qwen/Qwen3.5-4B mediante un adaptador LoRA, especializado en nomina y fiscalidad para asalariados de India. Lo desarrolla TinySnowy dentro del Adaption Adaptive Intelligence Challenge, empleando la herramienta AutoScientist de Adaption para el entrenamiento. Resuelve un problema concreto y de alto impacto economico: calcular retenciones (TDS), liquidaciones finales, gratificaciones (gratuity), comparativas de ofertas y cambios de empleo a mitad de ejercicio fiscal, donde los errores cuestan dinero real.

Su relevancia radica en el enfoque de "mostrar el trabajo antes de la respuesta": el modelo desglosa cada regla aplicada paso a paso y pide los datos que faltan en lugar de inventarlos. Con 4B de parametros y licencia Apache 2.0, puede ejecutarse en hardware modesto, lo que permite procesar datos salariales sin salir del dispositivo o de la infraestructura corporativa. La model card reporta un 96% de respuestas finales correctas sobre 550 preguntas no vistas, frente al 1% del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B con adaptador LoRA (pipeline image-text-to-text) |
| Parametros totales | 4B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | Ingles (en) e hindi (hi); admite Hinglish en la practica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de 4B de parametros, y se adapta mediante LoRA para la tarea de nomina y fiscalidad india. El entrenamiento se realizo con AutoScientist de Adaption, un sistema de entrenamiento y evaluacion automatico. Los datos de entrenamiento provienen de un motor de reglas probado, no de un LLM generador, lo que garantiza que cada cifra del dataset sea verificable. El dataset asociado es pocketCA-Instruct, publicado en Hugging Face.

Una innovacion destacable es el formato de respuesta "working-first": el modelo expone primero el calculo linea a linea y despues el resultado. Segun las ablaciones de la model card, entrenar con la respuesta primero producia solo un 5% de respuestas finales correctas, mientras que el formato working-first superaba el 90% con el mismo contenido. Ademas, se eliminaron las citas literales a secciones y formularios de la Income-tax Act 2025 porque el juez automatico (Gemini 3.1 Pro, anterior a esa ley) las marcaba como alucinaciones; sin citas, la puntuacion replicada del juez subio del 72,5% al 87,5% sin cambiar las cifras. El modelo debe ejecutarse con el modo de razonamiento desactivado (`enable_thinking=False`); con thinking activado vuelve a divagar como el modelo base.

## Capacidades

- Calculo fiscal y de nomina para asalariados indios: TDS, deduccion estandar de ₹75.000, rebaja de ₹12 lakh, recargo marginal, cess, regimen antiguo frente a nuevo.
- Cambio de empleo a mitad de ejercicio: combinacion de salarios de dos empleadores, Form 12B (ahora Form 122), TDS mensual del nuevo empleador y balance o devolucion.
- Liquidacion final (F&F): gratificacion (regla de 5 anos para fijos, 1 ano para contrato temporal, redondeo de seis meses, regla del 50% del Labour Code, tope de ₹20 lakh), pago de vacaciones, reclamaciones por preaviso corto, tope de deduccion del 50%, despido, bonificacion estatutaria y plazos.
- EPF: retirada frente a transferencia, TDS sobre retiradas, clausulas de devolucion de bonos de incorporacion.
- Comparativa de ofertas por salario neto en mano, no por CTC.
- Formato de respuesta estructurado: trabajo paso a paso, respuesta en negrita con formato numerico indio, tabla corta, alertas de trampas, datos faltantes y siguientes acciones.
- Peticion explicita de datos faltantes cuando una variable cambia el resultado (regimen, TDS previo, tipo de contrato, jornada, estatus de trabajador).
- Entrada en lenguaje natural informal: mensajes de WhatsApp, Hinglish, correos de RRHH, texto pegado de nominas o Form 16/130.
- Soporte de etiquetas think del modelo base, aunque la model card recomienda desactivarlas.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), sin evaluacion publicada en la model card.

## Casos de uso

- Atencion al cliente en apps de fintech: el modelo responde consultas de asalariados sobre TDS y regimen fiscal con el desglose paso a paso, lo que reduce escalados a agentes humanos y permite auditar el calculo.
- Comparador de ofertas laborales en plataformas de empleo: convierte dos CTC en salario neto en mano aplicando regimen nuevo o antiguo, deducciones y rebajas, para que el candidato compare correctamente.
- Triage de primera pasada en despachos de asesores fiscales (CA firms): clasifica y precalcula casos de cambio de empleo, gratificacion o liquidacion final antes de que los revise un profesional, con el trabajo ya expuesto.
- Bot de WhatsApp para RRHH: interpreta mensajes informales y Hinglish, pide los datos que faltan y devuelve el calculo con alertas sobre trampas como bonos cerca del umbral de ₹12 lakh.
- Software de nomina y RRHH: integrado como capa de explicacion, genera el desglose de liquidaciones finales y retenciones que el empleado puede revisar, reduciendo disputas.
- Procesamiento de nominas y Form 16/130 pegados como texto: extrae los datos relevantes y calcula el balance o devolucion sin enviar informacion salarial a la nube.
- Formacion interna en empresas: responde dudas de empleados sobre gratificacion, EPF y regimen fiscal con ejemplos numericos verificables.

## Benchmarks y rendimiento

| Metrica | Base Qwen3.5-4B | pocketCA-4B |
|---|---|---|
| Tasa de victoria AutoScientist vs base (juez Gemini 3.1 Pro, 200 prompts retenidos) | — | 93,3% (mejor ejecucion: 93,8%; rango 90,2-93,8% en 7 ejecuciones) |
| Respuesta final correcta en 550 preguntas retenidas no vistas (evaluado por codigo) | 1% | 96% (IC 95%: 94-97%) |
| Todos los numeros del desarrollo correctos (evaluado por codigo) | 0% | 94% |
| Tasa de victoria en dominio Adaption ("Personal Finance", grafico oficial) | — | 0% (enfocado a calculo; ver nota de alcance) |
| Puntuacion replicada del juez tras eliminar citas legales | — | 87,5% (antes 72,5%) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de 4B en safetensors (repo de 18,8 GB, probablemente con pesos en precision alta y adaptador), la inferencia en bf16 requiere del orden de 8-10 GB de VRAM; en cuantizacion de 4 bits, aproximadamente 3-4 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPU de consumo como RTX 4090 (24 GB) en bf16 y en RTX 3060/4060 (8-12 GB) con cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion en tarjetas de 8 GB o superiores.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `device_map="auto"` (metodo documentado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI; el formato safetensors y la dependencia de transformers sugieren que las alternativas requieren conversion previa.
- Latencia y throughput: no disponibles.
- Nota: el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketCA-4B | 4B (sin verificar) | No disponible | 96% respuestas correctas en 550 preguntas retenidas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 1% respuestas correctas en el mismo conjunto | No disponible en la informacion | Hugging Face |
| Alternativas especializadas en nomina/fiscalidad india | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es asesoramiento fiscal ni legal; las reglas corresponden al 17 de diciembre de 2026 (ejercicio 2026-27, Income-tax Act 2025 y los cuatro Labour Codes). Las reglas estatales y los contratos individuales pueden diferir.
- El modelo responde todas las preguntas con el formato de calculo working-first, incluidas las generales que no requieren calculo; su uso optimo es donde hay numeros de por medio.
- Anadir filas de dominio general intercambia precision en la tarea por respuestas generales; el autor publica el modelo de calculo, no el generalista.
- La tasa de victoria en el dominio "Personal Finance" del grafico oficial de Adaption es del 0%, por estar enfocado al calculo.
- Riesgo de alucinacion en cifras: aunque el entrenamiento usa un motor de reglas, el modelo puede equivocarse en el 4% de respuestas finales y el 6% de los numeros del desarrollo segun la evaluacion por codigo.
- Debe ejecutarse con thinking desactivado (`enable_thinking=False`); con thinking activado divaga como el modelo base.
- Citas legales deliberadamente ausentes: describe formularios y reglas en palabras, no cita secciones ni numeros de formulario de la ley de 2025.
- Idiomas limitados a ingles e hindi (con Hinglish); no hay soporte documentado de otros idiomas, incluido el castellano.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de "no es asesoramiento fiscal ni legal" debe respetarse en produccion.
- Longitud de contexto no disponible; no se recomienda para conversaciones muy largas sin verificacion previa.
- Repositorio de 18,8 GB: el despliegue requiere espacio en disco y ancho de banda considerables.
- Descargas y likes en cero en el momento de la consulta: modelo recien publicado, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TinySnowy/pocketCA-4B
- Dataset pocketCA-Instruct: https://huggingface.co/datasets/TinySnowy/pocketCA-Instruct
- Codigo en GitHub: https://github.com/TinySnowy/pocketCA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
