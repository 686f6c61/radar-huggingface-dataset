# orseliyas/accounting-qwen3-4b-lora-v4

## Resumen

El modelo `accounting-qwen3-4b-lora-v4` es un adaptador LoRA publicado por el usuario orseliyas sobre el modelo base cuantizado a 4 bits `mlx-community/Qwen3-4B-Instruct-2507-4bit`, de la familia Qwen3 de Alibaba. No se trata de un modelo completo, sino de un ajuste fino ligero (rank 16) orientado a un dominio muy concreto: contabilidad india, incluyendo TallyPrime, Excel, GST (impuesto sobre bienes y servicios), TDS (deducción en origen) e impuesto sobre la renta. El adaptador se distribuye en formato MLX y está pensado para ejecutarse en Macs con Apple Silicon.

El problema que aborda es el de un asistente contable especializado que pueda operar con precisión numérica en un dominio donde los errores de cálculo tienen consecuencias legales y fiscales. Para ello, el autor combina el adaptador con un mecanismo externo de calculadora y una hoja de reglas corta (aproximadamente 900 tokens), de modo que el modelo emite expresiones del tipo `<<expresion=resultado>>` que un componente externo resuelve para garantizar exactitud aritmética.

Es relevante ahora porque demuestra que un modelo pequeño de 4.000 millones de parámetros, ajustado con LoRA y apoyado en herramientas externas, puede igualar estadísticamente a un modelo mucho mayor (Qwen3-30B-A3B) en tareas contables especializadas, según los resultados reportados por el propio autor. El repositorio es de tamaño reducido (0,1 GB) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer Qwen3-4B-Instruct-2507, cuantizado a 4 bits en formato MLX |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-4B tiene aproximadamente 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El modelo base esta cuantizado a 4 bits; el adaptador se distribuye en precision propia de MLX (no especificada) |
| Idiomas soportados | Ingles (incluye Hinglish en los datos de evaluacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria mlx-lm); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas de atencion y MLP del modelo base Qwen3-4B-Instruct-2507, que a su vez es un transformer denso cuantizado a 4 bits para ejecucion en Apple MLX. El entrenamiento consistio en 300 pasos con una tasa de aprendizaje de 5e-5. Los datos de entrenamiento son problemas contables sinteticos en los que cada respuesta fue calculada por codigo Python, garantizando exactitud numerica en las etiquetas. El autor declara que no se empleo texto generado por modelos cerrados en el conjunto de entrenamiento.

La innovacion tecnica destacable no reside en la arquitectura, sino en el protocolo de inferencia: el modelo aprende a escribir cada calculo como `<<expresion=resultado>>`, de forma que un componente externo (la calculadora) intercepta cada signo igual, evalua la expresion y rellena el resultado. Este diseno de "calculadora en el bucle" reduce los errores aritmeticos propios de los modelos de lenguaje pequenos y permite obtener cifras exactas en un dominio donde la precision es critica.

## Capacidades

- Generacion de texto especializada en contabilidad india: TallyPrime, Excel, GST, TDS e impuesto sobre la renta.
- Razonamiento aritmetico asistido mediante el protocolo `<<expresion=resultado>>` con calculadora externa.
- Resolucion de problemas contables expresados en ingles informal y en Hinglish.
- Capacidad de mostrar el desarrollo del calculo ("short working") antes de la respuesta final.
- Soporte de prompt de sistema para fijar el rol de asistente contable.
- No se documenta soporte de tool calling nativo, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidades multilingues limitadas al ingles y al Hinglish segun los datos de evaluacion.

## Casos de uso

