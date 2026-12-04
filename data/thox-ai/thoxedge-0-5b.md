# Thox-ai/ThoxEdge-0.5B

## Resumen

ThoxEdge-0.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct desarrollado por Thox-ai, orientado a su uso como asistente en dispositivo (on-device) para el nivel ThoxMini de su linea de hardware. Se trata de un LoRA de rango 32 entrenado sobre un corpus propio de 982 ejemplos de conversacion, uso de herramientas y factualidad, fusionado posteriormente en los pesos base. El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 y sus aproximadamente 494 millones de parametros.

El modelo no busca competir en capacidad bruta, sino actuar como capa de comportamiento y enrutamiento de intenciones dentro de un ecosistema cerrado (ThoxOS, MeshStack), operando de forma totalmente offline. Su valor reside en el despliegue local: se distribuye en safetensors, en GGUF Q4_K_M (unos 398 MB) y con un Modelfile de Ollama, lo que permite ejecutarlo en dispositivos con recursos muy limitados.

Es relevante ahora por su enfoque "local-first" y por la transparencia de su evaluacion: el autor publica el resultado completo de su puerta de factualidad GATE49 (47/49, con un fallo duro), reconociendo que los pesos por si solos no son fiables para hechos y que requieren grounding desde la capa de servicio. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M; pesos safetensors sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con atencion causal estandar y mecanismos propios de la familia Qwen2.5 (RoPE, normalizacion RMSNorm, MLP con activacion SwiGLU). Sobre esta base se aplico un ajuste fino mediante LoRA de rango 32, entrenado con 982 ejemplos autorales de Thox que cubren conversacion breve, uso de herramientas y factualidad, y posteriormente fusionado en los pesos base para producir un unico conjunto de pesos.

No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card indica que no se reclama ningun entrenamiento adicional mas alla del descrito. El objetivo del ajuste no es ampliar capacidades, sino imponer un tono de marca (house voice) y un comportamiento de enrutamiento de intenciones hacia funciones de dispositivo y de malla, con tendencia a declinar respuestas cuando no dispone de informacion fiable.

## Capacidades

- Generacion de texto conversacional breve y respuestas de asistente en ingles.
- Enrutamiento de intenciones hacia funciones de dispositivo y de malla (tool routing).
- Uso de herramientas (tool use) como parte del corpus de entrenamiento.
- Comportamiento de absteccion: declina responder ante preguntas para las que no tiene informacion fiable.
- Adopcion de un tono y estilo propios de la marca THOX.
- Ejecucion totalmente offline en dispositivo.

## Casos de uso

- Asistente de dispositivo para el nivel ThoxMini: gestiona respuestas conversacionales cortas y enruta peticiones a funciones del dispositivo, operando sin conexion gracias a su tamano de 0,5B y a su formato GGUF Q4_K_M de 0,37 GB.
- Enrutamiento de intenciones en un ecosistema de dispositivos: el ajuste esta entrenado para clasificar y dirigir peticiones del usuario hacia las funciones de dispositivo y de malla correspondientes, lo que lo hace adecuado como capa de despacho previa a servicios mas potentes.
- Asistente local con grounding desde la capa de servicio: en despliegues donde el servidor inyecta los hechos de THOX en el contexto, el modelo puede ofrecer respuestas factuales sobre productos y servicios manteniendo la conversacion en local.
- Prototipado y pruebas de integracion en Ollama: al disponer de Modelfile y de un comando `ollama run` documentado, sirve para validar rapidamente flujos de asistente en portatiles y equipos de escritorio sin infraestructura GPU dedicada.
- Despliegue en hardware de bajo consumo: cabe en dispositivos con presupuestos de memoria de 2 GB o mas (ThoxAir, ThoxMini, ThoxClip, ThoxUltra), lo que permite integrarlo en productos empotrados.
- Filtro de absteccion y control de calidad conversacional: su comportamiento entrenado para declinar preguntas dificiles puede emplearse como primera capa que evita respuestas inventadas antes de derivar a un modelo mayor.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| THOX GATE49 (factualidad, conjunto de desarrollo, ponderado por absteccion) | 47/49, media 4,837/5 |
| Fallos duros | 1 |

El unico resultado publicado es la puerta interna GATE49 del autor, medida solo con los pesos y sin grounding del lado del servicio. El fallo duro corresponde a una pregunta de precios respondida sin la declinacion exigida. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 0,4 GB para el GGUF Q4_K_M y aproximadamente 1 GB para los pesos safetensors en precision completa, mas el overhead de la cache KV.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en ejecucion solo por CPU.
- Opciones de despliegue: Ollama (soporte oficial mediante Modelfile), llama.cpp para el GGUF y frameworks compatibles con safetensors (transformers, vLLM, TGI).
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de rendimiento y senala que el build no ha sido cualificado en hardware de dispositivo ThoxMini.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxEdge-0.5B | 0,5B | No disponible | Apache-2.0 | Hugging Face, Ollama | Fine-tune de Qwen2.5-0.5B-Instruct con corpus propio; requiere grounding |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion | Apache-2.0 | Hugging Face | Modelo base; capacidades generales sin ajuste de marca |
| Otros asistentes edge de ~0,5B | Variable | Variable | Variable | Variable | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de 0,5B: capacidad intrinsecamente limitada; el ajuste es una capa de hechos y comportamiento, no una mejora de capacidad.
- Las respuestas factuales de los pesos desnudos no son fiables en las categorias debiles; el autor exige grounding del lado del servicio para hechos.
- El build no supera la puerta GATE49 del propio autor (1 fallo duro frente a la politica de cero fallos) y se publica con la condicion de grounding obligatorio.
- No ha sido cualificado en hardware de dispositivo ThoxMini.
- Solo soporta ingles.
- Riesgo de alucinacion en preguntas factuales sin contexto inyectado.
- No apto para decisiones criticas de seguridad, medicas o legales sin supervision humana.
- Uso comercial permitido por Apache-2.0, con las condiciones del texto de licencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxEdge-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Sitio del fabricante: https://www.thox.ai
