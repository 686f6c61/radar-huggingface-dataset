# qriton/hlm5-3b-base

## Resumen

HLM5 3B Base es un modelo de lenguaje causal, de arquitectura decoder-only, desarrollado por Qriton Technologies S.R.L. (autor Marius Dima) y publicado en Hugging Face bajo el identificador `qriton/hlm5-3b-base`. Se trata de un modelo base en inglés, sin ajuste por instrucciones ni alineamiento de seguridad, pensado para investigación, evaluación y prototipado no comercial. Cuenta con 2.688.046.080 parámetros (2,688B), una ventana de contexto de 1.024 tokens y un vocabulario BPE de 65.536 tokens.

El modelo se entrenó sobre el corpus FineWeb y reporta una perplejidad de validación de 15,3042 en el checkpoint publicado. Su relevancia actual es limitada pero concreta: se distribuye en formato safetensors fragmentado con un script de inferencia mínimo (`modeling_hlm5.py`), e incluye una propuesta poco habitual de edición reversible de memoria mediante la CLI de Qriton (versión 0.6.2), que permite previsualizar, aplicar y deshacer una respuesta de un solo token en un prompt exacto sin modificar los pesos.

La licencia es Business Source License 1.1 (BSL 1.1), que permite uso no comercial, educativo, personal y evaluación interna, pero exige una licencia separada para uso comercial. El repositorio ocupa 10,8 GB e incluye únicamente pesos y activos de inferencia, sin estado de optimizador ni artefactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) |
| Parametros totales | 2.688.046.080 (2,688B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (el autor solo documenta FP32 y BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Business Source License 1.1 (BSL 1.1) |
| Formato de pesos | safetensors fragmentado (repo de 10,8 GB) |

Datos adicionales del modelo: vocabulario de 65.536 tokens con tokenizador BPE; perplejidad de validación de 15,3042 en el checkpoint publicado; corpus de entrenamiento FineWeb; librería declarada `pytorch`; pipeline `text-generation`.

## Arquitectura y entrenamiento

HLM5 3B Base es un modelo de lenguaje causal de arquitectura transformer decoder-only, con 2,688B de parámetros y un tokenizador BPE de 65.536 tokens. El autor no publica detalles sobre el número de capas, dimensiones de atención, número de cabezas, tipo de normalización ni si emplea atención lineal o decodificación especulativa; la model card solo describe el modelo como "decoder-only English base language model" empaquetado para inferencia en safetensors fragmentado. El script `modeling_hlm5.py` incluido en el repositorio es una implementación mínima solo de inferencia, y el stack completo de entrenamiento y experimentación no forma parte del repositorio.

El entrenamiento se realizó sobre el corpus FineWeb, con una perplejidad de validación de 15,3042 en el corpus de validación reservado del proyecto. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF, DPO o preferencia. El autor advierte explícitamente que la perplejidad reportada no debe compararse directamente con resultados obtenidos con otro tokenizador, corpus, construcción de contexto o protocolo de evaluación. No se reclama ningún resultado de benchmark downstream ni puntuación de seguimiento de instrucciones.

Una innovación destacable, aunque externa al modelo, es el soporte de ediciones reversibles de memoria mediante la CLI Qriton 0.6.2: permite previsualizar, aplicar y deshacer una respuesta de un solo token en un prompt exacto, manteniendo las ediciones separadas de los pesos. El ejemplo publicado cambia la respuesta de la ruta 14 de "Tuesday" a "Thursday" mientras la ruta 15 sigue devolviendo "Friday" con puntuaciones de siguiente token idénticas, y deshacer la corrección restaura "Tuesday". El autor aclara que la prueba cubre únicamente esos prompts.

## Capacidades

- Generación de texto en inglés: modelo base de lenguaje causal para continuación de texto y modelado de lenguaje.
- Razonamiento y matemáticas: no se documentan capacidades específicas ni resultados que las respalden.
- Generación de código: no documentada.
- Visión: no soportada (modelo de texto únicamente).
- Tool calling / function calling: no soportado de forma nativa; es un modelo base sin ajuste por instrucciones.
- Agentes y razonamiento multi-paso: no disponible; el modelo no está alineado ni ajustado para uso como asistente.
- Multilingüe: solo inglés; el entrenamiento está centrado en inglés.
- Capacidad especial: edición reversible de memoria a nivel de token mediante la CLI Qriton, separada de los pesos del modelo.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Investigación en modelado de lenguaje: el modelo sirve como punto de partida para estudiar perplejidad, dinámica de atención o comportamiento de modelos base de ~2,7B parámetros entrenados sobre FineWeb, con la ventaja de que el checkpoint y el script de inferencia son reproducibles y verificables mediante `SHA256SUMS`.
- Evaluación comparativa de tokenizadores y protocolos: dado que el autor advierte que la perplejidad de 15,3042 depende del tokenizador BPE de 65.536 tokens y del protocolo de evaluación, el modelo es útil como caso de estudio para medir el impacto del tokenizador en métricas de validación.
- Análisis de ediciones de memoria y mecanismos de interpretabilidad: la CLI Qriton permite aplicar y deshacer ediciones de un solo token en prompts exactos, lo que resulta adecuado para experimentos controlados de intervención sobre el comportamiento del modelo sin reentrenar.
- Prototipado no comercial de continuación de texto: con 1.024 tokens de contexto y entrenamiento en inglés, encaja en demos de autocompletado o generación de texto breve en entornos de investigación y educación.
- Docencia y formación: al ser un modelo base sin capa de seguridad, es un ejemplo didáctico de las limitaciones de los modelos sin alineamiento (sesgos, texto ofensivo, inexactitudes) y de la diferencia entre modelo base y modelo de chat.
- Evaluación interna de infraestructura de inferencia: el repositorio documenta requisitos de memoria (unos 20 GB de RAM en FP32 en CPU; unos 5,4 GB solo de pesos en BF16 y al menos 8 GB de VRAM para prompts cortos), lo que lo convierte en una carga de trabajo manejable para validar pipelines de despliegue en GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es la perplejidad de validación de 15,3042 en el corpus de validación reservado del proyecto, que el propio autor indica que no debe compararse directamente con resultados que usen otro tokenizador, corpus, construcción de contexto o protocolo de evaluación. No se reclama ningún resultado de benchmark downstream ni puntuación de seguimiento de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 5,4 GB solo para los pesos; el autor recomienda al menos 8 GB de VRAM para prompts cortos y más memoria para secuencias más largas (hasta la ventana de 1.024 tokens).
- RAM en CPU: el cargador FP32 por defecto necesita aproximadamente 20 GB de RAM del sistema.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos en BF16 (~5,4 GB), el modelo cabe en GPUs de consumo con 8 GB o más de VRAM, aunque el autor no enumera modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, según los requisitos de memoria declarados por el autor (8 GB de VRAM en BF16 para prompts cortos), aunque no se especifican modelos concretos.
- Opciones de despliegue: el repositorio incluye `generate.py` y `modeling_hlm5.py` como implementación mínima de inferencia en PyTorch, más la CLI Qriton 0.6.2 para configuración y descarga verificada (`qriton hlm setup hlm5-3b`, `qriton hlm fetch hlm5-3b`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas por el autor con modelos de la misma categoría. La siguiente tabla recoge únicamente los datos verificables del modelo frente a alternativas de tamaño comparable ampliamente conocidas; los valores de las alternativas no provienen de la información proporcionada en esta ficha y deben verificarse en sus respectivas model cards.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HLM5 3B Base | 2,688B | 1.024 tokens | BSL 1.1 (comercial con licencia aparte) | Hugging Face, safetensors |
| Alternativa de ~3B (ej. familia Llama 3.2 3B) | ~3B | no disponible en esta ficha | licencia propia del autor | Hugging Face |
| Alternativa de ~2,7B (ej. Gemma 2 2B) | ~2,6B | no disponible en esta ficha | licencia propia del autor | Hugging Face |

Comparativa cualitativa: HLM5 3B Base destaca por su ventana de contexto reducida (1.024 tokens, muy por debajo de los modelos actuales de su tamaño), su carácter de modelo base sin alineamiento y una licencia BSL 1.1 que restringe el uso comercial. No se han publicado resultados de benchmarks que permitan comparar su rendimiento con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: el autor advierte que el modelo puede generar texto inexacto, sesgado, ofensivo o indeseable; no se documentan análisis específicos de sesgo.
- Riesgo de alucinación: presente, como en todo modelo base de lenguaje; el autor exige revisión humana para aplicaciones consecuentes.
- Limitaciones de contexto: ventana de solo 1.024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: entrenamiento centrado en inglés; no se documenta soporte multilingüe.
- Restricciones de licencia: Business Source License 1.1 (BSL 1.1) permite uso no comercial, educativo, personal y evaluación interna, pero el uso comercial requiere una licencia separada.
- Ausencia de alineamiento: no hay ajuste por instrucciones, ajuste de preferencias ni capa de seguridad de despliegue; no debe usarse como asistente de usuario final sin trabajo adicional.
- No apto para decisiones autónomas de alto riesgo: el autor lo desaconseja explícitamente.
- Sin claim de estado del arte: el autor no reclama rendimiento SOTA.
- Perplejidad no comparable: el valor de 15,3042 depende del tokenizador, corpus y protocolo de evaluación del proyecto y no es directamente comparable con otras publicaciones.
- Integridad del paquete: el repositorio público contiene solo pesos y activos de inferencia; excluye estado de optimizador, estado de runtime, rutas de clúster, lanzadores de entrenamiento y artefactos experimentales internos. Los digests de los ficheros de release están en `SHA256SUMS`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qriton/hlm5-3b-base
- Snapshot fijado completo (con README original): https://huggingface.co/qriton/hlm5-3b-base/tree/d4b82f1c7073fe623e312d3ec28f30b1a2bd4b5a
- CLI Qriton en npm: https://www.npmjs.com/package/qriton
- Briefing sobre ediciones de memoria en HLM5: https://qriton.com/briefings/hlm5-memory-edits
