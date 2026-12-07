# sallani/ELISAR-Edge-TARA-Qwen3-1.7B-MLX-4bit

## Resumen

ELISAR-Edge-TARA-Qwen3-1.7B-MLX-4bit es una conversión cuantizada a 4 bits (MLX, group size 64) del modelo sallani/ELISAR-Edge-TARA-Qwen3-1.7B, un ajuste fino del Qwen3-1.7B de Alibaba orientado a la elaboración de análisis de amenazas y evaluación de riesgos (TARA) según la norma ISO/SAE 21434 para sistemas automotrices, IoT e ICS. Lo desarrolla el usuario independiente sallani y está pensado para ejecutarse en local sobre Apple Silicon con un peso aproximado de 1 GB, lo que permite disponer de un asistente de borrador TARA en un portátil Mac sin conexión a servicios en la nube.

El modelo no razona libremente sobre ciberseguridad: su tarea es generar un único objeto JSON con un esquema fijo que cubre ítem, activos, escenarios de daño, escenarios de amenaza, rutas de ataque y tratamientos. El valor de riesgo no lo calcula el modelo, sino que la aplicación lo deriva a partir de impacto × factibilidad usando la matriz de ejemplo del Anexo H de la ISO/SAE 21434. Es, por tanto, una pieza de un pipeline mayor, no un evaluador autónomo.

