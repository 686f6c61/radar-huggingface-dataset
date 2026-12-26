# yassin4478/smol-course-projects

## Resumen

`yassin4478/smol-course-projects` no es un modelo de lenguaje entrenado desde cero, sino un repositorio de PEFT (adaptadores LoRA) que agrupa tres experimentos didacticos de ajuste fino derivados del curso Smol Course. El autor, yassin4478, entrena adaptadores sobre dos modelos base distintos: HuggingFaceTB/SmolLM3-3B (para tareas de texto) y HuggingFaceTB/SmolVLM2-2.2B-Instruct (para tareas de vision-lenguaje). Los tres experimentos cubren ajuste supervisado para razonamiento matematico con GSM8K, optimizacion directa de preferencias (DPO) con HH-RLHF y respuesta visual a preguntas (VQA) con ChartQA.

El alcance es deliberadamente piloto: cada ejecucion se hizo en una Google Colab T4 gratuita con 32 ejemplos de entrenamiento, 16 pasos de optimizador y 8 ejemplos de evaluacion. Los resultados son muy limitados y no permiten inferir rendimiento en benchmarks estandar ni generalizacion. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia actual es puramente educativa o de replicacion metodologica: sirve como plantilla practica para aplicar LoRA y PEFT con pocos recursos, no como alternativa a modelos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre SmolLM3-3B y SmolVLM2-2.2B-Instruct |
| Parametros totales | 3B (modelo base SmolLM3-3B) y 2.2B (modelo base SmolVLM2-2.2B-Instruct); parametros entrenables del adaptador no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | Adaptadores PEFT (configuracion y pesos del adaptador); base en safetensors (fuera del repositorio) |

## Arquitectura y entrenamiento

El proyecto no entrena arquitecturas propias: aplica adaptadores LoRA de bajo rango (libreria PEFT) sobre modelos base preentrenados. Los dos adaptadores de texto (unit1 y unit2) se cargan sobre SmolLM3-3B; el adaptador de vision-lenguaje (unit3) se carga sobre SmolVLM2-2.2B-Instruct. Los pesos base deben descargarse por separado, ya que el repositorio solo aloja los adaptadores, sus configuraciones, los ficheros de tokenizer o processor y las metricas asociadas.

El entrenamiento consiste en tres ejecuciones independientes en Colab T4 gratuita, cada una con 32 ejemplos de entrenamiento, 16 actualizaciones de optimizador y 8 ejemplos de evaluacion separados (los mismos antes y despues del ajuste). Unit1 aplica ajuste supervisado sobre GSM8K, unit2 aplica DPO sobre HH-RLHF y unit3 aplica VQA sobre ChartQA. No se realizo ajuste completo de los pesos base ni se emplearon HF Jobs. El README declara explicitamente que estas mediciones son pilotos pequenos y que no pueden sostener conclusiones sobre generalizacion ni rendimiento en leaderboards.

## Capacidades

- Generacion de texto sobre SmolLM3-3B mediante el adaptador unit1, orientado a razonamiento aritmetico elemental (respuesta numerica final de GSM8K).
- Ajuste por preferencias sobre SmolLM3-3B mediante el adaptador unit2 (DPO con HH-RLHF), orientado a alinear respuestas segun pares elegido/rechazado.
- Respuesta visual a preguntas sobre SmolVLM2-2.2B-Instruct mediante el adaptador unit3 (ChartQA), orientada a extraer respuestas exactas de graficos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento se limita a 32 ejemplos por ejecucion, insuficiente para habilitar razonamiento multi-paso fiable.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: ninguna documentada aparte de las tres tareas de ajuste descritas.

## Casos de uso

- Replicacion academica de LoRA y PEFT: el repositorio incluye notebook, guia de reproduccion y script de verificacion (`verify.py`), por lo que sirve como referencia para aprender a montar un adaptador sobre un modelo base en una T4 gratuita.
- Validacion de metodologia de DPO: unit2 permite inspeccionar como cambia la probabilidad logaritmica de respuestas elegidas frente a rechazadas tras 16 pasos de DPO, util para cursos o talleres de alineacion.
- Practica de VQA con modelos compactos: unit3 muestra el flujo completo de carga de un processor SmolVLM2 y evaluacion exact-match sobre ChartQA en un entorno de bajo coste.
- Comparacion de curvas de entrenamiento: los JSON de metricas de cada unidad permiten trazar perdidas y metricas secundarias para entender el efecto de diferentes objetivos (SFT, DPO, VQA) con el mismo presupuesto de computo.
- Prototipado de pipelines de evaluacion: los scripts de evaluacion con ejemplos reservados (los mismos antes y despues) sirven como base para construir protocolos de evaluacion reproducibles antes de llevar un adaptador a un benchmark completo.
- Demostracion de carga de adaptadores PEFT: el README detalla como cargar unit1 y unit2 sobre SmolLM3-3B y unit3 sobre SmolVLM2-2.2B-Instruct de forma independiente, util para quien necesite integrar adaptadores LoRA en un flujo propio.

