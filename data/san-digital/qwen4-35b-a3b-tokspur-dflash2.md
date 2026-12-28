# san-digital/Qwen4-35B-A3B-tokspur-DFlash2

## Resumen

DFlash2 para Qwen4-35B-A3B es un *drafter* (modelo borrador) de decodificacion especulativa publicado por san-digital, disenado para acelerar la inferencia de Qwen4-35B-A3B sobre Apple Silicon mediante el runtime tokspur. No es un modelo de proposito general, sino un componente auxiliar: propone hasta 7 tokens por paso que el modelo base verifica en paralelo en la GPU, reduciendo el numero de pasos autorregresivos necesarios para generar el mismo texto.

El artefacto incluye un checkpoint BF16 en `safetensors` (unos 790 MB junto con `config.json`) y una version cuantizada `Q8_0` en GGUF de 431 MB para llama.cpp. El modelo base es Qwen4-35B-A3B, un MoE de 35.000 millones de parametros totales y 3.000 millones activos, con pesos bajo licencia Apache 2.0. El repositorio acumula 3.603 descargas desde su creacion el 7 de diciembre de 2026.

Su relevancia es practica: en las pruebas del autor sobre un M5 Max de 128 GB con tokspur v0.7.0, la generacion con DFlash2 y un vocabulario de borrador de 98K fue 8,1 veces mas rapida que con el drafter desactivado, con coincidencia exacta en los 484 tokens de salida. Es un caso claro de optimizacion de inferencia local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa sobre Qwen4-35B-A3B (arquitectura interna no disponible) |
| Parametros totales | 395.158.784 (segun metadatos del Hub) |
| Parametros activos | No disponible (aplica al modelo base: 3B activos sobre 35B totales) |
| Longitud de contexto | No aplica al drafter; el sistema conjunto soporta 65.536 tokens en Mac de 32 GB y 1.048.576 tokens en Mac de 128 GB |
| Tipos de cuantizacion | BF16 (safetensors) y Q8_0 (GGUF) para el drafter; Q4_K para los pesos de Qwen4 en tokspur |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16) y `GGUF` (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un *drafter* de decodificacion especulativa denominado DFlash2, afinado a partir de `Chris0105/Qwen4-35B-A3B-Loop-DFlash2`. Su funcion es predecir hasta 7 tokens candidatos que Qwen4-35B-A3B valida conjuntamente en un solo paso de GPU; cuando la verificacion acepta la secuencia, se evitan varios pasos de decodificacion autorregresiva. El vocabulario del borrador es configurable: el servidor usa por defecto 248.320 tokens, mientras que las pruebas de rendimiento emplearon una variante de 98K tokens.

Los metadatos del Hub y la model card no detallan la arquitectura interna del drafter (numero de capas, dimension oculta, mecanismo de atencion) ni el procedimiento de entrenamiento: no se indica el volumen de tokens, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. Si aparece la referencia a los datasets `google-research-datasets/mbpp` y `openai/gsm8k`, probablemente usados para evaluar o afinar el modelo base en tareas de programacion y matematicas, pero no se especifica su rol. Tampoco se documentan innovaciones adicionales del drafter mas alla de la decodificacion especulativa con verificacion por lotes y el soporte de reutilizacion de prefijos largos (cache de coincidencias de codigo) en tokspur.

## Capacidades

- Decodificacion especulativa de hasta 7 tokens propuestos por paso, verificados conjuntamente por el modelo base.
- Aceleracion de la generacion de texto con el modelo base Qwen4-35B-A3B (8,1x en las pruebas del autor frente a generacion sin drafter).
- Reutilizacion de prefijos largos en cache con tokspur a temperatura 0, lo que acelera consultas sucesivas sobre el mismo documento.
- Soporte de ramificaciones KV (*live forks*) en la API de tokspur: hasta 3 respuestas adicionales desde el mismo punto de una conversacion.
- Ejecucion en Apple Silicon con Metal (Metal 3.2 en M1-M4; Metal 4 en M5 con macOS 27 o superior).
- Prefill ancho NAX en Mac con Metal 4 y 64 GB o mas, para reducir el tiempo hasta el primer token en prompts largos.
- Se integra con agentes de codigo y flujos de revision documental a traves de las integraciones de tokspur.
- Capacidades del modelo base (generacion, razonamiento, codigo, tool calling) heredadas de Qwen4-35B-A3B, no documentadas en esta ficha.

## Casos de uso

- Aceleracion de inferencia local en Mac: instalar tokspur v1.2.0 y servir Qwen4 con `--drafter dflash2`, obteniendo hasta 8,1 veces mas velocidad de generacion en un M5 Max de 128 GB. Es el caso de uso principal y el unico validado por el autor.
- Asistencia a agentes de programacion: conectar un agente de codigo a tokspur para responder preguntas sobre tests que fallan y proponer correcciones, manteniendo el codigo al inicio de ambos prompts y la pregunta al final.
- Revision de contratos y documentos: tokspur puede generar un nuevo DOCX con comentarios y cambios registrados a partir de un original de Word, usando el drafter para reducir la latencia en documentos largos.
- Ramificacion de analisis (*live forks*): durante la explicacion de un test que falla, lanzar hasta 3 respuestas paralelas desde el mismo punto de la conversacion para explorar alternativas de correccion, con un rendimiento medido de 51,0 tokens/s agregados sobre 4 grupos de prompts compartidos de 9K tokens.
- Chatbot de baja latencia con contexto largo: en un Mac de 128 GB se pueden procesar prompts de hasta 1.048.576 tokens, con un prefijo compartido de 26K tokens reutilizado en 179 ms al cambiar la pregunta.
- Procesamiento de documentos en japones: existe un directorio `japanese` en el repositorio con un drafter especifico para documentos en ese idioma, complementario a la version principal en ingles.

## Benchmarks y rendimiento

Los datos de rendimiento publicados corresponden a mediciones de inferencia con tokspur, no a benchmarks academicos del drafter.

| Escenario | Hardware / version | Resultado |
|---|---|---|
| Generacion con DFlash2 frente a sin drafter (11 pruebas, vocabulario 98K) | M5 Max 128 GB, tokspur v0.7.0 | 8,1x mas rapida; 484/484 tokens identicos |
| Time to first text en prompts frescos de 26K | M5 Max 128 GB, tokspur v1.2.0, prefill NAX | 26,75 s a 11,26 s (mediana) |
| Pregunta nueva sobre documento de 26K | M5 Max 128 GB, tokspur v1.2.0 | 179 ms con 25.600 tokens reutilizados |
| Throughput en Anubis (BF16 drafter + pesos Q4_K) | tokspur v0.11.0 | 194,26 tokens/s, primer puesto entre 21 entradas de Qwen4-35B-A3B (19 de diciembre de 2026) |
| Live forks, 4 grupos de prompts compartidos de 9K | M5 Max 128 GB, tokspur v1.2.0 | 51,0 tokens/s agregados (frente a 30,6 en v1.1.0) |
| Chats independientes de 2K | M5 Max 128 GB, tokspur v1.2.0 | 66,2 tokens/s (frente a 37,5 en v1.1.0); primer texto de 9,37 s a 2,97 s |
| Lectura de prompt fresco de 65.447 tokens | M5 Max 128 GB, tokspur v0.13.0 | 72,3 s para devolver la respuesta correcta de 3 tokens |
| Repetibilidad a temperatura 0 | tokspur v0.13.0 y v1.2.0 | 50/50 respuestas identicas byte a byte; 183/352 acertadas en los 352 prompts evaluados |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) del drafter en la informacion disponible.

