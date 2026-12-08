# wardner/Qwen3.5-VL-9B

## Resumen

Qwen3.5-VL-9B es un modelo de lenguaje y vision (VLM) de tipo Qwen, distribuido por el usuario wardner en formato convertido para el acelerador NPU RK182x de Rockchip. No se trata de los pesos originales del modelo, sino de artefactos de despliegue (grafos RKNN y pesos empaquetados) generados para ejecutar el modelo sobre hardware de borde basado en RK3588 con tarjetas de computo RK182x. El modelo resuelve el problema de ejecutar inferencia multimodal (texto, imagen y tool calling) en dispositivos de borde de bajo consumo, fuera de GPUs convencionales.

La distribucion es de tipo "dos segmentos" (seg0/seg1): requiere simultaneamente dos tarjetas coprocesadoras RK182x (#0 y #1) para funcionar. El paquete incluye tambien un manifiesto de worker (`qwen3.5-vl-9b.json`) pensado para la interfaz web wdnwebui, que gestiona el despliegue y la habilitacion del modelo. El tamano total de pesos es de 6,89 GB y la estimacion de memoria de ejecucion ronda los 7900 MB, con un tiempo de inicializacion aproximado de 60 segundos.

Por su naturaleza, es relevante para desarrolladores que trabajan en IA de borde (edge AI) sobre plataformas Rockchip y necesitan capacidades multimodales y de tool calling en un dispositivo embebido. La licencia declarada es Apache 2.0, aunque los ficheros aqui publicados son derivados convertidos a RKNN, no los pesos originales sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen de tipo VLM; artefactos RKNN convertidos) |
| Parametros totales | no disponible (el nombre sugiere 9B, sin confirmar en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos empaquetados en formato propietario RKNN; embedding en fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (derivados RKNN; ver LICENSE y NOTICE) |
| Formato de pesos | RKNN (grafos) + `.weight` empaquetados; tokenizer en GGUF (GPT-2 BPE + ByteLevel); embedding en `.bin` fp16 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, numero de capas, atencion, etc.) ni sobre los datos de entrenamiento, el numero de tokens o si hubo fases de RLHF/DPO. La model card describe exclusivamente los artefactos de despliegue, no el entrenamiento del modelo original.

Lo que si se detalla es la estructura de despliegue: el modelo se divide en dos segmentos (seg0 y seg1) que se ejecutan sobre dos tarjetas RK182x, mas un grafo independiente para la parte de vision. Los grafos RKNN se acompanan de ficheros de pesos separados (`.weight`), y la tabla de embeddings se entrega en fp16. El tokenizer se distribuye en formato GGUF con BPE de GPT-2 y ByteLevel. El pipeline usa RKLLM junto con RKNN como runtime, y el manifiesto del worker (`qwen3.5-vl-9b.json`) declara las capacidades y los valores por defecto de muestreo.

## Capacidades

- Generacion de texto conversacional (capacidad `swcap_text_chat`).
- Conversacion con vision: procesamiento de imagenes junto con texto (capacidad `swcap_vision_chat`).
- Tool calling / function calling (capacidad `swcap_tool_call`).
- Ejecucion en dispositivo de borde sobre NPU RK182x con host RK3588.
- Integracion con la interfaz wdnwebui mediante manifiesto de worker.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia visual en dispositivos de borde: el modelo puede describir o interpretar imagenes capturadas por camaras conectadas a un RK3588, adecuado para inspeccion o accesibilidad en entornos sin GPU.
- Automatizacion industrial embebida: uso de vision chat para leer paneles o etiquetas en una linea de produccion y devolver texto estructurado, aprovechando el bajo consumo de la NPU RK182x.
- Agentes locales con tool calling: integracion del modelo en un flujo de agente que invoca funciones del dispositivo (sensores, actuadores) gracias a la capacidad `swcap_tool_call`.
- Chat multimodal en kioscos o terminales: conversaciones texto-imagen en puntos de atencion al publico desplegados sobre hardware Rockchip, sin depender de la nube.
- Procesamiento de documentos con imagen: extraccion de informacion de capturas o fotografias de documentos en un dispositivo de borde, combinando vision y generacion de texto.
- Prototipado de IA de borde: banco de pruebas para desarrolladores que evaluan el rendimiento de VLMs en RK182x antes de pasar a produccion, con verificacion de integridad mediante SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria estimada de ejecucion: aproximadamente 7900 MB.
- Tarjetas de computo requeridas: 2 x RK182x (obligatoriamente #0 y #1).
- Plataforma host: RK3588.
- Tiempo de inicializacion: aproximadamente 60 segundos.
- Tamano total de pesos: 6,89 GB (repositorio de 7,8 GB).
- GPU de consumo (RTX 4090, etc.): no aplica; el modelo esta empaquetado para NPU Rockchip, no para GPU convencional.
- Opciones de despliegue: RKLLM + RKNN sobre RK182x, gestionado mediante wdnwebui (manifiesto `qwen3.5-vl-9b.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (VLM empaquetados para RK182x) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Requiere obligatoriamente dos tarjetas RK182x; no funciona con una sola ni sobre GPU convencional.
- Los ficheros son derivados convertidos a RKNN, no los pesos originales de Qwen; el comportamiento puede diferir del modelo upstream.
- La longitud de contexto, los idiomas soportados y los parametros exactos no estan documentados en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Los detalles de muestreo, capacidades y efectos secundarios se remiten al campo `notes` del manifiesto, no incluido en la informacion.
- Antes del despliegue debe verificarse la integridad con `sha256sum -c SHA256SUMS`; todas las entradas deben reportar `OK`.
- Uso comercial: la licencia declarada es Apache 2.0, pero conviene revisar LICENSE y NOTICE por tratarse de derivados.
- El acceso a huggingface.co puede requerir un mirror (`HF_ENDPOINT`) en redes con interceptacion DNS.

## Enlaces

- Hugging Face: https://huggingface.co/wardner/Qwen3.5-VL-9B
- Mirror de descarga: https://hf-mirror.com
- Manifiesto del worker: `qwen3.5-vl-9b.json` (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
- Aviso legal: NOTICE (incluido en el repositorio)
