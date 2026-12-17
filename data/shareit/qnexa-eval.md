# shareit/Qnexa-Eval

## Resumen

Qnexa-Eval es un adaptador LoRA para evaluación automática de respuestas de atención al cliente en coreano, desarrollado por el usuario shareit sobre el modelo base Qwen/Qwen3.5-9B. Su función es actuar como juez (llm-as-a-judge) puntuando cada respuesta en cuatro dimensiones —exactitud, relevancia, consistencia y fundamentación— con una escala de 1 a 5 (o las etiquetas "no evaluable" y "no aplica"), devolviendo además el fragmento de texto (span) que justifica la puntuación en formato JSON.

La particularidad del proyecto es que no se trata de un evaluador genérico, sino de dos adaptadores especializados por formato: `adapter_conv` para conversaciones multi-turno de atención telefónica o chat (con contexto de hasta 14 turnos previos y 2 posteriores) y `adapter_doc` para reclamaciones documentales de pregunta-respuesta única, que incluye el texto de los artículos legales citados y el resultado de un verificador de citas. El entrenamiento se realizó con SFT (1 época) seguido de DPO (1 época) sobre datos de AI-Hub (reclamaciones privadas y públicas coreanas) y legislación vigente del Ministerio de Legislación de Corea.

Es relevante porque aborda un caso de uso muy concreto y poco cubierto —la evaluación de calidad de respuestas en servicios de atención al ciudadano en coreano— y porque publica de forma transparente tanto los resultados positivos (discriminación de pares correcto/defectuoso) como las limitaciones (incapacidad de predecir la satisfacción del cliente, AUC cercano a 0,5). La versión pública es la v2.3, con adaptadores v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, α=64) sobre transformer Qwen/Qwen3.5-9B; capas lineales de atención y MLP |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-9B no se incluye en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el adaptador conversacional usa ventana de 14 turnos previos + 2 posteriores |
| Tipos de cuantizacion | No disponible (el modelo base se usa en bf16 fijo; no se usa QLoRA) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las capas lineales de atención y MLP del modelo base Qwen/Qwen3.5-9B, que se mantiene en bf16 sin cuantización QLoRA. Se entrenó en dos fases: SFT durante 1 época y DPO durante 1 época. Existen dos adaptadores: `adapter_conv` (SFT con 10.000 ejemplos, DPO con 2.500 pares) para conversaciones multi-turno, y `adapter_doc` (SFT con 7.000 ejemplos, DPO con 2.500 pares) para reclamaciones documentales. El repositorio incluye además 8 adaptadores experimentales de LODO (leave-one-domain-out) para reproducir resultados de generalización a dominios no vistos.

Los datos de entrenamiento provienen de AI-Hub (Instituto Nacional de la Sociedad de la Información de Corea): 10.033 conversaciones de reclamaciones privadas (Activenture, LG Uplus, Hana Card) y 9.128 reclamaciones públicas (Centro Cultural Asiático Nacional, agencias centrales y administraciones locales). Las etiquetas no fueron anotadas manualmente por humanos: se generaron mediante corrupción controlada de respuestas correctas, etiquetas de tarea de AI-Hub y juicios de un modelo externo de pesos abiertos (google/gemma-4-31B-it) como etiqueta plateada. Los textos legales proceden del snapshot público del Centro Nacional de Información Legal de Corea (HF `mosshoon/korean-laws`, CC-BY-4.0). El conjunto de Seongnam (843 casos) se reservó íntegramente para simulación de nueva institución y no se usó en entrenamiento ni ajuste.

## Capacidades

