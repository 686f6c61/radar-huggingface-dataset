# superbird-labs/deputy

## Resumen

Deputy es un adaptador LoRA de 0,8B de parametros desarrollado por superbird-labs, construido sobre el modelo base Qwen/Qwen3.5-0.8B. Su proposito es convertir peticiones en lenguaje natural procedentes de un telefono (por ejemplo, "enciende la linterna y muestrame la biblioteca en el mapa") en las llamadas a funciones exactas que el dispositivo ejecutaria, incluyendo todos los nombres de funcion y argumentos en el orden correcto. El modelo cubre siete herramientas del conjunto de datos google/mobile-actions: linterna, ajustes de wi-fi, calendario, mapas, correo, contactos y creacion de contactos.

La relevancia de Deputy reside en su enfoque de eficiencia: se entrena con GRPO (reinforcement learning) sobre LoRA r16 en una sola GPU L40S durante aproximadamente 60 minutos y 20 pasos, y esta pensado para ejecutarse en dispositivo (on-device) sin ida y vuelta al servidor. El modelo parte de un exact match del 74,2% en el conjunto de evaluacion retenido (961 peticiones) y alcanza un 85,3% tras el entrenamiento, con especial mejora en comandos multi-paso donde los modelos pequenos suelen detenerse tras la primera accion.

La ficha se completa con la informacion publicada en la model card y el model-index del autor; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5: 24 capas en ritmo 3:1 (18 capas gated DeltaNet + 6 capas de atencion completa), ancho 1024 |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B); adaptador LoRA r16 sobre el base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se distribuyen en safetensors; el base admite las cuantizaciones de Qwen3.5-0.8B) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Deputy no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 16 aplicado sobre Qwen/Qwen3.5-0.8B, un transformer hibrido de 24 capas que combina 18 capas gated DeltaNet (memoria de ejecucion rapida) con 6 capas de atencion completa, con un ancho de 1024. El adaptador se entrena con GRPO (Group Relative Policy Optimization), una tecnica de reinforcement learning, durante 20 pasos en una unica GPU L40S con un coste aproximado de 60 minutos. La receta usa 32 peticiones por paso con 8 rollouts cada una, respuestas de hasta 256 tokens y el modo de pensamiento desactivado (thinking off).

El conjunto de entrenamiento es google/mobile-actions (licencia cc-by-4.0) con 8.693 peticiones. La recompensa emplea la regla de exact match del propio dataset: todos los nombres de funcion y todos los argumentos, en orden, o cero. No hay recompensa parcial por aciertos a medias. El prompt del sistema y las siete herramientas se pasan mediante `tools=` en la plantilla de chat, y el autor advierte de que el prompt debe usarse literalmente porque los modelos pequenos son sensibles a variaciones. El entrenamiento completo (configuraciones, entorno, recompensa y guia) esta publicado en el repositorio surogate.

## Capacidades

- Generacion de llamadas a funciones (function calling) a partir de peticiones en lenguaje natural, con nombres y argumentos exactos y en orden.
- Resolucion de comandos multi-paso: el modelo aprende a completar ambas mitades de instrucciones compuestas como "haz x y luego y".
- Soporte de tool calling con siete herramientas: `turn_on_flashlight`, `turn_off_flashlight`, `open_wifi_settings`, `create_calendar_event`, `show_map`, `send_email` y `create_contact`.
- Capacidad de ejecucion en dispositivo (on-device) por su tamano reducido de 0,8B.
- Modo de pensamiento desactivado (thinking off) durante el entrenamiento; no se documenta soporte de modo thinking activo.
- Capacidades multilingues: no disponibles; el modelo solo declara ingles.
- No se documentan capacidades de vision, audio ni agentes multi-paso genericos fuera del dominio de las siete herramientas.

## Casos de uso

- Capa de comandos de voz en dispositivo: el modelo recibe la transcripcion de voz (speech-to-text) y devuelve las llamadas a funciones sin ida y vuelta al servidor, lo que reduce latencia y preserva la privacidad. Su tamano de 0,8B permite ejecutarlo en un telefono.
- Automatizacion de casa inteligente y app intents: se puede reentrenar con la lista de funciones propia y unos pocos miles de peticiones para adaptar el mismo esquema de function calling a herramientas del hogar o de la aplicacion.
- Comandos multi-paso en asistentes moviles: instrucciones compuestas como "enciende la linterna y muestrame la biblioteca en el mapa" se resuelven completas, evitando el fallo tipico de los modelos pequenos que solo ejecutan la primera accion.
- Integracion en pipelines de automatizacion personal: el modelo puede encadenarse con un ejecutor de funciones que valide y ejecute las llamadas devueltas (calendario, correo, mapas) en un flujo de asistente personal.
- Prototipado rapido de asistentes de voz: al estar publicada la receta completa (configuraciones, recompensa y guia), un equipo puede reproducir el entrenamiento y apuntarlo a su propio dominio en una sola GPU.
- Evaluacion de modelos pequenos para function calling: sirve como referencia reproducible para comparar tecnicas de RL (GRPO) sobre adaptadores LoRA en modelos de menos de 1B.

