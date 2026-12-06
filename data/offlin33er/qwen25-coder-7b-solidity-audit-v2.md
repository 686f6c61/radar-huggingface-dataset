# Offlin33er/qwen25-coder-7b-solidity-audit-v2

## Resumen

Qwen2.5-Coder-7B Solidity Audit Adapter V2 es un adaptador LoRA (QLoRA) sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario Offlin33er. Su proposito es la deteccion y clasificacion de vulnerabilidades en contratos inteligentes escritos en Solidity, devolviendo hallazgos etiquetados dentro de una taxonomia cerrada de ocho clases canonicas: reentrancy, error aritmetico, fallo de control de acceso, error de validacion de entrada, frontrunning/MEV, denegacion de servicio, violacion de logica de negocio y contrato limpio.

La version V2 no cambia el modelo base ni la receta de entrenamiento respecto a V1; el cambio es el reetiquetado del dataset de instrucciones a esas ocho clases canonicas y la reescritura del system prompt para forzar la taxonomia cerrada. El resultado es una mejora sustancial en la coincidencia exacta del tipo de hallazgo (del 30% al 48,5% bajo un criterio mas estricto) a costa de una ligera perdida en deteccion (precision 0,986, recall 0,971).

Es relevante para equipos de seguridad que quieran un primer filtro automatizado sobre codigo Solidity antes de una auditoria humana, integrable en pipelines o en herramientas tipo scanner. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-7B-Instruct) con adaptador LoRA/QLoRA entrenado mediante SFT con TRL |
| Parametros totales | 7B en el modelo base; el adaptador LoRA no declara numero de parametros entrenables en la informacion disponible |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite las cuantizaciones habituales de la familia Qwen2.5 (no confirmado en la model card) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el modelo base es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros especializado en codigo. El entrenamiento usa QLoRA con la libreria TRL (SFT), un epoch sobre el dataset Offlin33er/solidity-audit-instruct-v2, con un total de 139 pasos, aproximadamente 69 minutos en una unica GPU A10G, perdida final de 0,5489 y precision de token de 0,857.

La innovacion principal de V2 es de datos, no de arquitectura: todas las etiquetas de hallazgos se normalizan a ocho clases canonicas y el system prompt se reescribe para exigir esa taxonomia cerrada de forma literal. El split de test preserva exactamente el mismo codigo que V1, lo que permite comparar tasas de forma directa. El dataset contiene aproximadamente 406 filas (16% de los datos vulnerables) con etiquetas mapeadas por defecto a "Business Logic Violation", lo que el autor reconoce como fuente principal de confusion restante.

## Capacidades

- Generacion de texto conversacional orientada a analisis de codigo Solidity.
- Deteccion de vulnerabilidades en contratos inteligentes y clasificacion en ocho clases canonicas cerradas.
- Emision de hallazgos con etiqueta de tipo exacta (no mediante coincidencia parcial de subcadenas).
- Clasificacion de contratos limpios sin vulnerabilidad (clase "Clean").
- Respuesta a un system prompt especifico que define la taxonomia; el modelo fue entrenado con ese prompt literal.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no declaradas en la model card.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Triaje previo a auditoria: pasar contratos Solidity al modelo para obtener una lista inicial de posibles vulnerabilidades clasificadas por tipo, que el auditor humano revisa y prioriza. Adecuado porque reduce el tiempo de lectura inicial y estandariza las etiquetas.
- Integracion en CI/CD: ejecutar el adaptador sobre los contratos de un repositorio en cada pull request para bloquear cambios que introduzcan patrones de reentrancy o control de acceso deficiente, usando la salida estructurada por clases.
- Revision de codigo en editores: desplegar el modelo detras de una extension de IDE que marque lineas sospechosas con la clase canonica correspondiente, aprovechando que el adaptador es ligero (0,2 GB) y se carga sobre un base de 7B.
- Formacion y concienciacion: usar el modelo como ejemplo interactivo en talleres de seguridad para mostrar como se clasifican errores aritmeticos, frontrunning o DoS en contratos reales.
- Generacion de informes preliminares: alimentar un pipeline que convierta los hallazgos del modelo en un borrador de informe con secciones por tipo de vulnerabilidad, que luego se valida manualmente.
- Filtrado de falsos positivos en scanners existentes: combinar la salida de herramientas como Slither con la clasificacion del modelo para asignar una clase canonica a cada alerta y descartar las que el modelo etiqueta como "Clean".
- Analisis de contratos de terceros en procesos de due diligence: revisar rapidamente codigo de contrapartes antes de interactuar con un protocolo, siempre con autorizacion y validacion humana posterior.

