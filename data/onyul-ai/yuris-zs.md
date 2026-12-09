# onyul-ai/YURIS-ZS

## Resumen

YURIS-ZS es una receta de inferencia zero-shot publicada por ONYULTEA (onyul-ai) que convierte dos modelos open-weight sin modificar en un clasificador de decisiones estructuradas. No es un checkpoint: el repositorio no contiene pesos, sino la descripción del método, las predicciones y la configuración de evaluación. El sistema responde tres tipos de decisión con distribución de probabilidad completa: elección única entre opciones (choice), sí/no con probabilidad (noul) y escala graduada (score).

Tecnicamente, YURIS-ZS combina por media aritmetica de log-probabilidades dos modelos: Quyet-1.0-Large (31B, cuantizado IQ4_XS) y amos-1-medium (9B, bf16). Para preguntas de tipo choice aplica rotacion ciclica de opciones sobre el modelo grande y promedia las probabilidades reordenadas. La fusion es de pesos iguales, sin ajuste por pregunta ni por opcion, y solo se selecciona un umbral de desempate de 0.05 nats sobre el split de entrenamiento.

Su relevancia es metodologica: demuestra que leer log-probabilidades de marcadores de respuesta en modelos open-weight, sin generacion ni fine-tuning, alcanza 0.8155 de accuracy en el benchmark LocalLLaMA/typed-decisions (2.000 decisiones), superando a cada componente por separado (0.7955 y 0.7570). Todo el split se procesa en una sola RTX 3090 en unos 40 minutos de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Receta de inferencia sobre dos transformers open-weight (no es un modelo entrenado) |
| Parametros totales | 31B (componente Quyet-1.0-Large) + 9B (componente amos-1-medium) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (componente 31B), bf16 (componente 9B) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica: el repositorio no contiene pesos; los componentes se usan en GGUF IQ4_XS y bf16 segun su publicacion original |

## Arquitectura y entrenamiento

YURIS-ZS no entrena ni ajusta ningun modelo. El pipeline consta de cuatro pasos. Primero, dos lecturas independientes: cada componente se evalua mediante la log-probabilidad de su marcador de respuesta, con una sola pasada por pregunta y sin generacion autoregresiva. Para preguntas choice, el componente de 31B responde una vez por cada reordenamiento ciclico de las opciones (hasta cuatro), y las probabilidades se rotan de vuelta a su orden original y se promedian. Segundo, fusion de pesos iguales: la puntuacion final es la media de los vectores de log-probabilidad de ambos modelos, sin correccion de prior, sin eliminacion de media de grupo y sin compuerta adaptativa. Tercero, regla de decision consciente de empates: cuando las dos probabilidades superiores estan dentro de un margen de 0.05 nats y la segunda corresponde a una opcion anterior en el orden, se intercambian. Cuarto, temperatura de salida constante de 1.333 por numero de componentes, que no altera la respuesta.

El unico parametro ajustado sobre datos es el margen de desempate (0.05 nats), seleccionado sobre el split train (1.200 casos, 6.000 decisiones) con una rejilla definida de antemano. No hay pesos de fusion ajustados. El autor declara explicitamente que esta variante se identifico con un diagnostico que uso etiquetas de test y que es el mejor candidato de CANDIDATES.md por accuracy en test, por lo que los ultimos digitos deben leerse con cautela de seleccion. La receta no usa etiquetas de test en su configuracion.

## Capacidades

- Clasificacion zero-shot con distribucion de probabilidad completa en tres formatos: choice (una opcion entre varias), noul (si/no con probabilidad) y score (escala graduada con distribucion).
- Calibracion de probabilidades: reporta ECE de 0.1148 con 10 bins, Brier de 0.0605 y KL de 0.1249 frente al gold.
- Rotacion de opciones para mitigar el sesgo de posicion en preguntas de eleccion multiple.
- Desempate controlado para gold empatado entre dos opciones.
- Procesamiento por lotes sin generacion, lo que reduce coste computacional frente a enfoques generativos.
- Idiomas: ingles y coreano.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento extendido: es un clasificador de decisiones, no un modelo conversacional.
- No expone prompts ni codigo; solo predicciones y configuracion.

## Casos de uso

- Moderacion de contenido con umbral probabilistico: el tipo noul devuelve una probabilidad calibrada de que un texto viole una politica, lo que permite fijar umbrales operativos sin reentrenar.
- Enrutamiento de tickets de soporte: con choice se asigna cada ticket a una cola (facturacion, tecnico, cuenta) y la distribucion completa permite derivar a revision humana cuando la confianza es baja.
- Encuestas y anotacion semiautomatica: el tipo score genera una distribucion sobre una escala Likert, util para preetiquetar grandes volumenes y priorizar la revision humana por incertidumbre.
- Triaje en pipelines de datos: clasificar pares pregunta-respuesta como validos o invalidos (noul) antes de incorporarlos a un dataset de entrenamiento.
- Evaluacion de respuestas de LLM: puntuar salidas generadas en una escala graduada (score) como señal automatica de calidad en un ciclo de evaluacion.
- Investigacion en calibracion: la receta sirve como linea base reproducible para estudiar fusion de log-probabilidades y sesgo de posicion en modelos open-weight, dado que publica predicciones, configuracion y pre-registro.

