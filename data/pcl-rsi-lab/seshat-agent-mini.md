# PCL-RSI-lab/Seshat-agent-mini

## Resumen

Seshat Agent Mini es una variante ligera de Seshat Agent, publicada por PCL-RSI Lab en Hugging Face. Segun su model card, esta construida sobre Qwen3.8-27B y utiliza MetaEvo, un framework de mejora recursiva (Recursive Self-Improvement, RSI) del propio laboratorio. El modelo esta orientado a ingenieria de software, generacion de codigo y razonamiento.

El dato mas llamativo de la model card es la mejora reportada en DeepSWE v1.1: pasa del 31,9 % del modelo base en modo 0-shot al 86,7 % con Seshat Agent Mini, lo que el autor presenta como un incremento de 54,8 puntos porcentuales y aproximadamente 2,72 veces la tasa de exito original. La model card afirma explicitamente que no se han realizado entrenamientos adicionales ni actualizaciones de pesos, por lo que la mejora procederia del framework meta-evolutivo que envuelve al modelo.

La relevancia actual del proyecto radica en su propuesta de aumentar las capacidades agenticas de modelos de 27B sin reentrenar pesos, un planteamiento que, si se confirma de forma independiente, reduciria el coste de obtener agentes de codigo competitivos. La ficha se publica con informacion muy limitada: no hay datos de arquitectura detallados, licencia, idiomas ni pesos descargables, y la model card incluye principalmente una invitacion a una beta privada con acceso por API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base declarado: Qwen3.8-27B) |
| Parametros totales | No disponible (base declarada de 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (no se publican pesos en el repositorio) |

## Arquitectura y entrenamiento

La model card indica que Seshat Agent Mini se construye sobre Qwen3.8-27B y se ejecuta dentro de MetaEvo, un framework de mejora recursiva (RSI). El autor declara que **no hubo entrenamiento adicional ni actualizacion de pesos**: el comportamiento agentico adicional provendria del framework que orquesta al modelo base, no de un ajuste fino.

No se aportan detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos, ni sobre tecnicas de alineacion como RLHF o DPO. Tampoco se describen innovaciones de inferencia como decodificacion especulativa o atencion lineal. La informacion disponible no permite verificar la arquitectura interna del modelo ni la metodologia concreta de MetaEvo.

## Capacidades

- Generacion de texto y razonamiento general, segun la descripcion del proyecto.
- Ingenieria de software autonoma: la tarea principal declarada es la resolucion de tareas de codigo del mundo real.
- Generacion y edicion de codigo en el contexto de tareas agenticas multi-paso.
- Razonamiento iterativo orientado a la resolucion de problemas mediante el bucle de mejora de MetaEvo.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de razonamiento explicito, vision, audio): no disponibles.

## Casos de uso

- **Resolucion automatica de issues en repositorios**: el modelo puede abordar tareas tipo DeepSWE (reparacion de bugs y cambios en bases de codigo) en ciclos iterativos; el 86,7 % reportado en DeepSWE v1.1 lo situa como candidato para automatizar tareas de mantenimiento sobre pull requests.
- **Agente de codigo en pipelines de desarrollo**: integrado via API en flujos de integracion continua, puede generar parches y validarlos contra la suite de tests del repositorio antes de abrir una pull request.
- **Asistente de programacion con contexto de proyecto**: para equipos que necesitan un asistente que ejecute tareas completas (analizar, editar, ejecutar tests) en lugar de solo autocompletar codigo.
- **Migracion y refactorizacion de codigo**: el enfoque iterativo permite aplicar transformaciones repetitivas y verificables sobre un repositorio, ejecutando el modelo repetidamente con validacion tras cada paso.
- **Evaluacion de agentes de software**: el propio prototipo sirve como baseline para investigacion en RSI y agentes de codigo, especialmente para comparar frameworks de orquestacion sobre un mismo modelo base.
- **Automatizacion de pruebas y generacion de casos**: el modelo puede generar tests para funciones existentes dentro del mismo bucle agente, usando la ejecucion de la suite como senal de correccion.

