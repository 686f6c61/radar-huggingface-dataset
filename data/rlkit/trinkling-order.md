# rlkit/trinkling-order

## Resumen

Trinkling Order es un agente conversacional especializado en pedidos de restaurante, desarrollado por Avinash Reddy (rlkit) a partir de Inkling 2 Mini de Thinking Machines. El modelo parte de un checkpoint de 26,4 B parametros con arquitectura MoE al que se le podan los expertos hasta dejarlo en 7,4 B, y despues se destila del modelo original en dos fases: texto general con conversaciones de tool calling y conversaciones simuladas de pedidos de restaurante.

El modelo gestiona por texto una conversacion de pedido: consulta el menu, mantiene un carrito, realiza el pedido y organiza el pago, todo mediante llamadas a herramientas (tool calls). Se distribuye en cuantizacion de 4 bits (expertos en NVFP4) servible directamente con vLLM, y como checkpoint bf16 para entrenamiento adicional.

Es relevante como ejemplo de investigacion abierta de bajo coste: la poda y la destilacion se hicieron en 73 minutos sobre una unica GPU B200 por unos 69 dolares, con el dataset de conversaciones publicado. No obstante, es un checkpoint de investigacion temprano con limitaciones importantes que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Inkling 2 Mini), con torre de vision conservada |
| Parametros totales | 7,4 B (partiendo de 26,4 B en Inkling 2 Mini) |
| Parametros activos | no disponible (cada token se enruta a 4 expertos de 64 por capa) |
| Longitud de contexto | 16.384 tokens (probado con `--max-model-len 16384`) |
| Tipos de cuantizacion | 4 bits (expertos en NVFP4) en la raiz del repo; bf16 en `bf16/` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raiz 4-bit de 6,9 GB; `bf16/` de 14,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) heredada de Inkling 2 Mini. La poda se hizo sin entrenamiento: cada capa conserva 64 de sus 128 expertos, cada experto conservado mantiene 512 de sus 1.152 unidades ocultas, y cada token se enruta a 4 expertos en lugar de 8. La seleccion de expertos se baso en mediciones sobre 98.304 tokens de calibracion. Atencion, routers, embeddings y la torre de vision no se modificaron.

La destilacion se realizo en dos etapas con el modelo original congelado como profesor, entrenando al estudiante para igualar las probabilidades del siguiente token en los turnos del asistente (divergencia KL). La etapa 1 uso 400 pasos sobre conversaciones en ingles de Tulu 3 mezcladas con conversaciones de tool calling convertidas de Hermes Function Calling v1 (4 conversaciones de hasta 2.048 tokens por paso). La etapa 2 uso 410 pasos sobre conversaciones simuladas de pedidos de restaurante (una conversacion de hasta 8.192 tokens por paso), donde Inkling 2 Mini hacia de agente y un modelo GPT de cliente. El entrenamiento completo duro 73 minutos en una GPU B200 con NVIDIA NeMo AutoModel.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling: el modelo emite llamadas a herramientas para consultar el menu, gestionar el carrito, realizar el pedido y gestionar el pago.
- Razonamiento multi-paso dentro de la conversacion de pedido (varios turnos cliente-agente con estado de carrito).
- Etiquetas think compatibles con el parser `inkling` de vLLM (`--reasoning-parser inkling`).
- Torre de vision presente en los pesos, pero sin entrenar ni evaluar con imagenes.
- Capacidades generales de asistente muy reducidas tras la poda (ver limitaciones).

## Casos de uso

- Prototipado de agentes de pedido en restaurante: el modelo demuestra un flujo completo de consulta de menu, carrito, pedido y pago mediante tool calls, util como base para experimentar con arquitecturas de agentes antes de pasar a modelos mayores.
- Investigacion sobre poda de MoE y destilacion: el repositorio incluye la receta de destilacion en `automodel/` y el dataset `rlkit/orderagent-sft`, lo que permite reproducir o extender el experimento con un coste de computo bajo.
- Evaluacion de pipelines de tool calling en vLLM: sirve para probar configuraciones de `--tool-call-parser inkling`, `--reasoning-parser inkling` y `--max-num-batched-tokens 2047` en un modelo 4-bit pequeno.
- Demostraciones academicas de agentes economicos: el coste de entrenamiento (73 minutos en B200) lo hace adecuado para cursos o talleres sobre destilacion y agentes.
- Generacion de datos sinteticos de conversaciones de pedido: el dataset publicado y el entorno OrderUp descrito en el blog permiten generar conversaciones etiquetadas para entrenar otros modelos.
- Banco de pruebas de cuantizacion NVFP4: el checkpoint 4-bit en la raiz permite medir rendimiento y calidad de NVFP4 en GPUs recientes (RTX 5090, B200).
- No se recomienda para atencion al cliente real ni para tareas generales de asistente (ver limitaciones).

