# orqan137/Kanana-Korean-RequestJSON-3B

## Resumen

Kanana-Korean-RequestJSON-3B es un modelo generativo especializado en convertir peticiones en coreano en marcos semánticos JSON con intención y slots, desarrollado por el usuario orqan137 como adaptación del modelo base kakaocorp/kanana-2-3b-instruct. El modelo no ejecuta acciones: produce una representación estructurada (`intent` + lista de `slots`) que la aplicación receptora debe validar y autorizar antes de actuar.

Se construyó mediante LoRA sobre las 32 capas del transformer del modelo base (54.001.664 parámetros LoRA entrenados) y posteriormente se fusionó en pesos BF16 independientes, por lo que se carga con `AutoModelForCausalLM` sin código personalizado ni adaptador separado. Trabaja sobre el conjunto de 60 intenciones y 55 tipos de slot definidos en MASSIVE 1.1 en coreano, e incorpora un parser opcional (`compact`) para peticiones sin espacios.

Su relevancia radica en que cubre una tarea muy concreta (comprensión de intenciones y extracción de slots en coreano) con un modelo de 3B parámetros desplegable localmente, lo que permite integrar interfaces de voz o texto en coreano sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), adaptado con LoRA y fusionado en BF16 |
| Parametros totales | 3B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (license: other) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de kakaocorp/kanana-2-3b-instruct, un transformer decoder-only de la familia Qwen3, y se ajusta con LoRA en las 32 capas del transformer. Según la model card, se entrenaron 54.001.664 parámetros LoRA que después se fusionaron en pesos BF16 independientes, de modo que el artefacto final es un checkpoint estándar de `Qwen3ForCausalLM` sin necesidad de cargar un adaptador aparte.

El entrenamiento adicional se realizó sobre el split de entrenamiento de MASSIVE ko-KR (1.536 ejemplos), con LoRA en las capas 24 a 31, rango r=16, learning rate 6e-5 y semilla 613. La evaluación se hizo sobre el test oficial de MASSIVE 1.1 en coreano con n=512. El modelo usa la plantilla de chat original sin modo think y un prompt de evaluación específico definido en `tasks.py`. Adicionalmente, el repositorio incluye un parser `compact` para peticiones sin espacios: usa el modelo original cuando la entrada contiene espacios o cuando la primera salida no valida; según la model card, activar siempre el adaptador redujo los aciertos exactos de 341 a 329 sobre 504 entradas originales, mientras que el enrutamiento preservó los 341.

## Capacidades

- Conversión de peticiones en coreano a JSON estructurado con `intent` y `slots`, cubriendo 60 intenciones y 55 tipos de slot de MASSIVE.
- Preservación literal de los valores extraídos del texto de entrada.
- Generación de texto en coreano dentro del dominio de la tarea (marcos semánticos de petición).
- Parser opcional `compact` para entradas sin espacios (coreano escrito sin separación entre palabras).
- Inferencia local sin endpoint alojado ni clave de API, mediante CLI incluida (`run.py`).
- No ejecuta acciones ni herramientas: solo produce la representación semántica.
- No dispone de tool calling genérico, visión, audio ni modo de razonamiento extendido más allá de la plantilla de chat sin think.

## Casos de uso

- Asistentes de voz en coreano: el modelo convierte transcripciones en marcos JSON de intención y slots que el backend valida antes de invocar acciones de alarma, calendario o clima.
- Enrutamiento de peticiones en aplicaciones de domótica: la salida estructurada permite mapear la intención a un comando concreto y extraer parámetros como fecha, ciudad o tipo de alarma.
- Preprocesado para pipelines de agentes: el JSON generado sirve como entrada a un planificador posterior que decide si la acción requiere confirmación del usuario.
- Análisis de tráfico de usuario: clasificación masiva de peticiones en coreano por intención y slots para métricas de producto o detección de temas frecuentes.
- Evaluación de sistemas de comprensión de lenguaje: el modelo puede usarse como referencia o baseline en tareas de slot filling e intent detection sobre MASSIVE.
- Prototipado local sin conectividad: al ejecutarse con pesos BF16 en CPU o GPU consumer, permite desarrollar y probar interfaces en coreano en entornos aislados.
- Normalización de entradas sin espacios: el parser `compact` facilita el tratamiento de texto coreano escrito sin separadores, habitual en mensajería.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Request JSON | MASSIVE 1.1 Korean official test (split test) | Exact intent-and-slot frame match | 70,1076 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6-7 GB para pesos de 3B más overhead de activaciones y KV cache; el tamaño del repositorio es de 12,8 GB, lo que incluye tokenizer, código y artefactos adicionales.
- GPU recomendadas: A100, H100 o L40S para despliegue con concurrencia; RTX 4090 o RTX 3090 para inferencia single-user en BF16.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM en BF16; con cuantización a 8 o 4 bits (no publicada en el repo) cabría en GPUs de 4-6 GB.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, CLI incluida (`run.py`), text-generation-inference (el repo está marcado como endpoints_compatible) y servidores compatibles con safetensors; no se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-RequestJSON-3B | 3B | No disponible | Request JSON (MASSIVE ko) | kanana-open-license | Hugging Face (repo público) |
| kakaocorp/kanana-2-3b-instruct | 3B | No disponible | Instrucciones generales en coreano | kanana-open-license | Hugging Face |
| Kanana-Korean-GroundedQA-3B (orqan137) | 3B | No disponible | QA con fundamento | kanana-open-license | Hugging Face |
| Kanana-Korean-News-3B (orqan137) | 3B | No disponible | Clasificación de temas de noticias | kanana-open-license | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas fuera de la familia Kanana en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre el dominio de las 60 intenciones y 55 tipos de slot de MASSIVE; peticiones fuera de ese conjunto pueden producir marcos incorrectos o inválidos.
- Un JSON válido no implica consentimiento del usuario: la aplicación debe validar etiquetas, valores y autorización antes de ejecutar cualquier acción.
- Riesgo de alucinación en valores de slots: la model card recomienda revisar cada resultado, incluso cuando el marco pasa la validación.
- El parser `compact` puede degradar la precisión si se activa siempre (de 341 a 329 aciertos exactos sobre 504 entradas originales en la prueba del autor).
- El idioma soportado es únicamente coreano; no se garantiza comportamiento en otros idiomas.
- La licencia kanana-open-license impone condiciones adicionales al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar.
- El stack de reproducción de benchmarks tiene avisos de dependencias conocidos y no está endurecido para producción; se recomienda entorno aislado y no cargar repositorios ni artefactos no confiables.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se documentan longitudes de contexto máximas ni cuantizaciones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B/blob/main/README_KO.md
- Skills del agente: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B/blob/main/skills/README.md
- Ejemplos de salida: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B/blob/main/examples/outputs.json
- Visor de ejemplos: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B/blob/main/examples/viewer.html
- Seguridad: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B/blob/main/SECURITY.md
- Contribución: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B/blob/main/CONTRIBUTING.md
- Atribución de datos: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B/blob/main/DATA_ATTRIBUTION.md
- Modelos hermanos: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B · https://huggingface.co/orqan137/Kanana-Korean-News-3B · https://huggingface.co/orqan137/Kanana-Korean-NLI-3B · https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions
