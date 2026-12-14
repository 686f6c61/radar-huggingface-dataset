# Thox-ai/ThoxRoute-1.5B

## Resumen

ThoxRoute-1.5B es un adaptador LoRA de rango 16 sobre Qwen2.5-1.5B-Instruct, desarrollado por Thox-ai (THOX.ai) como modelo de enrutamiento de preferencias e intenciones. Su funcion no es generar respuestas finales, sino clasificar peticiones para que la pila THOX (ThoxOS y MeshStack) decida a que modelo o herramienta derivar cada solicitud. Se publica como adaptador PEFT en safetensors, con un build fusionado en GGUF para llama.cpp y Ollama.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1,5 mil millones de parametros totales y una ventana de contexto que no se explicita en la informacion disponible. Su relevancia practica reside en el despliegue local: el build Q4_K_M ocupa 986 MB y esta probado en Ollama 0.40.22, lo que permite incorporar una capa de routing en dispositivos de consumo sin depender de APIs externas.

La propuesta encaja en arquitecturas multi-modelo donde un router ligero decide entre modelos especializados o llamadas a herramientas. Los datos publicados por el autor (una unica ejecucion del 13 de diciembre de 2026, 150 items por conjunto) muestran 73,3% en GSM8K, 72,0% en MATH niveles 1-4, 68,0% en ARC-Challenge, 99,3% de llamadas nativas a herramientas y 43,2% de coincidencia exacta en function calling. La licencia Apache-2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA de rango 16 |
| Parametros totales | 1,5 mil millones (modelo base); adaptador de 73.911.112 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (build GGUF fusionado de 986 MB); otros tipos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (build fusionado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar. El adaptador se publica en `adapter_model.safetensors` (74 MB) y se aplica sobre los pesos del modelo base; el repositorio incluye tambien el tokenizer y el template de chat de Qwen (`<|im_start|>` / `<|im_end|>`). Existe un build fusionado y cuantizado a Q4_K_M en Thox-ai/ThoxRoute-1.5B-GGUF para su uso directo en llama.cpp y Ollama.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor describe el entrenamiento como un adaptador LoRA orientado a clasificar peticiones para el enrutamiento de preferencias e intenciones de la pila THOX. El repositorio incluye artefactos de soporte como `taxonomy/routes.json`, scripts de evaluacion out-of-distribution (`ood_probe.py`, `ood_probe_v2.py`), `train.py`, `configs/train.yaml` y `to_gguf.py`, que documentan el pipeline pero no se describen en la ficha. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de peticiones para enrutamiento de preferencias e intenciones hacia modelos o herramientas de la pila THOX.
- Generacion de texto y razonamiento aritmetico: 73,3% en GSM8K y 72,0% en MATH niveles 1-4 segun la evaluacion del autor.
- Razonamiento de sentido comun y ciencia a nivel escolar: 68,0% en ARC-Challenge.
- Function calling nativo: 99,3% de llamadas nativas emitidas sobre 146 prompts retenidos; 43,2% de coincidencia exacta con la llamada esperada.
- Abstenccion ante herramientas no aplicables: 84,0% de no-llamada en 100 preguntas sin herramienta adecuada.
- Respuestas compactas: mediana de 278 tokens en GSM8K, 353 en MATH y 2 en ARC-Challenge.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo thinking no disponible (la evaluacion se ejecuto sin thinking mode).
- Vision y audio no disponibles.

## Casos de uso

- Enrutamiento en arquitecturas multi-modelo: el modelo clasifica cada peticion entrante y la deriva al modelo especializado o a la herramienta adecuada dentro de ThoxOS o MeshStack, aprovechando su tamano reducido para actuar como primera capa de decision.
- Seleccion de herramientas en agentes: con 99,3% de llamadas nativas y 84,0% de abstenccion cuando ninguna herramienta encaja, sirve como capa previa que evita invocaciones erroneas en pipelines de function calling.
- Despliegue local-first en equipos de consumo: el build Q4_K_M de 986 MB se ejecuta en Ollama 0.40.22 sobre PC o GPU, lo que permite routing sin conexion ni coste de API.
- Filtrado y preclasificacion de consultas: en un backend de atencion al cliente, etiqueta la intencion de cada mensaje antes de enviarlo al modelo generativo o al sistema de tickets correspondiente.
- Enrutamiento de coste en produccion: al decidir entre un modelo pequeno local y un modelo grande remoto, reduce el gasto en inferencia enviando solo las consultas que requieren capacidad superior.
- Evaluacion de preferencias de usuario: la taxonomia `routes.json` del repositorio permite mapear peticiones a categorias de preferencia configurables por el operador.
- Prototipado de routers personalizados: al ser un adaptador LoRA de 74 MB sobre Qwen2.5-1.5B-Instruct, se puede reentrenar o ajustar con `train.py` y `configs/train.yaml` para dominios especificos.

## Benchmarks y rendimiento

Resultados de la evaluacion estandar THOX publicados por el autor (una ejecucion del 13 de diciembre de 2026, 150 items por conjunto, Ollama 0.40.22, sin thinking mode, seed por item, prompt de sistema plano). El autor indica que el modelo base no fue evaluado, por lo que no hay columna comparativa.

| Test | Base | ThoxRoute-1.5B |
|---|---|---|
| GSM8K accuracy | no medido | 73,3% |
| MATH L1-4 accuracy | no medido | 72,0% |
| ARC-Challenge accuracy | no medido | 68,0% |
| Tool calls: llamada nativa emitida | no medido | 99,3% |
| Tool calls: coincidencia exacta | no medido | 43,2% |
| No llamada cuando ninguna herramienta encaja | no medido | 84,0% |
| GSM8K mediana de tokens de respuesta | no medido | 278 |
| MATH mediana de tokens de respuesta | no medido | 353 |
| ARC mediana de tokens de respuesta | no medido | 2 |

El autor advierte de que los conjuntos son pequenos (margen de ±4 puntos con 150 items y ±7 con 50) y se midieron en un solo PC, por lo que diferencias cercanas deben tratarse como empates.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para el build Q4_K_M de 986 MB; el adaptador PEFT en precision completa sobre el modelo base requiere del orden de 3-4 GB en FP16 (estimacion, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para el build cuantizado.
- Cabe en GPU consumer: si, el build Q4_K_M esta pensado para PC y GPU de consumo; el autor indica que el ajuste a dispositivos THOX no se ha medido.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxroute`), llama.cpp, y Transformers con PEFT para el adaptador en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables de enrutamiento en la informacion proporcionada. Como referencia estructural, se compara con su modelo base y con el formato de publicacion:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThoxRoute-1.5B | 1,5B (LoRA r16) | no disponible | safetensors, GGUF | Apache-2.0 | Router de preferencias e intenciones; 73,3% GSM8K |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | safetensors, GGUF | Apache-2.0 | Modelo base; sin evaluacion publicada en esta ficha |
| Otros routers de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks provienen de una unica ejecucion con 150 items por conjunto y margen de ±4 puntos; el propio autor pide tratar cifras cercanas como empates.
- El modelo base no fue evaluado, por lo que no existe una comparacion controlada que aísle el efecto del adaptador.
- La coincidencia exacta en function calling es del 43,2%: la llamada nativa se emite casi siempre, pero el contenido exacto de los argumentos falla con frecuencia, lo que exige validacion en produccion.
- Soporte unicamente en ingles segun la model card; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se explicita; no debe asumirse la del modelo base sin verificacion.
- No se documentan sesgos, datos de entrenamiento ni procesos de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de alucinacion y sesgo.
- El ajuste a dispositivos THOX no se ha medido, pese a la orientacion on-device del modelo.
- La licencia Apache-2.0 cubre el adaptador y las adiciones del repositorio; los terminos del modelo base se heredan y deben revisarse antes de uso comercial.
- El modelo esta disenado para routing, no para generacion final de alta calidad; usarlo como generador general puede dar resultados inferiores a su base.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxRoute-1.5B
- Build GGUF fusionado: https://huggingface.co/Thox-ai/ThoxRoute-1.5B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
