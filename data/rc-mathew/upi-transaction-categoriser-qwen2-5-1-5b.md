# rc-mathew/upi-transaction-categoriser-qwen2.5-1.5b

## Resumen

UPI transaction categoriser es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct desarrollado por rc-mathew, orientado a una tarea muy concreta: convertir una linea de extracto bancario o de una transferencia UPI india en campos estructurados JSON. El modelo recibe una narracion de transaccion y su direccion (debito o credito) y devuelve la categoria de gasto, el nombre del comercio, el canal de pago y si la operacion es persona-a-comercio (P2M) o persona-a-persona (P2P). Resuelve el problema tipico de la normalizacion de extractos bancarios, donde las narrativas son cadenas cripticas y heterogeneas entre entidades.

Se trata de un modelo transformer denso de 1.543.714.304 parametros (1.5B), derivado de Qwen2.5-1.5B-Instruct mediante QLoRA de 4 bits con Unsloth y TRL, entrenado en una sola GPU T4 de Kaggle durante unos 35 minutos. La longitud de contexto heredada del modelo base es de 32.768 tokens, aunque el caso de uso real opera con prompts de dos lineas. Se distribuye principalmente como un GGUF cuantizado Q4_K_M de 986 MB, pensado para ejecutarse en CPU de portatil sin enviar datos a la nube.

Su relevancia actual radica en la combinacion de coste cero de inferencia, privacidad de los datos financieros y un rendimiento cercano a un LLM alojado en la tarea especifica. Con un macro-F1 de 0.92 en categoria y una validez de JSON del 99,5%, se posiciona como alternativa local a APIs comerciales para el preprocesado de transacciones en procesos de underwriting de flujo de caja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), ajuste QLoRA |
| Parametros totales | 1.543.714.304 (1.5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (GGUF); base entrenada en 4 bits; adaptadores LoRA en precision superior |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (upi-categoriser-q4_k_m.gguf, 986 MB) y safetensors del modelo base |
| Parametros entrenables | 18.5M (1.2% del total), LoRA rank 16, alpha 32 |
| Tamano del repositorio | 1.0 GB |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion causal estandar y RoPE, sin mecanismos MoE ni hibridos. Sobre esa base se aplica un ajuste QLoRA: el modelo base se cuantiza a 4 bits y se entrenan adaptadores de bajo rango sobre todas las proyecciones de atencion y MLP. La configuracion es LoRA rank 16, alpha 32, learning rate 2e-4 con schedule coseno, una epoca, batch de 32 y calculo de la perdida unicamente sobre la respuesta JSON, no sobre el prompt. El entrenamiento se ejecuto en una unica GPU T4 de Kaggle en aproximadamente 35 minutos con Unsloth y TRL.

Los datos de entrenamiento son 22.800 narraciones sinteticas (con 1.200 reservadas para validacion) distribuidas en siete layouts bancarios, equilibradas por categoria e incluyendo un 35% de comercios locales inventados para que el modelo aprenda a copiar nombres no vistos. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida. El autor reporta que no observo olvido catastrofico en tres preguntas no relacionadas antes y despues del entrenamiento. El conjunto de datos es rc-mathew/upi-transaction-narrations-synthetic.

## Capacidades

- Extraccion de campos estructurados: genera JSON con categoria, merchant, channel y upi_type a partir de una narracion y una direccion.
- Clasificacion en 20 categorias disenadas para underwriting de flujo de caja (salario, EMIs, pagos de tarjeta, alquiler, seguros, cargos por rebote, etc.).
- Identificacion de canal de pago: UPI, NEFT, IMPS, RTGS, NACH, CARD, ATM, CHEQUE, INTERNAL u OTHER.
- Distincion P2M frente a P2P en operaciones UPI.
- Extraccion de nombre de comercio con valor null para personas, efectivo y entradas bancarias.
- Generacion de JSON con validez del 99,5% en el conjunto de prueba (1 fallo de esquema en 217 filas).
- Capacidad de copiar nombres de comercio no vistos en entrenamiento (macro-F1 de 0.85 en comercios no vistos).
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito; es un modelo de tarea unica.
- Capacidades multilingues limitadas al ingles; no se ha entrenado para castellano ni otras lenguas.

## Casos de uso

- Normalizacion de extractos bancarios para underwriting: el modelo convierte cada linea de un extracto en campos estructurados que alimentan un motor de scoring de flujo de caja, separando gastos recurrentes (EMIs, alquiler, seguros) del gasto discrecional. Es adecuado porque las 20 categorias estan disenadas exactamente para ese proposito.
- Procesamiento por lotes en local sin salida de datos: al ejecutarse en CPU de portatil con 986 MB de GGUF, permite categorizar miles de transacciones en una maquina sin conexion, cumpliendo requisitos de privacidad financiera. Los 3,7 s por transaccion encajan en trabajos batch nocturnos.
- Enriquecimiento de datos para conciliacion contable: la extraccion de canal y de upi_type permite agrupar y conciliar movimientos por tipo de rail de pago (UPI frente a NEFT, IMPS, RTGS) en un ERP o herramienta de tesoreria.
- Deteccion de cargos por rebote e impagos: al mantener bounce charges como categoria separada, el modelo facilita la identificacion de senales de riesgo crediticio en el historial de un solicitante.
- Preprocesado para modelos de riesgo: la salida JSON valida (99,5%) sirve como capa de feature engineering previa a un modelo de scoring, reduciendo el trabajo manual de etiquetado de narrativas cripticas.
- Prototipado rapido en fintech: con un `Modelfile` de Ollama y un prompt fijo de dos lineas, un equipo puede desplegar un categorizador funcional en minutos para validar un producto antes de invertir en infraestructura.
- Separacion de transferencias P2P y P2M en analitica de comercio: la distincion permite analizar patrones de gasto con comercios frente a transferencias entre particulares, util para estudios de comportamiento de pago.

## Benchmarks y rendimiento

Resultados sobre un conjunto de prueba etiquetado a mano de 217 filas, nunca sobre datos sinteticos. Comparacion con TF-IDF + regresion logistica y con Gemini 3.5 Flash-Lite en modo 8-shot.

| Metrica | TF-IDF + LR | Gemini 3.5 Flash-Lite (8-shot) | Este modelo, 4-bit en CPU |
|---|---|---|---|
| Macro-F1 de categoria (IC 95%) | 0.87 (0.82-0.91) | 0.95 (0.92-0.97) | 0.92 (0.88-0.95) |
| Layouts bancarios reales (35 filas), correctas | 30 | 25 | 29 |
| Macro-F1 en comercios no vistos en entrenamiento | 0.71 | 0.96 | 0.85 |
| Nombre de comercio, coincidencia exacta / laxa | 0.65 / 0.65 | 0.87 / 0.93 | 0.78 / 0.87 |
| Validez de JSON | 1.00 | 1.00 | 0.995 |
| Latencia mediana por transaccion | 0.2 ms | 1.4 s (API) | 3.7 s (CPU de portatil de 8 GB) |
| Los datos salen de la maquina | no | si | no |

El autor advierte que la porcion de layouts reales es de solo 35 filas, por lo que las diferencias de unas pocas filas son senales, no rankings probados.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 986 MB en disco y requiere aproximadamente 1,5-2 GB de RAM en CPU; en GPU, unos 2 GB de VRAM con la misma cuantizacion.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) para inferencia comoda; el modelo base en 4 bits tambien cabe en T4 y A100 sin problema, aunque el caso de uso declarado es CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU de portatil con 8 GB de RAM.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido), llama.cpp con el GGUF, y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI, aunque el autor no lo documenta.
- Latencia y throughput estimados: 3,7 s por transaccion en CPU de portatil de 8 GB (mediana). Adecuado para trabajos batch, no para uso en tiempo real. No se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Macro-F1 categoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UPI categoriser (este) | 1.5B (QLoRA) | 32.768 | Tarea unica, local, CPU | 0.92 | Apache 2.0 | GGUF en HF |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 | Proposito general | no disponible para esta tarea | Apache 2.0 | HF |
| Gemini 3.5 Flash-Lite (8-shot) | no disponible | no disponible | API comercial | 0.95 | propietaria | API |
| TF-IDF + regresion logistica | no aplica | no aplica | Clasificador clasico | 0.87 | no aplica | codigo propio |