## Requisitos de hardware

- Apple Silicon obligatorio: el despliegue documentado usa tokspur sobre macOS 26 o superior; Metal 3.2 en M1-M4 y Metal 4 en M5 con macOS 27 o posterior.
- Memoria: minimo 32 GB de RAM unificada; el autor recomienda 128 GB para aprovechar el contexto completo y el prefill NAX.
- Contexto segun memoria: 65.536 tokens en Mac de 32 GB y 1.048.576 tokens en Mac de 128 GB, incluida la respuesta.
- Tamano en disco: 3 shards Q4_K de Qwen4 mas el drafter BF16, unos 33,7 GB en total tras `tokspur --model qwen4 pull --dflash2`. El drafter por si solo ocupa 790 MB en BF16 o 431 MB en Q8_0 GGUF.
- Limite de worker: 25 GiB configurados en el M5 Max de 128 GB (el ajuste por defecto para un Mac de 32 GB).
- Workspace compartido de 50 MiB entre Qwen4 y DFlash2 en M5 con Metal 4.
- Checkpoints en SSD: hasta 6 GiB con `--checkpoint-cap-gib 6`, sin cifrar y derivados de los prompts del usuario.
- Despliegue: tokspur (`pull`, `serve`, `update`) es el runtime documentado. Existe un GGUF Q8_0 para llama.cpp, pero no se documentan instrucciones especificas de integracion en llama.cpp.
- No hay datos de latencia o throughput para GPUs NVIDIA, ROCm ni CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Funcion |
|---|---|---|---|---|
| san-digital/Qwen4-35B-A3B-tokspur-DFlash2 | 395 M (drafter) | No aplica (contexto del modelo base hasta 1M tokens) | Apache 2.0 | Decodificacion especulativa para Qwen4-35B-A3B |
| Chris0105/Qwen4-35B-A3B-Loop-DFlash2 | No disponible | No disponible | No disponible | Modelo base del finetune |
| Qwen4-35B-A3B-GGUF (ggml-org) | 35B totales / 3B activos | No disponible en la informacion | Apache 2.0 | Modelo generativo principal |
| Drafters EAGLE / Medusa para la familia Qwen | No disponible | No disponible | Segun cada repositorio | Decodificacion especulativa generica |

