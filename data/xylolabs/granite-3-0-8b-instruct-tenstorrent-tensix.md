# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix

## Resumen

Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix es una version cuantizada de ibm-granite/granite-3.0-8b-instruct preparada por Xylolabs para ejecutarse sobre aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo original de IBM es un transformer decoder-only de 8.000 millones de parametros, ajustado para instrucciones, con contexto de 128.000 tokens y licencia Apache 2.0. Esta variante no anade capacidades nuevas: su proposito es empaquetar los pesos en formato block-floating-point (bfloat8_b y bfloat4_b) y en tiles nativos de Tensix, de modo que puedan cargarse directamente con el runtime tensix-runner sobre hardware Tenstorrent.

La relevancia practica de esta ficha es que demuestra una via de despliegue de un LLM de 8B en NPUs de Tenstorrent sin GPU convencional. Los dos paquetes publicados difieren en tamano y fidelidad: bfp8-packed ocupa 9,277 GB empaquetado con una KL media de 0,00120 frente a BF16, y bfp4-packed ocupa 5,292 GB con una KL media de 0,06716. El repositorio completo pesa 13,8 GB e incluye ambos formatos, metadatos de empaquetado (tensix_pack.json, quant4.json) y ficheros de benchmarks.

Conviene subrayar que se trata de un proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc., y que el modelo base es granite-3.0-8b-instruct de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de granite-3.0-8b-instruct), con pesos cuantizados en block-floating-point y empaquetados en tiles Tensix |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada para esta variante (el modelo base declara 128.000 tokens) |
| Tipos de cuantizacion | bfloat8_b (atención y MLP) con resto en bf16; bfloat4_b (atención y MLP) con resto en bf16; empaquetado en tiles Tensix |
| Idiomas soportados | no disponible en la model card; la evaluacion de KL cubre texto en ingles y coreano |
| Licencia | Apache 2.0 (segun la model card del modelo base; cambios listados en NOTICE) |
| Formato de pesos | safetensors empaquetados como Tensix tiles (tensix_pack.json, quant4.json); convertible a BF16 con tensix-bfp-gptq |
| Tamano del repositorio | 13,8 GB |
| Tamano empaquetado por carpeta | bfp8-packed: 9,277 GB; bfp4-packed: 5,292 GB |
| Hardware objetivo | NPUs Tenstorrent Tensix (Wormhole, Blackhole) |
| Runtime requerido | tensix-runner e4361257+ (probado con f46e7e1 sobre TT-NN 0.83.0) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint ibm-granite/granite-3.0-8b-instruct. Xylolabs no ha reentrenado la red: aplica un esquema de block-floating-point (BFP) sobre las proyecciones de atencion y MLP, manteniendo el resto de capas en bf16, y reorganiza los tensores en tiles Tensix para que el runtime los consuma sin transformaciones en tiempo de carga. La cuantizacion se genera con la herramienta tensix-bfp-gptq del propio autor, que tambien permite deshacer el empaquetado y recuperar los pesos en BF16.

La validacion de fidelidad se realiza mediante divergencia KL frente a BF16 sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y aplicando la plantilla de chat. El criterio de aceptacion declarado es un limite de KL media de 1,5 veces la referencia Q4_K_M. Los valores obtenidos son 0,00120 para bfp8 y 0,06716 para bfp4. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que esos datos pertenecen al modelo base de IBM y no se reproducen aqui.

## Capacidades

- Generacion de texto autoregresiva en modo chat, con plantilla de conversacion del modelo base.
- Razonamiento y generacion de codigo heredados de granite-3.0-8b-instruct (no se documentan capacidades adicionales especificas de esta variante).
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner, con decodificacion trazada en batch 1.
- Prefill y decode medidos en Blackhole p300c con TT-QuietBox 2: prefill pp512 de 4.181 tok/s, primer token en 122,5 ms con prompt de 512 tokens, decode tg128 de 28,8 tok/s y 26,9 tok/s a profundidad 4096.
- Consumo de potencia en decode de 67,0 W en la configuracion medida.
- Verificacion de correccion: greedy-32 coincide con la implementacion de transformers.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito para esta variante.

## Casos de uso

- Inferencia en NPU Tenstorrent en entornos de laboratorio o prototipado: cargar bfp8-packed con tensix-runner para servir un asistente conversacional de 8B sobre Blackhole p300c, aprovechando el consumo de 67 W en decode y el throughput de 28,8 tok/s en batch 1.
- Evaluacion comparativa de cuantizacion BFP frente a BF16: usar las dos carpetas publicadas (bfp8 y bfp4) para medir el impacto de la cuantizacion en tareas propias, tomando como referencia la KL media reportada (0,00120 y 0,06716) y el limite de 1,5 veces Q4_K_M.
- Despliegue con restricciones de memoria: bfp4-packed reduce el peso empaquetado a 5,292 GB, lo que permite alojar el modelo en dispositivos Tensix con menos memoria disponible que los necesarios para bfp8-packed (9,277 GB), a costa de mayor divergencia respecto a BF16.
- Integracion en pipelines de generacion de texto en ingles y coreano: la validacion de fidelidad cubre ambos idiomas, por lo que es una opcion razonable para tareas de resumen, redaccion o respuesta a preguntas en esos dos idiomas sobre hardware Tenstorrent.
- Portabilidad y auditoria de pesos: desempaquetar a BF16 con tensix-bfp-gptq para inspeccionar los tensores, reempaquetar con otra configuracion o ejecutar el modelo en un runtime distinto al de Tensix.
- Reproduccion de benchmarks de hardware: el repositorio incluye BENCHMARKS.md con las condiciones completas (batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0), lo que permite reproducir las cifras de prefill, primer token, decode y potencia en un TT-QuietBox 2.
- Base para experimentos de cuantizacion en NPU: al mantener atencion y MLP en bfloat8_b o bfloat4_b y el resto en bf16, sirve como punto de partida para estudiar esquemas BFP en aceleradores Tensix.

