# zaltahir/qwen3.5-0.8b-urdu-romanizer

## Resumen

Qwen3.5-0.8B Urdu → Roman Urdu romanizer es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B (752 millones de parametros) desarrollado por el usuario zaltahir. Su tarea es convertir texto en urdu escrito en grafia perso-arabica a roman urdu, la variante en letras latinas que la mayoria de los pakistanies usa al escribir en chats y redes sociales. Resuelve un problema concreto de preprocesado: generar etiquetas en roman urdu para entrenar modelos de reconocimiento de voz en urdu.

El modelo se entrena mediante LoRA (rango 64, aplicado a todas las capas lineales y fusionado en los pesos) sobre 50.000 pares del dataset zaltahir/roman-urdu-parl-clean, con 1 epoca, learning rate 0.0002 y 64 frases por actualizacion, en una unica GPU RTX 5060 Ti de 16 GB. El resultado es un modelo pequeno (0,75B parametros) que supera a GPT-4o mini en chrF (69,2 frente a 68,0) en el conjunto de test Dakshina.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parametros, con un ajuste fino barato y un dataset especifico, puede igualar o superar a modelos comerciales mucho mayores en una tarea de transliteracion concreta. El modelo se publica bajo licencia Apache 2.0 y requiere transformers 5.x para su ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5 text), ajuste fino con LoRA fusionado |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 recomendado) |
| Idiomas soportados | ur (urdu, entrada perso-arabica; salida en roman urdu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,0 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Dataset de entrenamiento | zaltahir/roman-urdu-parl-clean (50.000 pares) |
| Hardware de entrenamiento | 1x RTX 5060 Ti (16 GB) |
| Libreria | transformers 5.x |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. Sobre el se aplica un ajuste fino supervisado con LoRA de rango 64 en todas las capas lineales, que posteriormente se fusiona en los pesos finales, de modo que el artefacto publicado es un modelo denso estandar sin adaptadores separados. El entrenamiento usa 50.000 pares urdu-roman urdu del dataset zaltahir/roman-urdu-parl-clean, con 1 epoca, learning rate 0.0002 y un tamano de batch efectivo de 64 frases. No se menciona uso de RLHF ni DPO; es un ajuste supervisado puro sobre pares de transliteracion.

La innovacion principal no esta en la arquitectura sino en el enfoque: un prompt fijo y especifico (el mismo usado en entrenamiento) mas un modelo pequeno especializado logra resultados competitivos en una tarea donde la ambiguedad ortografica del roman urdu hace que ningun sistema alcance error cero. El modelo se entreno en una sola GPU de consumo, lo que demuestra la viabilidad de especializar modelos de menos de mil millones de parametros con recursos limitados.

## Capacidades

- Transliteracion de urdu (grafia perso-arabica) a roman urdu (letras latinas), con la ortografia que usan los pakistanies al escribir informalmente.
- Generacion de texto conversacional limitada al dominio de la transliteracion; no es un modelo de proposito general.
- Soporte de plantilla de chat (apply_chat_template) con el parametro enable_thinking desactivado.
- Funciona con un prompt fijo y especifico; no se ha validado su robustez ante variaciones del prompt.
- Capacidad multilingue: solo urdu de entrada y roman urdu de salida; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta vision ni audio.

## Casos de uso

- Generacion de etiquetas para ASR en urdu: el modelo se diseno como helper para escribir etiquetas en roman urdu que alimenten el entrenamiento de un modelo de reconocimiento de voz en urdu. Se usaria en un pipeline de preprocesado por lotes, convirtiendo transcripciones perso-arabicas a roman urdu antes de entrenar el ASR.
- Normalizacion de corpus para NLP en urdu: convertir grandes volumenes de texto en grafia perso-arabica (noticias, Wikipedia, foros) a roman urdu para tareas de analisis de sentimiento o clasificacion en redes sociales, donde los usuarios escriben en letras latinas.
- Preprocesado de chats y redes sociales: los mensajes de usuarios pakistanies suelen mezclar urdu perso-arabico y roman urdu; el modelo permite unificar la representacion antes de alimentar un clasificador o un sistema de moderacion.
- Creacion de datasets paralelos: generar pares urdu-roman urdu a partir de corpus existentes para aumentar el volumen de datos de entrenamiento de otros modelos de transliteracion o traduccion.
- Herramienta de accesibilidad linguistica: convertir texto urdu a roman urdu para hablantes que leen con dificultad la grafia perso-arabica pero dominan el alfabeto latino, por ejemplo en interfaces de usuario o documentacion.
- Pipeline de localizacion para Pakistan: adaptar contenido escrito en urdu formal a roman urdu informal para campanas de marketing o soporte al cliente en canales digitales, donde el registro informal en letras latinas es la norma.
- Investigacion en transliteracion de bajo recurso: servir como linea base reproducible (modelo de 0,75B, Apache 2.0, entrenado en una GPU de consumo) para comparar tecnicas de LoRA y datasets en tareas de transliteracion.

## Benchmarks y rendimiento

Conjunto de test: Dakshina Urdu, 4.844 frases romanizadas por hablantes nativos (hasta 80 palabras), nunca vistas en entrenamiento. Puntuaciones tras pasar a minusculas y eliminar puntuacion.

| Modelo | CER ↓ | WER ↓ | char-BLEU ↑ | chrF ↑ |
|---|---|---|---|---|
| Qwen3.5-0.8B sin ajustar (mismo prompt) | 84,0% | 102,4% | 2,3 | 2,1 |
| GPT-4o mini, zero-shot * | — | — | 75,1 | 68,0 |
| m2m100, entrenado en Roman-Urdu-Parl * | — | — | 68,7 | 61,8 |
| m2m100, entrenado en Roman-Urdu-Parl + Dakshina * | — | — | 78,5 | — |
| **Este modelo** (0,8B, 50k pares) | 13,5% | 40,9% | 76,2 | 69,2 |

\* Filas reportadas en arXiv 2503.21530, no re-ejecutadas por el autor. El split de test y la normalizacion de texto de ese paper pueden diferir (lista un test de 500 frases), por lo que esas filas son indicativas. "—" = no reportado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en bfloat16 (0,75B parametros), mas el overhead del runtime; alrededor de 1 GB en cuantizacion de 8 bits y menos de 1 GB en 4 bits, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; el autor entreno en una RTX 5060 Ti de 16 GB, pero la inferencia cabe en GPUs mucho menores (GTX 1650, RTX 3050, RTX 4060).
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers 5.x (requisito explicito del autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados, llama.cpp y Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF (Dakshina) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-0.8B + LoRA) | 0,75B | no disponible | 69,2 | Apache 2.0 | Hugging Face |
| GPT-4o mini (zero-shot) | no disponible | no disponible | 68,0 | propietaria | API de OpenAI |
| m2m100 (entrenado en Roman-Urdu-Parl) | no disponible | no disponible | 61,8 | no disponible | Hugging Face |
| m2m100 (Roman-Urdu-Parl + Dakshina) | no disponible | no disponible | no disponible (char-BLEU 78,5) | no disponible | Hugging Face |

La comparacion es limitada: los datos de m2m100 y GPT-4o mini provienen del paper arXiv 2503.21530 y no se re-ejecutaron con el mismo split ni la misma normalizacion. Aun asi, el modelo de 0,75B iguala o supera a GPT-4o mini en chrF y supera claramente a m2m100 entrenado solo con Roman-Urdu-Parl.

## Limitaciones y advertencias

- La ortografia del roman urdu no esta estandarizada ("nahi" / "nahin"); ningun sistema coincide exactamente con una referencia humana unica, por lo que no debe esperarse un error del 0%.
- El modelo aprendio la mezcla ortografica de su dataset (noticias, Wikipedia, poesia y foros), no un estandar unico; la salida puede variar entre registros.
- Los nombres raros y los prestamos del ingles son los errores mas frecuentes: se escriben letra a letra (کالج sale como "kalij" en lugar de "college"; فریڈ sale como "free" en lugar de "Fred").
- El urdu omite vocales cortas, lo que genera ambiguedad sin contexto (چین puede ser Cheen/China o chain/peace); el modelo puede resolver mal estos casos.
- Requiere transformers 5.x; versiones anteriores no soportan Qwen3.5 y fallaran al cargar el modelo.
- El prompt debe usarse exactamente como se entreno; no se ha validado la robustez ante variaciones.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta evaluaciones de sesgo ni de seguridad; el modelo esta pensado como herramienta auxiliar, no como sistema de produccion autonomo.
- No se han publicado pesos cuantizados ni integraciones con servidores de inferencia de alto rendimiento; el despliegue en produccion requeriria trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaltahir/qwen3.5-0.8b-urdu-romanizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/zaltahir/roman-urdu-parl-clean
- Paper de referencia (arXiv 2503.21530): https://arxiv.org/abs/2503.21530
- Dataset Dakshina: https://github.com/google-research-datasets/dakshina