## Benchmarks y rendimiento

| Benchmark | Modelo base (0-shot) | Seshat Agent Mini | Mejora |
|---|---:|---:|---:|
| DeepSWE v1.1 | 31,9 % | 86,7 % | +54,8 pp (aprox. 2,72x) |

Unicos resultados publicados en la model card. No se informan MMLU, HumanEval, GSM8K ni otras evaluaciones, ni resultados de modelos comparables. Las cifras provienen exclusivamente del autor y no se ha encontrado verificacion independiente.

## Requisitos de hardware

- **VRAM para inferencia**: no disponible de forma oficial. Tomando como referencia el tamano declarado del modelo base (27B parametros), una carga en BF16 requeriria aproximadamente 54 GB de VRAM; en cuantizacion de 8 bits, en torno a 27-30 GB, y en 4 bits, alrededor de 14-16 GB. Son estimaciones basadas en el tamano del modelo base, no datos publicados.
- **GPU recomendadas**: no disponibles. Por tamano del base se necesitarian A100 80 GB o H100 para BF16; para cuantizacion de 8 bits, GPUs de 40-48 GB como A6000 o L40S.
- **GPU de consumo**: una RTX 4090 (24 GB) podria alojar el modelo base solo con cuantizacion de 4 bits, sin datos verificados de rendimiento; el acceso actual es mediante API, no mediante descarga de pesos.
- **Opciones de despliegue**: no disponibles. La model card no publica pesos ni integraciones con vLLM, llama.cpp, Ollama o TGI; el acceso anunciado es una beta privada con clave de API.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seshat Agent Mini | No disponible (base 27B) | No disponible | DeepSWE v1.1: 86,7 % | No disponible | Solo API en beta privada |
| Seshat Agent | No disponible | No disponible | No disponible | No disponible | Repositorio en Hugging Face |
| Qwen3.8-27B | 27B (modelo base) | No disponible | DeepSWE v1.1: 31,9 % (0-shot) | No disponible | No disponible en esta informacion |

No se proporcionan datos suficientes para una comparativa mas amplia con modelos de la misma categoria; no disponible.

## Limitaciones y advertencias

- **Datos ausentes**: la model card no especifica licencia, idiomas, contexto, formatos de pesos ni arquitectura detallada, lo que impide evaluar el modelo para uso en produccion.
- **Sin pesos publicados**: el acceso anunciado es mediante API y beta privada por solicitud de correo; no es un modelo descargable en el sentido habitual de open source.
- **Resultados no verificados**: la unica metrica (DeepSWE v1.1, 86,7 %) procede del propio autor, sin evaluacion independiente ni reproducibilidad publica; conviene tratarla con cautela.
- **Riesgo de alucinacion**: inherente a modelos de lenguaje; no hay informacion especifica sobre mitigaciones.
- **Sesgos**: no se documentan sesgos conocidos por la ausencia de documentacion tecnica.
- **Restricciones de licencia**: desconocidas; no puede asumirse uso comercial permitido.
- **Nombre y versionado inconsistentes**: la model card mezcla referencias a Seshat-Engineer-Pro-v1, Seshat-Engineer-Mini-v1 y Seshat Agent Mini, lo que anade incertidumbre sobre que version corresponde al repositorio.
- **Fecha y alcance**: el proyecto se presenta en 2026 como beta privada; no hay evidencia de soporte a largo plazo ni de actualizaciones de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PCL-RSI-lab/Seshat-agent-mini
- Modelo relacionado (Seshat Agent): https://huggingface.co/PCL-RSI-lab/Seshat-agent
- Organizacion PCL-RSI Lab: https://huggingface.co/PCL-RSI-lab
- Sitio oficial: https://seshat-ai.org/
- Guia de integracion de API: https://seshat-ai.org/api_instruct
- Contacto: seshat.ai2026@gmail.com