## Benchmarks y rendimiento

Rendimiento de inferencia en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decode trazado sin MTP, tensix-runner f46e7e1 sobre TT-NN 0.83.0):

| Metrica | Xylolabs BFP8 (bfp8-packed) |
|---|---|
| Prefill pp512 (tok/s) | 4.181 |
| Primer token, prompt de 512 tokens (ms) | 122,5 |
| Decode tg128 (tok/s) | 28,8 |
| Decode a profundidad 4096 (tok/s) | 26,9 |
| Potencia en decode (W) | 67,0 |

Fidelidad frente a BF16 (KL media sobre 16.248 posiciones de ingles y coreano, texto plano y con plantilla de chat):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| bfp8-packed | Atención y MLP en bfloat8_b, resto bf16 | 9,277 | 0,00120 |
| bfp4-packed | Atención y MLP en bfloat4_b, resto bf16 | 5,292 | 0,06716 |

No se han publicado en la informacion disponible resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K para esta variante. Tampoco se reportan cifras de rendimiento para bfp4-packed en el extracto de la model card.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. Las mediciones publicadas corresponden a Blackhole p300c en un TT-QuietBox 2.
- Memoria necesaria: aproximadamente 9,277 GB de pesos empaquetados para bfp8-packed y 5,292 GB para bfp4-packed, mas el espacio de activaciones y KV cache. El repositorio completo ocupa 13,8 GB.
- No cabe en GPU consumer convencional como formato nativo: los pesos estan en tiles Tensix y requieren tensix-runner o desempaquetado previo a BF16 con tensix-bfp-gptq.
- Despliegue: tensix-runner e4361257 o superior (probado con f46e7e1 sobre TT-NN 0.83.0). No se documentan en la informacion disponible soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 de 4.181 tok/s, primer token en 122,5 ms con prompt de 512 tokens, decode de 28,8 tok/s en tg128 y 26,9 tok/s a profundidad 4096, con 67,0 W de potencia en decode (bfp8-packed, batch 1).
- Descarga selectiva: el comando de la model card permite bajar solo una carpeta con `--include "bfp4-packed/*"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix (bfp8) | 8B | no disponible (base: 128k) | Tensix tiles, NPU Tenstorrent | Apache 2.0 | Hugging Face, 95 descargas |
| Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix (bfp4) | 8B | no disponible (base: 128k) | Tensix tiles, NPU Tenstorrent | Apache 2.0 | Hugging Face, 95 descargas |
| ibm-granite/granite-3.0-8b-instruct | 8B | 128.000 tokens | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face (modelo base) |

No se dispone en la informacion proporcionada de datos de rendimiento de calidad (MMLU, HumanEval, GSM8K) que permitan comparar esta variante con alternativas de 8B como Llama 3.1 8B Instruct o Qwen2.5 7B Instruct, por lo que la comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Dependencia estricta de hardware y runtime: los pesos estan empaquetados en tiles Tensix y solo se cargan con tensix-runner e4361257 o superior; no son utilizables directamente en GPU o CPU sin desempaquetar a BF16.
- Fidelidad reducida en bfp4: la KL media de 0,06716 frente a BF16 es aproximadamente 56 veces mayor que la de bfp8 (0,00120), lo que puede degradar tareas sensibles a precision.
- Evaluacion de fidelidad limitada a dos idiomas (ingles y coreano) y a 16.248 posiciones; no se documentan evaluaciones en castellano ni en tareas de razonamiento o codigo.
- No se documentan capacidades de tool calling, function calling ni uso agentico para esta variante; conviene verificarlas antes de asumirlas en produccion.
- Riesgo de alucinacion inherente a un modelo de 8B ajustado para instrucciones; no se aportan datos especificos de mitigacion en la model card.
- Licencia Apache 2.0 heredada del modelo base, con cambios documentados en NOTICE; el proyecto es comunitario e independiente, sin afiliacion ni respaldo de Tenstorrent Inc.
- Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.; su mencion no implica patrocinio.
- Las cifras de rendimiento publicadas corresponden a una configuracion concreta (Blackhole p300c, batch 1, decode trazado sin MTP, TT-NN 0.83.0) y no son extrapolables sin reproducir las condiciones de BENCHMARKS.md.
- El repositorio tiene 95 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Activos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Benchmarks del repositorio: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
- Resultado de busqueda web no relacionado con el modelo (foro de Canvas LMS): https://community.canvaslms.com/t5/Idea-Conversations/Show-how-late-an-assignment-is-in-SpeedGrader/idc-p/307921
