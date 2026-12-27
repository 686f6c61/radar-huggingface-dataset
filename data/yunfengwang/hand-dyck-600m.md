# yunfengwang/Hand-Dyck-600M

## Resumen

Hand-Dyck-600M es un transformer de 599.655.168 parametros (FP32, con solo 220.801 pesos distintos de cero) desarrollado por el usuario de Hugging Face `yunfengwang`, orientado a una unica tarea: completar prefijos de cadenas de parentesis balanceados (lenguajes de Dyck con los cuatro tipos `()`, `[]`, `{}` y `<>`). El modelo no se entrena con gradiente: sus tensores se generan de forma analitica y determinista mediante un script (`compile_model.py`) que codifica el algoritmo de cierre de parentesis en los pesos. Emplea la arquitectura `Qwen3ForCausalLM` estandar de Transformers y un vocabulario de 132 caracteres.

El interes del proyecto es experimental y divulgativo, en la linea de la investigacion sobre "LMs escritos a mano": demuestra que un modelo de lenguaje de arquitectura convencional puede ejecutar una tarea algoritmica exacta sin entrenamiento supervisado, con dos configuraciones (9,41M y 599,66M parametros) que obtienen el mismo resultado (250/250 aciertos exactos en una evaluacion greedy local sobre BBH Dyck Languages). Publicado el 27 de diciembre de 2026 bajo licencia Apache-2.0, su relevancia practica es muy acotada: no es un modelo de proposito general y no debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`, configuracion estandar de Transformers) |
| Parametros totales | 599.655.168 (FP32); 220.801 no nulos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens, incluyendo salida y caracteres especiales (limite indicado por el autor) |
| Tipos de cuantizacion | Solo FP32 validado; el autor advierte de que la baja precision no esta verificada y perjudica la exactitud en cadenas largas |
| Idiomas soportados | no disponible (vocabulario de 132 caracteres orientado a parentesis y plantilla de chat) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,4 GB, libreria `transformers`) |

## Arquitectura y entrenamiento

Se trata de un transformer causal estandar con cabecera `Qwen3ForCausalLM`, pero sin ningun proceso de entrenamiento: el autor escribe los tensores directamente con un script basado en NumPy, `tokenizers` y `safetensors`, que materializa el algoritmo de cierre de prefijos Dyck en los pesos. El modelo no lee ningun parametro previo de Qwen ni ejemplos de test; es un experimento independiente y no esta afiliado al equipo de Qwen.

El resultado es una red enorme y practicamente vacia: de los 599.655.168 parametros, solo 220.801 son distintos de cero, de modo que el tamano del modelo no refleja complejidad algoritmica alguna. El autor indica que la configuracion de 9,41M y la de 599,66M obtienen exactamente la misma puntuacion en el subtask evaluado. Para generar secuencias validas en cadenas largas son necesarios FP32 y un escalado RMS correcto; ni la baja precision ni otras longitudes de entrada han sido validadas.

## Capacidades

- Completado de cadenas de parentesis balanceados sobre los cuatro tipos de parentesis: `()`, `[]`, `{}` y `<>`.
- Entrada mediante prefijos validos; el modelo predice la secuencia de cierres esperada (por ejemplo, para `< ( [ ] { < >` la salida esperada es `} ) >`).
- Interfaz conversacional via `apply_chat_template` con un unico turno de usuario.
- Generacion determinista con decodificacion greedy (`do_sample=False`).
- Vocabulario de 132 caracteres orientado a simbolos de parentesis y plantilla de chat.
- No dispone de tool calling, capacidad de agente, razonamiento multietapa, vision, audio ni multilingueismo en sentido general.

## Casos de uso

- Validacion de prefijos Dyck en un aula o articulo tecnico: sirve como demostracion reproducible de que un transformer puede ejecutar un algoritmo exacto sin gradientes, util para explicar conceptos de interpretabilidad y construccion de modelos.
- Pruebas unitarias de una cadena de inferencia: al tener una salida esperada conocida (`} ) >`), puede usarse como smoke test para verificar que una instalacion de Transformers, PyTorch y CUDA produce resultados correctos en FP32.
- Evaluacion comparativa de precision numerica: permite medir como BF16, FP16 o cuantizacion a 8 y 4 bits degradan una tarea exacta frente a FP32, lo que resulta util para calibrar politicas de cuantizacion en pipelines propios.
- Investigacion sobre modelos escritos a mano: punto de partida para quienes quieren construir tensores analiticos propios y comparar configuraciones (9,41M frente a 599,66M) con el mismo comportamiento funcional.
- Generacion de datos sinteticos de prefijos y cierres: aunque el algoritmo es trivial, la salida del modelo puede servir como fuente de pares para experimentos de destilacion o de analisis de circuitos internos.
- Benchmark de referencia para tareas de cierre de parentesis: sirve como linea base "teorica" (exacta por construccion) con la que comparar modelos entrenados de proposito general en BBH Dyck Languages.

## Benchmarks y rendimiento

Unica evaluacion publicada por el autor: evaluacion local greedy sobre el subtask BBH Dyck Languages, con 250 de 250 completados exactos. La misma puntuacion se obtuvo con las configuraciones de 9,41M y 599,66M parametros.

| Benchmark | Hand-Dyck-600M | Hand-Dyck-9.41M |
|---|---|---|
| BBH Dyck Languages (evaluacion local greedy) | 250/250 | 250/250 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en FP32 obligatoria segun el autor: ~600M parametros implican unos 2,4 GB solo de pesos en FP32, mas memoria de activaciones.
- Cabe en GPU de consumo con 6-8 GB de VRAM o mas, como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, siempre que se mantenga FP32; tambien en CPU con suficiente RAM.
- GPUs de centro de datos (A100, H100, L4) son innecesarias dado el tamano, aunque funcionan sin problema.
- Despliegue mediante Transformers 4.57.6 con PyTorch 2.8 y `attn_implementation="eager"`, tal como indica la model card; el repositorio esta marcado como compatible con text-generation-inference y endpoints de Hugging Face.
- No hay datos de latencia ni throughput publicados. No se recomienda llama.cpp, Ollama ni cuantizacion 4/8 bits, porque la precision reducida no esta validada.
- El autor advierte: el contexto, incluyendo salida y caracteres especiales, debe limitarse a 1024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hand-Dyck-600M | 599,66M (220.801 no nulos) | 1024 tokens | 250/250 en BBH Dyck (greedy local) | Apache-2.0 | Hugging Face |
| Hand-Dyck-9.41M | 9,41M | no disponible | 250/250 en BBH Dyck (greedy local) | no disponible | Script del mismo autor |
| Modelos Qwen3 de proposito general | desde 0,6B en adelante | decenas de miles de tokens | no comparable; capacidad general frente a una unica tarea | Apache-2.0 en la mayoria de variantes | Hugging Face |

La comparativa relevante es con la propia variante pequena del experimento (mismo resultado con dos ordenes de magnitud menos de parametros). Frente a modelos Qwen3 entrenados de tamano similar, Hand-Dyck-600M solo es superior en el subtask que implementa por construccion; en cualquier otra tarea su rendimiento carece de sentido. No se dispone de datos publicados que comparen Hand-Dyck-600M con modelos entrenados especificamente en BBH Dyck.

## Limitaciones y advertencias

- Tarea unica: solo completa parentesis y no tiene capacidad de lenguaje general, razonamiento fuera de dominio, codigo ni conversacion de proposito general.
- Solo acepta prefijos validos con `()`, `[]`, `{}` y `<>`; cualquier otra entrada queda fuera de su dominio previsto.
- Contexto limitado a 1024 tokens, incluida la salida y los caracteres especiales.
- FP32 con escalado RMS correcto es requisito en cadenas largas; no esta validado el comportamiento en BF16, FP16 o cuantizacion.
- No hay informacion sobre sesgos; al no entrenarse con datos, no contiene sesgos adquiridos por corpus, pero tampoco dispone de ninguna salvaguarda.
- Riesgo de alucinacion: el modelo puede producir secuencias incoherentes si el prefijo o la longitud no son los esperados, ya que no ha sido validado en todos los rangos de longitud.
- Licencia Apache-2.0: permite uso comercial, pero el uso practico fuera del experimento es practicamente nulo.
- Requiere Transformers 4.57.6 y PyTorch 2.8; versiones distintas pueden romper la reproduccion.
- La model card incluye texto en chino que insiste en que el modelo solo cierra parentesis y en que el tamano del modelo no representa complejidad; dicha advertencia debe tomarse como parte de las limitaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunfengwang/Hand-Dyck-600M
- BBH Dyck Languages (BIG-Bench-Hard): https://github.com/suzgunmirac/BIG-Bench-Hard/blob/main/bbh/dyck_languages.json
- Background sobre hand-written LM (Vals.ai): https://www.vals.ai/research/hand-built-language-model
