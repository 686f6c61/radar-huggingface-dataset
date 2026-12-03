# volantis-labs/moxie-intelligence-1

## Resumen

Moxie Intelligence 1 es un modelo de lenguaje derivado de Qwen3.5-9B, desarrollado por volantis-labs como motor local de la aplicación de notas de reunión Moxie. Se distribuye exclusivamente en formato GGUF cuantizado en precisión mixta (3,39 bits por peso) para ejecutarse en dispositivo mediante llama.cpp, lo que lo convierte en un modelo orientado al despliegue local y no a la inferencia en servidor.

El modelo parte de los 8.261.956.096 parámetros del Qwen3.5-9B original y ha sido ajustado específicamente para las peticiones que genera la aplicación Moxie, es decir, tareas de resumen, extracción y procesamiento de notas de reunión. Esta especialización implica que su comportamiento fuera de ese dominio puede ser inferior al del modelo base.

Es relevante por su enfoque: un modelo de casi 8.300 millones de parámetros comprimido a 3,5 GB, con tabla de tokens reducida a 163.866 entradas (eliminando escrituras china, japonesa, coreana, árabe, tailandesa, índicas y hebrea) y licencia GPL-3.0. Su disponibilidad es muy limitada (65 descargas, 0 likes) y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de atención no disponibles) |
| Parametros totales | 8.261.956.096 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precision mixta a 3,39 bits por peso: Q2_K 35%, Q3_K 45%, Q4_K 19%, Q5_K 1% |
| Idiomas soportados | ingles, aleman, frances, neerlandes |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (unico fichero: `moxie-intelligence-1.gguf`, 3.507.169.184 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B del equipo Qwen (Alibaba Cloud), publicado bajo licencia Apache 2.0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO en el modelo base o en el ajuste posterior.

La innovacion tecnica documentada es la cuantizacion mixta por tensor: cada tensor recibe un formato distinto segun su sensibilidad, con un 35% de los pesos en Q2_K, un 45% en Q3_K, un 19% en Q4_K y un 1% en Q5_K, resultando en 3,39 bits por peso y un fichero de 3,5 GB. Ademas, se ha reducido la tabla de tokens a 163.866 entradas eliminando los tokens de las escrituras china, japonesa, coreana, árabe, tailandesa, índicas y hebrea; el texto en esas escrituras se divide en bytes y produce resultados pobres. El fichero es solo texto, sin componente de vision, y requiere una compilacion de llama.cpp con soporte `qwen35`.

## Capacidades

- Generacion de texto conversacional en ingles, aleman, frances y neerlandes.
- Procesamiento de notas de reunion: resumen, extraccion y estructuracion de contenido, segun el ajuste para las peticiones de la aplicacion Moxie.
- Inferencia local en dispositivo mediante llama.cpp, sin dependencia de servicios en la nube.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del repositorio).
- No soporta vision (el fichero no incluye parte visual).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Notas de reunion en local: la aplicacion Moxie envia transcripciones o apuntes al modelo para generar resumenes y actas; es el escenario para el que fue ajustado y donde rinde mejor.
- Extraccion de acciones y decisiones: a partir de una transcripcion, el modelo puede estructurar tareas asignadas y acuerdos, aprovechando el ajuste especifico sobre peticiones de la app.
- Procesamiento de documentos en neerlandes, aleman o frances: el modelo cubre estas lenguas europeas, util para equipos multilingues en Belgica, Paises Bajos, Alemania o Francia.
- Despliegue en portatiles sin GPU dedicada: con 3,5 GB de fichero y cuantizacion de 3,39 bits, cabe en equipos de gama media y permite inferencia en CPU con llama.cpp.
- Herramientas de productividad offline: integracion en aplicaciones de escritorio que requieren privacidad total, ya que el modelo no necesita conexion a red.
- Prototipado de asistentes de reunion en entornos con requisitos de soberania de datos: al ejecutarse en dispositivo, el contenido sensible no sale del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 3,5 GB para los pesos mas el overhead de contexto y el runtime de llama.cpp; con contexto moderado, un presupuesto de 5-6 GB de memoria es realista.
- GPU recomendadas: no se especifican; al ser un GGUF para llama.cpp, funciona tanto en CPU como en GPU.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4070); tambien puede ejecutarse parcial o totalmente en CPU.
- Opciones de despliegue: llama.cpp con soporte `qwen35` (requisito explicito del autor); Ollama u otros frontends basados en llama.cpp si incorporan esa version del runtime. No se documenta soporte para vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moxie Intelligence 1 | 8,26 B | no disponible | GGUF 3,39 bits | GPL-3.0 | 65 descargas, repo de 3,5 GB |
| Qwen3.5-9B (base) | 8,26 B | no disponible | safetensors | Apache 2.0 | Modelo base publico de Alibaba Cloud |
| Alternativas de ~8-9 B en GGUF | no disponible | no disponible | GGUF | variable | no disponible |

La comparacion mas directa es con su modelo base Qwen3.5-9B: Moxie Intelligence 1 anade un ajuste especifico para la app Moxie y una cuantizacion agresiva, pero restringe idiomas, elimina vision y cambia la licencia a GPL-3.0. No se dispone de datos de rendimiento para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Especializacion estrecha: el autor advierte que el modelo esta ajustado para las peticiones de la app Moxie y que otros prompts pueden dar peores resultados que el modelo base.
- Idiomas limitados: solo ingles, aleman, frances y neerlandes; el texto en escrituras china, japonesa, coreana, árabe, tailandesa, índica o hebrea se divide en bytes y produce resultados pobres.
- Sin vision: el fichero es solo texto.
- Licencia GPL-3.0: es copyleft fuerte; el uso comercial es posible, pero integrarlo en productos propietarios puede obligar a liberar el codigo derivado. Revisar implicaciones antes de produccion.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; en tareas de resumen de reuniones, verificar siempre las salidas.
- Requiere una compilacion de llama.cpp con soporte `qwen35`; versiones sin ese soporte no cargaran el modelo.
- Cuantizacion agresiva (3,39 bits): la perdida de calidad frente al modelo base en precision completa no esta cuantificada.
- Sin benchmarks publicados ni adopcion significativa (65 descargas, 0 likes): madurez y soporte comunitario muy limitados.
- Sesgos: no documentados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/volantis-labs/moxie-intelligence-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
