# QianqianTech/custos-1.0

## Resumen

custos 1.0 (顾斯) es un ajuste fino vertical de Qwen3.5-9B orientado a operaciones de ciberseguridad en entornos de seguridad corporativa y gubernamental. Lo desarrolla QianqianTech y se publica bajo licencia Apache-2.0, con pesos en BF16 safetensors divididos en cuatro fragmentos, listos para cargarse con Transformers o servirse con vLLM.

El modelo parte de una base densa de 9.000 millones de parametros (Qwen3.5-9B) y se ha reentrenado para tareas de analisis de amenazas, trazabilidad de ataques, interpretacion de vulnerabilidades, auditoria de cumplimiento normativo y apoyo a la respuesta ante incidentes. Su ambito declarado es el de asistente de analisis: procesa logs y alertas, ordena cadenas de ataque y redacta material de autoevaluacion, sin sustituir herramientas de escaneo ni conclusiones formales de cumplimiento.

Es relevante ahora porque cubre un nicho poco atendido por los modelos generalistas en idioma chino e ingles: el razonamiento operativo de seguridad sobre texto tecnico denso (alertas, trazas, CVE, politicas). La ficha del autor no aporta datos de contexto, volumen de entrenamiento ni evaluaciones cuantitativas, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.000 millones (derivados del nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors en el repositorio principal; MLX 16-bit en repositorio separado; otras cuantizaciones (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 fragmentos, BF16); variante MLX 16-bit en repositorio aparte |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, un transformer decoder-only denso de 9.000 millones de parametros. QianqianTech declara un reentrenamiento adicional sobre esta base para el dominio de ciberseguridad, pero la model card no especifica el numero de tokens de ajuste, la composicion del dataset, la mezcla de datos sinteticos y reales, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias del ajuste (por ejemplo, decodificacion especulativa o atencion lineal); las capacidades de inferencia provienen del modelo base.

El unico detalle tecnico verificable es el formato de distribucion: pesos BF16 en cuatro fragmentos safetensors, compatibles con `trust_remote_code=True` tanto en Transformers como en vLLM, y una variante MLX de 16 bits para Apple Silicon publicada en un repositorio independiente. No se indica si el ajuste congelo capas, uso LoRA y fusion posterior, o un entrenamiento completo.

## Capacidades

- Generacion de texto tecnico en chino e ingles sobre dominios de seguridad.
- Analisis asistido de logs y alertas: correlacion de eventos, priorizacion de senales y resumen de incidentes.
- Reconstruccion de cadenas de ataque y trazabilidad de indicadores de compromiso a partir de descripciones textuales.
- Interpretacion de vulnerabilidades y analisis de riesgo (lectura de CVE, impacto, superficies afectadas).
- Redaccion de material de autoevaluacion y cumplimiento normativo.
- Propuestas de respuesta ante incidentes y elaboracion de informes de revision posterior.
- Soporte de tool calling / function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente; el modelo base puede soportarlas, pero el ajuste no las declara.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Triaje de alertas SOC: el modelo recibe el texto de alertas y logs y genera una clasificacion preliminar con justificacion, reduciendo el volumen que llega al analista humano de nivel 2.
- Analisis de cadena de ataque: a partir de una descripcion de incidente, reconstruye la secuencia de tecnicas (estilo MITRE ATT&CK) y senala huecos de evidencia que requieren mas telemetria.
- Interpretacion de vulnerabilidades: dado un CVE y la configuracion descrita de un activo, produce un analisis de exposicion y prioridad de parcheo en lenguaje operativo.
- Redaccion de informes de cumplimiento: genera borradores de autoevaluacion y material de auditoria a partir de politicas y controles descritos por el equipo, que luego revisa un responsable humano.
- Asistencia en respuesta a incidentes: propone pasos de contencion, erradicacion y recuperacion, y estructura el informe de revision posterior con lineas de tiempo.
- Formacion y simulacion: genera escenarios de ejercicios de mesa y preguntas de evaluacion sobre procedimientos de seguridad para equipos internos.
- Soporte bilingue en equipos chino-ingles: permite mantener un unico asistente para documentacion y analisis en ambos idiomas, sin traduccion intermedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de ciberseguridad (por ejemplo, CTF o conjuntos de analisis de vulnerabilidades), ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para pesos (9.000 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 24 GB o mas para contexto corto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, justo para BF16 con contexto limitado). Para servicio concurrente, A100/H100 con tensor parallelism.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto reducido; en GPUs de 16 GB requeriria cuantizacion, que no se distribuye en el repositorio principal.
- Opciones de despliegue: vLLM (`vllm serve QianqianTech/custos-1.0 --trust-remote-code`), Transformers con `device_map="auto"`, y MLX en Apple Silicon mediante el repositorio `custos-1.0-mlx`. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| custos 1.0 | 9.000 M (heredado) | no disponible | Ciberseguridad (zh/en) | Apache-2.0 | Hugging Face, ModelScope (variante MLX) |
| Qwen3.5-9B (base) | 9.000 M | no disponible | Generalista | Apache-2.0 | Hugging Face |
| Alternativas de seguridad de 7-8 B | no disponible | no disponible | Ciberseguridad | no disponible | no disponible |

No se dispone de datos publicados de otros ajustes verticales de ciberseguridad comparables en la informacion proporcionada, ni de metricas que permitan contrastar rendimiento con el modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse sobre datos de seguridad en chino e ingles, es previsible un sesgo hacia terminologia y practicas de esos ecosistemas, sin cuantificar.
- Riesgo de alucinacion en la identificacion de indicadores de compromiso, CVE o tecnicas de ataque: el modelo puede generar referencias plausibles pero inexactas. Toda salida debe validarse contra fuentes primarias.
- El autor declara explicitamente que el modelo es de apoyo al analisis y a la redaccion, y que no sustituye escaneos reales, acciones de respuesta ni conclusiones formales de cumplimiento.
- Cobertura linguistica limitada a chino e ingles; no se declara soporte para castellano ni otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar el analisis de logs o trazas largas sin pruebas previas.
- Licencia Apache-2.0 permite uso comercial, pero el autor no declara la identidad del desarrollador, politica de versiones comerciales ni certificaciones; conviene verificar la procedencia antes de integrarlo en produccion.
- Sin resultados de benchmarks ni evaluaciones de seguridad publicadas, la calidad relativa frente al modelo base es desconocida.
- Repositorio con cero descargas y cero likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/QianqianTech/custos-1.0
- Hugging Face (variante MLX): https://huggingface.co/QianqianTech/custos-1.0-mlx
- ModelScope (variante MLX): https://modelscope.cn/models/QianqianTech/custos-1.0-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
