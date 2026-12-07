# seneca-lm/SENECA-mini-preview

## Resumen

SENECA-mini-preview es un checkpoint de pesos abiertos de un modelo de lenguaje de 455,7 millones de parametros (etiquetado internamente como `looped_v4_450m`) desarrollado por el proyecto seneca-lm. Se trata de un transformer con nucleo recurrente ("looped transformer"), es decir, un bloque de capas que se aplica iterativamente un numero variable de veces, lo que permite escalar la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. El modelo se entrena de forma completamente abierta y descentralizada mediante Semi-Async DiLoCo, un optimizador Moonlight-Muon y un mecanismo de defensa bizantina de cuatro capas, con contribuciones de GPU de participantes externos.

En el momento de la ultima actualizacion del repositorio (7 de diciembre de 2026, ronda #27) el modelo habia procesado 810,9 millones de tokens de un objetivo de 25.000 millones, es decir, un 3,24% del entrenamiento previsto. Se distribuye como un checkpoint vivo que se actualiza cada hora mientras el entrenamiento esta en marcha, con pesos en formato safetensors, tokenizer BPE de 49.000 entradas para ingles, aleman y codigo, y licencia Apache 2.0.

Su relevancia es doble: por un lado, es un ejemplo practico de entrenamiento descentralizado realmente abierto, con dashboard publico y posibilidad de unirse con GPU propia; por otro, la arquitectura looped con atencion global mas ventana deslizante y FiLM por indice de bucle resulta un caso de estudio interesante para investigadores que exploran eficiencia parametrica. No obstante, al estar en una fase tan temprana (3,24% del entrenamiento), sus capacidades practicas son todavia muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (LoopedLM v4): 4 capas de entrada + nucleo looped de 14xk + 4 capas de salida; 36 capas efectivas con k=2, hasta 78 con k=5 |
| Parametros totales | 455.726.362 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 tokens mas atencion global; el ejemplo de generacion trunca a 512 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bfloat16/float32) |
| Idiomas soportados | ingles, aleman (y codigo, segun tokenizer EN+DE+Code) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), tokenizer en `tokenizer.json` |

Otros datos tecnicos: `d_model=1280`, atencion GQA con ratio 20:4, Value Residuals, Loop-Index FiLM, deep supervision y multi-token prediction (MTP) disponibles en la API del modelo, y tamano del repositorio de 1,8 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con una innovacion estructural central: un nucleo de 14 capas que se reaplica k veces (bucle), flanqueado por 4 capas de entrada y 4 de salida. Con k=2 produce 36 capas efectivas y con k=5 llega a 78, manteniendo fijo el numero de parametros (455,7 M). Combina atencion global con ventana deslizante de 2048 tokens, atencion agrupada con 20 cabezas de query y 4 de key/value, conexiones de valor residual y modulacion FiLM condicionada por el indice del bucle, lo que permite que cada iteracion del nucleo se comporte de forma distinta. El entrenamiento admite deep supervision y prediccion multi-token.

El entrenamiento es descentralizado: los nodos participantes calculan gradientes locales y el agregador los combina mediante Semi-Async DiLoCo con un optimizador externo Nesterov (OuterNesterovOptimizer), usando Moonlight-Muon como optimizador interno y una defensa bizantina de cuatro capas para tolerar nodos maliciosos o defectuosos. El dataset combina ingles, aleman y codigo con un tokenizer BPE de 49.000 entradas. En la ronda #27 se habian procesado 810.876.928 tokens (3,24% del objetivo de 25.000 millones) con una perplejidad de validacion en holdout privado de 63,67. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva basica en ingles y aleman, con calidad propia de un modelo en fase temprana de entrenamiento.
- Modelado de lenguaje y prediccion de siguiente token; el checkpoint incluye soporte de deep supervision y multi-token prediction en su interfaz.
- Generacion de codigo incipiente, dado que el tokenizer incluye codigo, aunque sin datos de evaluacion especificos.
- Razonamiento y conocimiento factual muy limitados: MMLU del 28,5% y LAMBADA del 11,5% en la ronda #25.
- Capacidad de profundidad adaptativa mediante el parametro k del nucleo looped (de 36 a 78 capas efectivas), ajustable en inferencia.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre transformers recurrentes: el modelo permite estudiar como afecta el numero de iteraciones del nucleo (k) a la calidad, comparando 36 frente a 78 capas efectivas con los mismos pesos, un experimento dificil de replicar en arquitecturas convencionales.
- Estudio de entrenamiento descentralizado: sirve como referencia reproducible de DiLoCo semi-asincrono con defensa bizantina, util para grupos que disenan infraestructuras de entrenamiento distribuidas.
- Pruebas de pipelines de agregacion y tolerancia a fallos: los checkpoints horarios y el codigo del agregador permiten validar estrategias de agregacion de gradientes en entornos con nodos heterogeneos.
- Prototipado de inferencia en hardware modesto: con 455,7 M de parametros en bfloat16 ocupa alrededor de 0,9 GB, por lo que cabe en cualquier GPU consumer y permite experimentar con decodificacion y truncado de contexto sin coste de infraestructura.
- Educacion y divulgacion: el dashboard publico y la posibilidad de unirse con `seneca-node join` lo convierten en un caso practico para explicar entrenamiento abierto y pesos vivos en cursos o talleres.
- Baseline para comparativas de eficiencia parametrica: util como punto de partida para medir perplejidad y benchmarks de modelos pequenos con arquitecturas alternativas.
- Generacion de texto de baja exigencia en ingles o aleman (relleno, completado de frases cortas) solo en entornos de prueba, nunca en produccion dado su estado de entrenamiento.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor en la ronda #25 (745,3 M de tokens, n=200 por benchmark):

