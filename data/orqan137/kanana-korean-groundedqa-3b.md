# orqan137/Kanana-Korean-GroundedQA-3B

## Resumen

Kanana-Korean-GroundedQA-3B es un modelo de generacion de texto especializado en respuesta extractiva sobre documentos en coreano. Lo publica el usuario independiente orqan137 sobre el modelo base kakaocorp/kanana-2-3b-instruct, desarrollado por Kakao Corp. El modelo resuelve una tarea concreta: dada una pregunta y un documento de contexto que aporta la aplicacion, devuelve un objeto JSON con `{"answer": "<span textual>"}` o `{"answer": null}` cuando la respuesta no esta respaldada por el documento. La aplicacion es responsable de recuperar el documento; el modelo no hace retrieval.

Tecnicamente es un ajuste LoRA (rank 32, alpha 64) aplicado sobre las 32 capas del transformer del modelo base y fusionado en pesos BF16 independientes. Se entrenaron 54.001.664 parametros de adaptador, que tras la fusion forman un checkpoint de 3.180.636.672 parametros totales. Se distribuye como safetensors y se carga con `AutoModelForCausalLM` estandar de Transformers, sin codigo de modelo personalizado.

Su relevancia es practica: convierte un modelo instructivo generalista de 3B en un extractor de respuestas con salida estructurada y capacidad de abstenerse, algo util para pipelines RAG en coreano donde se necesita una salida JSON validable y trazable al texto fuente. La licencia es la kanana-open-license, no una licencia de codigo abierto estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), ajuste LoRA fusionado |
| Parametros totales | 3.180.636.672 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | kanana-open-license (license: other) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Kanana 2 3B Instruct, un transformer decoder-only de la familia Qwen3. Sobre el se aplico un ajuste LoRA de rank 32, alpha 64 y dropout 0.05 que adapta las proyecciones de atencion q/k/v/o y las proyecciones MLP gate/up/down en las 32 capas del transformer. Los pesos base permanecieron congelados durante el entrenamiento y las actualizaciones aprendidas se fusionaron en un checkpoint BF16 autonomo. No es un ajuste de parametros completos.

El conjunto de entrenamiento consta de 13.581 filas, con 747 filas de desarrollo y 5.841 de evaluacion. Se excluyeron 3.226 filas cuyo documento normalizado tambien aparecia en validacion, y la particion de desarrollo se hizo por hash de documento. La optimizacion usa perdida causal LM solo sobre la respuesta, AdamW, learning rate 1e-4, batch efectivo 32, 2 epocas y semilla 137; se selecciono el checkpoint de la epoca 2 por menor perdida de tokens de respuesta en desarrollo. El dataset de referencia es KLUE (klue/klue), en concreto la tarea MRC.

## Capacidades

- Generacion de respuestas extractivas: devuelve un span textual del documento proporcionado como valor de `answer`.
- Salida JSON estructurada: produce `{"answer": "..."}` o `{"answer": null}` con esquema validable (claves, tipos y etiquetas permitidas).
- Abstención ante preguntas no respondibles: detecta cuando el documento no respalda la respuesta y emite `null`.
- Respuesta a preguntas en coreano sobre documentos cortos suministrados por la aplicacion.
- Modo sin thinking: usa la plantilla de chat original no-think del modelo base.
- Integracion con Transformers y text-generation-inference; el repo incluye `run.py` con el prompt de evaluacion exacto.
- No realiza retrieval ni tool calling; el documento debe aportarlo la aplicacion.

## Casos de uso

- Pipelines RAG en coreano: la aplicacion recupera fragmentos de un corpus y el modelo extrae el span de respuesta, devolviendo JSON listo para validar en el backend.
- Atencion al cliente sobre base documental: con FAQ o manuales como contexto, el modelo responde citando el texto fuente y se abstiene cuando la consulta queda fuera del documento, reduciendo respuestas inventadas.
- Extraccion de datos de contratos o normativa coreana: dado un documento y una pregunta concreta (fechas, importes, condiciones), devuelve el fragmento literal que respalda el dato.
- Verificacion de respuestas en sistemas de QA: se usa como comprobador que confirma si una afirmacion esta soportada por el documento y devuelve el span o `null`.
- Procesamiento por lotes de documentos administrativos: al ser un modelo de 3B, cabe en una GPU consumer en BF16 o cuantizado, lo que permite procesar volumenes moderados con coste contenido.
- Generacion de datasets de QA grounded: sirve para etiquetar pares pregunta-respuesta extractivos sobre documentos coreanos con salida estructurada consistente.
- Moderacion de contenido documental: detecta preguntas no cubiertas por la fuente y las marca como no respondibles antes de escalar a un humano.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre KLUE MRC validation (5.841 ejemplos), con prompts identicos, decodificacion greedy y limite de 192 tokens. Metricas de generacion personalizadas, no el evaluador oficial del leaderboard KLUE. Valores en porcentaje.

