# sallani/ELISAR-Edge-TARA-Qwen3-1.7B-ONNX

## Resumen

ELISAR-Edge-TARA-Qwen3-1.7B-ONNX es la distribucion en formato ONNX del modelo afinado sallani/ELISAR-Edge-TARA-Qwen3-1.7B, un modelo de lenguaje pequeno (1.700 millones de parametros) especializado en la generacion de borradores de analisis de amenazas y evaluacion de riesgos (TARA) segun la norma ISO/SAE 21434 para sistemas de automocion, IoT e industrial. Lo desarrolla el autor independiente sallani y esta pensado para ejecutarse en el borde: portatiles, equipos Mac o directamente en el navegador mediante WebGPU con Transformers.js.

La relevancia de esta version concreta reside en su empaquetado: incluye pesos ONNX cuantizados en q4 (2320 MB) y q4f16 (1592 MB), con ficheros de datos externos de como maximo 450 MB para sortear los limites de construccion de objetos Response en Chrome. Incorpora un fallback WASM/CPU para entornos sin soporte de shader-f16. El modelo base es Qwen3-1.7B, afinado sobre un dataset sintetico privado para producir salidas JSON estructuradas conforme al esquema TARA.

Se trata de un modelo "abliterated/uncensored" con licencia Apache 2.0, orientado a un unico caso de uso muy vertical: convertir una descripcion de item (por ejemplo, una unidad de telematica) en un objeto JSON con activos, escenarios de dano, escenarios de amenaza, rutas de ataque y tratamientos. No es un modelo de proposito general y sus propios autores advierten que la salida es un borrador que requiere validacion experta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos exportados a ONNX |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4 (WASM/CPU) y q4f16 (WebGPU, con RMSNorm y Softmax en fp32) |
| Idiomas soportados | Ingles (en) y frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con datos externos), GGUF Q4_K_M y MLX 4-bit en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Sobre el se aplico un fine-tuning orientado a una unica tarea estructurada: dado un item descrito en lenguaje natural (en ingles o frances), generar un unico objeto JSON con las claves item, assets, damage_scenarios, threat_scenarios, attack_paths y treatments. El dataset de entrenamiento es sintetico y privado, generado por la misma familia de generadores que el conjunto de test, lo que segun el propio autor produce metricas optimistas.

La exportacion ONNX presenta dos innovaciones tecnicas relevantes para el despliegue en navegador. En primer lugar, la tabla de embeddings se divide a lo largo del eje 0 y se reensambla con una operacion Concat, de modo que cada fichero de datos externo no supere los 450 MB (limite de Chrome para objetos Response). En segundo lugar, la variante q4f16 se construye a partir de q4 manteniendo RMSNorm y Softmax en fp32, ya que el desbordamiento de fp16 producia valores NaN y texto corrupto en WebGPU. El fichero config.json expone en transformers.js_config.use_external_data_format el numero de ficheros de datos por modelo. No se dispone de informacion sobre volumen de tokens de entrenamiento ni sobre uso de RLHF/DPO.

## Capacidades

- Generacion de JSON estructurado conforme a un esquema TARA fijo (ISO/SAE 21434) a partir de descripciones de items.
- Identificacion de activos con propiedades de seguridad C-I-A (confidencialidad, integridad, disponibilidad).
- Generacion de escenarios de dano categorizados (Safety, Financial, Operational, Privacy) con impacto (Severe, Major, Moderate, Negligible).
- Generacion de escenarios de amenaza clasificados con la taxonomia STRIDE.
- Construccion de rutas de ataque con vector (Network, Adjacent, Local, Physical) y factibilidad (High, Medium, Low, Very Low).
- Propuesta de tratamientos con decision (Reduce, Avoid, Share, Retain) y controles.
- Conversacion multi-turno basica (tag conversational) y respuesta en el idioma del usuario (en/fr).
- Modo thinking desactivado en el ejemplo de uso; el modelo soporta etiquetas think de Qwen3 aunque la demo las omite.
- No se documentan capacidades de vision, audio ni tool calling explicito.

## Casos de uso

