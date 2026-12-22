# runmyai/Qwen4-35B-A3B-TokenWing

## Resumen
Qwen4-35B-A3B-TokenWing es una distribucion en formato GGUF del modelo Qwen4-35B-A3B de Qwen (Alibaba), empaquetada por runmyai para su runtime TokenWing. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros nominales y unos 3.000 millones activos por token, segun la nomenclatura A3B. La particularidad de esta ficha no es el modelo en si, sino el layout de pesos: el primer archivo GGUF se reorganiza para que los expertos puedan leerse directamente desde SSD, de modo que el modelo puede ejecutarse en equipos con menos memoria que su tamano total (~37 GB en disco).

La cuantizacion es la UD-Q4_K_XL de Unsloth, sin modificar, y se acompana de un archivo de proyeccion multimodal (mmproj BF16) para vision y de una tabla de n-gramas para decodificacion especulativa. El modelo declara una ventana de contexto de hasta 1 millon de tokens, con la mayor parte de la memoria de una conversacion larga residiendo en SSD. Esta pensado para el runtime TokenWing y la aplicacion Run My AI, que automatizan la descarga y configuracion en PC de consumo.

Su relevancia actual es practica: demuestra que un MoE de 35B puede desplegarse en hardware domestico mediante streaming de expertos desde almacenamiento, sin necesidad de VRAM equivalente al peso completo. La licencia es Apache 2.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; layout TokenWing con streaming de expertos desde SSD |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (denominacion comercial 35B-A3B) |
| Parametros activos | 3B aproximados (sufijo A3B); cifra exacta no disponible |
| Longitud de contexto | Hasta 1M tokens (segun model card) |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth); archivo de vision mmproj en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: pesos con layout TokenWing y tabla de n-gramas), mas mmproj BF16 y archivos de datos de TokenWing |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: solo una fraccion de los parametros (del orden de 3.000 millones) se activa por token, lo que reduce el coste computacional por paso frente a un modelo denso de tamano equivalente. La model card no detalla el numero de capas, el numero de expertos por capa ni el mecanismo de enrutamiento; esos datos no estan disponibles en la informacion proporcionada.

El entrenamiento del modelo base no se documenta en esta ficha: no se especifican tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion de esta distribucion es de inferencia: el primer GGUF reorganiza el layout de pesos para que los expertos se lean secuencialmente desde SSD, y se anade una tabla de n-gramas que habilita decodificacion especulativa (propuesta de varios tokens por paso verificados por el modelo). El runtime TokenWing gestiona el orden de capas, una lista de VRAM y una semilla de uso para decidir que porciones del modelo residen en memoria y cuales se transmiten desde disco.

## Capacidades
- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento y resolucion de tareas multi-paso, potenciado por la ventana de contexto de hasta 1M tokens.
- Capacidad multimodal de vision mediante el archivo mmproj BF16 (procesamiento de imagenes).
- Ejecucion de modelos MoE con memoria inferior al tamano total del modelo, gracias al streaming de expertos desde SSD.
- Decodificacion especulativa mediante tabla de n-gramas incluida en el paquete.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso
- Asistente conversacional local en PC de consumo: el modelo puede mantener conversaciones largas aprovechando el contexto de hasta 1M tokens, con la memoria de la conversacion almacenada mayoritariamente en SSD en lugar de VRAM.
- Analisis de documentos extensos: resumen y preguntas sobre contratos, informes o codigo de decenas de miles de lineas en una sola pasada, gracias a la ventana de contexto de 1M tokens.
- Procesamiento de imagenes en local: con el archivo mmproj BF16 se pueden describir capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Prototipado de agentes con memoria persistente: la combinacion de contexto largo y streaming desde disco permite mantener historiales de sesion extensos en equipos con 16-32 GB de RAM.
- Inferencia en entornos sin GPU dedicada: al residir los expertos en SSD, el modelo puede ejecutarse en portatiles o estaciones con grafica integrada, a costa de mayor latencia por token.
- Evaluacion de tecnicas de decodificacion especulativa: la tabla de n-gramas incluida permite medir aceleraciones de generacion frente a decodificacion autoregresiva estandar.
- Despliegue integrado en la aplicacion Run My AI: instalacion y ejecucion guiada para usuarios finales que quieren un MoE de 35B sin configurar manualmente cuantizaciones ni runtime.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware
- VRAM estimada: no disponible de forma exacta; con cuantizacion Q4_K_XL el peso completo ronda los 20-22 GB, pero el diseno TokenWing permite ejecutar con menos VRAM que el tamano del modelo, transmitiendo expertos desde SSD.
- Almacenamiento: el repositorio ocupa 37,1 GB; se recomienda SSD NVMe para que el streaming de expertos no penalice en exceso la latencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el diseno del runtime, el modelo esta orientado a PC de consumo, incluidas configuraciones con grafica integrada.
- Cabe en GPU de consumo: si, segun la model card, incluso en equipos con menos memoria que el tamano del modelo, siempre que se use el layout TokenWing.
- Opciones de despliegue: runtime TokenWing (https://github.com/runmyai/tokenwing) y aplicacion Run My AI (https://runmyai.org). Compatibilidad con llama.cpp, vLLM, Ollama o TGI: no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-TokenWing (esta ficha) | 35B nominales / ~3B activos | Hasta 1M tokens | Apache 2.0 | GGUF con layout TokenWing en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B nominales / ~3B activos | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B nominales / ~3B activos | No disponible | Apache 2.0 | GGUF estandar (UD-Q4_K_XL) en Hugging Face |

La diferencia frente al modelo base y a la cuantizacion estandar de Unsloth no esta en capacidades del modelo, sino en el formato de empaquetado: TokenWing reorganiza los pesos para streaming desde SSD y anade la tabla de n-gramas y los archivos de configuracion del runtime. No se dispone de datos de rendimiento comparativo entre las tres variantes.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo derivado de Qwen4, hereda los sesgos del modelo base, que no se detallan aqui.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como todo modelo generativo, puede producir contenido incorrecto con apariencia plausible, especialmente en contextos muy largos.
- Limitaciones de contexto: aunque se declara 1M tokens, la calidad de recuperacion en ventanas extremas no esta verificada en la informacion disponible.
- Idiomas soportados: no disponibles; conviene verificar el soporte multilingue del modelo base antes de usarlo en produccion.
- Rendimiento dependiente del disco: el streaming de expertos desde SSD hace que la latencia dependa del ancho de banda y la latencia del almacenamiento; discos lentos degradaran notablemente la generacion.
- Dependencia del runtime: el layout modificado del primer GGUF no es compatible con cargadores GGUF estandar; requiere TokenWing o Run My AI.
- Licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribucion a Qwen y Unsloth.
- Metadatos inconsistentes: el Hub declara 56.376.690.560 parametros frente a la denominacion comercial 35B-A3B; conviene revisar el modelo base para confirmar la cifra real.

## Enlaces
- Hugging Face: https://huggingface.co/runmyai/Qwen4-35B-A3B-TokenWing
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio TokenWing: https://github.com/runmyai/tokenwing
- Aplicacion Run My AI: https://runmyai.org