## Benchmarks y rendimiento

Tabla extraida del README del autor. Cada fila compara el modelo base frente al adaptador ajustado sobre 8 ejemplos de evaluacion reservados.

| Unidad | Tarea y metrica | Base | Ajustado | Medida secundaria |
|---|---|---:|---:|---|
| 1 | GSM8K, numero final correcto | 3/8 | 4/8 | NLL media por token: 1,771 -> 1,182 (menor es mejor) |
| 2 | HH-RLHF, respuesta preferida | 3/8 | 3/8 | Log-prob elegida menos rechazada: 1,135 -> 1,288 (mayor es mejor) |
| 3 | ChartQA, respuesta exacta | 0/8 | 1/8 | NLL media por token: 6,308 -> 3,844 (menor es mejor) |

El propio autor advierte que se trata de mediciones piloto con 8 ejemplos y que no permiten establecer generalizacion ni rendimiento en leaderboards. No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica que las tres ejecuciones se realizaron en una Google Colab T4 gratuita (16 GB de VRAM en configuracion estandar), lo que sugiere que caben en GPU de consumo.
- GPU recomendadas: T4 verificada por el autor; otras GPU no documentadas.
- Cabe en GPU de consumo: si, segun la ejecucion reportada en T4; no se documentan pruebas en RTX 4090, A100 ni H100.
- Opciones de despliegue: carga via libreria `peft` sobre los modelos base; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | smol-course-projects | SmolLM3-3B (base) | SmolVLM2-2.2B-Instruct (base) | Otros adaptadores de curso Smol Course |
|---|---|---|---|---|
| Parametros | Adaptadores LoRA sobre bases de 3B y 2.2B | 3B | 2.2B | no disponible |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Rendimiento declarado | GSM8K 4/8, HH-RLHF 3/8, ChartQA 1/8 (8 ejemplos) | Referencia base en la tabla anterior | Referencia base en la tabla anterior | no disponible |
| Licencia | no disponible | no disponible en esta ficha | no disponible en esta ficha | no disponible |
| Disponibilidad | Hugging Face, repositorio pequeno sin descargas | Hugging Face | Hugging Face | no disponible |

No se dispone de datos suficientes para comparar con alternativas fuera del propio curso Smol.

## Limitaciones y advertencias

- Alcance experimental muy reducido: 32 ejemplos de entrenamiento y 8 de evaluacion por unidad; los resultados no indican comportamiento general, solo sobre el conjunto reservado.
- No hay pesos base incluidos: hay que descargar SmolLM3-3B y SmolVLM2-2.2B-Instruct por separado; el repositorio solo contiene adaptadores, configuraciones, tokenizer o processor y metricas.
- Licencia no declarada: no figura licencia en los metadatos ni en el README, lo que impide asumir uso comercial.
- Idiomas no declarados: no hay informacion que asegure soporte de castellano u otros idiomas.
- No se han ejecutado benchmarks completos, ejecucion de LLaVA en produccion ni envio a leaderboard, segun el propio autor.
- Riesgo de alucinacion y sesgos: no evaluados; con 16 pasos de optimizador no se puede medir su impacto.
- La comparativa entre adaptadores (unit1, unit2 y unit3) no es homogenea porque se montan sobre dos modelos base distintos.
- El número de descargas y likes es 0, por lo que no hay evidencia de uso real en la comunidad que respalde su fiabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yassin4478/smol-course-projects
- Descarga de adaptadores y reportes: https://huggingface.co/yassin4478/smol-course-projects/resolve/main/SmolResults.zip
- Notebook de reproduccion: SmolCourse.ipynb (referenciado en el README del repositorio)
- Guia de reproduccion: GUIDE.md (referenciado en el README del repositorio)
- Modelo base de texto: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo base de vision-lenguaje: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Datasets citados: https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/Anthropic/hh-rlhf y https://huggingface.co/datasets/HuggingFaceM4/ChartQA