- Borrador de TARA en automocion: dada la descripcion de una unidad de telematica con modem LTE, cliente OTA y gateway CAN, el modelo genera un JSON completo con activos, amenazas y tratamientos que un ingeniero de ciberseguridad revisa y completa antes de incorporarlo al expediente ISO/SAE 21434.
- Analisis preliminar de riesgos en IoT: para un dispositivo conectado descrito en una frase, el modelo produce escenarios STRIDE y rutas de ataque que sirven como punto de partida en una revision de diseno, ahorrando el trabajo de estructura inicial.
- Herramienta interactiva en navegador: gracias al empaquetado ONNX y WebGPU, un analista puede ejecutar el modelo localmente en Chrome sin enviar descripciones de sistemas confidenciales a un servidor externo.
- Formacion y concienciacion: el modelo genera ejemplos didacticos de amenazas y tratamientos para talleres internos de ciberseguridad industrial, con la salvedad de que deben validarse.
- Preprocesamiento en pipelines de gestion de riesgos: la salida JSON puede parsearse y alimentar una herramienta que calcule la matriz de riesgo impacto x factibilidad (segun el ejemplo del anexo H de ISO/SAE 21434), dejando al modelo solo la parte de redaccion.
- Despliegue en portatiles de campo: la variante q4 en WASM/CPU permite usar el modelo en equipos sin GPU dedicada durante auditorias in situ en plantas o vehiculos.
- Prototipado rapido de asistentes sectoriales: sirve como base para equipos que quieran construir un asistente TARA propio sin depender de APIs en la nube.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| JSON valido (test sintetico, n=160) | 100,0 % | Test sintetico de la misma familia de generadores que el entrenamiento (optimista) |
| Riesgo exacto (test sintetico, n=160) | 31,2 % | Calculo de riesgo impacto x factibilidad |
| JSON valido (10 prompts libres escritos a mano) | 90,0 % | Sin gold standard |
| Esquema valido (10 prompts libres) | 70,0 % | Sin gold standard |
| Idioma de respuesta correcto (10 prompts libres) | 90,0 % | Sin gold standard |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB para q4f16 y 2,3 GB para q4, mas overhead de runtime.
- WebGPU requiere soporte de shader-f16 para la variante q4f16; en su defecto, usar q4 sobre WASM/CPU.
- Cabe en cualquier GPU de consumo moderna (RTX 3060 en adelante, Apple Silicon con Metal) e incluso en CPU para la variante q4.
- Despliegue principal: Transformers.js 4 o superior en navegador (WebGPU o WASM). Existen variantes GGUF Q4_K_M (para llama.cpp/Ollama) y MLX 4-bit (para Apple Silicon) en repositorios hermanos.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El repositorio ONNX ocupa 7,8 GB, aunque la descarga efectiva depende del fichero de cuantizacion elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| ELISAR-Edge-TARA-Qwen3-1.7B-ONNX | 1,7B | No disponible | TARA / ISO 21434 | Apache 2.0 | ONNX, GGUF, MLX |
| Qwen3-1.7B (base) | 1,7B | No disponible | Proposito general | Apache 2.0 | safetensors, GGUF |
| Modelos TARA comerciales | No disponible | No disponible | TARA | Propietaria | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada. La comparacion con el Qwen3-1.7B base es cualitativa: el afinado restringe el modelo a la tarea TARA y mejora la adherencia al esquema JSON, a costa de perder generalidad.

## Limitaciones y advertencias

- Las metricas de calidad son optimistas: el test de 160 casos es sintetico y proviene de la misma familia de generadores que los datos de entrenamiento. En prompts libres escritos a mano el JSON valido baja al 90 % y el esquema valido al 70 %.
- Con 1,7B de parametros es fuerte en analisis estructurado y plantillado, pero debil en razonamiento de dominio profundo; las valoraciones de impacto y factibilidad son sugerencias plausibles, no evaluaciones.
- El modelo es "abliterated/uncensored", lo que puede aumentar el riesgo de contenido inapropiado o no alineado en usos fuera del dominio previsto.
- Riesgo de alucinacion en la identificacion de amenazas y controles: puede proponer tratamientos genericos o inexistentes que un experto debe descartar.
- La salida debe validarse siempre por un experto cualificado en ciberseguridad o seguridad funcional antes de incorporarla a un producto de trabajo; el propio autor lo advierte de forma explicita.
- Solo soporta ingles y frances; no hay soporte documentado de castellano.
- La cuantizacion puede degradar la calidad respecto al modelo original en safetensors.
- La variante q4f16 requiere soporte de shader-f16 en el navegador; sin el, hay que recurrir a q4 sobre WASM/CPU.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y la naturaleza de borrador generado por IA trasladan toda la responsabilidad de validacion al integrador.

## Enlaces

- Modelo ONNX en Hugging Face: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B-ONNX
- Modelo principal: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B
- Variante GGUF Q4_K_M: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B/blob/main/elisar-edge-tara-qwen3-1.7b-q4_k_m.gguf
- Variante MLX 4-bit: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B-MLX-4bit
- Demo ELISAR TARA Studio: https://huggingface.co/spaces/sallani/ELISAR-TARA-Studio
