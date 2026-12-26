# Venkatpachala/resolv-edge-v2

## Resumen

Resolv Edge V2 es un adaptador LoRA (PEFT) experimental publicado por Venkatpachala sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct (revision inmutable `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`). No es un modelo autonomo: requiere cargar el base original de Qwen mas el adaptador, y el autor distribuye tambien un tokenizer compatible, la configuracion de entrenamiento saneada, metricas y un artefacto opcional GGUF Q8_0 para despliegue ligero en CPU.

Su proposito concreto es actuar como supervisor estructurado de tipo clasificacion en ocho campos (intencion, contexto, forma de peticion, disposicion, riesgo, etc.) seguido de comprobaciones deterministas de esquema y contexto y enrutado de avisos. El autor lo enmarca explicitamente en uso de investigacion y modo sombra, no como generador de respuestas al cliente, autorizador de transacciones ni agente ejecutor de herramientas. El modelo se entreno con QLoRA (NF4 con doble cuantizacion, rango 8, alpha 16, dropout 0,05) sobre `q_proj` y `v_proj`, con 1.400 ejemplos sinteticos y 175 actualizaciones en una RTX 4050 Laptop.

Su relevancia es limitada pero concreta: demuestra un flujo completo de ajuste muy barato (~6 GB de VRAM, 491 segundos de entrenamiento) para tareas de enrutado y clasificacion en comercio electronico, con metricas publicadas frente a V1 y GPT-4o-mini en un conjunto sintetico de 150 ejemplos. Cualquier evaluacion seria debe tratar sus cifras con cautela porque el conjunto de validacion son borradores sinteticos sin revision humana independiente y se reutilizo durante el desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 1.544.803.840 (1.543.714.304 del base + 1.089.536 del adaptador) |
| Parametros activos | No aplica (no es MoE); 1.089.536 parametros entrenables en el adaptador |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima usada en entrenamiento: 512 tokens) |
| Tipos de cuantizacion | Entrenamiento QLoRA NF4 con doble cuantizacion y computo BF16; artefacto GGUF Q8_0 incluido; mencion a Q4 con alta tasa de fallo de contrato; modo CPU del adaptador en float32 sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (adaptador y codigo); el base Qwen conserva Apache-2.0; los datos de entrenamiento tienen terminos CDLA-Sharing-1.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF Q8_0 opcional |
| Biblioteca | PEFT (`library_name: peft`) |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El componente ajustado es un adaptador LoRA de rango 8 y alpha 16 aplicado a las proyecciones `q_proj` y `v_proj` del transformer Qwen2.5-1.5B-Instruct congelado. El entrenamiento emplea QLoRA: pesos del base en NF4 con doble cuantizacion, computo en BF16 y un dropout de 0,05 en el adaptador. Solo se actualizan 1.089.536 parametros, lo que explica el bajo coste de ajuste.

Los datos de entrenamiento corresponden a la configuracion `sft_v2`: 1.400 ejemplos, semilla 42, una epoca y 175 actualizaciones con microbatch 1 y acumulacion de gradientes 8, tasa de aprendizaje 2e-4 y longitud maxima de secuencia de 512 tokens. El entrenamiento registro 491,13 segundos en una RTX 4050 Laptop con aproximadamente 6 GB de VRAM. El entorno historico documentado es Python 3.12.16, PyTorch 2.8.0+cu128, Transformers 4.56.2, PEFT 0.17.1, BitsAndBytes 0.47.0, Accelerate 1.10.1 y Datasets 4.0.0. No se documenta uso de RLHF, DPO ni decodificacion especulativa.

El flujo de inferencia previsto es hibrido: el modelo produce una clasificacion estructurada de ocho campos y despues una capa determinista de comprobacion de esquema y contexto aplica el enrutado de avisos sin reescritura por parte del modelo.

## Capacidades

- Clasificacion estructurada en ocho campos de intencion, contexto, forma de peticion, disposicion y riesgo, orientada a dominios de comercio electronico.
- Generacion de texto conversacional en ingles heredada del base Qwen2.5-1.5B-Instruct.
- Salida en formato estructurado estimada por el autor con tasa de contrato variable: el propio README advierte que la validez de JSON por si sola es una comprobacion de calidad insuficiente.
- Enrutado de avisos (advisory routing) acoplado a comprobaciones deterministas de esquema y contexto.
- No es un generador de respuestas al cliente, no autoriza transacciones y no ejecuta herramientas; el uso previsto es investigacion y modo sombra.
- No se documentan capacidades de vision, audio, matematica avanzada ni razonamiento multi-paso verificado.
- Multilingue: solo ingles.

## Casos de uso

- Clasificacion de peticiones de devolucion en comercio electronico: el modelo recibe un mensaje como "I want to return the shoes." y devuelve los ocho campos de intencion, contexto y disposicion que alimentan un sistema de enrutado posterior. Es adecuado porque la tarea es cerrada y deterministica por diseno.
- Enrutado en modo sombra de decisiones de atencion: ejecutar en paralelo al proceso real para comparar la disposicion propuesta por el modelo con la decision humana o del sistema produccion sin impactar al cliente. El autor lo describe explicitamente como uso shadow.
- Filtrado previo de solicitudes con riesgo de privacidad: aunque las metricas son limitadas, el campo de riesgo permite marcar mensajes que exceden fronteras de privacidad antes de que lleguen a un flujo automatizado (en la validacion se detectaron 1 caso de frontera de privacidad y 18 falsos "proceed" de 60 aceptaciones).
- Etiquetado asistido de corpus de comercio electronico: usar el clasificador para preanotar miles de mensajes y revisar solo las salidas marcadas como ambiguas o de riesgo, dado el bajo coste de inferencia en Q8_0 en CPU.
- Deteccion de peticiones multiples en un mismo mensaje: el modelo destaca en separar peticiones independientes y en marcar solicitudes no soportadas (facturacion, referencias ambiguas), util como senal de escalado a supervisor.
- Despliegue en entornos sin GPU: el GGUF Q8_0 con `llama-server` permite inferencia en CPU, adecuado para preprocesamiento de alto volumen donde la latencia por peticion no es critica.

