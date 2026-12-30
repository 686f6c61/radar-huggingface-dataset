# nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16-L

## Resumen

LFM3-1.7B-DoomQuant-W4A16-L es una version cuantizada en formato W4A16-L del modelo LiquidAI/LFM3-1.7B, publicada por el usuario nexus-syntegra bajo la coleccion DoomQuant. El modelo base pertenece a la familia LFM3 de LiquidAI y cuenta con 1.728.801.536 parametros y una ventana de contexto de 262.144 tokens, tal y como recoge la model card del autor. La cuantizacion reduce el tamano de descarga de 3,46 GB a 1,35 GB (un 61% menos) manteniendo, segun las mediciones del publicador, el 92,5% de coincidencia en la prediccion del siguiente token respecto al original.

El paquete esta empaquetado con la libreria `compressed-tensors` y disenado para servirse en vLLM con la opcion de kernel `humming` para precision mixta en el backend lineal. La model card reporta que la version resultante genera 598 tokens por segundo con una sola conversacion y 67.020 tokens por segundo en lectura, frente a los 349 y 65.259 del modelo original, medidas ambas en una NVIDIA GeForce RTX 5090. La validacion se realizo sobre 279.459 tokens de texto no visto durante la cuantizacion.

Su relevancia actual radica en que permite ejecutar un modelo conversacional de ~1,7 mil millones de parametros con contexto muy largo en GPUs RTX 30 o superiores con un peso de archivo de 1,35 GB, y la infraestructura de cuantizacion compara cuatro alternativas estandar y muestra un "drift" de 38,1 frente a valores superiores en las otras variantes del propio publicador. La licencia es `lfm1.0`, por lo que conviene revisar sus condiciones antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16-L (pesos int4, activaciones fp16, con capas seleccionadas en mayor precision; media efectiva 6,24 bits por parametro) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | other (`lfm1.0`) |
| Formato de pesos | safetensors (`compressed-tensors`), libreria `vllm` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base LiquidAI/LFM3-1.7B; la informacion disponible no detalla si se trata de un transformer puro, una arquitectura hibrida con capas de estado o un esquema MoE, ni el desglose de parametros activos. El proceso de cuantizacion DoomQuant parte del checkpoint original y produce una representacion W4A16-L (pesos de 4 bits, activaciones de 16 bits, con selectividad L) que se carga mediante `compressed-tensors` en vLLM. El publicador indica que la configuracion se optimiza "calidad primero, luego velocidad, luego tamano" y que se ajusta por modelo y por runtime, lo que justifica la configuracion `kernel-config` con `linear_backend_per_quant: mixed_precision: humming` al servir.

No se documentan en la model card datos de entrenamiento del modelo base: no se especifica el numero de tokens, la composicion del dataset, ni si hubo RLHF, DPO u otros procesos de alineamiento. Tampoco se describen innovaciones del base como atencion lineal, decodificacion especulativa o linealizacion de estados. La unica innovacion atribuida al paquete es la metodologia de cuantizacion propia del publicador y la metrica "drift" empleada para comparar variantes. La validacion reportada se realizo sobre 279.459 tokens fuera de muestra y la coincidencia del siguiente token es del 92,5% respecto al original.

## Capacidades

- Generacion de texto en modo conversacional, con `pipeline_tag: text-generation` y `custom_code` habilitado.
- Contexto de 262.144 tokens, adecuado para documentos extensos y conversaciones de largo recorrido.
- Multilingue: soporte declarado para 16 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Capacidad de razonamiento y codigo: no se declara de forma explicita; la ficha del modelo base no esta detallada en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Vision, audio o modo thinking: no disponible en la informacion.

## Casos de uso

- Servicio de chat multi-turno con contexto largo: el modelo soporta una ventana de 262.144 tokens, de modo que puede mantener historicos extensos por conversacion; la cuantizacion reduce el requisito de memoria a 1,35 GB de archivo, lo que facilita desplegar varias instancias por GPU.
- Atencion al cliente automatizada: la coincidencia del 92,5% en la prediccion del siguiente token respecto al modelo original permite usar la version cuantizada como sustituto directo en flujos ya construidos para LFM3-1.7B sin reentrenar prompts.
- Resumen y analisis de documentos largos: con 262.144 tokens de contexto, un pipeline de extraccion puede enviar informes extensos completos; la lectura reportada de 67.020 tokens por segundo en RTX 5090 acelera el prellenado.
- Generacion de codigo asistida en servidores de desarrollo: al servirse por vLLM con la API compatible con OpenAI (`/v1/chat/completions`), se integra como endpoint de chat en IDEs o en pipelines de revision de codigo.
- Prototipado multilingue: los 16 idiomas declarados permiten construir demos de traduccion y atencion en idiomas europeos, arabes y asiaticos con un unico checkpoint de 1,35 GB.
- Despliegue en entornos con memoria limitada: al necesitar solo 1,35 GB de pesos, el modelo cabe en GPU de consumo RTX 30 o superiores y en estaciones de trabajo modestas donde el original de 3,46 GB no entra.
- Evaluacion de versiones: la propia metodologia del publicador permite comparar W4A16, W4A16-L y NVFP4 para elegir la variante segun el objetivo (memoria, lectura larga o fidelidad al original).