## Benchmarks y rendimiento

Resultados sobre LocalLLaMA/typed-decisions, split test (400 casos, 2.000 decisiones), autoevaluados con la regla de referencia del benchmark:

| Metrica | YURIS-ZS | Componente 31B | Componente 9B |
|---|---|---|---|
| Accuracy | 0.8155 (1.631/2.000) | 0.7955 | 0.7570 |
| KL desde gold | 0.1249 | No disponible | No disponible |
| Brier | 0.0605 | No disponible | No disponible |
| ECE (10 bins) | 0.1148 | No disponible | No disponible |

Desglose por tipo de decision:

| Tipo | Accuracy | Aciertos |
|---|---|---|
| choice | 0.7933 | 476/600 |
| noul | 0.8783 | 527/600 |
| score | 0.7850 | 628/800 |

Compute: una RTX 3090 (24 GB), aproximadamente 40 minutos de GPU para todo el split (31B unos 30 minutos incluyendo rotaciones de opciones; 9B unos 5 minutos). Cifra de procesamiento por lotes, no latencia por peticion.

## Requisitos de hardware

- VRAM estimada: el componente de 31B en IQ4_XS ocupa aproximadamente 17-18 GB, y el de 9B en bf16 unos 18 GB; no necesitan cargarse simultaneamente si se ejecutan en dos fases.
- GPU: una RTX 3090 (24 GB) es suficiente segun el autor; tambien cabria en RTX 4090 (24 GB), A100 40/80 GB y H100.
- Consumer GPU: si, en tarjetas de 24 GB o mas. En 16 GB habria que recuantizar el componente grande, algo no documentado por el autor.
- Despliegue: el componente 31B se distribuye en GGUF (compatible con llama.cpp), por lo que puede servirse con llama.cpp u Ollama; el 9B en bf16 requiere un runtime tipo Transformers, vLLM o TGI. La receta en si no publica codigo de orquestacion.
- Throughput: aproximadamente 50 decisiones por minuto en una RTX 3090 para el split completo (2.000 decisiones en 40 minutos), incluyendo las rotaciones de opciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en typed-decisions | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YURIS-ZS (receta) | 31B + 9B | No disponible | 0.8155 | Apache-2.0 | Predicciones y configuracion publicas; sin pesos ni codigo |
| Quyet-1.0-Large (componente) | 31B | No disponible | 0.7955 | Apache-2.0 | Pesos publicos (GGUF IQ4_XS) |
| amos-1-medium (componente) | 9B | No disponible | 0.7570 | Apache-2.0 | Pesos publicos (bf16) |

No se dispone de datos publicados de otros sistemas comparables en este benchmark dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos, prompts ni codigo: no es replicable de forma directa a partir de este repo; solo se publican predicciones, configuracion y pre-registro en el dataset ONYULTEA/yuris-zs-typed-decisions.
- Riesgo de seleccion: la variante presentada se eligio con un diagnostico que uso etiquetas de test, y es la mejor de una lista de candidatos evaluada sobre los primeros 200 casos de test; los ultimos digitos de accuracy deben interpretarse con cautela.
- La autoevaluacion usa una reimplementacion propia de la regla de referencia del benchmark; la rescoring por los mantenedores esta pendiente (discusion #93 del dataset).
- ECE de 0.1148 indica calibracion imperfecta: las probabilidades no deben usarse como confianza absoluta en produccion sin recalibracion sobre datos propios.
- Solo ingles y coreano; sin soporte documentado para castellano.
- No es un modelo generativo ni conversacional: no soporta tool calling, agentes, vision ni razonamiento multi-paso.
- Depende de dos componentes de terceros cuyas relaciones con el benchmark son las que declaran sus autores; un cambio o retirada de esos pesos invalida la receta.
- Sin datos publicados de latencia por peticion, solo cifras de procesamiento por lotes.
- Licencia Apache-2.0 en la receta y en los componentes, lo que permite uso comercial, pero la ausencia de codigo limita su integracion directa.

## Enlaces

- Repositorio del modelo: https://huggingface.co/onyul-ai/YURIS-ZS
- Dataset con predicciones y configuracion: https://huggingface.co/datasets/ONYULTEA/yuris-zs-typed-decisions
- Benchmark: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Componente 31B: https://huggingface.co/chinhnc/Quyet-1.0-Large
- Componente 9B: https://huggingface.co/mukaddamzaid/amos-1-medium
- Sitio del autor: https://onyultea.kr