## Benchmarks y rendimiento

Evaluacion del autor sobre un conjunto retenido de 100 filas estratificadas, decodificacion greedy, semilla 42, mismo codigo que V1:

| Metrica | Adaptador V1 | Adaptador V2 |
|---|---|---|
| Precision de deteccion | 1,00 | 0,986 |
| Recall de deteccion | 1,00 | 0,971 |
| Tasa de falsos positivos en contratos limpios | 0,00 | 0,033 (1/30) |
| Coincidencia de tipo de hallazgo | 0,30 (criterio laxo por subcadena) | 0,485 (coincidencia exacta canonica) |

El autor senala que V2 falla 2 de 70 filas vulnerables y marca 1 de 30 filas limpias (Business Logic Violation sobre un constructor de token-fee). La coincidencia exacta de tipo se situa en 33 de 68 hallazgos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; el modelo base Qwen2.5-Coder-7B-Instruct debe cargarse aparte.
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 14-16 GB para el modelo base completo.
- VRAM estimada con cuantizacion de 4 bits (por ejemplo, bitsandbytes): aproximadamente 5-6 GB, lo que permite ejecucion en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090.
- GPU recomendadas para produccion: A10G (el autor entreno en una), A100, H100 o L40S para mayor throughput.
- Cabe en GPU de consumo: si, con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores PEFT, transformers con PEFT, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo de 139 pasos tardo unos 69 minutos en una A10G.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B Solidity Audit Adapter V2 | 7B (base) + adaptador LoRA | no disponible | Auditoria Solidity con taxonomia cerrada de 8 clases | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-Coder-7B Solidity Audit Adapter V1 (mismo autor) | 7B (base) + adaptador LoRA | no disponible | Auditoria Solidity con etiquetas menos normalizadas | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B Solidity Audit Adapter V3 (mismo autor) | 7B (base) + adaptador LoRA | no disponible | Auditoria Solidity con resolucion de fallback verificada, F1 de deteccion 0,986 | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (modelo base) | 7B | no disponible en la informacion proporcionada | Generacion de codigo general, sin especializacion en auditoria | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros adaptadores de auditoria Solidity de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No sustituye una auditoria profesional de seguridad; es una herramienta de triaje defensivo.
- La taxonomia cerrada de ocho clases sacrifica granularidad: aproximadamente la mitad de los hallazgos detectados reciben una etiqueta mas gruesa o adyacente.
- Aproximadamente 406 filas del dataset (16% de los datos vulnerables) llevan etiquetas mapeadas por defecto a Business Logic Violation, lo que concentra la confusion restante.
- Tasa de falsos positivos del 3,3% sobre contratos limpios en la evaluacion del autor (1 de 30).
- Riesgo de alucinacion inherente a un modelo de 7B; las etiquetas deben validarse contra el codigo.
- Solo debe usarse sobre contratos para los que se tenga autorizacion explicita de revision.
- El modelo exige el system prompt exacto de la taxonomia V2; usarlo con otro prompt degrada la calidad de la salida.
- Idiomas soportados no declarados; el analisis esta orientado a codigo Solidity, no a documentacion en lenguaje natural.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de los hallazgos.
- La model card incluye promociones de venta de datasets de terceros (Oxford Digital, DataBazaar) que no forman parte del modelo y deben ignorarse como material tecnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit-v2
- Version V1: https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit
- Version V3: https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit-v3
- Dataset de instrucciones V2: https://huggingface.co/datasets/Offlin33er/solidity-audit-instruct-v2
- Demo Solidity Audit Scanner: https://huggingface.co/spaces/Offlin33er/solidity-audit-scanner
- Resultados de evaluacion: https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit-v2/blob/main/eval_results.json
- Dashboard de entrenamiento: https://huggingface.co/spaces/Offlin33er/solidity-audit-sft-qwen25-coder-trackio
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