| Metrica | Kanana original | Este modelo | Cambio (pp) |
|---|---:|---:|---:|
| Exact match segun referencia KLUE | 51,98 | 79,49 | +27,51 |
| ROUGE-W por caracteres (referencia KLUE) | 58,06 | 83,41 | +25,35 |
| F1 por tokens separados por espacios | 55,08 | 81,58 | +26,50 |
| JSON valido segun esquema | 98,89 | 100,00 | +1,11 |
| Precision de respondibilidad | 70,84 | 89,35 | +18,51 |
| No respondibles: abstencion correcta | 66,39 | 79,27 | +12,88 |

El intervalo de confianza bootstrap pareado al 95 % para el cambio en F1 por tokens es [+25,20, +27,90] puntos porcentuales (1.000 remuestreos, semilla 137). El split contiene 4.008 preguntas respondibles y 1.833 no respondibles; la abstencion correcta se mide solo sobre las no respondibles. El modelo base se evaluo zero-shot sin decodificacion restringida ni busqueda de prompt, por lo que la comparacion mide adaptacion a la tarea bajo un prompt fijo.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 6,4 GB de pesos mas overhead de activaciones y cache KV; en la practica conviene reservar 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,2 GB de pesos, con margen adicional para contexto.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1,6-2 GB de pesos, apto para GPUs de 4-6 GB.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090, RTX 3090 o L4 para despliegue en una sola GPU.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas en BF16 y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), text-generation-inference (el repo esta marcado como endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF, aunque el repo no los distribuye.
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-GroundedQA-3B | 3,18B | no disponible | QA extractiva coreano con JSON | kanana-open-license | Hugging Face |
| kakaocorp/kanana-2-3b-instruct | 3B (familia) | no disponible | Instructivo generalista coreano | kanana-open-license | Hugging Face |
| Qwen3 4B Instruct | 4B (familia) | no disponible | Instructivo generalista multilingue | licencia Qwen | Hugging Face |

Frente al Kanana 2 3B Instruct original, este modelo gana 26,50 puntos de F1 por tokens y alcanza el 100 % de JSON valido segun esquema en la evaluacion del autor, a costa de perder generalidad: solo responde en modo extractivo sobre documento suministrado. Frente a un instructivo multilingue como Qwen3 4B, la ventaja es la salida estructurada y la abstencion calibrada para coreano; la desventaja es el alcance limitado y la ausencia de soporte multilingue.

## Limitaciones y advertencias

- Alcance restringido a documentos coreanos cortos suministrados por la aplicacion; no hace retrieval ni razonamiento multi-paso.
- No se documentan sesgos conocidos; al derivar de un modelo coreano, el comportamiento fuera del dominio KLUE no esta evaluado.
- Riesgo de alucinacion: aunque el entrenamiento busca spans del contexto, no hay garantia formal de que la respuesta este copiada literalmente del documento.
- Las metricas son de generacion personalizadas y no equivalen al evaluador oficial del leaderboard KLUE; el autor lo indica explicitamente.
- Evaluacion con una sola semilla de entrenamiento y sin trafico de produccion ni evaluacion cross-domain.
- La licencia kanana-open-license no es una licencia de codigo abierto estandar; hay que revisar el archivo LICENSE antes de uso comercial.
- Solo soporta coreano; no se declara soporte de otros idiomas.
- El modelo no incluye tool calling ni function calling; la integracion con herramientas debe hacerla la aplicacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Definiciones de metricas KLUE baseline: https://github.com/KLUE-benchmark/KLUE-baseline/blob/main/klue_baseline/metrics/utils.py
- Reproduccion: REPRODUCE.md (en el repositorio del modelo)
- Metricas completas: benchmarks.json (en el repositorio del modelo)
- Ejemplos de salida: examples/outputs.json (en el repositorio del modelo)
- Resumen de entrenamiento: training_summary.json (en el repositorio del modelo)
