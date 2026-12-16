# orqan137/Kanana-Korean-RequestJSON-3B

## Resumen
Kanana-Korean-RequestJSON-3B es un modelo generativo especializado en convertir peticiones en coreano a JSON estructurado con intención y slots, sin ejecutar ninguna acción. Lo publica el usuario independiente orqan137 (OR137) como derivado de kakaocorp/kanana-2-3b-instruct, el modelo instructivo de 3B de Kakao, mediante un ajuste LoRA de 54.001.664 parámetros repartidos por las 32 capas del transformer, que posteriormente se fusionan en pesos BF16 estándar. La tarea cubre 60 intenciones y 55 tipos de slot del corpus MASSIVE, preservando literalmente los valores extraídos del texto original.

El modelo resuelve un problema acotado pero muy frecuente en asistentes de voz y chatbots en coreano: transformar una frase libre en una estructura semántica verificable que la aplicación pueda validar antes de decidir si actúa. Es relevante porque muchos asistentes fallan precisamente en el paso de extracción de intención y slots, y este modelo ofrece un contrato de salida explícito con métricas declaradas sobre el split de test oficial de MASSIVE 1.1 en coreano.

Técnicamente es un transformer denso de la familia Qwen3 (se carga con `AutoModelForCausalLM` y pesos `Qwen3ForCausalLM`), de aproximadamente 3B parámetros, con licencia kanana-open-license y solo idioma coreano. El repositorio ocupa 12,8 GB e incluye pesos fusionados, tokenizador, CLI, definiciones de tarea y código de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 (`Qwen3ForCausalLM`), 32 capas |
| Parametros totales | Aproximadamente 3B (modelo base kanana-2-3b-instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (etiquetada como `other`) |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento
El modelo parte de kakaocorp/kanana-2-3b-instruct, un transformer denso de la familia Qwen3 con 32 capas. Sobre esa base se aplicó un ajuste LoRA de 54.001.664 parámetros en todas las capas del transformer (rango r=16, learning rate 6e-5, semilla 613), entrenado con 1.536 ejemplos del split de entrenamiento de MASSIVE ko-KR. Los adaptadores se fusionaron después en pesos BF16 independientes, de modo que el artefacto final se carga con `AutoModelForCausalLM` sin código de modelo personalizado ni adaptador separado.

La tarea de entrenamiento es la generación de un frame semántico con la forma `{"intent": "...", "slots": [{"name": "...", "value": "..."}]}`, usando el conjunto de 60 intenciones y 55 tipos de slot de MASSIVE y conservando la redacción original de los valores extraídos. La plantilla de chat empleada es la original sin modo de razonamiento (no-think), y la prompt de evaluación se documenta en `tasks.py`. El repositorio incluye además un parser opcional `compact` para peticiones en coreano sin espacios, que enruta al modelo original cuando la entrada contiene espacios o la primera salida no valida; según la model card, activarlo siempre redujo los aciertos exactos de 341 a 329 sobre 504 entradas originales, mientras que el enrutado preservó los 341.

## Capacidades
- Generación de JSON estructurado con intención y slots a partir de peticiones en coreano.
- Cobertura de 60 intenciones y 55 tipos de slot definidos por MASSIVE.
- Preservación literal de los valores extraídos del texto de entrada.
- Modo de salida sin razonamiento (plantilla no-think) orientado a producción.
- Parser opcional `compact` para entradas en coreano sin espacios.
- CLI incluido (`run.py`) que imprime `raw_output` y `parsed_output`.
- No ejecuta acciones ni herramientas: solo produce el frame semántico para revisión.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo fuera del coreano.

## Casos de uso
- Asistentes de voz en coreano: el modelo convierte una frase como una petición de alarma, calendario o clima en un JSON con intención y slots que el sistema valida antes de actuar, evitando ejecutar comandos ambiguos.
- Automatización de calendario y recordatorios: la aplicación recibe el intent y los slots (fecha, hora, título) y decide si crea el evento tras comprobar permisos y valores.
- Consultas de clima por voz: el frame extraído alimenta un backend meteorológico que resuelve la ubicación y la fecha antes de responder.
- Enrutado de peticiones en chatbots de atención al cliente: el JSON generado permite clasificar la intención del usuario y dirigir la conversación al flujo adecuado.
- Pipeline de validación previa a la ejecución: al separar la extracción semántica de la ejecución, el equipo puede auditar cada frame y registrar decisiones antes de lanzar cualquier acción.
- Evaluación y benchmarking de NLU en coreano: el modelo sirve como referencia reproducible sobre el split de test oficial de MASSIVE 1.1 ko-KR con la métrica de exact match de intención y slots.
- Normalización de entradas sin espacios: el parser `compact` permite procesar transcripciones de voz o mensajes rápidos donde el coreano aparece sin separación entre palabras.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Request JSON | MASSIVE 1.1 Korean official test (split test, n=512) | Exact intent-and-slot frame match | 70,1076 |

El resultado está declarado por el autor y marcado como no verificado (`verified: false`). La métrica exige coincidencia exacta de la intención y de los nombres y valores de los slots en orden. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con pesos BF16 de un modelo de aproximadamente 3B, el peso en memoria ronda los 6 GB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible; el repositorio incluye un lock de dependencias para CPU en Linux x86-64 con Python 3.12, lo que sugiere que la inferencia en CPU es viable para pruebas.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño de pesos BF16 sería esperable en tarjetas con 8 GB o más, pero no hay dato publicado.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, CLI `run.py` incluido y compatibilidad declarada con text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-RequestJSON-3B | ~3B | No disponible | 70,1076 exact match en MASSIVE 1.1 ko-KR test | kanana-open-license | Hugging Face, pesos safetensors |
| kakaocorp/kanana-2-3b-instruct | ~3B | No disponible | No disponible | kanana-open-license | Hugging Face |
| Otros derivados OR137 (GroundedQA, News, NLI) | ~3B | No disponible | No disponible | kanana-open-license | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no es posible.

## Limitaciones y advertencias
- El modelo solo cubre coreano; no se documenta soporte para otros idiomas.
- El alcance se limita a las 60 intenciones y 55 tipos de slot de MASSIVE; peticiones fuera de ese contrato pueden producir frames inválidos o incorrectos.
- Un JSON válido no implica consentimiento del usuario: la aplicación debe validar etiquetas, valores y autorización antes de ejecutar cualquier acción.
- Riesgo de alucinación en la extracción de slots: la model card advierte explícitamente de que incluso un frame válido puede ser erróneo y debe revisarse.
- El parser `compact` puede degradar la precisión si se activa siempre; el enrutado condicional es la opción recomendada.
- La licencia kanana-open-license es de tipo `other`; deben revisarse sus términos antes de uso comercial.
- El stack de dependencias para reproducir benchmarks tiene avisos de seguridad conocidos y no se considera una base endurecida para producción; se recomienda entorno aislado y no cargar repositorios, código Python, pickle o artefactos PT2 no confiables.
- Los resultados de benchmark están declarados por el autor y no verificados de forma independiente.
- No se documenta la longitud de contexto soportada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Perfil del autor: https://huggingface.co/orqan137
- Derivado D01 Grounded QA: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B
- Derivado D03 News Topics: https://huggingface.co/orqan137/Kanana-Korean-News-3B
- Derivado D04 Text Inference: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B/blob/main/README_KO.md
- Agent skills: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B/blob/main/skills/README.md
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
