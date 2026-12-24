# senninsugar1/senninai-360m-ja

## Resumen

senninai-360m-ja es un modelo de generacion de texto de 360 millones de parametros derivado de HuggingFaceTB/SmolLM2-360M-Instruct, ajustado mediante LoRA sobre datos de conversacion y conocimiento propio en japones. Lo publica el usuario senninsugar1 y esta orientado a ejecutarse integramente en el navegador mediante transformers.js y WebAssembly, lo que lo convierte en una opcion practica para inferencia local sin GPU dedicada.

El modelo hereda la arquitectura transformer compacta de SmolLM2 y anade especializacion en japones (el unico idioma declarado en la model card). Su relevancia actual reside en el nicho de despliegues en cliente: interacciones conversacionales dentro de aplicaciones web sin enviar datos a servidores externos, con un peso total de repositorio de unos 0,8 GB en formato ONNX.

La licencia Apache 2.0 permite uso comercial y redistribucion sin restricciones relevantes, aunque al derivar de SmolLM2 conviene revisar los terminos del modelo base. No se han publicado metricas de evaluacion ni detalles cuantitativos del proceso de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM2-360M-Instruct), ajuste LoRA |
| Parametros totales | 360 millones (segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base SmolLM2-360M-Instruct declara 8K tokens, dato no confirmado por el autor) |
| Tipos de cuantizacion | q4 (dtype indicado en el ejemplo de transformers.js); pesos exportados a ONNX |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (para transformers.js); safetensors no disponible en el repo segun los tags y la libreria declarada |
| Libreria de despliegue | transformers.js 3.0.2 |
| Tamano del repositorio | 0,8 GB |
| Pipeline | text-generation |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parametros. Sobre esa base se aplico un ajuste adicional con LoRA (adaptadores de bajo rango) empleando datos de conversacion en japones y una coleccion de datos de conocimiento propia del autor. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, el rango de LoRA ni si se aplicaron etapas de RLHF o DPO adicionales.

La innovacion principal no es arquitectonica sino de despliegue: los pesos se exportan a ONNX y se ejecutan en WebAssembly a traves de transformers.js, con cuantizacion q4 en el ejemplo oficial. Esto permite la inferencia completamente en cliente (navegador) sin backend. El contexto de instrucciones y el comportamiento conversacional provienen de la variante Instruct del modelo base. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en japones con formato conversacional (herencia de la variante Instruct).
- Ajuste con datos de conocimiento propio, orientado a respuestas sobre el dominio especifico que el autor haya incluido en el dataset (no detallado).
- Ejecucion en navegador via transformers.js y WebAssembly con cuantizacion q4.
- Soporte de conversaciones multi-turno dentro de los limites de contexto del modelo base.
- Soporte de tool calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el tamano de 360M limita esta capacidad en la practica.
- Capacidades multilingues: limitadas al japones segun el campo `language`; el modelo base podria conservar algo de ingles, pero no se ha documentado.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Asistentes conversacionales embebidos en paginas web: el modelo corre integramente en el navegador con ONNX y WebAssembly, de modo que una aplicacion puede ofrecer un chat en japones sin enviar los mensajes a un servidor ni necesitar GPUs en backend.
- Privacidad y cumplimiento en aplicaciones de cliente: al no salir los datos del dispositivo, resulta adecuado para herramientas internas que procesan informacion sensible en japones donde no se permite llamadas a APIs externas.
- Chat de soporte en japones de bajo coste: con 360M de parametros y cuantizacion q4, el modelo puede desplegarse en infraestructura muy pequena o incluso en cliente, gestionando interacciones cortas de tipo FAQ.
- Prototipado rapido de aplicaciones de texto en japones: el codigo de integracion con transformers.js es minimo, lo que facilita validar ideas de producto antes de escalar a modelos mayores.
- Educacion y demos de inferencia local: sirve para mostrar en un tutorial o taller como ejecutar un modelo de lenguaje en el navegador con un peso de repositorio de 0,8 GB.
- Generacion de respuestas de conocimiento especifico: el ajuste LoRA sobre datos propios permite experimentar con dominios verticales concretos, siempre que el autor haya incluido ese conocimiento en el dataset de entrenamiento.
- Uso offline o en entornos con conectividad intermitente: una aplicacion web progresiva puede cachear el modelo y mantener la generacion conversacional sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones cuantitativas (MMLU, HumanEval, GSM8K, Japanese benchmarks como JGLUE ni similares) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al ejecutarse en WebAssembly con cuantizacion q4, el requisito de memoria es el de un modelo de 360M cuantizado a 4 bits (del orden de unos cientos de MB en RAM); no se aporta una cifra exacta en la model card.
- Repositorio de 0,8 GB en disco o en cache del navegador (incluye los pesos ONNX exportados).
- GPU recomendadas: no es necesario GPU dedicada; el caso de uso declarado es CPU via WebAssembly en navegador.
- Cabe en cualquier portatil o dispositivo de sobremesa actual; no requiere GPUs como A100, H100 o RTX 4090.
- Opciones de despliegue documentadas: transformers.js 3.0.2 con `dtype: "q4"` y `device: "wasm"`. No se documentan otras rutas (vLLM, llama.cpp, Ollama, TGI) aunque el modelo base soporta ecosistema variable.
- Latencia y throughput estimados: no disponibles; dependera del navegador, de la CPU del cliente y del uso de WebAssembly.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Ejecucion en navegador | Notas |
|---|---|---|---|---|---|---|
| senninai-360m-ja | 360M | No disponible (base 8K no confirmado) | Japones | Apache 2.0 | Si (transformers.js + ONNX) | Ajuste LoRA en japones sobre SmolLM2-360M-Instruct |
| SmolLM2-360M-Instruct | 360M | 8K (segun el modelo base) | Ingles y otros | Apache 2.0 | Si (existen exportaciones ONNX de la comunidad) | Modelo base de referencia; sin ajuste especifico en japones |
| SmolLM2-135M-Instruct | 135M | 8K (segun el modelo base) | Ingles y otros | Apache 2.0 | Si | Menor tamano y menor calidad; alternativa para dispositivos muy limitados |
| Modelos japoneses compactos (p. ej. variantes instruidas de ~0,3-0,5B) | ~300-500M | Variable | Japones | Variable | Depende de la exportacion | No se proporcionan datos comparativos concretos en la informacion disponible |

La comparativa se limita a lo que puede derivarse del modelo base declarado; no hay metricas para comparar rendimiento real frente a alternativas en japones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo entrenado principalmente en ingles, pueden persistir sesgos del modelo base aplicados al japones.
- Riesgo de alucinacion: alto en relacion con el tamano (360M) y con el ajuste sobre datos propios; no hay evaluaciones que lo cuantifiquen.
- Limitaciones de idioma: el campo `language` solo declara japones; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Limitaciones de contexto: no se especifica la longitud de contexto en la model card; el limite real puede ser el del modelo base, pero no hay confirmacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial; conviene verificar el cumplimiento de los terminos del modelo base SmolLM2-360M-Instruct al distribuir el derivado.
- Despliegue en produccion: el modelo esta orientado a ejecucion en navegador con cuantizacion q4; no hay documentacion de despliegues servidor (vLLM, TGI) ni de soporte de herramientas.
- Uso comercial y calidad: al ser un ajuste de autor unico con 0 descargas y 0 likes en el momento de la ficha, no existe validacion comunitaria; deberia evaluarse internamente antes de usarlo en produccion.
- Reproducibilidad: no se publican hiperparametros de entrenamiento, dataset ni evaluaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senninsugar1/senninai-360m-ja
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Libreria transformers.js: https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.0.2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