## Benchmarks y rendimiento

La model card no incluye evaluaciones de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los datos publicados son metricas comparativas del propio publicador frente al modelo original, todas en una NVIDIA GeForce RTX 5090:

| Metrica | W4A16-L | Original |
|---|---|---|
| Descarga | 1,35 GB | 3,46 GB |
| Acierto del siguiente token (de 100) | 92,5 | 100 |
| Drift (menor es mejor) | 38,1 | 0 |
| Generacion, 1 chat (tokens/s) | 598 | 349 |
| Generacion, 128 chats (tokens/s total) | 26.581 | 25.039 |
| Lectura (tokens/s) | 67.020 | 65.259 |
| Bits por parametro (media) | 6,24 | 16 |
| Parametros | 1.728.801.536 | 1.728.801.536 |
| Contexto (tokens) | 262.144 | 262.144 |

Comparacion interna de las variantes del publicador en la misma GPU:

| Version | Descarga | Palabras cambiadas (de 100) | Drift | Escritura (tok/s) | Lectura (tok/s) |
|---|---|---|---|---|---|
| W4A16 | 1,28 GB | 9,7 | 65,7 | 610 | 66.755 |
| NVFP4 | 1,35 GB | 10,3 | 71,3 | 442 | 139.045 |
| W4A16-L | 1,35 GB | 7,5 | 38,1 | 598 | 67.020 |

El publicador afirma que su modelo se acerca mas al original que las cuatro versiones estandar probadas, aunque no detalla cuales son esas cuatro versiones ni proporciona sus resultados individuales.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,35 GB de pesos comprimidos; con activaciones fp16 y contexto largo, la VRAM efectiva sera mayor, pero no se publica una cifra de pico de memoria.
- GPU recomendadas: NVIDIA RTX 30 series y superiores segun la tabla de la model card; las mediciones de rendimiento se obtuvieron en RTX 5090.
- Cabe en GPU de consumo: si, en RTX 30 o superiores.
- Opciones de despliegue: vLLM (principal, probado con la version 0.36.0rc1.dev475+g83481a0be), y en el ecosistema DoomQuant tambien hay variantes GGUF (para llama.cpp, Ollama y LM Studio) y MLX (para Apple Silicon) en repositorios separados.
- Latencia y throughput: 598 tokens/s en generacion con una conversacion y 67.020 tokens/s en lectura sobre RTX 5090; con 128 conversaciones simultaneas, 26.581 tokens/s totales de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DoomQuant-W4A16-L | 1.728.801.536 (6,24 bits medios) | 262.144 | 598 tok/s gen (1 chat), 67.020 tok/s lectura, 92,5% acierto siguiente token en RTX 5090 | other (`lfm1.0`) | Hugging Face (vLLM) |
| LiquidAI/LFM3-1.7B (original) | 1.728.801.536 (16 bits) | 262.144 | 349 tok/s gen (1 chat), 65.259 tok/s lectura en RTX 5090 | other (`lfm1.0`) | Hugging Face |
| LFM3-1.7B-DoomQuant-W4A16 | 1.728.801.536 | 262.144 | 610 tok/s gen, 66.755 tok/s lectura, drift 65,7 | other (`lfm1.0`) | Hugging Face |
| LFM3-1.7B-DoomQuant-NVFP4 | 1.728.801.536 | 262.144 | 442 tok/s gen, 139.045 tok/s lectura, drift 71,3 | other (`lfm1.0`) | Hugging Face |

No se proporcionan comparaciones con modelos de otros fabricantes de tamano equivalente (1-2 mil millones de parametros).

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de fidelidad: unicamente el 92,5% de los tokens coinciden con el original y el indicador drift es 38,1 en la escala del publicador.
- No se han publicado benchmarks academicos estandar, por lo que no es posible comparar el rendimiento en tareas concretas (razonamiento, codigo, matematicas) frente a otras familias.
- La arquitectura subyacente no se describe con detalle en la informacion disponible; funciones como tool calling, agentes o razonamiento estructurado no estan documentadas.
- El modelo usa `custom_code`, lo que implica ejecucion de codigo remoto y revision previa antes de desplegarlo en produccion.
- Requiere vLLM reciente: la model card advierte de que versiones anteriores pueden no reconocerlo; el soporte probado es sobre 0.36.0rc1.dev475+g83481a0be.
- La atencion con contexto de 262.144 tokens no se ha detallado por consumo de memoria; el usuario debe validar el comportamiento en su configuracion de serving.
- La licencia `lfm1.0` es distinta de las licencias permisivas comunes (MIT, Apache 2.0); es necesario revisar sus clausulas y condiciones comerciales antes de usar el modelo en productos o en produccion.
- Los sesgos especificos del modelo base no se documentan en la informacion disponible.
- El recuento de descargas y likes indica un uso muy reducido (0 descargas y 1 like en el momento de la consulta), por lo que el paquete no tiene un historial publico de validacion en comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16-L
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante W4A16: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16
- Variante NVFP4: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-NVFP4
- Variante GGUF: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF
- Variante MLX oQ4e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ4e
- Licencia LFM 1.0: incluida en el repositorio como `LICENSE`
