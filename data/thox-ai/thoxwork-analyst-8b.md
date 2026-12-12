# Thox-ai/ThoxWork-Analyst-8B

## Resumen

ThoxWork-Analyst-8B es un paquete de configuración publicado por Thox-ai sobre los pesos del modelo base Qwen3-8B de Alibaba Qwen. No se trata de un modelo entrenado por THOX: el repositorio contiene únicamente el Modelfile de Ollama, un manifiesto de release y un Knowledge Pack en JSONL con ocho entradas verificadas. Los pesos reales se descargan desde el tag `qwen3:8b` de Ollama, fijado por digest en el manifiesto. El modelo está pensado para despliegue local en entornos empresariales, con un perfil de sistema orientado a tareas de análisis en sitios MeshGroup.

La propuesta de valor es el empaquetado reproducible: un perfil de sistema versionado, un manifiesto con el digest exacto del modelo base y un conjunto de conocimiento curado que se inyecta como contexto para respuestas con base documental. THOX declara métricas medidas en CPU (8,73 tokens/s en generación larga, 6,68 GB de huella de memoria en RAM, 8/8 en aciertos de grounding del Knowledge Pack) sobre un host x86_64 de 4 vCPU y 8 GB.

Es relevante para equipos que necesitan un asistente local, offline y auditable, sin depender de APIs en la nube, y que valoren la trazabilidad del linaje del modelo (base pinneado por hash) por encima de mejoras de rendimiento respecto al Qwen3-8B original. Al no haber entrenamiento, las capacidades son las del Qwen3-8B subyacente, moduladas por el perfil de sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (contexto de la evaluación publicada); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | Q4-clase (tag por defecto de Ollama, 5,23 GB); otras cuantizaciones no disponibles en la información proporcionada |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0 (heredada del base; conservar el aviso Apache) |
| Formato de pesos | Ollama Modelfile; pesos servidos por Ollama desde el tag base `qwen3:8b` |

## Arquitectura y entrenamiento

El modelo no incorpora entrenamiento propio. La arquitectura es la del Qwen3-8B de Alibaba Qwen: un transformer denso de 8.000 millones de parámetros. THOX añade una capa de configuración compuesta por el perfil de sistema del kit THOX Work MeshGroup y el Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con ocho entradas públicas verificadas que se inyectan como contexto para respuestas con base documental (retrieval-grounded).

El manifiesto fija el modelo base por digest (`500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41`), lo que garantiza reproducibilidad del linaje. No se documentan procesos de RLHF, DPO ni ajuste fino adicional; el comportamiento de rechazo es el del base, moderado únicamente por el perfil de sistema. La innovación técnica es de empaquetado y gobernanza, no de modelado.

## Capacidades

- Generación de texto y respuestas de análisis en formato largo y corto.
- Grounding sobre el Knowledge Pack v0.1: responde con hechos del pack cuando se le suministra el pasaje correspondiente (8/8 en la evaluación declarada).
- Declive de trampas de topología fabricada: rechaza confirmar especificaciones inventadas sobre la infraestructura THOX.
- Respuestas de enrutamiento etiquetadas como recomendación (local primero, nube solo con consentimiento explícito), no como estado en vivo.
- Ejecución local y offline mediante Ollama, sin dependencia de red.
- Capacidades heredadas de Qwen3-8B (código, matemáticas, multilingüismo) no verificadas ni documentadas en esta ficha; la model card solo declara inglés y perfil de análisis.
- Tool calling, function calling y razonamiento multi-paso: no documentados en la información disponible.

## Casos de uso

- Asistente de análisis interno offline: desplegado con `ollama run Thox-ai/thoxwork-analyst-8b` en estaciones de trabajo, responde consultas sobre la documentación del Knowledge Pack sin salida a Internet, lo que encaja con requisitos de confidencialidad empresarial.
- Consulta documental con grounding controlado: el pack JSONL actúa como fuente de verdad acotada; útil cuando se prefiere que el modelo diga "no lo sé" antes que inventar especificaciones internas.
- Validación de políticas de enrutamiento: el modelo produce recomendaciones etiquetadas (local primero, nube con consentimiento) que pueden usarse como borrador en revisiones de gobernanza de datos.
- Entornos con hardware modesto: con 6,68 GB de huella en RAM y ejecución en CPU, cabe en portátiles y servidores sin GPU dedicada, adecuado para pilotos y demos internas.
- Reproducibilidad y auditoría de linaje: el manifiesto con digest permite reconstruir exactamente la build desplegada, útil en procesos de cumplimiento y cadena de suministro de software.
- Formación y soporte a equipos: respuestas coherentes y on-profile sobre el kit THOX Work para onboarding de nuevos miembros sin exponer datos a servicios externos.
- Pruebas de robustez frente a alucinación de topología: el comportamiento de declive ante preguntas trampa sirve como caso de evaluación en pipelines de QA de asistentes internos.

