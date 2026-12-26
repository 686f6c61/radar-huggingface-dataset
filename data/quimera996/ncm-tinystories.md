# Quimera996/ncm-tinystories

## Resumen

ncm-tinystories es un checkpoint de generacion de texto entrenado desde cero con Next-Concept Modeling (NCM), una arquitectura presentada en el articulo arXiv 2610.14162 que genera texto de forma paralela y de grueso a fino. Lo publica el usuario Quimera996 como proyecto independiente, no afiliado a los autores del paper, con el objetivo de reproducir la receta oficial de NCM sobre el conjunto de datos TinyStories.

El modelo consta de dos piezas: un compresor (tokenizador semantico) que convierte 128 tokens en 12 niveles de codigos, y un generador que opera sobre esos conceptos con atencion por niveles y pesos EMA. El entrenamiento se hizo integramente en una unica RTX 4070, lo que lo convierte en un ejemplo reproducible de entrenamiento de un modelo NCM a escala de juguete.

Su relevancia es experimental: sirve para validar la implementacion de NCM, comparar curvas de perplejidad frente a los checkpoints oficiales y disponer de un checkpoint ligero (0,6 GB) compatible con el codigo upstream `generate.py` y `evaluate.py` de HazyResearch. La calidad medida es de perplejidad 18,40 en generacion, por debajo del release oficial de 15.000 updates (15,80) pero dentro del mismo orden de magnitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Next-Concept Modeling (NCM): compresor + generador con atencion por niveles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventanas de entrenamiento de 4.096 en el compresor; 128 tokens comprimidos a 12 niveles de codigos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (dataset TinyStories); no se declaran otros |
| Licencia | Apache 2.0 (codigo upstream NCM: MIT) |
| Formato de pesos | PyTorch (`generator.pt`, `tokenizer.pt`), BPE en pickle, `config.yaml` |

## Arquitectura y entrenamiento

NCM es un esquema de generacion de grueso a fino y paralela: un compresor aprende a representar 128 tokens de texto como jerarquias de 12 niveles de codigos conceptuales, y un generador predice esos conceptos con atencion por niveles en lugar de token a token. El autor sigue la receta del paper para el compresor (30.000 updates sobre ventanas de 4.096, unas 19 horas) y el calendario de la Tabla 6 del paper para el generador (coseno de 3e-4 a 3e-5 sobre 50.000 updates, 500 de warm-up, batch de 2.048, EMA de 0,999 y atencion por niveles). El generador se detuvo a los 15.000 updates, con unos 19,5 segundos por update y unas 80 horas totales en una RTX 4070.

Durante el entrenamiento se detecto un gradiente no finito en el update 14.293, antes de aplicar el paso; el autor reanudo desde el update 14.288 con semilla 43 en lugar de 42. Se probo ademas un cool-down de learning rate (2,5e-4 a 3e-6 entre los updates 15.000 y 17.000): mejora solo los pesos en crudo (18,87 frente a 19,38), mientras que los pesos EMA ya no mejoran, por lo que el checkpoint publicado conserva el EMA de 15.000. El tokenizador BPE tiene un vocabulario de 8.192 tokens. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles sencillo, orientada a historias cortas infantiles (estilo TinyStories).
- Generacion paralela y de grueso a fino mediante conceptos jerarquicos de 12 niveles.
- Prediccion autoregresiva sobre codigos de concepto con atencion por niveles.
- Compatibilidad directa con las herramientas upstream de HazyResearch (`generate.py` y `evaluate.py`).
- Evaluacion mediante perplejidad con GPT-2 large como modelo de referencia.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento.

## Casos de uso

- Validacion y reproduccion de la implementacion NCM: el checkpoint permite reproducir la curva de perplejidad del paper con el `evaluate.py` upstream y comprobar que un fallo de implementacion (por ejemplo, un error en el bucle de atencion por niveles) se traduce en una perplejidad claramente superior a 18,40 a los 15.000 updates.
- Banco de pruebas de generacion paralela: sirve para medir la ganancia de rendimiento de NCM frente a decodificacion token a token sobre un modelo pequeno, con la ventaja de que el compresor reduce 128 tokens a 12 niveles de codigos.
- Investigacion sobre tokenizacion semantica: el fichero `tokenizer.pt` se puede usar de forma aislada para estudiar como el compresor agrupa texto de TinyStories en conceptos y como cambia la representacion segun el nivel jerarquico.
- Entrenamiento en hardware de consumo: el repositorio publica la receta completa (batch, calendario, EMA, tiempos), lo que permite replicar el entrenamiento en una unica RTX 4070 y comparar curvas con las publicadas (22,24 a 5.000 updates, 19,67 a 10.000, 18,40 a 15.000).
- Generacion de historias cortas para pruebas de pipeline: con 0,6 GB de pesos, se puede integrar en un prototipo local de generacion de texto en ingles sencillo sin depender de GPU de datacenter.
- Estudio de estabilidad numerica en entrenamiento: el incidente del update 14.293 documentado por el autor sirve como caso de referencia para probar estrategias de recuperacion (reanudar desde un checkpoint previo con otra semilla).