## Benchmarks y rendimiento

Evaluacion en 480 conversaciones simuladas de pedido con pedidos objetivo no vistos en entrenamiento, con el mismo cliente simulado y servido en 4 bits:

| Metrica | Trinkling Order | Inkling 2 Mini |
|---|---|---|
| Conversaciones | 480 en held out | 5.000 usadas para generar datos |
| Pedido correcto realizado | 97,3 % | 99,8 % |
| Pago gestionado correctamente | 97,7 % | 99,9 % |
| Pedido y pago correctos, sin tool call rechazada | 87,7 % | 96,8 % |
| Conversaciones con tool call rechazada | 10,0 % | 3,0 % |
| Conversaciones con respuesta cortada por limite de tokens | 3,5 % | 0 % |

Nota del autor: las dos columnas no corresponden a los mismos escenarios. Ademas, antes del entrenamiento el modelo podado obtuvo 45 % en GSM8K y 3,6 % en MATH-500 (no se repitieron tras el entrenamiento).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 6,5 GiB solo para pesos en el checkpoint 4-bit (NVFP4), segun el autor; hay que sumar la cache KV para el contexto configurado (16.384 tokens).
- GPU recomendadas: NVIDIA RTX 5090 (probado con vLLM 0.36.0rc1); GPUs con soporte NVFP4 en general.
- Cabe en GPU de consumo: si, en RTX 5090 con el checkpoint 4-bit; el checkpoint bf16 (14,8 GB) requiere mas memoria.
- Opciones de despliegue: vLLM (probado); NeMo AutoModel para cargar `bf16/` y continuar entrenamiento. No se mencionan llama.cpp, Ollama ni TGI.
- Throughput y latencia: no disponible.
- Nota de configuracion: es necesario `--max-num-batched-tokens 2047` porque un kernel de vLLM para expertos 4-bit asume 8 expertos por token y este modelo usa 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en pedidos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trinkling Order | 7,4 B (MoE podado) | 16.384 | 97,3 % pedido correcto; 87,7 % sin tool call rechazada | Apache 2.0 | Hugging Face (rlkit/trinkling-order) |
| Inkling 2 Mini | 26,4 B | no disponible | 99,8 % pedido correcto; 96,8 % sin tool call rechazada | Apache 2.0 | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Modelos generales de ~7 B | no disponible | no disponible | no evaluados en esta tarea | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han publicado resultados de otros modelos en la tarea de pedidos de restaurante.

## Limitaciones y advertencias

- Un solo restaurante: entrenado y probado con un menu de 25 items, un conjunto de 8 herramientas y un unico simulador de cliente; no hay evidencia de que funcione con otro menu o herramientas.
- Sin medicion antes/despues: el modelo podado no se evaluo en la tarea antes del entrenamiento, por lo que la mejora atribuible al entrenamiento no esta cuantificada.
- Cobertura parcial de datos: la etapa 2 solo cubrio 410 de las 3.859 conversaciones de entrenamiento.
- Bucles ocasionales: en el 3,5 % de las conversaciones de prueba una respuesta alcanzo el limite de tokens.
- Habilidad general reducida: antes del entrenamiento el modelo podado obtuvo 45 % en GSM8K y 3,6 % en MATH-500; no debe usarse como asistente general.
- Vision sin evaluar: la torre de vision se conserva pero no se entreno ni evaluo con imagenes.
- Seguridad y peticiones fuera de dominio sin evaluar: no se ha probado como trata a usuarios abusivos o en riesgo ni si rechaza peticiones ajenas a pedidos; no debe ponerse delante de clientes reales.
- Solo clientes simulados: no se uso ninguna conversacion real de cliente en entrenamiento ni en pruebas.
- Ejecuciones unicas: un solo entrenamiento y una sola evaluacion.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas anteriores desaconsejan produccion.

## Enlaces

- Hugging Face: https://huggingface.co/rlkit/trinkling-order
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de conversaciones: https://huggingface.co/datasets/rlkit/orderagent-sft
- Blog de poda: https://rlkit.github.io/research-in-public/trinkling/
- Blog de entrenamiento: https://rlkit.github.io/research-in-public/trinkling-order/
- Blog del entorno OrderUp: https://rlkit.github.io/research-in-public/orderup/
- Sitio de rlkit: https://rlkit.github.io/
- Perfil del autor: https://www.linkedin.com/in/avinashreddydev/
