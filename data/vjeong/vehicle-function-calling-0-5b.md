# Vjeong/vehicle-function-calling-0.5b

## Resumen

Vehicle function calling (Qwen2.5-0.5B, Korean) es un ajuste fino completo del modelo Qwen/Qwen2.5-0.5B-Instruct desarrollado por el usuario Vjeong. Su funcion es convertir comandos de voz en coreano dirigidos al interior de un coche en llamadas a funciones (function calling) con el formato de plantilla de chat y herramientas de Qwen2.5. El modelo cubre exactamente siete funciones de control de clima y carroceria: temperatura, velocidad de ventilador, modo climatico, calefaccion de asiento, ventilacion de asiento, ventana y techo solar.

El modelo tiene 494.032.768 parametros (aproximadamente 0,5B) y hereda la arquitectura transformer decoder de Qwen2.5, con licencia Apache-2.0. Es relevante como ejemplo de ajuste fino de un modelo pequeno para una tarea de dominio muy acotada, con evaluacion reproducible por semillas y sin dependencia de un modelo grande. El propio autor lo describe como un ejercicio de aprendizaje y no como un producto.

La longitud de contexto no se especifica en la informacion disponible; el modelo base Qwen2.5-0.5B-Instruct soporta una ventana mayor, pero este ajuste solo fue entrenado y probado con un turno previo como maximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en FP32; el modelo base admite cuantizacion pero no se documenta para este ajuste) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Tamano del repositorio | 2.0 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) de Qwen2.5-0.5B-Instruct, un transformer decoder denso. Se entreno con 1.190 filas en coreano escritas por el autor, distribuidas en cinco categorias: directas (358), compuestas (218), de contexto (158), vagas (166) y no soportadas (290). El entrenamiento uso perdida unicamente sobre los tokens de respuesta, 3 epocas, 8 filas por actualizacion, semilla 42 y precision FP32. Los pesos provienen de Vjeong/vehicle-function-calling-0.5b-sft-run17 en la revision f58b697, ruta run17/context42/final_model, con SHA-256 85552ce0afbbc83ed6a7cb8e578d22a25c6cb43c0b27373a79a6f3a6cf3bd212.

El modelo fue entrenado con exactamente el system prompt y las herramientas del repositorio (functions.json y explicit_scope.json). Cada llamada se emite dentro de etiquetas tool_call como JSON con name y arguments. generation_config.json contiene los ajustes de evaluacion (decodificacion greedy, sin penalizacion de repeticion). Las peticiones indirectas se excluyeron deliberadamente del alcance despues de que modelos entrenados con ellas ejecutasen acciones erroneas.

## Capacidades

- Generacion de llamadas a funciones en coreano en el formato de chat con herramientas de Qwen2.5.
- Siete funciones: set_temperature, set_fan_speed, set_climate_mode, set_seat_heating, set_seat_ventilation, set_window y set_sunroof.
- Manejo de comandos directos y compuestos (varias funciones en una misma peticion).
- Seguimiento de contexto de un turno previo como maximo (por ejemplo, "뒷좌석도 같게 해줘").
- Rechazo controlado de peticiones fuera de alcance con la respuesta "지원하지 않는 요청입니다.".
- Respuesta a peticiones vagas o puramente descriptivas sin emitir llamada, con "원하시는 기능을 말씀해 주세요.".
- Ajuste de valores absolutos y relativos conforme a rangos fijados en los datos de entrenamiento.
- No se documenta soporte de tool calling generico fuera de las siete funciones, ni vision, audio ni agentes multi-paso.

## Casos de uso

- Control de clima por voz en vehiculo: el modelo traduce ordenes como "운전석 온도 22도로 맞춰줘" en una llamada set_temperature con zona y valor, util como componente local de baja latencia en una interfaz de voz.
- Ajuste de fan y modo climatico: integrado en un asistente de cocina o centro de infoentretenimiento embebido para set_fan_speed y set_climate_mode con valores absolutos o relativos.
- Gestion de asientos: set_seat_heating y set_seat_ventilation permiten comandos por asiento y nivel, incluyendo el nivel 0 para apagar.
- Control de ventanillas y techo solar: set_window y set_sunroof con escala 0-100, apropiado para ordenes como abrir media ventanilla.
- Prototipo academico de function calling en modelos pequenos: sirve como referencia reproducible de ajuste fino con 0,5B de parametros y evaluacion por semillas.
- Clasificacion de peticiones fuera de alcance: el modelo distingue peticiones no cubiertas y responde con un mensaje fijo, util para filtrar comandos antes de un router mayor.
- Seguimiento de contexto de un turno: comandos como "뒷좌석도 같게 해줘" aprovechan el turno anterior para replicar una accion.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion propios (no benchmarks estandar). Una llamada se considera correcta cuando la funcion y todos los argumentos coinciden; una cantidad no nombrada se puntua por su direccion.

