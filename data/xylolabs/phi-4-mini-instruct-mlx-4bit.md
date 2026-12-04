# Xylolabs/Phi-4-mini-instruct-MLX-4bit

## Resumen

Phi-4-mini-instruct-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple Silicon. El modelo base es un transformer denso de aproximadamente 3.836 millones de parametros, disenado por Microsoft para tareas de generacion de texto, razonamiento y conversacion con una ventana de contexto de 32K tokens. Esta version cuantizada reduce el peso del repositorio a unos 2.6 GB, lo que permite ejecutar el modelo en equipos Mac con memoria unificada de 16 GB o superior.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en hardware Apple, sin necesidad de GPUs dedicadas, manteniendo una calidad de salida cercana a la referencia BF16. Segun la model card, la cuantizacion 4-bit emplea calibracion Hessian OBS con precision mixta (4, 6 y 8 bits) y grupos de cuantizacion de tamano 64, con normas, escalas y sesgos en BF16. El resultado es una divergencia KL media de 0.106258 frente a la referencia BF16 en WikiText-2, con una tasa de acuerdo top-1 del 83.59%.

El modelo hereda la licencia MIT del modelo base, lo que facilita su uso comercial y su integracion en productos. Esta pensado para desarrolladores que trabajan en el ecosistema Apple y necesitan un modelo pequeno, rapido y con contexto largo para tareas de asistencia, generacion de codigo o procesamiento de documentos, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4, tag `phi3` en Hugging Face) |
| Parametros totales | 3.836.021.760 (aproximadamente 3.84 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit con precision mixta (4/6/8 bits), calibracion Hessian OBS, grupos de tamano 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-mini-instruct es un transformer denso de la familia Phi, con aproximadamente 3.84 mil millones de parametros y una ventana de contexto de 32K tokens. La model card de esta version cuantizada no detalla la composicion del dataset de entrenamiento original, el numero de tokens utilizados ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui. La arquitectura se identifica en Hugging Face con el tag `phi3`, lo que indica compatibilidad con la familia de configuraciones Phi-3/Phi-4.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. Xylolabs aplica calibracion Hessian OBS (Optimal Brain Surgeon) con precision mixta: asigna 4, 6 u 8 bits por capa o grupo segun su sensibilidad, mantiene normas, escalas y sesgos en BF16 y usa grupos de cuantizacion de tamano 64. La model card reporta metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0.106258 y acuerdo top-1 del 83.59% en WikiText-2, y 0.139254 y 81.32% respectivamente en prosa reservada (held-out). El modelo se publica junto a una variante de 8 bits (4.08 GB) para comparacion.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte para instrucciones y formato de chat.
- Razonamiento de nivel medio y resolucion de problemas paso a paso, heredado del modelo base Phi-4-mini-instruct.
- Generacion y explicacion de codigo en lenguajes habituales, aunque sin datos de benchmarks especificos en la informacion disponible.
- Matematicas basicas e intermedias, limitadas por el tamano del modelo.
- Procesamiento de contexto largo de hasta 32K tokens, adecuado para documentos extensos o historiales de conversacion.
- Capacidades multilingues: no disponibles de forma explicita en la model card; se recomienda validar el comportamiento en castellano antes de usarlo en produccion.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Modo thinking o etiquetas think: no confirmado en la informacion proporcionada.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Asistente de escritorio local en macOS: el modelo se ejecuta con `mlx_lm.generate` en equipos Apple Silicon con 16 GB o mas de memoria unificada, lo que permite integrarlo en aplicaciones nativas sin enviar datos a la nube. Es adecuado por su tamano reducido y su licencia MIT.
- Procesamiento de documentos largos: con 32K tokens de contexto, puede resumir contratos, articulos o informes extensos en una sola pasada, algo util para herramientas de productividad en local.
- Generacion de codigo en entornos de desarrollo Apple: puede integrarse en editores o scripts de automatizacion en Mac para autocompletar funciones, explicar fragmentos o generar tests, aprovechando la inferencia local y la baja latencia del formato MLX.
- Chatbot de atencion al cliente en prototipos: permite construir asistentes conversacionales multi-turno con contexto largo para pruebas de concepto, sin coste de API y con control total sobre los datos.
- Educacion y tutoria: puede emplearse como tutor local que explica conceptos, resuelve ejercicios de matematicas o corrige texto, con la ventaja de funcionar sin conexion.
- Investigacion en cuantizacion: sirve como caso de estudio para evaluar el impacto de la cuantizacion 4-bit con calibracion OBS en modelos de ~4B, comparando las metricas KL y top-1 reportadas frente a la variante de 8 bits.
- Automatizacion de tareas de texto en pipelines locales: clasificacion, extraccion de entidades o reescritura de contenido en scripts de macOS, con un consumo de memoria de aproximadamente 2.6 GB de pesos.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 4.08 GB | 2.55 GB |
| WikiText-2 KL (media) | 0.077579 | 0.106258 |
| WikiText-2 top-1 | 86.05% | 83.59% |
| Held-out KL (media) | 0.112911 | 0.139254 |
| Held-out top-1 | 83.14% | 81.32% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en MacBook Air o Mac mini para ejecutar la variante de 4 bits con contexto de 32K.
- Equipos recomendados: MacBook Pro o Mac mini con 24 GB o mas; Mac Studio con 64 GB o mas para margen adicional.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada. No esta pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Peso en disco: aproximadamente 2.6 GB para el repositorio completo.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), libreria MLX de Apple. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no soportan el formato MLX de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Phi-4-mini-instruct-MLX-4bit | 3.84B | 32K | MIT | MLX safetensors 4-bit | Cuantizacion OBS con precision mixta; 2.55 GB |
| microsoft/Phi-4-mini-instruct | 3.84B | 32K | MIT | Safetensors BF16 | Modelo base de referencia; mayor precision, mayor peso |
| Xylolabs/Phi-4-mini-instruct-MLX-8bit | 3.84B | 32K | MIT | MLX safetensors 8-bit | Variante de 8 bits; 4.08 GB, mejor fidelidad KL |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento real frente a otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se recomienda evaluar el comportamiento en dominios sensibles antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de ~4B, especialmente en tareas de conocimiento factual y matematicas complejas.
- La lista de idiomas soportados no esta disponible; el soporte de castellano no esta confirmado y debe validarse empiricamente.
- El modelo esta limitado al ecosistema MLX de Apple Silicon; no es directamente utilizable en GPUs NVIDIA, AMD o en servidores x86 sin herramientas de conversion adicionales.
- La cuantizacion 4-bit introduce una degradacion medible: 83.59% de acuerdo top-1 en WikiText-2 frente a la referencia BF16, lo que puede afectar a tareas que requieren alta fidelidad.
- Aunque la licencia es MIT, conviene revisar los terminos del modelo base microsoft/Phi-4-mini-instruct para confirmar obligaciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria ni informes de uso en produccion.
- No se confirma soporte de tool calling, function calling ni modo thinking; no asumir estas capacidades sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
