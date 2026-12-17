# PiotrSty/HIP-agent-128k

## Resumen

HIP-agent-128k es un tokenizador de tipo byte-level BPE con un vocabulario de 128 000 tokens, desarrollado por PiotrSty y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje completo, sino un componente de tokenizacion optimizado especificamente para sesiones de agentes: definiciones de herramientas en JSON Schema, invocaciones de funciones y resultados de herramientas, que es el contenido que un modelo agente lee y escribe de forma habitual y que los tokenizadores de texto convencionales no comprimen de manera eficiente.

El tokenizador se entrena sobre datos de function calling de Hermes (esquemas JSON reales, llamadas y resultados) combinados con FineWeb-Edu para chat en ingles. El autor reporta una mejora de compresion del 20 % respecto a su tokenizador previo de 256 000 tokens y del 35 % frente a o200k (GPT-4o/5) en una sesion agentica sintetica en formato Slayer ChatML, con una compresion 2,2 veces mejor en las definiciones de herramientas (7,58 BPT frente a 3,48 BPT de o200k). Su relevancia radica en que reduce el coste en tokens de las sesiones de agentes, que son intensivas en JSON y en contexto largo (hasta 128k).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (sin regex, `use_regex=False`, lossless sobre 256 bytes) |
| Parametros totales | No disponible (es un tokenizador, no un modelo de pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | 128 000 tokens de vocabulario (el nombre 128k se refiere al tamano del vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (en) y polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers` de Hugging Face) |

## Arquitectura y entrenamiento

El componente es un tokenizador byte-level BPE con un vocabulario de 128 000 tokens y `use_regex=False`, es decir, sin division previa por fronteras de palabra. Esta configuracion es lossless sobre los 256 valores de byte, por lo que cualquier secuencia UTF-8 puede codificarse y decodificarse sin perdidas. El autor indica que probo vocabularios de 64k y 128k, y que 128k ofrece mejores resultados por disponer de mas espacio para esquemas JSON y vocabulario.

El entrenamiento combina dos fuentes: datos de function calling de Hermes (esquemas JSON Schema reales, llamadas a herramientas y resultados de herramientas) y FineWeb-Edu para chat en ingles. La innovacion principal es el sesgo del vocabulario hacia la sintaxis JSON de definiciones de herramientas, que es precisamente el fragmento de una sesion agentica con peor ratio de compresion en tokenizadores genericos.

## Capacidades

- Tokenizacion y detokenizacion lossless de texto UTF-8 arbitrario (256 bytes cubiertos).
- Compresion optimizada de definiciones de herramientas en JSON Schema, invocaciones de funciones y resultados de herramientas.
- Compresion de texto de chat en ingles y polaco.
- Integracion directa con la libreria `tokenizers` de Hugging Face mediante `Tokenizer.from_file("tokenizer.json")`.
- Uso como capa de tokenizacion en pipelines de agentes con tool calling y function calling.
- No es un modelo generativo: no produce texto, no razona, no ejecuta herramientas y no soporta vision ni audio.

## Casos de uso

- Reduccion de coste en sesiones de agentes: al comprimir mejor las definiciones de herramientas (7,58 BPT frente a 3,48 BPT de o200k en la medicion del autor), disminuye el numero de tokens consumidos por cada llamada a un LLM con tool calling, lo que abarata y acelera el bucle de agente.
- Aumento de la ventana efectiva en contexto largo: con un vocabulario especializado en JSON, una sesion agentica con muchas herramientas y resultados ocupa menos tokens, dejando mas margen dentro de una ventana fija.
- Pipelines de function calling en produccion: tokenizar de forma consistente esquemas JSON Schema y respuestas de herramientas para modelos entrenados con este tokenizador, evitando el desajuste entre tokenizador y formato de prompt.
- Fine-tuning de modelos agenticos: usar el tokenizador como base al entrenar modelos pequenos orientados a agentes en ingles y polaco, con vocabulario adaptado al dominio.
- Evaluacion de eficiencia de tokenizadores: servir como referencia para medir BPT (bits por token) en sesiones sinteticas de agentes en formato Slayer ChatML.
- Procesamiento de logs y trazas de agentes: tokenizar historiales de conversacion con llamadas a herramientas para analisis, indexado o calculo de costes por sesion.
- Aplicaciones multilingues en ingles y polaco: tokenizar texto de chat en ambos idiomas con un vocabulario que cubre las dos lenguas declaradas.

## Benchmarks y rendimiento

Medicion del autor sobre una sesion agentica sintetica en formato Slayer ChatML, con ponderacion `1 / (0.4/tools_bpt + 0.6/rest_bpt)` (herramientas al 40 %, resto de la sesion al 60 %):

| Tokenizador | Tools BPT | Rest BPT | ChatOutEval (formula) |
|---|---:|---:|---:|
| HIP-agent-128k | 7,58 | 3,39 | 4,36 |
| HIP-tokenizer 256k (anterior del autor) | 4,72 | 3,16 | 3,64 |
| o200k (GPT-4o/5) | 3,48 | 3,08 | 3,23 |

El autor reporta +20 % frente a su tokenizador previo de 256k y +35 % frente a o200k en la metrica agregada, y una compresion 2,2 veces mejor en definiciones de herramientas (7,58 BPT frente a 3,48 BPT de o200k). El propio autor advierte que la medicion es sobre una sesion sintetica y no sobre el ChatOutEval completo (159 millones de caracteres, Exgentic + Toolathlon), cuya evaluacion completa se publica en `GregA/chatouteval`.

## Requisitos de hardware

- No requiere GPU: es un tokenizador, se ejecuta en CPU.
- Memoria estimada: muy reducida (el repositorio ocupa 0,0 GB segun Hugging Face; solo contiene `tokenizer.json`).
- Despliegue: libreria `tokenizers` de Hugging Face en Python; tambien puede cargarse en entornos que consuman `tokenizer.json` (por ejemplo, transformers).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un BPE en CPU, la latencia es del orden de microsegundos a milisegundos por secuencia, pero no hay cifras publicadas.
- No cabe aplicar recomendaciones de GPU (A100, H100, RTX 4090) porque no ejecuta inferencia de red neuronal.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Tools BPT | Rest BPT | ChatOutEval | Licencia |
|---|---|---:|---:|---:|---:|---|
| HIP-agent-128k | 128 000 | Byte-level BPE orientado a agentes | 7,58 | 3,39 | 4,36 | Apache 2.0 |
| HIP-tokenizer 256k | 256 000 | Byte-level BPE previo del autor | 4,72 | 3,16 | 3,64 | No disponible |
| o200k (GPT-4o/5) | ~200 000 | BPE generalista de OpenAI | 3,48 | 3,08 | 3,23 | Propietaria |

Los valores de BPT son los reportados por el autor en su medicion sintetica; no hay comparativas independientes publicadas en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni ejecuta razonamiento; solo tokeniza.
- La evaluacion se basa en una sesion agentica sintetica en formato Slayer ChatML, no en el ChatOutEval completo (159 millones de caracteres); los numeros pueden no trasladarse a trazas reales.
- Idiomas declarados limitados a ingles y polaco; el rendimiento en castellano u otros idiomas no esta medido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0,0 GB: conviene verificar que `tokenizer.json` este efectivamente presente antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos de los datos de entrenamiento (Hermes, FineWeb-Edu) si se redistribuye el tokenizador.
- Al ser un tokenizador especifico, un modelo entrenado con otro vocabulario no puede intercambiarlo sin reentrenar los embeddings; solo es util con modelos entrenados o adaptados a este vocabulario.
- No hay pipeline declarado en Hugging Face ni demos publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-agent-128k
- Evaluacion completa de referencia citada por el autor: `GregA/chatouteval` (no se proporciona URL en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
