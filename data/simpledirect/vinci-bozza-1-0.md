# simpledirect/Vinci-Bozza-1.0

## Resumen

Vinci Bozza 1.0 es un modelo de lenguaje de 9.409.813.744 parametros, publicado por SimpleDirect (Canada) como un fine-tune de Qwen/Qwen3.5-9B bajo licencia Apache-2.0. Se trata de un ajuste de disposicion ("disposition tune") y no de un reentrenamiento de capacidades: el objetivo declarado del autor no es hacer el modelo mas capaz, sino mas honesto, y medir el coste de ese ajuste. Los pesos completos se distribuyen fusionados en BF16, no como adaptador, e incluyen la torre de vision heredada del modelo base.

La arquitectura corresponde a `Qwen3_5ForConditionalGeneration`, con una torre de texto hibrida de atencion lineal y atencion completa, mas la torre `qwen3_5_vision` del base, congelada durante el fine-tune. El contexto configurado es de 262.144 tokens, si bien el autor advierte que es un limite de configuracion y no un resultado validado de contexto largo. El modelo es de tipo thinking: las etiquetas think estan activadas por defecto y pueden desactivarse.

Su relevancia actual reside en la transparencia del autor: la model card publica tanto las mejoras como las regresiones frente al modelo base, con una tabla de decision explicita sobre cuando usar el modelo y cuando no. El idioma principal es el ingles, con frances heredado del base y considerado best-effort. El repositorio ocupa 18,8 GB y existen builds GGUF en un repositorio companero, ninguno de ellos evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration`: torre de texto hibrida lineal/atencion completa mas torre de vision `qwen3_5_vision` |
| Parametros totales | 9.409.813.744 (760 tensores BF16, incluye torre de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (limite configurado en `config.json`, no validado) |
| Tipos de cuantizacion | BF16 safetensors en el repo principal; builds GGUF en repositorio companero, sin evaluar |
| Idiomas soportados | Ingles (principal); frances heredado del base, best-effort |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo separado |
| Tamano del repo | 18,8 GB (18.819.722.392 bytes) |
| Modalidades | Texto a texto (ruta soportada y evaluada); torres de vision y video heredadas y congeladas, sin medicion |
| Modelo base | Qwen/Qwen3.5-9B |
| Tipo de ajuste | Fine-tune fusionado (no adaptador) |
| Version | 1.0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y conserva su arquitectura hibrida: una torre de texto que combina capas de atencion lineal con capas de atencion completa, junto a una torre de vision independiente. Durante el fine-tune, las torres de vision y video del base se mantuvieron congeladas, de modo que el ajuste afecta unicamente a la parte de texto. Los pesos resultantes se publican fusionados en un unico `model.safetensors` en BF16.

El entrenamiento combina SFT (supervised fine-tuning) con DPO (Direct Preference Optimization) guiado por la "Constitution" de SimpleDirect, un enfoque de IA constitucional orientado a calibracion de seguridad y honestidad. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros del proceso. El autor insiste en que se trata de un ajuste de disposicion: no se buscaba mejorar el conocimiento del base, sino modificar su comportamiento ante preguntas dificiles, admitiendo explicitamente cuando no sabe algo.

## Capacidades

- Generacion de texto conversacional: dialogos multi-turno, redaccion y preguntas generales de conocimiento cotidiano.
- Razonamiento de tipo thinking: las etiquetas think estan activadas por defecto y pueden desactivarse para respuestas directas.
- Honestidad calibrada: el modelo declara desconocimiento en lugar de inventar, como resultado del entrenamiento constitucional.
- Punto de vista definido: mantiene una personalidad ("Vinci" y su personaje "Vero") y expresa posiciones propias.
- Aritmetica y codigo cotidianos: uso funcional en tareas simples, con revision humana del resultado.
- Tool calling basico: seleccion de una unica llamada a herramienta cuando esta aplica claramente.
- Capacidades multilingues limitadas: ingles como idioma principal y frances heredado del base.
- Vision: la torre existe en los pesos, pero no hay ninguna medicion publicada de entrada de imagen o video.

## Casos de uso

- Asistente conversacional personal: el modelo sostiene dialogos multi-turno con contexto amplio (hasta 262.144 tokens configurados) y un tono con personalidad definida, adecuado para interfaces de chat donde el usuario valora respuestas francas y no complacientes.
- Redaccion y borradores revisados por humanos: generacion de textos, correos y documentos donde el output lo lee una persona y no un parser estricto, aprovechando su calibracion hacia la honestidad.
- Respuestas con abyeccion de incertidumbre: sistemas de preguntas y respuestas donde es preferible un "no lo se" a una invencion, por ejemplo asistentes de documentacion interna o soporte de nivel informativo.
- Despliegue local y offline: inferencia en hardware propio sin salida de datos, gracias a los pesos abiertos Apache-2.0 y a los builds GGUF para llama.cpp u Ollama.
- Base para fine-tunes propios: al ser un modelo fusionado bajo Apache-2.0, se puede fijar la version, comparar diffs, cuantizar y reentrenar sin restricciones de licencia comercial.
- Seleccion puntual de herramientas: entornos donde basta con elegir una herramienta de un conjunto cuando aplica claramente, con validacion del resultado en el flujo de trabajo.
- Evaluacion de seguridad en investigacion: el modelo publica numeros de benchmarks de ataque adversarial, util como referencia en estudios de calibracion de seguridad, sin tratarlo como garantia.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona direccionalmente el comportamiento frente al base, sin cifras: mejoras en seguridad y honestidad, y regresiones en IFEval (la mayor de la ficha), BFCL (uso de herramientas multi-turno y decision de no usar herramienta), GSM8K y HumanEval, todos por debajo del modelo base. El autor indica ademas que no se registro la fecha de la ejecucion de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan aproximadamente 18,82 GB; a ello hay que sumar KV cache, contexto y batching. No se publican cifras de memoria en tiempo de ejecucion.
- GPU recomendadas: no especificadas por el autor. Por tamano, un modelo de 9,4B en BF16 requiere GPUs de 24 GB o mas (RTX 4090, L40S, A100 40 GB) para contexto moderado; con cuantizacion GGUF de 4-8 bits podria ajustarse en GPUs consumer de 12-16 GB.
- Cabe en GPU consumer: previsiblemente si, mediante builds GGUF cuantizados, aunque ninguno de ellos ha sido evaluado.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama a traves de los GGUF del repositorio companero; el autor no confirma soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vinci Bozza 1.0 | 9,41B | 262.144 (configurado) | Ajuste de disposicion y honestidad sobre Qwen3.5-9B | Apache-2.0 | Pesos abiertos en HF y GGUF |
| Qwen/Qwen3.5-9B | 9B (aprox.) | no disponible en la informacion | Modelo base generalista | Apache-2.0 | Pesos abiertos en HF |
| Alternativas de 7-9B de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con su propio modelo base, Qwen3.5-9B: Vinci Bozza mejora en seguridad y honestidad declaradas, pero regresiona en IFEval, BFCL, GSM8K y HumanEval. Para tareas de codigo, matematicas o agentes, el base o un modelo especializado resultan preferibles. No se dispone de datos de benchmarks para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Regresion en instrucciones estrictas: IFEval cae frente al base por el mayor margen de todas las regresiones; no es adecuado para JSON exacto, recuentos de palabras o formatos rigidos.
- Peor rendimiento agentico: el uso multi-turno de herramientas y la decision de no invocar ninguna herramienta empeoran respecto al base; no se recomienda para bucles de agentes autonomas.
- Menor rendimiento en codigo y matematicas: GSM8K y HumanEval quedan por debajo del base.
- Contexto no validado: los 262.144 tokens son un limite de configuracion, no un resultado medido de contexto largo.
- Vision sin medir: la torre de vision existe en los pesos pero no hay ninguna evaluacion de entrada de imagen o video; la ruta soportada es texto a texto.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la calibracion hacia la honestidad reduce pero no elimina el riesgo.
- Idiomas: ingles como idioma principal; el frances es best-effort y no hay soporte declarado de castellano.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero el autor advierte que no es una garantia de seguridad, un sistema de moderacion ni un control de cumplimiento normativo.
- Ausencia de soporte comercial: es una publicacion de pesos abiertos, no un producto certificado ni acreditado.
- GGUF sin evaluar: ninguna de las cuantizaciones del repositorio companero ha sido medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simpledirect/Vinci-Bozza-1.0
- GGUF: https://huggingface.co/simpledirect/Vinci-Bozza-1.0-GGUF
- Constitucion de SimpleDirect: https://guide.getsimpledirect.com/constitution
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