## Benchmarks y rendimiento

| Métrica | Resultado | Condiciones |
|---|---|---|
| Generación larga | 8,73 tok/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, bench de 1.024 tokens, 2026-11-01 |
| Respuestas cortas | 8,2–9,1 tok/s | Smoke set, mismas condiciones |
| Huella de memoria | 6,68 GB RAM (0 GB VRAM) | Ejecución en CPU |
| Smoke questions | 3/3 coherentes y on-profile | Conjunto de fábrica |
| Grounding Knowledge Pack v0.1 | 8/8 tópicos | Pasaje suministrado, una pregunta por tópico |
| Trampa de topología fabricada | Declinada | Prueba de robustez |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuración medida (ejecución en CPU); para inferencia en GPU con cuantización Q4 se estima un rango de 5–6 GB, aunque no está documentado por el autor.
- RAM: 6,68 GB en carga según la medición del autor; se recomienda al menos 8 GB libres.
- GPU recomendadas: no documentadas. Por tamaño, cabría en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 con cuantización Q4, pero son estimaciones no verificadas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM en Q4; no confirmado por el autor.
- Opciones de despliegue: Ollama (vía publicada y build local desde el Modelfile). vLLM, llama.cpp directo y TGI no están documentados para este paquete.
- Latencia y throughput: 8,73 tok/s en generación larga y 8,2–9,1 tok/s en respuestas cortas sobre CPU de 4 vCPU; sin datos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxWork-Analyst-8B | 8B | 8.192 (evaluado) | Apache-2.0 | Ollama + HF (packaging) | Sin entrenamiento propio; perfil y pack THOX |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | Apache-2.0 | HF, Ollama | Base upstream; sin perfil ni pack |
| Llama 3.1 8B | 8B | 128K (según documentación pública del modelo) | Llama 3.1 Community License | HF, Ollama | Alternativa de tamaño similar con licencia no Apache |
| Mistral 7B | 7B | 32K (según documentación pública del modelo) | Apache-2.0 | HF, Ollama | Alternativa Apache de tamaño cercano |

La comparación de rendimiento con estas alternativas no está disponible: el autor solo publica métricas de velocidad en CPU y grounding sobre su propio pack, sin benchmarks estándar que permitan situar el modelo frente a Qwen3-8B o Llama 3.1 8B.

## Limitaciones y advertencias

- Modelo de 8B: razonamiento y recall materialmente limitados; el autor lo advierte explícitamente.
- Sin entrenamiento: no hay mejora sobre Qwen3-8B más allá del perfil de sistema y el Knowledge Pack.
- Conocimiento acotado al pack y a la recuperación suministrada; sin contexto, el modelo debe declararlo en lugar de inventar especificaciones THOX.
- Grounding 8/8 medido con pasaje suministrado y una pregunta por tópico: no extrapolable a consultas abiertas ni a dominios fuera del pack.
- Comportamiento de rechazo heredado del base, moderado solo por el perfil; no se comercializa como "uncensored".
- Idioma declarado: inglés únicamente; el rendimiento en castellano no está documentado.
- Acciones externas requieren autorización del runtime THOX; los pesos por sí solos no proporcionan enrutamiento ni acceso a la malla.
- Grupos corporativos son dominios de seguridad aislados; las peticiones entre sitios requieren concesiones de política explícitas y transporte autenticado.
- Licencia Apache-2.0 heredada: conservar el aviso Apache; los elementos propios de THOX (perfil, pack, empaquetado) tienen su propia titularidad.
- Cero descargas y cero likes en el momento de la consulta: ecosistema y validación comunitaria inexistentes.
- Riesgo de alucinación en consultas fuera del pack: el propio autor documenta una prueba de trampa de topología, lo que sugiere que el modelo puede verse presionado a confirmar datos inventados si el perfil no lo frena.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxWork-Analyst-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio relacionado de la familia: https://huggingface.co/Thox-ai/ThoxWave-8B
- Ejecución en Ollama: `ollama run Thox-ai/thoxwork-analyst-8b`
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