La comparacion con el modelo base no es directa porque Qwen2.5-1.5B-Instruct no se ha evaluado en este conjunto de prueba; el valor del ajuste esta en la especializacion y en el formato JSON fiable. Frente a la API comercial, el modelo local pierde 3 puntos de macro-F1 pero gana en privacidad, coste cero y funcionamiento offline.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos; los layouts bancarios distintos del Federal Bank son aproximaciones y pueden degradar el rendimiento.
- La mayoria de las filas de prueba fueron redactadas, no copiadas de extractos reales; solo 35 filas corresponden a layouts reales.
- Confunde o categoriza mal algunos comercios que nunca vio; el macro-F1 en comercios no vistos cae a 0.85 frente al 0.96 de Gemini.
- El modelo cuantizado a 4 bits produce ocasionalmente un valor fuera del esquema (1 de 217 casos), por lo que es obligatorio validar la salida JSON antes de usarla.
- Latencia de 3,7 s por transaccion en CPU: valido para procesos batch, no para uso interactivo o en tiempo real.
- Solo soporta ingles; no se ha evaluado en castellano ni en otras lenguas.
- El autor lo describe explicitamente como un proyecto de portafolio, no como una herramienta de decision crediticia en produccion.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantias ni soporte del autor.
- No se han documentado sesgos especificos mas alla de la cobertura limitada de layouts bancarios y de la naturaleza sintetica de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rc-mathew/upi-transaction-categoriser-qwen2.5-1.5b
- Repositorio de codigo, generador de datos y evaluacion: https://github.com/rc-mathew/upi-transaction-categoriser-qlora
- Dataset sintetico: https://huggingface.co/datasets/rc-mathew/upi-transaction-narrations-synthetic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Demo en video: https://raw.githubusercontent.com/rc-mathew/upi-transaction-categoriser-qlora/main/docs/demo.gif