- Calculo de valor imponible a partir de un importe con GST incluido: el modelo descompone la operacion y delega la aritmetica en la calculadora externa, lo que resulta adecuado porque evita errores de redondeo en facturas.
- Resolucion de dudas sobre tipos y reglas de TDS: el adaptador se apoya en la hoja de reglas corta para responder consultas frecuentes de contables y CAs, con la ventaja de que el modelo base pequeno cabe en un Mac.
- Asistencia en el manejo de TallyPrime: generacion de explicaciones paso a paso sobre asientos, vouchers y conciliaciones, aprovechando el ajuste especifico del dominio.
- Formulas y plantillas de Excel para tareas contables: el modelo puede proponer expresiones y calculos que luego se verifican con la calculadora, lo que es util en hojas de calculo fiscales.
- Apoyo en la preparacion de la declaracion del impuesto sobre la renta: resumen de conceptos y comprobaciones intermedias, siempre con la advertencia de verificar contra la ley vigente.
- Formacion y autoaprendizaje para estudiantes de contabilidad: el modelo muestra el desarrollo del calculo, lo que facilita entender el razonamiento detras de cada cifra.
- Prototipado local en Mac para despachos contables: al ejecutarse con MLX sobre Apple Silicon y ocupar un repositorio de 0,1 GB, permite desplegar un asistente interno sin depender de la nube.

## Benchmarks y rendimiento

Los resultados proceden de dos conjuntos de preguntas escritas a mano en ingles informal y Hinglish, ninguna presente en los datos de entrenamiento.

| Configuracion | hw1 (54 preguntas) | hw2 (34 preguntas) |
|---|---|---|
| Qwen3-4B base, sin reglas ni calculadora | 31,5 % | 41,2 % |
| Qwen3-30B-A3B + hoja de reglas completa de 5.000 tokens | 70,4 % | 79,4 % |
| Este adaptador + lookup de reglas + calculadora | 79,6 % | 76,5 % |

El autor senala que la diferencia frente al modelo de 30B no es estadisticamente significativa (test de signos emparejado, p = 0,60), por lo que la afirmacion justa es que "iguala a un modelo mucho mayor con un prompt de unos 900 tokens", no que lo supere. Ademas, advierte que estas puntuaciones dependen del lookup de reglas y de la calculadora; sin ellos, los resultados serian inferiores.

## Requisitos de hardware

- VRAM estimada: al estar el modelo base cuantizado a 4 bits y pesar el repositorio del adaptador 0,1 GB, el conjunto cabe en la memoria unificada de un Mac con Apple Silicon; no se dispone de cifras exactas de VRAM.
- GPU recomendadas: el adaptador esta disenado para MLX sobre Apple Silicon (M1, M2, M3, M4 y posteriores). No se documenta soporte para GPU NVIDIA en este repositorio.
- Cabe en hardware de consumo: si, en equipos Mac con memoria unificada suficiente para el modelo base de 4 bits; no se especifica el minimo exacto.
- Opciones de despliegue: `mlx-lm` mediante `mlx_lm.generate` con `--adapter-path`; no se documenta vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas contables | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| accounting-qwen3-4b-lora-v4 (este) | ~4.000 M (base) + LoRA r16 | No disponible | 79,6 % / 76,5 % (hw1/hw2, con reglas y calculadora) | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | No disponible | 31,5 % / 41,2 % (sin reglas ni calculadora) | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B | ~30.000 M totales (MoE) | No disponible | 70,4 % / 79,4 % (con hoja de reglas de 5.000 tokens) | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos frente a otros asistentes contables especializados.

## Limitaciones y advertencias

- Los tipos y reglas fiscales cambian cada ano; el autor advierte explicitamente de que toda respuesta debe verificarse contra la legislacion vigente.
- El modelo no constituye asesoramiento fiscal ni legal.
- Las puntuaciones reportadas dependen de un lookup de reglas y de una calculadora externos; el repositorio solo contiene el adaptador y, sin esas piezas, el rendimiento esperado es menor.
- El alcance linguistico se limita al ingles y al Hinglish; no se documenta soporte de castellano ni de otros idiomas.
- El dominio esta acotado a la contabilidad india (GST, TDS, TallyPrime, impuesto sobre la renta); fuera de ese ambito el adaptador no aporta ventajas sobre el modelo base.
- Riesgo de alucinacion en cifras y referencias normativas si no se aplica el protocolo de calculadora y la verificacion humana.
- El adaptador solo es utilizable con el modelo base exacto `mlx-community/Qwen3-4B-Instruct-2507-4bit` y con la libreria MLX; no es portable directamente a otros formatos.
- No se documentan sesgos especificos, pero al entrenarse con datos sinteticos podria no reflejar la variabilidad de casos reales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orseliyas/accounting-qwen3-4b-lora-v4
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