## Benchmarks y rendimiento

Perplejidad de generacion (Gen. PPL, menor es mejor), evaluada con el `evaluate.py` upstream, GPT-2 large como modelo de referencia, 5 semillas x 256 muestras:

| Modelo | Updates del generador | Gen. PPL |
|---|---|---|
| Ours (EMA) | 15.000 | 18,40 +- 0,32 |
| Ours, pesos en crudo | 15.000 | 19,38 +- 0,43 |
| Ours + cool-down (EMA) | 17.000 | 18,43 +- 0,19 |
| Ours + cool-down, pesos en crudo | 17.000 | 18,87 +- 0,35 |
| Official 15k release | 15.000 | 15,80 +- 0,32 |
| Official October release | no disponible | 16,74 +- 0,49 |
| Official HEAD release (EMA) | 30.000 | 15,10 +- 0,38 |

Curva propia publicada por el autor: 22,24 a 5.000 updates, 19,67 a 10.000 y 18,40 a 15.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,6 GB, de modo que el checkpoint completo cabe con holgura en cualquier GPU de consumo con 8 GB o mas.
- GPU recomendadas: el entrenamiento se realizo en una RTX 4070; para inferencia en un modelo de este tamano es suficiente una GPU consumer (RTX 3060, RTX 4070, RTX 4090) o incluso CPU.
- Cabe en GPU consumer: si, segun el propio autor, que entreno el modelo en una RTX 4070.
- Opciones de despliegue: no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI; el despliegue documentado es el script `generate.py` del repositorio HazyResearch/ncm cargando el checkpoint local.
- Latencia y throughput estimados: no disponible para inferencia; el unico dato de computo es el de entrenamiento, con unos 19,5 segundos por update del generador en RTX 4070.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ncm-tinystories | no disponible | no disponible (12 niveles sobre 128 tokens) | Gen. PPL 18,40 (15.000 updates, EMA) | Apache 2.0 | Hugging Face, 0,6 GB |
| Official 15k release (NCM) | no disponible | no disponible | Gen. PPL 15,80 | MIT (upstream NCM) | Repositorio HazyResearch/ncm |
| Official October release (NCM) | no disponible | no disponible | Gen. PPL 16,74 | MIT (upstream NCM) | Repositorio HazyResearch/ncm |
| Official HEAD release (NCM, EMA) | no disponible | no disponible | Gen. PPL 15,10 (30.000 updates) | MIT (upstream NCM) | Repositorio HazyResearch/ncm |

El checkpoint de este autor se situa entre el release oficial de octubre (16,74) y el release oficial de 15.000 updates (15,80), a 2,6 puntos de perplejidad de este ultimo y a 3,3 puntos del HEAD de 30.000 updates.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con TinyStories, genera historias cortas y sencillas en ingles para ninos; no es apto para texto general, codigo, matematicas ni tareas de razonamiento.
- La perplejidad de generacion mide fluidez, no veracidad ni seguridad; el autor lo indica explicitamente en la model card.
- Riesgo de alucinacion en el sentido de que el modelo puede producir frases gramaticalmente coherentes sin contenido factual; no hay evaluacion de factualidad.
- No se declaran idiomas soportados distintos del ingles; no se ha validado su comportamiento fuera de TinyStories.
- Licencia del modelo Apache 2.0, pero el codigo upstream NCM es MIT y el dataset TinyStories es CDLA-Sharing-1.0; conviene revisar las condiciones de distribucion de datos si se reentrena o se redistribuyen derivados.
- El checkpoint publicado es un EMA de 15.000 updates, no el modelo convergido: la receta del paper apunta a 50.000 actualizaciones, y el HEAD oficial de 30.000 obtiene 15,10 frente a 18,40.
- Incidente documentado de gradiente no finito en el update 14.293, con reanudacion desde el 14.288 y cambio de semilla; no hay indicacion de que el checkpoint publique incorpore correcciones posteriores.
- No hay informacion sobre cuantizacion, despliegue en servidores de inferencia de alto rendimiento ni metricas de latencia, por lo que no se recomienda para produccion sin un estudio previo.
- Proyecto independiente no afiliado a los autores del paper; no hay revision por pares ni validacion externa de los resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Quimera996/ncm-tinystories
- Paper (arXiv): https://arxiv.org/abs/2610.14162
- Repositorio de entrenamiento: https://github.com/Quimera996/ncm-trainer
- Repositorio upstream NCM: https://github.com/HazyResearch/ncm
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
