# oamna/money-book-350m

## Resumen

Money Book assistant es un ajuste fino (fine-tune) del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario oamna para funcionar como asistente local dentro de la aplicacion Money Book, una app de gestion de finanzas personales. El modelo esta especializado en registrar gastos, ingresos, transferencias, prestamos y devoluciones a traves de las herramientas (tools) propias de la aplicacion, en ingles y roman urdu.

Se distribuye unicamente como archivo GGUF con cuantizacion Q4_K_M, pensado para ejecutarse en el dispositivo mediante llama.cpp o wllama. Con 354.483.968 parametros y un tamano de repositorio de 0,2 GB, el objetivo es ofrecer inferencia local sin conexion en moviles o equipos de bajos recursos.

La relevancia de este modelo es acotada: no es un modelo de proposito general, sino un componente de producto entrenado contra un system prompt y un conjunto de herramientas concretos. Su interes tecnico radica en el salto de precision reportado en casos reservados (77,6 % frente al 13,5 % del modelo base) sobre una tarea de function calling muy delimitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles y roman urdu |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (money-book-350m-v2.q4.gguf) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM2.5-350M ni los datos exactos de entrenamiento del ajuste fino. Se sabe que el fine-tune se ha realizado sobre el modelo base de LiquidAI y que esta orientado a un system prompt y un conjunto de herramientas especificos de la aplicacion Money Book.

El entrenamiento se evalua mediante casos reservados (held-out cases): el modelo ajustado supera el 77,6 % de casos frente al 13,5 % del modelo base, lo que indica una especializacion intensa en la tarea de invocar correctamente las herramientas de registro financiero. No se especifica si se emplearon tecnicas de RLHF, DPO ni el volumen de datos de entrenamiento.

## Capacidades

- Generacion de texto conversacional orientada a la gestion de finanzas personales.
- Invocacion de herramientas (tool calling) para registrar gastos, ingresos, transferencias, prestamos y devoluciones.
- Razonamiento multi-paso limitado al flujo de la aplicacion (identificar la operacion, extraer importes y entidades, invocar la tool).
- Soporte bilingue: ingles y roman urdu.
- Ejecucion en dispositivo (on-device) mediante llama.cpp o wllama.
- No esta disenado como modelo de chat general: su comportamiento depende del system prompt y las tools de Money Book.

## Casos de uso

- Registro de gastos por voz o texto en la app: el modelo interpreta una frase como "gaste 500 en comida" y genera la llamada a la herramienta de gasto con el importe y la categoria.
- Registro de ingresos: extrae el importe y la fuente de una frase del usuario y construye la llamada correspondiente a la tool de ingresos.
- Transferencias entre cuentas: identifica cuenta origen, cuenta destino e importe, y emite la invocacion de transferencia.
- Gestion de prestamos y devoluciones: distingue entre prestar y devolver, y rellena los parametros de la herramienta adecuada.
- Asistente financiero local sin conexion: al ejecutarse como GGUF Q4_K_M en llama.cpp o wllama, permite uso offline en moviles y equipos de bajos recursos.
- Soporte en roman urdu: atiende a usuarios que escriben en roman urdu, idioma poco cubierto por asistentes financieros comerciales.
- Integracion embebida en la app: al ocupar 0,2 GB, puede empaquetarse dentro de la aplicacion sin depender de servidores externos.

## Benchmarks y rendimiento

| Metrica | money-book-350m-v2.q4.gguf | Modelo base (stock) |
|---|---|---|
| Casos reservados superados | 77,6 % | 13,5 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el archivo Q4_K_M (repositorio de 0,2 GB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es mas que suficiente.
- Dispositivos moviles: viable gracias al formato GGUF y a los 354 M de parametros.
- Opciones de despliegue: llama.cpp y wllama (segun la model card); otros runners compatibles con GGUF no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| money-book-350m | 354 M | no disponible | lfm1.0 | GGUF Q4_K_M | Fine-tune especializado en tools de Money Book |
| LiquidAI/LFM2.5-350M (base) | 350 M | no disponible | lfm1.0 | no disponible | Modelo base; 13,5 % en los casos reservados de la app |
| Otros fine-tunes de 350 M para function calling | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

No se dispone de informacion sobre alternativas equivalentes de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: esta entrenado para el system prompt y las herramientas de Money Book, por lo que su comportamiento fuera de ese contexto sera deficiente.
- Riesgo de alucinacion en importes, entidades o llamadas a herramientas cuando la entrada es ambigua; conviene validar los parametros antes de ejecutar operaciones financieras.
- Cobertura linguistica limitada a ingles y roman urdu; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia lfm1.0: es necesario revisar las condiciones del modelo base de LiquidAI para uso comercial y redistribucion.
- Solo se distribuye en GGUF Q4_K_M; no hay pesos en safetensors ni otras cuantizaciones publicadas.
- Sin datos publicados sobre sesgos, contexto maximo ni robustez frente a entradas adversarias.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oamna/money-book-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