| Benchmark | SENECA-mini-preview (%) |
|---|---:|
| LAMBADA (ultima palabra, exact match) | 11,5 |
| HellaSwag (4 opciones, normalizado) | 36,0 |
| PIQA (2 opciones, normalizado) | 55,0 |
| ARC-Easy (4 opciones, normalizado) | 37,0 |
| WinoGrande (2 opciones) | 57,0 |
| MMLU (4 opciones, normalizado) | 28,5 |
| Media de la suite de 6 | 37,50 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni comparaciones directas con otros modelos. La perplejidad de validacion en holdout privado es de 63,67 en la ronda #27.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en bfloat16 (455,7 M de parametros) y alrededor de 1,8 GB en float32; el repositorio completo ocupa 1,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para entrenamiento de nodos participantes se recomienda una GPU dedicada, aunque la informacion disponible no especifica minimos.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650, RTX 3050 y modelos integrados con memoria suficiente.
- Opciones de despliegue: el autor proporciona carga directa con PyTorch y el paquete `seneca-lm` (`build_model("looped_v4_450m")`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF la cuantizacion no esta disponible de fabrica.
- Latencia y throughput: no disponibles. La generacion del ejemplo es token a token con argmax y reenvia la ventana de 512 tokens en cada paso, lo que resulta ineficiente; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas por el autor. Como referencia de categoria (modelos pequenos de pesos abiertos), la informacion disponible no permite establecer una comparativa con datos verificados de rendimiento de SENECA-mini-preview frente a alternativas, por lo que se indica "no disponible". Cualquier comparacion seria prematura dado que el modelo ha visto solo el 3,24% de su presupuesto de entrenamiento.

## Limitaciones y advertencias

- Estado de entrenamiento muy temprano: 810,9 M de tokens de 25.000 M (3,24%), con perplejidad de validacion de 63,67; la calidad de generacion es baja y no apta para produccion.
- Riesgo elevado de alucinacion y de texto incoherente, coherente con un MMLU del 28,5% y un LAMBADA del 11,5%.
- Cobertura linguistica limitada a ingles y aleman; no hay soporte documentado de castellano.
- Contexto efectivo limitado: ventana deslizante de 2048 tokens mas atencion global, con truncado a 512 tokens en el ejemplo oficial.
- No hay pesos cuantizados (GGUF, AWQ, GPTQ) ni integracion con runtimes de inferencia estandar, lo que limita el despliegue.
- El checkpoint se actualiza cada hora y puede cambiar sin aviso; los resultados de benchmarks corresponden a rondas concretas (#25) y no al estado actual.
- El codigo de carga depende de un paquete instalado desde GitHub (`seneca-lm`), lo que introduce riesgo de reproducibilidad y de dependencias no versionadas.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo hace desaconsejable cualquier uso en produccion; no se documentan sesgos especificos, aunque al entrenarse con datos web en ingles y aleman es probable que herede sesgos de esas fuentes.
- No se documenta filtrado de datos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seneca-lm/SENECA-mini-preview
- Dashboard de entrenamiento en vivo: https://seneca-lm.net
- Codigo fuente y guia para unirse: https://github.com/seneca-lm/seneca-lm