Su relevancia actual radica en la combinación de tres factores: un tamaño reducido (1.720.574.976 parámetros) que cabe en hardware de consumo, una licencia Apache 2.0 permisiva y una salida estructurada verificable por esquema. El modelo base está abliterado (sin rechazos), y la contención se apoya en el ajuste fino y en el contrato JSON, no en un sistema de seguridad separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado y cuantizado con MLX |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits MLX con group size 64; el modelo base ofrece tambien GGUF Q4_K_M y ONNX q4f16 para WebGPU |
| Idiomas soportados | Ingles y frances (en, fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF y ONNX disponibles en repositorios hermanos |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3 con 1,7 mil millones de parámetros, ajustado mediante fine-tuning sobre un dataset sintético privado generado por el propio autor. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El ajuste persigue una única competencia: producir un JSON TARA conforme a un esquema cerrado, con 3 a 6 activos y 3 a 5 escenarios de amenaza, cada uno con una ruta de ataque y un tratamiento.

La conversión a MLX 4 bits emplea cuantización por grupos de 64 elementos, una técnica habitual en MLX para preservar calidad relativa en modelos pequeños. El modelo base está abliterated, es decir, se le han eliminado los mecanismos de rechazo, de modo que la restricción de alcance (solo nivel de diseño, sin código de explotación ni payloads) proviene del ajuste fino y del contrato de salida. El modo thinking está desactivado y el turno del asistente arranca con un bloque de etiquetas think vacío cuando se invoca con enable_thinking=False.

## Capacidades

- Generación de borradores TARA estructurados en JSON conforme a ISO/SAE 21434: ítem, activos con propiedades C/I/A, escenarios de daño con categoría e impacto, escenarios de amenaza con clasificación STRIDE, rutas de ataque con vector y factibilidad, y tratamientos con decisión (Reduce, Avoid, Share, Retain).
- Salida con esquema fijo y validable por máquina, apta para integrarse en herramientas que calculen el riesgo por separado.
- Soporte bilingüe inglés y francés, con respuesta en el idioma del usuario.
- Capacidad de razonamiento de dominio limitada: adecuado para análisis estructurado y plantillado, débil en razonamiento profundo de ciberseguridad.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No dispone de capacidades de visión, audio ni modo thinking activo.
- No se documentan capacidades de agente multi-paso; el modelo produce una única respuesta JSON por invocación.

## Casos de uso

- Borrador de TARA en escritorio para ingenieros de ciberseguridad automotriz: el modelo genera un JSON inicial a partir de una descripción de ítem (por ejemplo, una unidad de telemática con módem LTE, cliente OTA y gateway CAN) que el experto revisa y completa. Es adecuado porque elimina el trabajo de plantilla y mantiene el esquema normativo.
- Análisis de amenazas para dispositivos IoT: descripciones de controladores de edificio con BACnet y pasarela cloud se convierten en escenarios STRIDE con rutas de ataque y tratamientos, acelerando la fase de identificación en auditorías.
- Evaluación de riesgo en sistemas ICS: el modelo propone activos, daños y factibilidades que el equipo de seguridad industrial usa como punto de partida, con el cálculo de riesgo delegado a la herramienta.
- Asistente local sin conexión en portátil Mac: al pesar aproximadamente 1 GB y ejecutarse con mlx-lm, permite trabajar con datos sensibles de arquitectura de sistemas sin enviarlos a un servicio externo.
- Integración en pipelines de documentación de seguridad: la salida JSON puede consumirse programáticamente para poblar plantillas de expediente TARA, con validación de esquema previa a la revisión humana.
- Formación y concienciación: el modelo sirve para generar ejemplos didácticos de TARA sobre arquetipos de sistemas, siempre con la advertencia de que las valoraciones de impacto y factibilidad son sugerencias plausibles, no evaluaciones.
- Prototipado rápido de herramientas de threat modeling: desarrolladores que construyen asistentes TARA pueden usar este modelo como backend de referencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluado en bf16 sobre un test sintético congelado de 160 casos, generado por la misma familia de generador que los datos de entrenamiento (por tanto, optimista):

| Metrica | Resultado |
|---|---|
| JSON valido | 100,0 % |
| Esquema valido | 95,6 % |
| Riesgo exacto | 31,2 % (n=160) |
| JSON valido en 10 prompts libres escritos a mano | 90,0 % |
| Esquema valido en esos 10 prompts | 70,0 % |
| Idioma de respuesta correcto en esos 10 prompts | 90,0 % |

La conversión a 4 bits solo se sometió a pruebas de humo (smoke test); el autor advierte de una pequeña pérdida de calidad esperable. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco: aproximadamente 1 GB para los pesos MLX 4 bits; el repositorio ocupa 1,0 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que MLX está optimizado para memoria unificada de estos chips.
- Cabe en cualquier Mac con Apple Silicon y memoria unificada de 8 GB o superior; no requiere GPU dedicada.
- Opciones de despliegue: mlx-lm (CLI y API Python), con ejemplos oficiales de generación; el modelo base ofrece además GGUF Q4_K_M para llama.cpp/Ollama y ONNX q4f16 para WebGPU en Chrome/Edge recientes con soporte de shader-f16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ELISAR-Edge-TARA-Qwen3-1.7B-MLX-4bit | 1,72 B | No disponible | TARA ISO/SAE 21434, salida JSON | Apache 2.0 | Hugging Face, MLX |
| Qwen3-1.7B (base) | 1,72 B | No disponible | Propósito general | Apache 2.0 | Hugging Face |
| Modelos TARA especializados de mayor tamano | No disponible | No disponible | TARA / threat modeling | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. La comparación con el Qwen3-1.7B base es estructural (mismo tamaño y licencia), pero este último no está especializado en TARA y no produce el esquema JSON cerrado.

## Limitaciones y advertencias

- Las puntuaciones de calidad son optimistas: los 160 casos de test son sintéticos y provienen de la misma familia de generador que los datos de entrenamiento; los casos held-out por arquetipo también son sintéticos. En prompts libres reales el rendimiento baja a 70 % de esquema válido.
- Con 1,7 B de parámetros es fuerte en análisis estructurado y plantillado, pero débil en razonamiento profundo de dominio; las valoraciones de impacto y factibilidad son sugerencias plausibles, no evaluaciones.
- Esquema fijo: 3 a 6 activos y 3 a 5 escenarios de amenaza. No cubre objetivos y claims de ciberseguridad, CAL ni trazabilidad de productos de trabajo TARA más allá del JSON.
- El valor de riesgo no lo predice el modelo: lo deriva la aplicación con la matriz de ejemplo del Anexo H de la ISO/SAE 21434; las organizaciones deben usar sus propios criterios de rating.
- La cuantización a 4 bits (GGUF, ONNX, MLX) puede costar calidad; q4f16 WebGPU requiere Chrome o Edge recientes con shader-f16.
- El modelo base está abliterated (sin rechazos): la contención depende del ajuste fino y del contrato JSON. Mantener siempre un humano en el bucle y no exponerlo sin filtros a usuarios no confiables.
- Advertencia explícita del autor: borrador generado por IA que debe validarse por un experto cualificado en ciberseguridad o seguridad funcional antes de cualquier uso en un producto de trabajo.
- Idiomas limitados a inglés y francés; no se documenta soporte de castellano.
- Riesgo de alucinación en descripciones de amenazas y rutas de ataque: plausibles pero no verificadas contra el sistema real.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad normativa del TARA recae en la organización, no en el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B
- Demo ELISAR TARA Studio: https://huggingface.co/spaces/sallani/ELISAR-TARA-Studio
- GGUF Q4_K_M: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B/blob/main/elisar-edge-tara-qwen3-1.7b-q4_k_m.gguf
- ONNX / WebGPU: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B-ONNX
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
