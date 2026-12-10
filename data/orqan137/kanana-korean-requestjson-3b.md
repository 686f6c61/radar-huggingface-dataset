# orqan137/Kanana-Korean-RequestJSON-3B

## Resumen

Kanana-Korean-RequestJSON-3B es un modelo generativo especializado en convertir peticiones en coreano a una estructura JSON con intención y slots, siguiendo una ontología fija de 60 intenciones y 55 tipos de slot derivada del corpus MASSIVE 1.1. Lo publica el usuario independiente orqan137 como release comunitario sobre el modelo base kakaocorp/kanana-2-3b-instruct, propiedad de Kakao Corp. El modelo no ejecuta acciones: produce un marco semántico que la aplicación valida y decide cómo interpretar.

Técnicamente es un ajuste LoRA sobre Kanana 2 3B Instruct, con 54.001.664 parámetros LoRA entrenados en las 32 capas del transformer y fusionados posteriormente en pesos BF16 autónomos. Los pesos usan la clase estándar Qwen3ForCausalLM de transformers, de modo que no requiere código de modelo personalizado ni un adaptador separado. El repositorio ocupa 12,7 GB y acumula 710 descargas.

Su relevancia práctica está en el rendimiento medido sobre el test oficial de MASSIVE 1.1 en coreano: eleva el exact frame match del 8,64% del modelo original al 70,11%, y la exactitud de intención del 35,27% al 88,03%. Es, por tanto, un ejemplo de especialización estrecha mediante LoRA que supera ampliamente a su base en una tarea de extracción estructurada, a costa de perder generalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), ajuste LoRA fusionado sobre Kanana 2 3B Instruct |
| Parametros totales | 3.180.636.672 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Presupuesto de entrenamiento de 2.048 tokens (prompt y respuesta incluidos); calidad en contexto largo no probada |
| Tipos de cuantizacion | No disponible (el repositorio distribuye pesos BF16 fusionados; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (BF16), compatible con transformers |

## Arquitectura y entrenamiento

El modelo parte de Kanana 2 3B Instruct, un transformer decoder-only de 3.180 millones de parámetros. Sobre él se entrenó un adaptador LoRA de 54.001.664 parámetros distribuido en las 32 capas del transformer, que después se fusionó en pesos BF16 independientes. El resultado se carga con AutoModelForCausalLM sin código personalizado, y la plantilla de chat utilizada es la original sin modo de razonamiento (no-think).

El entrenamiento se orientó a una tarea única: mapear una petición en coreano a `{"intent": "...", "slots": [{"name": "...", "value": "..."}]}`. El corpus de referencia es MASSIVE 1.1 en coreano, con 60 intenciones y 55 tipos de slot fijos. El autor documenta la eliminación de solapamiento normalizado de enunciados entre train y desarrollo, así como de enunciados duplicados, para evitar filtración. El presupuesto de secuencia fue de 2.048 tokens incluyendo prompt y respuesta, y la generación en la evaluación reportada usa decodificación greedy con un máximo de 192 tokens nuevos. No se documentan detalles sobre volumen total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

Como innovación destacable, el repositorio incluye un validador independiente, output_guard.py, que solo depende de la biblioteca estándar de Python y rechaza claves JSON duplicadas, campos o etiquetas desconocidas, tipos incorrectos, salidas sobredimensionadas y texto generado que no sea un fragmento literal de la fuente. Los valores de los slots se copian del enunciado original y las fechas no se normalizan.

## Capacidades

- Generación de marcos JSON estructurados con intención y slots a partir de peticiones en coreano.
- Clasificación de intención restringida a 60 etiquetas fijas de la ontología MASSIVE.
- Extracción de slots limitada a 55 tipos predefinidos, preservando la redacción literal del valor.
- Salida en formato JSON parseable, con CLI incluida que imprime raw_output y parsed_output.
- Validación estructural mediante output_guard.py, con códigos de salida 0 (válido) y 2 (rechazado).
- Capacidad conversacional heredada del modelo base, aunque el ajuste está orientado a la tarea RequestJSON.
- No se documenta soporte de tool calling, function calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutado de intenciones en asistentes de voz o chat en coreano: el modelo clasifica la petición en una de las 60 intenciones y extrae los slots relevantes, y la aplicación decide qué acción ejecutar tras validar el JSON con output_guard.py.
- Extracción de parámetros para APIs internas: por ejemplo, una petición como "내일 부산 날씨 알려 줘" se convierte en intención weather_query con slots date y place_name, listos para alimentar una llamada a un servicio meteorológico.
- Preprocesado de comandos en sistemas de domótica o IoT: las peticiones de control se transforman en marcos estructurados que un orquestador valida antes de actuar sobre dispositivos.
- Automatización de atención al cliente: el marco de intención y slots permite clasificar y priorizar tickets en coreano sin necesidad de un endpoint alojado, ejecutando la inferencia en local.
- Generación de datos etiquetados para entrenamiento: el modelo puede anotar enunciados coreanos con intención y slots para construir datasets de clasificación o extracción, siempre con validación posterior.
- Integración en pipelines de CI/CD o pruebas: la CLI y el validador permiten comprobar de forma reproducible que los cambios en el prompt o en la ontología no rompen el contrato de salida.
- Prototipado de interfaces de lenguaje natural en aplicaciones coreanas: al no requerir API key ni endpoint, se puede desplegar en local para validar el flujo completo antes de invertir en infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el test oficial de MASSIVE 1.1 en coreano (2.974 ejemplos). La métrica de frame match exige que coincidan la intención y todos los slots; un JSON inválido cuenta como fallo.

| Métrica | Kanana original | Este modelo | Cambio (pp) |
|---|---:|---:|---:|
| Exactitud de intención | 35,27 | 88,03 | +52,76 |
| F1 macro de intención | 39,79 | 84,06 | +44,27 |
| F1 micro de pares de slot exactos | 19,38 | 80,26 | +60,88 |
| Exact frame match | 8,64 | 70,11 | +61,47 |

El model-index del repositorio declara un exact intent-and-slot frame match de 70,1076 sobre el split test de AmazonScience/massive, marcado como no verificado (verified: false). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 6,4 GB solo para pesos, más overhead de activaciones y KV cache; con cuantización a 8 bits bajaría a unos 3,2 GB y a 4 bits a unos 1,6 GB, aunque el repositorio no distribuye variantes cuantizadas.
- GPU recomendadas: A100 o H100 para despliegues con concurrencia; RTX 4090, RTX 3090 o RTX A6000 para inferencia en BF16 sin problemas de memoria.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en tarjetas con 6 GB si se cuantiza.
- Opciones de despliegue: transformers con AutoModelForCausalLM, text-generation-inference (el repositorio está marcado como endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF, que no se incluye en el repositorio.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-RequestJSON-3B | 3,18 B | 2.048 tokens de entrenamiento | Extracción JSON con ontología fija (60 intenciones, 55 slots) | kanana-open-license | Hugging Face, pesos safetensors |
| kakaocorp/kanana-2-3b-instruct | 3 B | No disponible en la información proporcionada | Instrucciones generales en coreano | kanana-open-license | Hugging Face |
| Otros modelos especializados en MASSIVE coreano | No disponible | No disponible | Clasificación de intención y slots | No disponible | No disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. El único punto de referencia documentado es el propio modelo base, sobre el que este ajuste mejora el exact frame match en 61,47 puntos porcentuales.

## Limitaciones y advertencias

- Ontología cerrada: solo reconoce 60 intenciones y 55 tipos de slot; cualquier petición fuera de ese conjunto queda sin cubrir o se mapea incorrectamente.
- Los valores de los slots se copian literalmente del enunciado y las fechas no se normalizan, por lo que la aplicación debe encargarse de la normalización.
- El presupuesto de entrenamiento es de 2.048 tokens; la calidad en contexto largo no está probada y no debe asumirse.
- Un JSON válido no autoriza a ejecutar una herramienta: el marco semántico puede ser engañoso o contener instrucciones maliciosas copiadas del texto fuente, por lo que hay que aplicar permisos de aplicación de forma independiente y renderizar la salida como texto, nunca como HTML o comandos ejecutables.
- El parser histórico del benchmark es más laxo que output_guard.py; las comprobaciones estrictas del validador no modifican las puntuaciones reportadas.
- El stack de reproducción del benchmark tiene avisos de dependencias upstream conocidos y no es una base de despliegue endurecida; debe mantenerse en un entorno aislado y no cargar repositorios, código Python, pickles o artefactos PT2 no confiables.
- Riesgo de alucinación en la asignación de intención o en la extracción de slots cuando la petición es ambigua o está fuera de dominio; se recomienda validación y umbrales de rechazo.
- Licencia kanana-open-license: es necesario revisar el archivo LICENSE antes de cualquier uso comercial, ya que no es una licencia permisiva estándar.
- El modelo solo soporta coreano; no se documenta rendimiento multilingüe.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- README en coreano: README_KO.md (dentro del repositorio)
- Notas de release: RELEASE_NOTES.md (dentro del repositorio)
- Política de seguridad: SECURITY.md (dentro del repositorio)
- Guía de contribución: CONTRIBUTING.md (dentro del repositorio)
- Ejemplos de salida: examples/outputs.json (dentro del repositorio)
- Visor interactivo: examples/viewer.html (dentro del repositorio)
- Validador: output_guard.py (dentro del repositorio)
