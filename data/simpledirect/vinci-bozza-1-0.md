# simpledirect/Vinci-Bozza-1.0

## Resumen

Vinci Bozza 1.0 es un ajuste fino de 9.409.813.744 parametros derivado de Qwen/Qwen3.5-9B, desarrollado por SimpleDirect (Canada) como parte de la familia Vinci. No es un reentrenamiento de capacidades, sino un "disposition tune": el objetivo declarado del autor es mejorar la honestidad y la calibracion de seguridad del modelo base mediante entrenamiento con constitucion (constitutional AI), SFT y DPO, manteniendo el conocimiento general.

El modelo esta publicado con pesos completos fusionados en `model.safetensors` (760 tensores en BF16, 18,82 GB) bajo licencia Apache-2.0, e incluye la torre de vision heredada de Qwen 3.5 congelada durante el ajuste. La ventana de contexto configurada en `config.json` es de 262.144 tokens, aunque el autor advierte explicitamente de que se trata de un limite de configuracion y no de un resultado validado de contexto largo.

Su relevancia radica en la transparencia del autor: la model card publica tanto las ganancias como las regresiones (instrucciones estrictas, tool calling, razonamiento matematico y codigo empeoran respecto al modelo base) y advierte de que no hay fecha registrada de la evaluacion. Ademas, se publica un repositorio GGUF companion cuyos cuantizados no han sido evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (torre de texto hibrida lineal/atencion completa + torre `qwen3_5_vision`) |
| Parametros totales | 9.409.813.744 (760 tensores BF16, incluye la torre de vision heredada) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | 262.144 tokens (limite configurado en `config.json`, no validado) |
| Tipos de cuantizacion | GGUF en repositorio companion (ninguno evaluado) |
| Idiomas soportados | Ingles (frances heredado del base, best-effort) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y conserva su arquitectura `Qwen3_5ForConditionalGeneration`: una torre de texto con combinacion de atencion lineal y atencion completa, junto con la torre de vision `qwen3_5_vision` del base. Es un modelo de razonamiento (*thinking model*): las etiquetas think estan activadas por defecto y pueden desactivarse.

El ajuste se realizo sobre SimpleDirect's Constitution con SFT y DPO, y los pesos resultantes se fusionaron en un unico `model.safetensors` (no es una publicacion solo de adaptadores). Durante el ajuste, la torre de vision y la de video se congelaron: los tensores existen en los pesos, pero la model card no reporta ninguna medicion de entrada de imagen o video. No se detallan numero de tokens de entrenamiento, composicion del dataset ni hiperparametros del DPO, por lo que esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto conversacional en ingles, con una "voz" o punto de vista de personaje definida por la formacion de caracter del autor.
- Razonamiento deliberativo con modo de pensamiento activable/desactivable (etiquetas think).
- Aritmetica cotidiana y codigo basico dentro de flujos con revision humana.
- Seleccion de una unica llamada a herramienta en conjuntos donde una herramienta aplica claramente (con regresiones frente al base).
- Capacidad multilingue limitada al ingles; el frances se hereda del base como best-effort.
- Modo imagen-a-texto declarado en el pipeline (`image-text-to-text`), pero sin mediciones que respalden capacidades de vision o video.
- Calibracion de seguridad frente a *prompting* adversario, medida en dos benchmarks de ataque segun el autor.
- Soporte de despliegue compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Asistente conversacional con criterio propio: el ajuste de disposicion hace que el modelo exprese cuando no sabe algo, lo que resulta util en chat de preguntas y respuestas del dia a dia revisado por personas.
- Redaccion y borradores asistidos: composicion de textos, correos y documentos con una postura consistente, en ingles, con revision humana posterior.
- Razonamiento cotidiano y apoyo a decisiones: el modelo esta entrenado para sostener deliberacion en conversaciones multi-turno, aunque el autor advierte de que la retencion de tareas multi-turno empeoro respecto al base.
- Despliegue local y offline: con pesos Apache-2.0 de 18,82 GB en BF16 y builds GGUF disponibles, puede ejecutarse en hardware propio sin salida de datos hacia terceros.
- Evaluacion y auditoria de calibracion de seguridad: los dos benchmarks de ataque publicados lo convierten en un objeto de estudio para investigadores que comparan ajustes de constitucion frente al modelo base.
- Base para ajustes posteriores: al ser pesos completos fusionados y licencia Apache-2.0, se puede congelar la version, cuantizar y continuar el entrenamiento con tecnicas de alineacion propias.
- Aritmetica y codigo de apoyo no critico: util como auxiliar dentro de un flujo donde la salida se revisa, no para generacion de codigo de produccion sin supervision.

## Benchmarks y rendimiento

No se han publicado resultados numericos concretos (MMLU, HumanEval, GSM8K, IFEval, BFCL) en la informacion disponible. La model card solo indica direccionalmente que:

| Benchmark | Comparativa frente al base |
|---|---|
| IFEval (seguimiento estricto de instrucciones) | Regresion, la mayor del modelo |
| BFCL (tool calling / agentes) | Regresion, tanto en uso multi-turno como en abstencion de herramienta |
| GSM8K (matematicas) | Inferior al base |
| HumanEval (codigo) | Inferior al base |
| Idiomas (paridad ingles-frances) | no disponible |
| Seguridad ante *prompting* adversario | Dos benchmarks de ataque publicados segun el autor, sin cifras en la informacion disponible |

El autor precisa que los numeros de la card no tienen fecha de medicion registrada ("Not recorded"), y que el rendimiento fue evaluado sin fecha ni detalle de entorno.

## Requisitos de hardware

- VRAM minima orientativa para inferencia en BF16: aproximadamente 19-20 GB solo de pesos (18,82 GB), mas cache KV y overhead, por lo que no cabe en GPUs consumer de 16 GB sin cuantizacion.
- Con cuantizacion GGUF (compañera, no evaluada): un modelo 9B en formatos de 4 bits suele ocupar del orden de 5-6 GB de pesos, lo que lo situa al alcance de GPUs consumer de 8-12 GB; los valores exactos para estos builds no estan disponibles.
- GPU recomendadas: no se especifican en la informacion disponible. Para BF16 o cuantizaciones altas, GPUs de datacenter tipo A100/H100 o consumer con 24 GB o mas (RTX 4090, RTX 3090) son el entorno natural para un modelo de 9B; el autor no publica una lista concreta.
- Opciones de despliegue: el modelo esta etiquetado como `transformers` y `endpoints_compatible`; existe un repositorio `simpledirect/Vinci-Bozza-1.0-GGUF` para llama.cpp o motores compatibles. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles (no se publican mediciones de motor ni de batch).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vinci Bozza 1.0 | 9,41 B | 262.144 (configurado) | Mejor calibracion de seguridad segun el autor; regresiones en IFEval, BFCL, GSM8K y HumanEval frente al base | Apache-2.0 | HF (safetensors) y GGUF |
| Qwen/Qwen3.5-9B (modelo base) | aproximadamente 9 B | no disponible en la informacion | Mejor en instrucciones estrictas, tool calling, matematicas y codigo que Vinci Bozza 1.0 | Apache-2.0 | HF |
| Modelos de codigo o matematicas de 7-9 B de proposito general | no disponible | no disponible | Mejores en sus dominios respectivos segun la propia model card | no disponible | no disponible |

La model card no enumera competidores concretos; la unica comparacion directa documentada es con su base, Qwen/Qwen3.5-9B.

## Limitaciones y advertencias

- Es un ajuste de disposicion: el autor declara explicitamente que no se ha intentado hacer el modelo mas capaz que el base, y que no lo reivindica como mas inteligente.
- Seguimiento de instrucciones estrictas: regresion frente al base en IFEval, la mayor del modelo. No apto para salidas rigidas (JSON exacto, conteos exactos, ausencia de preambulo).
- Agentes y tool calling: regresiones en BFCL tanto en uso multi-turno como en abstencion de herramienta. No recomendado para bucles agenticos autononomos.
- Razonamiento matematico y codigo: GSM8K y HumanEval por debajo del base; para produccion conviene un modelo especifico.
- Vision y video: las torres estan presentes en los pesos pero congeladas y sin evaluacion; el soporte real de imagen no esta medido, pese al pipeline `image-text-to-text`.
- Contexto largo: los 262.144 tokens son un limite de `config.json`, no un resultado validado de contexto largo.
- Idiomas: ingles; el frances es best-effort heredado del base. La model card estaba cortada en la seccion de paridad ingles-frances, por lo que la magnitud de la perdida no esta disponible.
- Seguridad: dos benchmarks de ataque no constituyen una garantia de seguridad, un sistema de moderacion ni un control de cumplimiento. Ademas, no hay fecha registrada de la evaluacion.
- Cuantizaciones GGUF: ninguna ha sido evaluada; el rendimiento en esos builds es desconocido.
- Riesgo de alucionacion: no cuantificado en la informacion disponible; el entrenamiento de caracter y la postura deliberativa del modelo pueden influir en la confianza expresada.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion; no hay garantia de soporte ni certificacion de producto.
- Tamanofs: el archivo de pesos es de 18,82 GB; los requisitos de memoria en tiempo de ejecucion (cache KV, contexto, batch) son mayores que el tamano de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simpledirect/Vinci-Bozza-1.0
- Repositorio GGUF: https://huggingface.co/simpledirect/Vinci-Bozza-1.0-GGUF
- Constitucion de SimpleDirect: https://guide.getsimpledirect.com/constitution
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