## Benchmarks y rendimiento

Conjunto de validacion sintetico de 150 ejemplos, segun los datos publicados en la model card:

| Modelo | Precision de enrutado | Precision exacta | Precision operativa | Falsos "proceed" aceptados | Cobertura estricta de "proceed" utiles |
|---|---|---|---|---|---|
| Resolv Edge V2 | 79,33 % | 69,33 % | 72,00 % | 18/60 | 75/90 |
| Resolv Edge V1 | 63,33 % | 50,00 % | 56,67 % | 4/60 | 43/90 |
| GPT-4o-mini (improved+structured) | 69,33 % | 54,67 % | 63,33 % | 1/60 | 66/90 |

Desglose de falsos "proceed" de V2: facturacion no soportada 9, peticiones multiples independientes 7, referencia ambigua 1 y frontera de privacidad 1.

Caveat del autor: las etiquetas de validacion son borradores sinteticos, no hay revision humana independiente establecida, la validacion se reutilizo durante el desarrollo y no existe evaluacion final independiente. No hay datos de TCO local frente a nube.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para la ruta historica con el base en NF4 y el adaptador cargado (dato inferido del entrenamiento, no de una medicion de inferencia publicada).
- Ruta CPU: adaptador sobre base en float32 sin cuantizar (no numericamente equivalente a la ruta NF4 historica) o GGUF Q8_0 con `llama-server`.
- GPU recomendadas: el propio autor valida en una RTX 4050 Laptop; cualquier GPU con >= 6 GB de VRAM deberia soportar la ruta NF4.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 4050, 3060, 4060 o superiores con al menos 6 GB.
- Opciones de despliegue: CLI propia del proyecto (`resolv-edge infer --backend adapter` o `--backend gguf`), `llama-server` para el GGUF Q8_0, PEFT/Transformers para la ruta Python. No se documenta despliegue en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico tiempo publicado es de entrenamiento (491,13 segundos).
- Verificacion de integridad: `resolv-edge verify --directory ./model --manifest ./model/manifest.json --component adapter`.
- Nota sobre cuantizacion: Q8 no garantiza ser identico a NF4/BF16, y la tasa de fallo de contrato en Q4 se califica de elevada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Resolv Edge V2 (este) | 1,54 B base + 1,09 M adaptador | No disponible (512 tokens en entrenamiento) | 79,33 % enrutado / 69,33 % exacto en validacion sintetica | Apache-2.0 (adaptador), Apache-2.0 (base) | Hugging Face, release inicial privada |
| Resolv Edge V1 | No disponible | No disponible | 63,33 % enrutado / 50,00 % exacto | No disponible | Version historica del mismo autor |
| GPT-4o-mini (improved+structured) | No disponible (propietario) | No disponible | 69,33 % enrutado / 54,67 % exacto | Propietaria | API de OpenAI |
| Qwen2.5-1.5B-Instruct | 1,5 B | No disponible | No evaluado en esta tarea; referencia como base | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Las metricas provienen de 150 ejemplos sinteticos sin revision humana independiente; la validacion se reutilizo durante el desarrollo y no hay test final independiente.
- El autor restringe el uso a investigacion y modo sombra; no esta autorizado como generador de respuestas al cliente, autorizador de transacciones ni agente con ejecucion de herramientas.
- El README indica que la publicacion publica no esta autorizada por la tarea de distribucion privada y aplican fronteras de acceso y revision del propietario.
- La tasa de falsos "proceed" aceptados es 18/60, con concentracion en facturacion no soportada (9) y peticiones multiples (7); cualquier despliegue debe bloquear automaticamente esas categorias.
- La validez de JSON no es una comprobacion de calidad suficiente; la tasa de fallo de contrato en Q4 es elevada.
- Solo ingles; no hay evaluacion multilingue.
- La ruta CPU en float32 no es numericamente equivalente a la ruta NF4 historica, y Q8 no garantiza equivalencia con NF4/BF16.
- Los checksums del GGUF preservan los bytes actuales pero no pueden vincular retroactivamente los ficheros usados en benchmarks historicos.
- Los datos de entrenamiento tienen terminos CDLA-Sharing-1.0 independientes de la licencia Apache-2.0 del codigo; entrenar sobre entradas publicas o sinteticas no garantiza ausencia de memorizacion ni procedencia de anotacion.
- Riesgo de sesgo y alucinacion no evaluado; al ser un modelo base de 1,5 B sin evaluacion de seguridad, puede emitir salidas no fidedignas en entradas fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Venkatpachala/resolv-edge-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Revision inmovilizada del base: `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`
- Informe de cualificacion para release publica (referido en la model card, sin URL en la informacion disponible)
- Repositorio y paquete `resolv-edge` (referido en la model card, sin URL en la informacion disponible)