- Evaluación automática de respuestas de atención al cliente en coreano en cuatro dimensiones: exactitud, relevancia, consistencia y fundamentación.
- Emisión de puntuaciones en escala 1-5 o etiquetas especiales ("no evaluable", "no aplica") con justificación en formato JSON.
- Extracción de fragmentos de texto (span) que respaldan la puntuación, con una tasa de coincidencia real del 0,990.
- Detección de citas legales fabricadas o inexistentes con precisión de 0,996.
- Dos modos de operación por formato: conversacional multi-turno (hasta 14 turnos de contexto previo) y documental de pregunta-respuesta única con artículos legales y verificador de citas.
- No es un modelo generativo de respuestas: es un evaluador (llm-as-a-judge). No se ha documentado soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Comparación A/B de chatbots de atención al ciudadano**: el adaptador permite puntuar las respuestas de dos sistemas ante la misma consulta y obtener una clasificación relativa dentro de la misma institución, usando las cuatro dimensiones como criterios de comparación.
- **Filtrado preliminar de respuestas defectuosas en reclamaciones documentales**: aplicando `adapter_doc` se detectan problemas de relevancia, consistencia y fundamentación en respuestas a reclamaciones formales antes de su envío o publicación.
- **Auditoría de citas legales en respuestas administrativas**: el adaptador documental, combinado con el verificador de citas y la consulta de legislación vigente, detecta nombres de leyes inventados o artículos inexistentes con una tasa de acierto del 0,996.
- **Control de calidad en generación de respuestas de chatbot**: el adaptador conversacional se usa para detectar alucinaciones en respuestas generativas contrastando la respuesta contra el contexto y los documentos proporcionados.
- **Monitorización de consistencia en cadenas de conversación**: con la ventana de 14 turnos previos, el adaptador detecta contradicciones entre lo dicho por el agente en turnos anteriores y la respuesta actual.
- **Simulación de nueva institución**: el flujo documentado (`kocef diagnose` → verificación de pares de validación locales → calibración de anclas) permite desplegar el evaluador en una organización nueva sin reentrenar, usando el conjunto de calibración incluido.
- **Investigación sobre evaluación con LLM como juez**: los adaptadores LODO incluidos permiten reproducir experimentos de generalización a dominios no vistos (puntuación de discriminación de pares 0,68-0,79).

## Benchmarks y rendimiento

Discriminación de pares (respuesta correcta frente a respuesta con defecto), sobre el mismo conjunto de test, antes y después del entrenamiento:

| Dimensión | Antes (base zero-shot) | Después (adaptador v2) |
|---|---:|---:|
| Exactitud | 0,458 | 0,766 |
| Relevancia | 0,858 | 0,961 |
| Consistencia | 0,637 | 0,936 |
| Fundamentación | 0,687 | 0,877 |

Otras métricas publicadas:

| Métrica | Valor |
|---|---:|
| Detección de citas legales fabricadas o inexistentes | 0,996 |
| Span de justificación presente en la respuesta | 0,990 |
| Caída en legislación no vista en entrenamiento | -0,009 |
| Discriminación de pares en dominios no vistos (LODO) | 0,68-0,79 |
| Detección de errores factuales naturales en conversacional | 0,711 |
| Detección de errores factuales naturales en documental | 0,900 |

Correlación con la satisfacción real del cliente (ancla de resultado de la reclamación):

| Ámbito | AUC (intervalo de confianza 95 %) | Correlación de rangos ρ |
|---|---:|---:|
| Conversacional, controlado por dominio | 0,481 | -0,013 |
| Documental, controlado por dominio | 0,515 | 0,022 |

Los objetivos declarados en el plan del proyecto (ρ ≥ 0,55 y AUC ≥ 0,80) no se alcanzaron. El propio autor lo documenta como hallazgo: la calidad de un turno de respuesta (4 dimensiones) y la satisfacción global de la conversación son fenómenos distintos.

## Requisitos de hardware