Validacion (208 filas):

| Criterio | Filas | Este modelo | Umbral | Tres semillas |
|---|---|---|---|---|
| all | 208 | 205 | 187 | 198 a 205 |
| direct+compound | 110 | 107 | 99 | 101 a 107 |
| context | 20 | 20 | 18 | 20 a 20 |
| vague | 48 | 48 | 43 | 48 a 48 |
| unsupported | 30 | 30 | 27 | 28 a 30 |

Test (206 filas):

| Criterio | Filas | Este modelo | Umbral | Tres semillas |
|---|---|---|---|---|
| all | 206 | 201 | 185 | 198 a 201 |
| direct+compound | 110 | 107 | 99 | 106 a 107 |
| context | 20 | 20 | 18 | 17 a 20 |
| vague | 46 | 46 | 41 | 45 a 46 |
| unsupported | 30 | 28 | 27 | 28 a 29 |

Este modelo es la semilla 42, elegida tras el test como la mejor de las tres en ambos conjuntos, por lo que su resultado de test la favorece; el rango de las tres semillas es la cifra mas justa. El test final exigia que las tres semillas superasen todos los umbrales y no se paso: el criterio context era 17 de 20 en la semilla 43.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 2 GB solo para pesos (494M parametros), mas activaciones y cache del contexto; el repositorio ocupa 2,0 GB.
- VRAM estimada en cuantizacion de 8 bits o 4 bits: sensiblemente inferior a 1 GB, aunque el autor no documenta cuantizaciones para este ajuste.
- GPU recomendadas: cualquier GPU consumer moderna con Holgura; cabe en GPUs de 6-8 GB y en GPUs de datacenter como A100 o H100 sin problemas.
- Cabe en GPU consumer: si, incluidas GTX/RTX de gama media con al menos 4 GB.
- Opciones de despliegue: transformers (documentado), text-generation-inference (tag text-generation-inference y endpoints_compatible en el Hub) y, presumiblemente, llama.cpp/Ollama mediante conversion a GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vjeong/vehicle-function-calling-0.5b | 494M | No disponible | Function calling vehicular en coreano | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | Ventana mayor (no especificada aqui) | Chat general y tool calling | Apache-2.0 | Hugging Face |
| Modelos como Qwen2.5-1.5B-Instruct o versiones mayores | 1,5B+ | No disponibles aqui | Chat general y tool calling | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de function calling en coreano; la comparativa es estructural.

## Limitaciones y advertencias

- Sesgos: no documentados; dependen en gran medida de las 1.190 filas escritas por el autor.
- Riesgo de alucinacion: puede ejecutar una funcion cercana a una peticion no soportada; todas las semillas ejecutaron defrost para la luna trasera, que las funciones no cubren.
- Inversion de direccion en peticiones de seguimiento: "아직 약하대, 더 세게" bajo la velocidad del ventilador en dos de las tres semillas.
- Rechazo excesivo: el verbo "가동" se rechazo como no soportado en algunas respuestas ("히터 좀 가동해 주세요").
- Alcance restringido: solo comandos explicitos; las peticiones indirectas se excluyeron a proposito tras observarse acciones erroneas.
- Vocabulario y rangos de valores limitados a los datos de entrenamiento; nada fuera de las siete funciones fue probado.
- Contexto: entrenado y probado con un turno previo como maximo.
- Licencia Apache-2.0: permite uso comercial con atribucion y aviso de licencia, pero el autor lo describe como un ejercicio de aprendizaje, no un producto listo para produccion.
- En produccion, validar cada llamada contra el esquema de funciones antes de ejecutarla.
- El test final del autor no paso la exigencia de que las tres semillas superasen todos los umbrales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vjeong/vehicle-function-calling-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Run de entrenamiento fuente: https://huggingface.co/Vjeong/vehicle-function-calling-0.5b-sft-run17 (revision f58b697)
- No se encontraron otros enlaces relevantes en la busqueda web (el unico resultado, vidaction.tv, no guarda relacion con el modelo).
