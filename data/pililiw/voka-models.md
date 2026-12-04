# pililiw/voka-models

## Resumen

Voka models es un repositorio de modelos Core ML publicados por el desarrollador pililiw para Voka, un metodo de entrada de texto en ingles para macOS. No se trata de un modelo de lenguaje generalista, sino de una conversion del modelo jhu-clsp/ettin-decoder-17m (17 millones de parametros, desarrollado por el Johns Hopkins University Center for Language and Speech Processing) a un grafo Core ML reducido especificamente a una tarea de puntuacion de palabras candidatas. El modelo se ejecuta en el dispositivo del usuario, sin llamadas a servidores externos.

El problema que resuelve es concreto: dado el texto que precede al cursor, el modelo devuelve log P(palabra | contexto) para hasta seis palabras candidatas, sumando las probabilidades de los tokens de cada palabra y usando los ultimos 32 tokens como contexto. Esta senal se emplea para ordenar o filtrar sugerencias de autocompletado en el teclado. La relevancia es acotada pero clara para quien construya correctores o metodos de entrada ligeros en el ecosistema Apple: demuestra como adaptar un modelo de 17M a una tarea de scoring con un grafo minimo y pesos en float16.

El repositorio es de tamano practicamente nulo (0.0 GB reportados), con 9 descargas y 0 likes en el momento de la consulta, y se publico y actualizo el 1 de diciembre de 2026. La licencia es MIT, heredada del modelo original, e incluye la nota de copyright de la universidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (ettin-decoder-17m), convertido a Core ML |
| Parametros totales | 17 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens (ventana usada por el grafo de scoring) |
| Tipos de cuantizacion | Pesos en float16, computo en float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage) |

## Arquitectura y entrenamiento

El modelo subyacente es jhu-clsp/ettin-decoder-17m, un transformer decoder de 17 millones de parametros de la familia Ettin. Sobre esa base, la conversion a Core ML reduce el grafo a la tarea de scoring: recibe `context_ids` y `context_length` con los tokens previos al cursor, y `word_ids` y `positions` con los tokens de las palabras candidatas y las posiciones a puntuar, y devuelve `log_probs` con la log-probabilidad de cada token puntuado. La suma de esas log-probabilidades por palabra produce la puntuacion final de cada candidata.

Los pesos se almacenan en float16 mientras que el computo se realiza en float32. Segun la model card, en las peticiones de referencia la mayor diferencia respecto al modelo original en PyTorch es de 0.018 y la palabra con mejor puntuacion no cambia, lo que indica una perdida de precision despreciable para la tarea. No se detallan en la informacion disponible los datos de entrenamiento del modelo original, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; la model card remite al paper de jhu-clsp/ettin-decoder-17m para esos detalles. El tokenizador no se incluye en el repositorio: se debe usar el `tokenizer.json` original en la misma revision (`728fb5b6b3dc5916aa20829c027143ae8eca4eeb`).

## Capacidades

- Puntuacion de palabras candidatas: devuelve log P(palabra | texto antes del cursor) para hasta seis palabras por peticion.
- Suma de log-probabilidades por tokens: agrega la probabilidad de cada token de la palabra para obtener una puntuacion unica por candidata.
- Contexto corto: utiliza los ultimos 32 tokens del texto previo al cursor.
- Ejecucion en dispositivo: inferencia local en macOS mediante Core ML, sin dependencia de red.
- Versionado por carpetas: cada version del modelo ocupa una carpeta propia que no se modifica una vez usada por Voka.
- No dispone de generacion de texto libre, tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en metodos de entrada: el modelo puntua las palabras que el usuario esta escribiendo y permite ordenar las sugerencias del teclado segun el contexto previo, usando los 32 tokens de ventana.
- Correccion ortografica contextual: dado un texto y una lista de palabras candidatas, se elige la de mayor log-probabilidad, lo que ayuda a distinguir errores tipicos en funcion de la frase.
- Prediccion de siguiente palabra en editores de texto ligeros: integrado en un pipeline de sugerencias, el scorer prioriza candidatas coherentes con el contexto inmediato.
- Filtrado de candidatas en buscadores locales: en una app de notas o documentos, se reordena una lista de terminos sugeridos antes de mostrarlos al usuario.
- Teclados y apps de accesibilidad en macOS: al ejecutarse en Core ML y en el dispositivo, encaja en extensiones de teclado que no pueden enviar texto a servidores por privacidad.
- Prototipado de correctores para ingles en entornos Apple: sirve como componente de referencia para experimentar con scoring de palabras sin montar infraestructura de GPU.
- Evaluacion de tecnicas de conversion a Core ML: el repositorio incluye el script de conversion en `scripts/lm` del repositorio de Voka, util para replicar el proceso con otros modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de la conversion: en las peticiones de referencia, la diferencia maxima respecto al modelo en PyTorch es de 0.018 en log-probabilidad y la mejor palabra coincide.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo corre en el dispositivo mediante Core ML y un modelo de 17M en float16 ocupa del orden de decenas de megabytes.
- GPU recomendadas: no disponible; la ejecucion depende de los frameworks de Apple (Core ML, Metal) y no de GPU dedicadas.
- Cabe en hardware consumer: si, en cualquier Mac que soporte Core ML; el modelo es de tamano muy reducido.
- Opciones de despliegue: Core ML en macOS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voka models (ettin-decoder-17m-scorer) | 17M | 32 tokens | Scoring de palabras en Core ML | MIT | Hugging Face, 9 descargas |
| jhu-clsp/ettin-decoder-17m | 17M | no disponible | Modelo base en PyTorch | no disponible en esta ficha | Hugging Face |
| Otros correctores ligeros para teclados | no disponible | no disponible | Scoring o autocompletado | variable | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y pensado para texto en ingles; no soporta otros idiomas.
- Contexto muy corto: la ventana de 32 tokens limita la coherencia con textos largos y puede degradar las puntuaciones en parrafos extensos.
- Tarea restringida: no genera texto ni razona; solo puntua palabras candidatas, por lo que no sirve como modelo de chat o de codigo.
- Perdida de precision por la conversion: aunque la diferencia maxima reportada es de 0.018, existe una desviacion respecto al modelo original en PyTorch.
- Tokenizador no incluido: es necesario obtener el `tokenizer.json` del modelo original en la revision indicada, lo que anade un paso de integracion.
- Riesgo de sesgos y alucinacion: no se documentan evaluaciones de sesgo; al ser un scorer, el riesgo de alucinacion se traduce en sugerencias de palabras poco probables en contextos ambiguos.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright de Johns Hopkins University Center for Language and Speech Processing que acompania al repositorio.
- Madurez baja: 9 descargas y 0 likes; no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pililiw/voka-models
- Modelo base: https://huggingface.co/jhu-clsp/ettin-decoder-17m
- Repositorio de Voka: https://github.com/pililiw/voka
- Script de conversion: https://github.com/pililiw/voka/tree/main/scripts/lm