La comparativa se limita a las alternativas mencionadas en la model card; no hay datos de rendimiento de terceros ni de otros drafters en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo funciona como acelerador de Qwen4-35B-A3B: no es un modelo generativo autonomo y no produce salidas utiles sin el modelo base.
- Idiomas: los metadatos declaran unicamente ingles. Existe un drafter separado para japones en el directorio `japanese` del repositorio.
- El rendimiento publicado procede de un entorno concreto (M5 Max de 128 GB, versiones especificas de tokspur y macOS). No hay datos para otras configuraciones, por lo que las cifras no son extrapolables.
- Las cifras de 8,1x, 194,26 tokens/s y el primer puesto en Anubis son mediciones del autor; no se han encontrado evaluaciones independientes en la informacion disponible.
- El modo speed preset "deja las comprobaciones de argumentos de herramientas a tu agente", lo que traslada la validacion de tool calling al cliente.
- Las ramificaciones *live forks* solo funcionan con Chat Completions de texto, temperatura 0 y thinking desactivado; no admiten herramientas ni cadenas de parada personalizadas.
- Los checkpoints guardados en SSD contienen estado del modelo derivado de los prompts sin cifrar: implicaciones de privacidad si se manejan datos sensibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que deben verificarse por separado.
- Existe riesgo de alucinacion inherente al modelo base; el drafter no lo mitiga y, al ser un modelo de asistencia, cualquier token propuesto que no verifique se descarta, pero conviene validar las salidas en produccion.
- La ficha no documenta sesgos conocidos, limites de seguridad ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Directorio del drafter en japones: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/tree/japanese
- Checksums SHA256: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/blob/main/SHA256SUMS
- Modelo base: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-DFlash2
- Pesos Qwen4-35B-A3B GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Resultados de Qwen4 nativo: https://tokspur.com/results/#qwen4-native
- Resultados de live forks: https://tokspur.com/results/#live-forks
- Resultados de contexto: https://tokspur.com/results/#qwen4-context
- Resultados de repetibilidad: https://tokspur.com/results/#repeatability
- Guia de live forks: https://tokspur.com/guides/live-forks/#example
- Instalacion de tokspur: https://tokspur.com/get-started/#prepare
- Primera peticion: https://tokspur.com/get-started/#first-request
- Configuracion (cache, qwen4, ssd): https://tokspur.com/docs/configuration/#cache y https://tokspur.com/docs/configuration/#qwen4
- Integraciones con clientes: https://tokspur.com/docs/integrations/#clients
- Revision de documentos: https://tokspur.com/docs/review/#document
- API de live forks: https://tokspur.com/docs/api/#live-forks
- Clasificacion Anubis: https://devpadapp.com/leaderboard.html#q=qwen4-35b-a3b