## Benchmarks y rendimiento

| Modelo | Metrica | Dataset | Valor |
|---|---|---|---|
| Base Qwen3.5-0.8B | exact match | google/mobile-actions eval (961 peticiones) | 74,2% |
| Deputy (step 20) | exact match | google/mobile-actions eval (961 peticiones) | 85,3% |
| Deputy (step 40) | exact match | google/mobile-actions eval (961 peticiones) | 83,8% |
| Deputy, verificacion externa (primeras 48 peticiones, transformers + peft) | exact match | google/mobile-actions eval (48 peticiones) | 89,6% (base: 72,9%) |

Los datos proceden del model-index y de la model card del autor. El resultado de 85,3% corresponde al checkpoint step 20 con decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, en una unica ejecucion. El autor senala que el step 40 rinde peor, por lo que recomienda usar el step 20. En la verificacion externa con transformers + peft sobre las primeras 48 peticiones retenidas, el modelo acerto 8 de 8 peticiones que el base fallaba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de 0,8B en bfloat16 se situa en el rango de 2-3 GB incluyendo el adaptador LoRA, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizo en una unica L40S durante unos 60 minutos; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: si, por el tamano de 0,8B es apto para GPU de consumo y para ejecucion en dispositivo (telefono), segun declara el autor.
- Opciones de despliegue: transformers + peft (ejemplo oficial con `AutoModelForCausalLM`, `PeftModel.from_pretrained`), y `surogate serve Qwen/Qwen3.5-0.8B` con el adaptador cargado en tiempo de ejecucion. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deputy (superbird-labs) | 0,8B (adaptador LoRA sobre Qwen3.5-0.8B) | no disponible | 85,3% exact match en google/mobile-actions eval (961 peticiones) | Apache-2.0 | Hugging Face |
| Base Qwen3.5-0.8B | 0,8B | no disponible | 74,2% exact match en el mismo eval | Apache-2.0 (heredada) | Hugging Face |
| Tracker (superbird-labs) | no disponible | no disponible | 87,8% (tarea distinta: documento a JSON segun esquema) | no disponible | Hugging Face |
| Sheriff (superbird-labs) | no disponible | no disponible | 78,1% (tarea distinta: politica y mensaje a seguro/inseguro) | no disponible | Hugging Face |

No se dispone de comparativas con modelos de function calling de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura limitada a siete herramientas: las del conjunto de datos google/mobile-actions. Cualquier herramienta nueva requiere nuevas filas de entrenamiento.
- El modelo solo soporta ingles; no se documenta comportamiento multilingue.
- Las fechas son relativas a la fecha incluida en el prompt del sistema del dataset (2024-09-15T17:35:19, domingo), por lo que el comportamiento con fechas distintas no esta garantizado.
- La metrica de exact match es estricta: una palabra extra en un argumento cuenta como error, lo que puede penalizar respuestas semanticamente correctas.
- El resultado de 85,3% procede de una unica ejecucion con una sola semilla; no hay intervalos de confianza ni repeticiones publicadas.
- Mas pasos de entrenamiento no mejoran el resultado: el step 40 obtuvo 83,8% frente al 85,3% del step 20.
- El prompt del sistema debe usarse literalmente; los modelos pequenos son sensibles a cambios en el prompt.
- Riesgo de alucinacion en nombres de funciones o argumentos fuera del dominio de las siete herramientas; no se documenta evaluacion especifica de alucinacion.
- Licencia Apache-2.0: permite uso comercial y reentrenamiento segun la model card, pero el dataset de entrenamiento google/mobile-actions tiene licencia cc-by-4.0, cuyas obligaciones de atribucion deben verificarse antes de redistribuir derivados.
- No se publican datos de sesgos, contexto maximo ni comportamiento fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/deputy
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/google/mobile-actions
- Demo (ejecuciones reales): https://huggingface.co/spaces/cetusian/model-hangar
- Documentacion y receta completa: https://docs.superbirdlabs.com/models/a-01/
- Guia de ejecucion offline: https://docs.superbirdlabs.com/models/a-01/#run-it
- Todos los modelos de superbird-labs: https://superbirdlabs.com/releases
- Modelos personalizados para empresas: https://superbirdlabs.com/business
- Motor de entrenamiento surogate: https://github.com/invergent-ai/surogate
- Guia del kit de telefono: https://docs.surogate.ai/engine/examples/kits/phone/
- Publicacion alternativa: https://huggingface.co/cetusian/mantix-0.8b
- Modelo Tracker: https://huggingface.co/superbird-labs/tracker
- Modelo Sheriff: https://huggingface.co/superbird-labs/sheriff
- Modelo Drifter: https://huggingface.co/superbird-labs/drift