- **VRAM para inferencia**: no disponible en la información proporcionada. Como referencia, el modelo base Qwen3.5-9B en bf16 requiere aproximadamente 18 GB de VRAM, pero el dato no está confirmado en la documentación del adaptador.
- **GPU recomendadas**: no disponible. El entrenamiento se realizó con el modelo base en bf16 sin QLoRA.
- **Compatibilidad con GPU de consumo**: no disponible. Depende del modelo base (Qwen3.5-9B) y del formato de despliegue.
- **Opciones de despliegue**: la librería declarada es PEFT; el adaptador se carga sobre el modelo base Qwen/Qwen3.5-9B en bf16. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.
- **Tamaño del repositorio**: 3,9 GB (incluye los dos adaptadores de producción, los 8 adaptadores LODO y los archivos de calibración).

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos evaluadores en la información disponible. Los datos comparativos internos del propio proyecto son:

| Aspecto | Qnexa-Eval (adaptador v2) | Base Qwen3.5-9B sin adaptar | Modelo externo google/gemma-4-31B-it (etiqueta plateada) |
|---|---|---|---|
| Función | Juez especializado en 4 dimensiones, coreano | Juez genérico zero-shot | Juez de referencia con 31B de parámetros |
| Discriminación de pares (exactitud) | 0,766 | 0,458 | No disponible |
| Discriminación de pares (relevancia) | 0,961 | 0,858 | No disponible |
| Detección de citas fabricadas | 0,996 | No disponible | No disponible |
| Licencia | Apache 2.0 | No disponible | No disponible |

## Limitaciones y advertencias

- **No predice la satisfacción del cliente**: el AUC de dominio interno es 0,481 en conversacional y 0,515 en documental, muy por debajo del objetivo de 0,80. El propio autor advierte explícitamente que no debe usarse la puntuación para predecir si un cliente quedará satisfecho.
- **La exactitud (errores factuales) es la dimensión más débil**: 0,766 tras el entrenamiento; en errores factuales naturales de otros modelos, 0,711 en conversacional y 0,900 en documental.
- **Fundamentación conversacional no debe usarse sobre registros reales**: el 91 % de las respuestas reales reciben la etiqueta "no aplica" porque la información que el agente consulta en sistemas no está en el contexto de la conversación, por lo que no puede distinguirse de una invención. Solo es fiable para detectar alucinaciones en respuestas de chatbots generativos con contexto o documentos aportados.
- **Fundamentación documental de 1 punto puede ser sobreactuada**: el 33 % de las respuestas reales reciben 1 punto (frente al ~11 % en etiquetas del modelo maestro), atribuible al peso de pares defectuosos en el entrenamiento. Debe cruzarse con el verificador de citas.
- **Baja especificidad por dimensión**: introducir un defecto tiende a bajar las puntuaciones de varias dimensiones a la vez; las puntuaciones deben leerse como "qué dimensión cayó más", no como valor absoluto por dimensión.
- **Sin validación humana**: la validación con evaluadores humanos queda fuera del alcance de este proyecto; en su lugar se usaron valores sustitutos generados por LLM. Los scripts de muestreo y herramientas de anotación se distribuyen junto al repositorio.
- **Solo coreano**: el modelo está entrenado y evaluado exclusivamente en coreano; no se ha verificado su comportamiento en otros idiomas.
- **Licencia Apache 2.0**: permite uso comercial, pero hay que verificar las condiciones de uso de los datos originales de AI-Hub, que no se incluyen en el repositorio y requieren solicitud directa según sus términos.
- **El modelo base no está incluido**: es necesario descargar Qwen/Qwen3.5-9B por separado en bf16 para cargar los adaptadores.
- **Los adaptadores LODO son solo para experimentación**: el propio autor indica explícitamente que no deben usarse en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shareit/Qnexa-Eval
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Código, generador, diagnóstico, módulo legal y guía de incorporación: https://github.com/jdy-brf/Qnexa-Eval
- Snapshot de legislación coreana: https://huggingface.co/mosshoon/korean-laws
- AI-Hub (Instituto Nacional de la Sociedad de la Información de Corea): https://aihub.or.kr
