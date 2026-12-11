# peijix/qwen3-0.6b-int4

## Resumen

qwen3-0.6b-int4 es una adaptacion cuantizada a 4 bits del modelo Qwen3-0.6B de Alibaba Qwen, publicada por el usuario peijix. No es un checkpoint estandar de transformers, AutoGPTQ ni llama.cpp: el autor incluye su propio motor de inferencia escrito en Triton y Python, y el archivo `int4.safetensors` solo funciona con el codigo de este repositorio. El paquete carga los pesos originales de Qwen3-0.6B y sustituye las capas densas por versiones de 4 bits, manteniendo la cabeza de lenguaje (LM head) tambien en int4.

El objetivo es claro: exprimir al maximo una GPU de gama baja. Segun el autor, en una GTX 1660 Ti de 6 GB alcanza unos 500 tokens/s en decodificacion con contexto corto, frente a los 86 tokens/s que consigue transformers con cache estatico y compilacion. Para lograrlo combina CUDA graphs, kernels fusionados y una cache KV en int8.

La relevancia es doble: por un lado demuestra tecnicas de optimizacion de inferencia aplicables a modelos pequenos en hardware consumer; por otro, documenta con honestidad el coste en calidad de la cuantizacion a 4 bits en un modelo de 0,6 mil millones de parametros, con una divergencia KL de 0,064 frente al modelo fp32 (aproximadamente un 6% mas de perplejidad).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (base Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de chat del motor) |
| Tipos de cuantizacion | int4 (GPTQ con escalado estilo AWQ, grupo 64, act-order) e int8; cache KV en int8 |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`int4.safetensors`), no compatible con transformers, AutoGPTQ ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer decoder-only causal. Sobre el, peijix aplica un pipeline de cuantizacion propio descrito en `gptq.py`: primero escalado de canales estilo AWQ, despues GPTQ con act-order y tamano de grupo 64, y finalmente un ajuste fino de escalas, offsets y pesos de normalizacion de cada capa contra el modelo en punto flotante, manteniendo fijos los codigos de 4 bits. Los datos de calibracion son 128 conversaciones generadas por el propio modelo, un tercio de ellas con razonamiento activado. La LM head se cuantiza con GPTQ sobre los estados ocultos finales. El proceso completo tarda unos 30 minutos en la GTX 1660 Ti del autor.

El motor de inferencia incorpora varias innovaciones tecnicas. Cada token se ejecuta como un unico CUDA graph de unas 144 kernels, con muestreo, contador de posicion y tokens generados residentes en GPU. RMSNorm no tiene kernel propio: el ultimo programa en terminar una multiplicacion de matrices normaliza el resultado y escribe la entrada del siguiente. SwiGLU se fusiona dentro del kernel gate/up, y las normas q/k, RoPE y la escritura en cache se hacen dentro de atencion. En int4 sobre Turing el cuello de botella resulto ser aritmetico, no de memoria; el kernel usa PTX inline para insertar dos valores de 4 bits directamente en numeros fp16 y hacer dos multiply-add por instruccion. La cache KV en int8 requiere dividir las claves por un factor fijo por dimension antes de cachear (las claves de Qwen3 tienen dimensiones con pesos de k_norm de hasta ~96). Ademas, cada capa recibe una escala de entrada potencia de 2 calibrada para evitar desbordamientos en las sumas fp16.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activable mediante `/think` en el chat o `enable_thinking` en la API de Python (las etiquetas think se muestran en gris en la interfaz).
- Matematicas y razonamiento simple: el autor indica que el modelo int4 sigue resolviendo operaciones sencillas y razonamiento basico.
- Plantilla de chat compatible con el formato de Qwen3 (`apply_chat_template`).
- Soporte de system prompt (`--system`).
- Reutilizacion de cache KV entre turnos: solo se preprocesa el mensaje nuevo.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Prototipado rapido en GPU consumer: desarrolladores con tarjetas de 6 GB pueden probar un modelo conversacional Qwen3 a velocidades interactivas (500 tokens/s con prompt corto) sin recurrir a APIs externas. Es adecuado porque el motor esta disenado especificamente para ese perfil de hardware.
- Demostracion de tecnicas de optimizacion de inferencia: el repositorio sirve como referencia practica de CUDA graphs, fusion de kernels, cuantizacion GPTQ y cache KV en int8 aplicados a un transformer pequeno.
- Chat de terminal ligero: `chat.py` ofrece una interfaz de consola con comandos `/think`, `/reset` y `/quit`, util para pruebas manuales de calidad y comportamiento del modelo cuantizado.
- Evaluacion de calidad bajo cuantizacion: investigadores pueden comparar la salida int4 e int8 contra el modelo fp32 usando las metricas de KL y coincidencia top-1 publicadas, o replicar el pipeline `gptq.py` con sus propios datos de calibracion.
- Generacion de texto con contexto medio: con 4096 tokens de contexto y prefill de aproximadamente 2000 tokens/s, sirve para resumir o continuar conversaciones de varios turnos en local.
- Educacion y experimentacion con LLM: al ser un modelo de 0,6B con licencia Apache 2.0 y motor legible, es apropiado para cursos y talleres sobre cuantizacion e inferencia eficiente en NVIDIA.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Velocidad de decodificacion en GTX 1660 Ti (6 GB), una conversacion a la vez, muestreo activo (temp 0,7, top_p 0,8, top_k 20), 256 tokens nuevos, sin contar prefill:

