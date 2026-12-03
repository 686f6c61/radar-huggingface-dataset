# unnamedvariable/inkling-2-mini-tweet-writer

## Resumen

Inkling-2-Mini Tweet Writer es un adaptador LoRA de rango 32 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario independiente unnamedvariable. Su funcion es convertir una nota breve de 8 a 18 palabras (denominada "spark") en un borrador de publicacion para X/Twitter con un tono casual y de apariencia humana. No es un modelo completo, sino un ajuste fino ligero que se carga sobre el modelo base y hereda sus capacidades generativas.

El adaptador se entrena en dos fases: un ajuste supervisado (SFT) sobre 619 tuits reales de 64 cuentas, seguido de un pulido por muestreo de rechazo (ReST) en el que se seleccionan borradores que superan filtros de deteccion de texto IA, fidelidad a la nota original y control de muletillas de redactor. Es una reproduccion independiente del adaptador `poseljacob/Inkling-2-Mini-tweet-v5`, entrenada con Tinker y los scripts y dataset publicados por el autor original.

La relevancia del modelo es acotada: se trata de una pieza de investigacion sobre deteccion de texto generado y sobre estilo de escritura en redes, con cero descargas y un unico "like" en el momento de la consulta. El modelo base es un MoE de 26.000 millones de parametros totales, por lo que el adaptador exige el hardware necesario para ejecutar Inkling-2-Mini completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 26B en el modelo base; el adaptador LoRA es de rango 32 (numero de parametros del adaptador no disponible) |
| Parametros activos | no disponible (corresponde al modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (la model card no declara idiomas; los datos de entrenamiento son tuits en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 entrenado con la libreria PEFT sobre el modelo base Inkling-2-Mini, un transformer con arquitectura de mezcla de expertos (MoE) de 26.000 millones de parametros totales. El entrenamiento se realizo en Tinker, la plataforma de Thinking Machines, siguiendo los scripts publicados por el autor del adaptador original.

El proceso consta de dos etapas. Primero, un SFT de 3 epocas sobre 619 tuits reales de 64 cuentas, cada uno emparejado con una nota "spark" dispersa del dataset `poseljacob/tweet-human-vs-ai-v5`. Despues, un pulido por muestreo de rechazo (ReST): se generaron 8 borradores por cada una de 260 notas (2.080 borradores en total) y se conservaron solo los que superaban cuatro filtros: una compuerta de voz basada en regex que rechaza antithesis y muletillas de redactor, una comprobacion de fidelidad por palabras clave contra la nota, un ensamblado de tres detectores humano-vs-IA con umbral p_human >= 0,55, y una verificacion de logica y fidelidad por LLM. Quedaron 156 ganadores, sobre los que se entreno un nuevo LoRA durante 3 epocas con los 619 tuits reales mas los ganadores contados dos veces. La diferencia respecto al original es que el predictor de "hits" del autor no es publico, por lo que los ganadores se ordenaron solo por puntuacion del detector.

## Capacidades

- Generacion de texto breve orientada a publicaciones de X/Twitter a partir de una nota de 8 a 18 palabras.
- Reformulacion y parafrasis fiel a la nota original, sin inventar hechos ni angulos nuevos.
- Estilo de salida en minusculas, con saltos de linea y registro casual.
- No incorpora tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingues no declaradas; el entrenamiento se basa en tuits en ingles.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Uso previsto secundario: investigacion sobre deteccion de texto generado por IA.

## Casos de uso

- Borradores de publicaciones propias: el adaptador convierte una nota breve en un tuit con tono casual, adecuado para creadores que quieren mantener una voz informal sin escribir desde cero.
- Investigacion en deteccion de texto IA: sirve como generador controlado para probar clasificadores humano-vs-IA, dado que su entrenamiento incluye filtros explicitos contra detectores.
- Estudio de estilo y voz en redes sociales: permite analizar como se reproduce el registro de un grupo concreto de cuentas (64 autores, con un 22% de los datos de un unico autor).
- Generacion de variantes de un mismo mensaje: a partir de una nota semilla se pueden producir borradores alternativos para elegir el mas adecuado antes de publicar.
- Pruebas de fidelidad en parafrasis: util para evaluar hasta que punto un modelo ligero mantiene el contenido de una nota corta sin anadir informacion.
- Experimentacion con PEFT y Tinker: sirve como ejemplo reproducible de un pipeline SFT + ReST sobre un modelo MoE grande con adaptadores de bajo rango.

## Benchmarks y rendimiento

Los datos proceden de 71 notas reservadas de 10 autores no vistos, puntuadas con el ensamblado de detectores del propio autor. Son puntuaciones autoevaluadas.

| Metrica | Este adaptador | Original v5 |
|---|---:|---:|
| p_human media | 41,9% | 40,5% |
| Borradores con p_human >= 0,5 | 40,8% | no disponible |
| Sin antithesis | 100% | 100% |
| Sin muletillas de IA | 98,6% | 100% |
| Fidelidad a los hechos | 93,0% | 95,8% |

Advertencia del autor: los filtros ReST usan el mismo detector que luego puntua, por lo que las cifras miden el ajuste a ese detector y no la calidad humana real de los tuits. En el mismo detector, los tuits humanos reales del conjunto de evaluacion promedian solo un 59,5%.

## Requisitos de hardware

- El adaptador no se puede ejecutar de forma aislada: requiere cargar el modelo base Inkling-2-Mini de 26B parametros totales (MoE).
- VRAM estimada: no disponible en la informacion proporcionada; depende de la cuantizacion y del numero de expertos activos del modelo base.
- GPU recomendadas: no disponible; para un MoE de 26B en precision completa se requieren aceleradores de clase A100/H100, y el ajuste en GPU de consumo depende de la cuantizacion del base.
- Despliegue: el adaptador es PEFT, por lo que se integra con frameworks compatibles con LoRA (por ejemplo, transformers + PEFT); opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| unnamedvariable/inkling-2-mini-tweet-writer | LoRA r32 sobre base de 26B | no disponible | Apache 2.0 | Reproduccion independiente; 0 descargas |
| poseljacob/Inkling-2-Mini-tweet-v5 | LoRA sobre base de 26B | no disponible | no disponible | Adaptador original; incluye predictor de hits no publico |
| thinkingmachines/Inkling-2-Mini | 26B (MoE) | no disponible | no disponible | Modelo base sin ajuste especifico para tuits |

## Limitaciones y advertencias

- Las metricas de evaluacion son autoevaluadas y estan sesgadas por el uso del mismo detector en el filtrado y en la puntuacion.
- El modelo a veces malinterpreta la nota o anade una frase vulgar; el autor recomienda leer cada borrador antes de publicar.
- Ignora indicaciones de tono como "sarcastico" y no inventa chistes ni angulos: el gancho debe estar en la nota de entrada.
- Los datos de entrenamiento son tuits publicos de cuentas reales, con aproximadamente un 22% procedente de un unico autor, por lo que el estilo refleja ese grupo concreto.
- Riesgo de sesgo derivado de la composicion del dataset y de un unico registro de escritura.
- Uso prohibido por el autor para suplantar a otras personas o para operar cuentas no autenticas.
- Capacidades multilingues no declaradas; el rendimiento fuera del ingles no esta documentado.
- La licencia Apache 2.0 se aplica al adaptador; deben verificarse las condiciones del modelo base para uso comercial.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/unnamedvariable/inkling-2-mini-tweet-writer
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador original reproducido: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Dataset de entrenamiento: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Plataforma Tinker: https://thinkingmachines.ai/tinker/
