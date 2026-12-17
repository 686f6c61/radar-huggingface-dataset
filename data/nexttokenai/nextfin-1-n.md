# NextTokenAI/NextFin-1-N

## Resumen

NextFin-1-N es un modelo de lenguaje especializado en investigación financiera, desarrollado por NextTokenAI. Se trata de un ajuste fino (post-entrenamiento) del modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, una arquitectura MoE (Mixture of Experts) de 30.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. El modelo está diseñado para localizar documentos financieros (como presentaciones ante la SEC), reconciliar cifras entre periodos y definiciones contables, y ejecutar cálculos multi-paso hasta llegar a una respuesta final.

Su relevancia radica en que aborda una tarea concreta y exigente —el análisis financiero asistido por agentes— donde los modelos generalistas suelen fallar al mezclar definiciones contables o al no citar correctamente las fuentes. NextFin-1-N se entrena explícitamente como agente, con soporte para herramientas de búsqueda web, búsqueda de filings, descarga de páginas y ejecución de Python. El modelo se publica bajo la licencia OpenMDW 1.1, la misma que el modelo base, y los pesos en bf16 ocupan 66 GB, lo que permite su despliegue en una única GPU de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (MoE, transformer híbrido con capas Mamba/SSM) |
| Parametros totales | 32.913.266.240 (~32,9B) |
| Parametros activos | ~3B (30B-A3B MoE) |
| Longitud de contexto | 131.072 tokens (según comando de vLLM de la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se indican cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

NextFin-1-N parte del modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, un modelo de arquitectura Nemotron H con mezcla de expertos (MoE) de 30B parámetros totales y ~3B activos. La arquitectura Nemotron H combina capas de atención con capas de tipo Mamba (SSM), lo que se refleja en los parámetros de despliegue recomendados (`--mamba-backend flashinfer --mamba-ssm-cache-dtype float16`). El modelo está entrenado para operar como agente con modo de razonamiento activado ("thinking on") y un límite recomendado de hasta 16.000 tokens por turno.

El post-entrenamiento se orienta a investigación financiera: localizar filings correctos, reconciliar cifras entre periodos y definiciones, y resolver cálculos multi-paso. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas como RLHF o DPO. El modelo se distribuye con soporte para tool calling y parsers específicos (`--reasoning-parser nemotron_v3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`), lo que indica que el entrenamiento incluyó uso de herramientas y razonamiento estructurado.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento activado (etiquetas think).
- Uso de herramientas (tool calling / function calling) con parsers compatibles en vLLM.
- Comportamiento de agente: planificación y ejecución de tareas multi-paso orientadas a investigación financiera.
- Localización y consulta de documentos financieros (filings SEC) cuando se le proporcionan herramientas de búsqueda y descarga.
- Reconciliación de cifras entre periodos y definiciones contables.
- Ejecución de cálculos financieros mediante herramientas de Python.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación financiera asistida por agente: el modelo puede recibir una consulta sobre una empresa cotizada, planificar la búsqueda de sus filings en la SEC, descargar las páginas relevantes y reconciliar cifras entre ejercicios. Es adecuado porque está entrenado específicamente para ese flujo y para trabajar con herramientas externas.
- Análisis comparativo entre periodos: dado un conjunto de estados financieros, el modelo identifica discrepancias entre definiciones contables (por ejemplo, EBITDA reportado frente a ajustado) y produce una síntesis con las cifras reconciliadas. Su contexto de 131.072 tokens permite cargar varios documentos extensos en una misma sesión.
- Automatización de informes de seguimiento: integrado en un pipeline que alimenta filings recientes, el modelo genera borradores de resúmenes trimestrales con cálculos de variación interanual usando Python como herramienta.
- Asistente de análisis para equipos de renta variable: el modelo actúa como copiloto que responde preguntas sobre cuentas de resultados y balances, citando las fuentes consultadas mediante las herramientas de búsqueda de filings.
- Extracción y normalización de métricas financieras: a partir de tablas y notas de filings, el modelo extrae magnitudes y las normaliza a una estructura común, apoyándose en cálculos multi-paso para ajustes y conversiones.
- Evaluación de riesgo y due diligence documental: el modelo revisa secciones de riesgo y notas contables de varios documentos y resume los puntos relevantes, con la ventaja de su ventana de contexto amplia para documentos largos.
- Formación y prototipado de agentes financieros: sirve como base para construir agentes que combinen búsqueda web, búsqueda de filings, descarga de páginas y Python, gracias a su soporte nativo de tool calling y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `nexttoken.co/research/nextfin-1` para los resultados completos de entrenamiento y evaluación, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan 66 GB, por lo que se necesita una GPU de 80 GB para cargar el modelo completo sin cuantizar.
- GPU recomendadas: una única GPU de 80 GB (A100 80GB, H100 80GB) según la model card ("fit on one 80 GB GPU").
- Cabe en GPU de consumo: no en bf16. No se han publicado versiones cuantizadas oficiales (GGUF, AWQ, GPTQ) en la información disponible, por lo que no se puede confirmar su viabilidad en RTX 4090 (24 GB) u otras GPU de consumo sin cuantización adicional.
- Opciones de despliegue: vLLM, con los parámetros recomendados `--max-model-len 131072 --mamba-backend flashinfer --mamba-ssm-cache-dtype float16 --reasoning-parser nemotron_v3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`. No se mencionan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Configuración de muestreo recomendada: temperatura 1.0, hasta 16.000 tokens por turno, con el modo de razonamiento activado.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NextFin-1-N | Nemotron 3.5 Lightning | 30B-A3B MoE | 131.072 | OpenMDW 1.1 | Hugging Face (NextTokenAI/NextFin-1-N) |
| NextFin-1-I | Inkling 2 Mini | 26B-A3.5B MoE | no disponible | no disponible | Hugging Face (NextTokenAI/NextFin-1-I) |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16 | — | 30B-A3B MoE | no disponible | OpenMDW 1.1 | Hugging Face (nvidia) |

NextFin-1-I es el otro modelo de la familia NextFin-1, con base Inkling 2 Mini y 26B-A3.5B MoE; no se dispone de más datos comparativos en la información proporcionada. El modelo base Nemotron-3.5-Lightning comparte arquitectura y licencia, pero no está especializado en investigación financiera ni entrenado como agente con herramientas financieras.

## Limitaciones y advertencias

- Riesgo de alucinación: la propia model card advierte de que las salidas pueden ser incorrectas y que las cifras deben verificarse contra los filings originales.
- Dependencia de herramientas: sin herramientas de búsqueda de filings, el modelo no tiene acceso a documentos financieros y sus cifras no deben utilizarse.
- No es asesoramiento financiero: nada de lo que produce el modelo constituye recomendación de inversión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se especifica cobertura multilingüe.
- Restricciones de licencia: OpenMDW 1.1; deben revisarse los términos del archivo LICENSE para uso comercial y redistribución.
- Requisitos de despliegue: necesita una GPU de 80 GB en bf16; no hay cuantizaciones oficiales publicadas.
- Fecha de la tarea: el modelo espera que se indique la fecha de la tarea en el system prompt, lo que es un requisito operativo a tener en cuenta en producción.
- Recomendación de muestreo: temperatura 1.0 y hasta 16.000 tokens por turno con razonamiento activado; desviarse de esta configuración puede degradar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/NextTokenAI/NextFin-1-N
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Modelo hermano NextFin-1-I: https://huggingface.co/NextTokenAI/NextFin-1-I
- Informe de investigación y evaluación: https://nexttoken.co/research/nextfin-1