| Configuracion | Prompt corto | ~1150 tokens | ~2900 tokens |
|---|---|---|---|
| transformers fp16 | 37 tok/s | no disponible | no disponible |
| transformers fp16, cache estatica + compile | 86 tok/s | no disponible | no disponible |
| este motor, `--quant int8` | 325 tok/s | 293 tok/s | 259 tok/s |
| este motor, `--quant int4` (por defecto) | 500 tok/s | 427 tok/s | 372 tok/s |

Calidad frente al modelo fp32 (8 prompts reservados, la mitad con thinking, 192 tokens muestreados cada uno, evaluados con los kernels reales de decodificacion):

| Configuracion | KL por token | Coincidencia top-1 |
|---|---|---|
| transformers bf16 | 0,0007 | 98,5% |
| este motor, int8 | 0,005 | 96,9% |
| este motor, int4 | 0,064 | 88,3% |

Otros datos: el primer texto aparece a los ~45 ms, el prefill ronda los 2000 tokens/s y el consumo de VRAM es de unos 4 GB en pico durante la carga y 2,5 GB durante el chat con contexto de 4096 tokens.

## Requisitos de hardware

- VRAM: ~4 GB en pico durante la carga, 2,5 GB en conversacion con contexto de 4096 tokens.
- GPU: solo NVIDIA. Probado unicamente en GTX 1660 Ti (Turing, 6 GB) con torch 2.14.1 y triton 3.8.0. Otras tarjetas NVIDIA deberian funcionar, pero los tamanos de tile de los kernels estan ajustados a esa GPU y el rendimiento sera distinto.
- Sin soporte para CPU, AMD ni Mac.
- Cabe en GPUs consumer con al menos 4-6 GB de VRAM; no se han probado otras tarjetas.
- Despliegue: exclusivamente mediante el motor incluido (`chat.py` o la clase `Qwen3` de `engine.py`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni AutoGPTQ.
- La primera ejecucion compila los kernels Triton, lo que tarda aproximadamente un minuto; despues queda en cache.
- Latencia y throughput: ver tabla de benchmarks (hasta 500 tok/s en decodificacion con prompt corto; primer token a ~45 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| peijix/qwen3-0.6b-int4 | 0,6B | 4096 (motor) | int4 GPTQ / int8, motor propio | Apache 2.0 | Solo motor incluido, GPU NVIDIA |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en la informacion | fp16/bf16 | Apache 2.0 | transformers y ecosistema estandar |
| Alternativas int4 de 0,5-1B en formato GPTQ/AWQ | no disponible | no disponible | int4 estandar | variable | AutoGPTQ, vLLM, llama.cpp |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada; la unica comparacion publicada es contra el propio modelo base en fp16/bf16 (ver seccion de benchmarks).

## Limitaciones y advertencias

- La cuantizacion int4 degrada la calidad de forma apreciable en un modelo tan pequeno: KL de 0,064 y 88,3% de coincidencia top-1, equivalente a un ~6% mas de perplejidad. El autor recomienda int8 si prima la calidad.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- No es un checkpoint estandar: `int4.safetensors` solo funciona con el codigo del repositorio. No se puede cargar con transformers, AutoGPTQ, llama.cpp, vLLM ni Ollama.
- Requiere Linux, GPU NVIDIA y versiones concretas de torch y triton; los kernels estan ajustados a una GTX 1660 Ti y el rendimiento en otras tarjetas puede diferir.
- Sin soporte de CPU, AMD ni Mac.
- Riesgo de alucinacion inherente a un modelo de 0,6B, agravado por la cuantizacion a 4 bits; no apto para tareas que exijan alta fidelidad factual sin verificacion.
- No se documentan sesgos especificos; al derivar de Qwen3-0.6B hereda los del modelo base, no detallados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad de validar la calidad tras la cuantizacion recae en el integrador.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento comunitario demostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peijix/qwen3-0.6b-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Proyecto previo del autor (referencia del motor): https://huggingface.co/peijix/pygmalion-350m-int4
