# nirdeshacharya/nepali-translit-0.5b-onnx

## Resumen

Nepali translit 0.5B (ONNX) es una version cuantizada y exportada para ONNX Runtime Web del modelo `nirdeshacharya/nepali-translit-0.5b`, desarrollado por el mismo autor. Su proposito es convertir texto en nepalí romanizado (escritura latina informal) a escritura devanagari, manteniendo el formato conversacional de chat. Se distribuye especificamente para ejecutarse dentro de un navegador web, tanto sobre WebGPU como sobre WebAssembly, lo que lo convierte en una pieza poco habitual dentro del ecosistema de modelos de transliteracion de bajos recursos.

El modelo parte de una base Qwen2 de 0,5 mil millones de parametros (la model card enlaza la licencia de Qwen2.5-0.5B-Instruct), reentrenada o ajustada para la tarea de transliteracion nepalí. La exportacion ONNX aplica cuantizacion de 4 bits por bloques de 32 en todas las matrices de pesos y cuantizacion de 8 bits con una escala por fila en la matriz de embeddings, logrando un archivo de aproximadamente 447 MB que mantiene una calidad cercana a la version bf16 (CER del 6,8% frente al 5,9% en el conjunto de evaluacion).

Su relevancia actual reside en la combinacion de tamano reducido, licencia Apache 2.0 y despliegue 100% local en el cliente: permite ofrecer transliteracion nepalí sin enviar texto del usuario a un servidor ni depender de infraestructura de GPU. Incluye ademas decodificacion especulativa mediante un lexico de borradores (`draft_lexicon.json`) para acelerar la generacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), exportado a ONNX |
| Parametros totales | 0,5 mil millones (modelo base de 0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos 4 bits (bloque 32); embeddings 8 bits (una escala por fila); existe version bf16 de referencia y una variante MLX 4-bit |
| Idiomas soportados | Nepalí (romanizado y devanagari); tag de idioma `ne` |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_q4e8.onnx`, ~447 MB); modelo base en bf16 (988 MB) y variante MLX 4-bit (277 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2 con 24 capas, deducible del layout de las claves de cache (`past_key_values.{0..23}.{key,value}` con forma `[1, 2, seq, 64]`, es decir, 2 cabezas KV de dimension 64). El modelo se ha especializado en transliteracion romanizado→devanagari mediante ajuste sobre el modelo base Qwen2.5-0.5B-Instruct, y se consume siempre en formato de chat: la plantilla de chat incluida en `tokenizer_config.json` anade el system prompt con el que fue entrenado.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable esta en la exportacion: cuantizacion mixta (4 bits en matrices, 8 bits en embeddings con escala por fila) usando operadores estandar para garantizar compatibilidad tanto con WebGPU como con WebAssembly, y decodificacion especulativa apoyada en un lexico de borradores que verifica varios tokens por pasada durante el decoding greedy. El script `web/export_onnx.py` del repositorio de GitHub permite reconstruir el archivo ONNX a partir del modelo bf16.

## Capacidades

- Transliteracion de nepalí romanizado a devanagari en formato conversacional de chat (un mensaje en minusculas por llamada).
- Generacion de texto autoregresiva con decoding greedy (el autor recomienda explicitamente greedy).
- Ejecucion en navegador sobre WebGPU y WebAssembly mediante ONNX Runtime Web, con tokenizer cargado por transformers.js.
- Decodificacion especulativa con lexico de borradores para reducir latencia.
- Capacidad limitada de conversacion multi-turno heredada de la plantilla de chat del modelo base.
- No realiza traduccion: unicamente translitera, por lo que la entrada en ingles se devuelve igualmente en devanagari.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Transliteracion en el navegador sin servidor: un sitio web nepalí puede incluir el modelo via ONNX Runtime Web para que el usuario escriba en romanizado y obtenga devanagari, sin enviar texto a ningun backend y con un archivo de ~447 MB cacheable.
- Formularios y cajas de busqueda en nepalí: el modelo normaliza la entrada romanizada del usuario a devanagari antes de consultar un indice o base de datos, mejorando la coincidencia con contenido almacenado en escritura nativa.
- Mensajeria y chat informal: al estar entrenado con mensajes de chat, encaja en la normalizacion de conversaciones informales entre usuarios que escriben en romanizado y sistemas que almacenan en devanagari.
- Aplicaciones de escritorio o moviles con WebView: al ejecutarse sobre WebAssembly multihilo, puede integrarse en apps que embeben un navegador y necesitan transliteracion offline.
- Prototipado y demos educativas: el Space de demostracion y el ejemplo `web/index.html` sirven como referencia completa de integracion de transformers.js + onnxruntime-web con decodificacion especulativa.
- Preprocesado de corpus nepalí: utilidad para normalizar grandes volumenes de texto romanizado a devanagari antes de tareas de NLP posteriores, ejecutando el modelo localmente sin coste de API.
- Extensiones de navegador: al no requerir GPU dedicada ni backend, puede empaquetarse en una extension que translitere texto seleccionado en cualquier pagina.

## Benchmarks y rendimiento

| Version | CER en 198 mensajes de chat reservados (menor es mejor) | Exactos (de 198) | Tamano |
|---|---|---|---|
| bf16 (pesos estandar) | 5,9% | 92/198 | 988 MB |
| Este modelo (ONNX 4-bit, embeddings 8-bit) | 6,8% | 88/198 | 447 MB |
| MLX 4-bit (Apple Silicon) | 7,0% | 88/198 | 277 MB |

Latencia medida en la demo sobre un MacBook con chip M4: aproximadamente 0,6–0,9 s por mensaje de chat con WebGPU y aproximadamente 2,5 s con WebAssembly multihilo (la pagina debe estar aislada entre origenes para habilitar hilos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en el navegador. El archivo ONNX ocupa ~447 MB y debe caber en memoria del dispositivo (GPU o RAM segun backend).
- GPU recomendadas: cualquier GPU compatible con WebGPU; la medicion de referencia se hizo en un Apple M4. No hay datos para A100, H100 o RTX 4090 en el contexto de navegador.
- Cabe en hardware de consumo: si, es uno de sus objetivos principales (portatiles y equipos de escritorio con navegador moderno).
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WebAssembly), transformers.js para el tokenizer, y variante MLX 4-bit para Apple Silicon fuera del navegador.
- Latencia y throughput: ~0,6–0,9 s por mensaje con WebGPU y ~2,5 s con WebAssembly multihilo en M4; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ONNX 4-bit) | 0,5B | no disponible | 6,8% | Apache 2.0 | Hugging Face, navegador |
| Base bf16 `nirdeshacharya/nepali-translit-0.5b` | 0,5B | no disponible | 5,9% | Apache 2.0 | Hugging Face |
| Variante MLX 4-bit | 0,5B | no disponible | 7,0% | Apache 2.0 | Apple Silicon |
| Qwen2.5-0.5B-Instruct (modelo origen) | 0,5B | no disponible | no aplica (no especializado) | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos de transliteracion nepalí comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Entrenado para nepalí informal de chat; el registro formal o tecnico puede degradar la precision.
- Palabras dependientes del contexto (por ejemplo `ma` como म o como sufijo -मा) suelen resolverse bien pero no siempre.
- Solo translitera: la entrada en ingles se devuelve en devanagari, lo que puede sorprender en produccion.
- Translitera tambien jerga vulgar si aparece en la entrada; no hay filtro de contenido documentado.
- La evaluacion se realizo sobre 198 mensajes escritos por un LLM, no por humanos, lo que puede sobreestimar la robustez ante errores reales de escritura.
- El contexto maximo no esta documentado; no se recomienda asumir ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-0.5B-Instruct enlazadas en la model card.
- El despliegue en WebAssembly multihilo exige aislamiento entre origenes (cabeceras COOP/COEP); sin ellas el rendimiento cae.
- Riesgo de alucinacion en palabras fuera del vocabulario o muy ruidosas; conviene validar la salida en flujos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirdeshacharya/nepali-translit-0.5b-onnx
- Modelo base: https://huggingface.co/nirdeshacharya/nepali-translit-0.5b
- Demo (Space): https://huggingface.co/spaces/nirdeshacharya/nepalish-to-devanagari
- Repositorio GitHub: https://github.com/nirdeshacharya/nepali-translit-mlx
- Documentacion de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Licencia del modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
