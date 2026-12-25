# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit es una cuantizacion de 2,5 bits del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, empaquetada en formato MLX para Macs con Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) de 30 000 millones de parametros totales, de los que aproximadamente 3 000 millones estan activos por token, disenado por NVIDIA para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de hasta 1 millon de tokens.

El paquete lo publica netprojects (Paris Michalas), que aplica su metodo LayerFit con cuantizacion codificada por trellis (TCQ) sobre los pesos del modelo original: los expertos se codifican agrupados a lo largo de un trellis a unos 2,4 bits por peso, mientras que las capas de atencion, Mamba y expertos compartidos, los embeddings y la capa de salida se mantienen en 8 bits y los routers y las normalizaciones en BF16.

Su relevancia practica reside en que comprime el modelo hasta 11,4 GB de descarga manteniendo una fidelidad alta frente a los pesos BF16 de NVIDIA (94,1 % de coincidencia en el siguiente token y una divergencia KL de 0,036 sobre respuestas del propio modelo), lo que permite ejecutar un MoE de 30B con soporte de tool calling y modo de razonamiento en equipos Apple Silicon con memoria unificada, sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) hibrida Nemotron-H con capas de atencion y Mamba; 23 capas de expertos con 128 expertos cada una; decodificador TCQ con codigo personalizado (`cascade_trellis.py`) |
| Parametros totales | 30 000 millones (modelo base 30B-A3B); recuento no verificado |
| Parametros activos | Aproximadamente 3 000 millones (modelo base 30B-A3B) |
| Longitud de contexto | 1 000 000 de tokens (limite del modelo base) |
| Tipos de cuantizacion | LayerFit TCQ a ~2,4 bits por peso en los expertos; 8 bits en atencion, Mamba, expertos compartidos, embeddings y capa de salida; BF16 en routers y normas |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (redistribucion bajo los mismos terminos que el modelo base de NVIDIA; incluye avisos de sesgo, explicabilidad, privacidad y seguridad) |
| Formato de pesos | MLX safetensors (libreria `mlx-lm`, requiere `--trust-remote-code`) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de tipo MoE con capas Mamba, denominacion `nemotron_h` en los tags de MLX. Cuenta con 23 capas de expertos, cada una con 128 expertos, y activa aproximadamente 3 000 millones de parametros por token. La cuantizacion de este paquete no reentrena el modelo: parte de la revision `69f8b672` de los pesos de NVIDIA y aplica LayerFit TCQ, que codifica conjuntamente los pesos de cada experto a lo largo de un trellis (tecnica procedente de Sushi, licencia MIT) usando como calibracion el texto que realmente se enruta a ese experto.

El decodificador descomprime los expertos que una peticion necesita directamente en la GPU dentro de la multiplicacion: en Macs M5 emplea las unidades matriciales de la GPU y en el resto de Macs utiliza una ruta alternativa. El formato trellis y la herramienta de redondeo vienen de Sushi; el decodificador MLX y el texto de calibracion (que incluye el conjunto de oMLX, Apache-2.0) son del autor del paquete. No hay datos en la informacion proporcionada sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`).
- Modo de razonamiento activado por defecto: la respuesta comienza con razonamiento marcado con etiquetas think; se puede desactivar con `enable_thinking=False` en `apply_chat_template`.
- Soporte de tool calling y function calling, tambien expuesto mediante el servidor compatible con OpenAI de `mlx_lm.server`.
- Razonamiento multi-paso y flujos agenticos, orientacion principal del modelo base.
- Programacion agentica y generacion de codigo en Python y otros lenguajes (el ejemplo de la model card solicita una busqueda binaria en Python).
- Aritmetica y resolucion de problemas matematicos: 187 de 200 preguntas correctas en GSM8K segun las mediciones del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponibles.

## Casos de uso

- Asistente de programacion local en Mac: con 11,4 GB de descarga y soporte de tool calling, se puede usar como copiloto que genera codigo, ejecuta herramientas y razona sobre errores sin salir del portatil.
- Agentes de automatizacion con tool calling: el servidor `mlx_lm.server` es compatible con OpenAI y permite integrar el modelo en orquestadores de agentes que encadenan llamadas a funciones.
- Analisis de documentacion tecnica: su ventana de 1M tokens permite cargar repositorios, manuales o especificaciones extensas y hacer preguntas sobre ellos (el autor reporta 86,8 % de coincidencia de siguiente token en documentos tecnicos).
- Razonamiento matematico y tutorizacion: con el modo think activado y 187/200 en GSM8K, es util para resolver problemas paso a paso y explicar el proceso.
- Chat conversacional offline en Apple Silicon: con `mlx_lm.chat` se obtiene un asistente privado multi-turno sin conexion a Internet.
- Evaluacion de la metodologia LayerFit TCQ: investigadores interesados en cuantizacion de pesos a <3 bits pueden reproducir la receta (`layerfit-recipe.json`) y comparar con las variantes de 3, 2,5, 2 y 1,75 bits del mismo autor.
- Prototipado de agentes en oMLX: el paquete tambien funciona en oMLX activando "Trust Remote Code", util para probar aplicaciones agenticas en entornos de escritorio Mac.

## Benchmarks y rendimiento

Datos publicados por el autor del paquete (MacBook Pro M5 Max de 128 GB, 19-21 de diciembre de 2026, frente a los pesos BF16 de NVIDIA ejecutados en MLX, sobre texto no usado para construir las cuantizaciones):

| Metrica | 3-bit LayerFit | 2,5-bit LayerFit | **2,5-bit LayerFit TCQ (este build)** | 2-bit LayerFit | 1,75-bit LayerFit TCQ |
|---|---|---|---|---|---|
| Tamano | 15,2 GB | 13,4 GB | **11,4 GB** | 11,5 GB | 9,1 GB |
| Coincidencia de siguiente token, respuestas propias | 95,2 % | 93,7 % | **94,1 %** | 91,2 % | 91,8 % |
| Coincidencia de siguiente token, documentos | 88,9 % | 85,8 % | **86,8 %** | 81,9 % | 82,4 % |
| KL, respuestas propias | 0,026 | 0,046 | **0,036** | 0,090 | 0,073 |
| KL, documentos | 0,083 | 0,142 | **0,114** | 0,221 | 0,208 |
| GSM8K (50 preguntas) | 47/50 | 47/50 | **47/50** | 47/50 | 47/50 |

En la evaluacion ampliada de GSM8K con 200 preguntas, este build obtiene 187 aciertos. El autor indica que tambien se comprobaron prompts de texto, codigo, matematicas y tool calling, aunque no publica cifras individuales de esas categorias. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval u otros) del modelo base en la informacion disponible.

## Requisitos de hardware

- Tamano de descarga del repositorio: 11,5 GB en disco (pesos efectivos de 11,4 GB).
- Plataforma objetivo: Macs con Apple Silicon. La ejecucion se valida en un MacBook Pro M5 Max de 128 GB.
- VRAM equivalencia: al ser MLX sobre memoria unificada, el modelo requiere al menos los ~11,4 GB de pesos mas el estado de la cache KV; con contexto muy largo la memoria creciente de la cache KV puede ser significativa, por lo que no se recomienda un Mac de 16 GB para contextos amplios.
- Macs M5: ruta optimizada que usa las unidades matriciales de la GPU para descomprimir los expertos dentro de la multiplicacion.
- Otros Macs con Apple Silicon: ruta alternativa del decodificador; el rendimiento no se detalla en la informacion proporcionada.
- Rendimiento medido en M5 Max: aproximadamente 140 tokens/s en generacion y aproximadamente 3 500 tokens/s en lectura de un prompt de 4 096 tokens.
- Despliegue: `mlx-lm` (chat, `generate` en Python y servidor compatible con OpenAI via `mlx_lm.server`), y oMLX activando la opcion "Trust Remote Code".
- Requisito imprescindible: `--trust-remote-code` o `trust_remote_code=True`, porque el decodificador `cascade_trellis.py` es codigo ad-hoc del repositorio.
- No aplica a GPU NVIDIA o AMD: es una build exclusiva de MLX; para esas plataformas habria que usar el modelo original de NVIDIA en otro formato.

## Comparativa con modelos similares

Comparativa entre las propias variantes LayerFit del mismo modelo base, que son las alternativas directas:

| Variante | Tamano | Contexto | Fidelidad (respuestas / documentos) | Licencia | Requiere codigo extra |
|---|---|---|---|---|---|
| **2,5-bit LayerFit TCQ** | 11,4 GB | 1M tokens | 94,1 % / 86,8 % | OpenMDW 1.1 | Si (`--trust-remote-code`) |
| 3-bit LayerFit | 15,2 GB | 1M tokens | 95,2 % / 88,9 % | OpenMDW 1.1 | No |
| 2,5-bit LayerFit | 13,4 GB | 1M tokens | 93,7 % / 85,8 % | OpenMDW 1.1 | No |
| 2-bit LayerFit | 11,5 GB | 1M tokens | 91,2 % / 81,9 % | OpenMDW 1.1 | No |
| 1,75-bit LayerFit TCQ | 9,1 GB | 1M tokens | 91,8 % / 82,4 % | OpenMDW 1.1 | Si (`--trust-remote-code`) |

Comparacion con modelos de otra familia del mismo tamano o tarea: no disponible en la informacion proporcionada. Respecto al modelo base de NVIDIA en BF16, este build ocupa aproximadamente una cuarta parte del espacio con una divergencia KL de 0,036 sobre respuestas propias.

## Limitaciones y advertencias

- Es una cuantizacion a unos 2,4 bits por peso: hay perdida medible de fidelidad respecto a los BF16 originales (KL de 0,036 en respuestas propias y 0,114 en documentos; 86,8 % de coincidencia en documentos frente a 94,1 % en respuestas propias), por lo que puede degradarse en tareas muy sensibles a detalles.
- Requiere ejecutar codigo remoto (`--trust-remote-code`): `cascade_trellis.py` se descarga y ejecuta al cargar el modelo, con el riesgo de seguridad que ello implica en entornos controlados.
- Exclusivo de Apple Silicon con `mlx-lm`; no es portable a vLLM, llama.cpp, TGI ni GPUs NVIDIA sin otro formato o el modelo original.
- Modo de razonamiento activado por defecto: las respuestas incluyen etiquetas think; en produccion conviene decidir si se dejan o se pasa `enable_thinking=False`, y ajustar temperatura 1,0 y top_p 0,95 segun recomienda NVIDIA.
- No hay informacion sobre idiomas soportados ni sesgos especificos de esta cuantizacion; la licencia OpenMDW 1.1 del modelo base incluye notas de sesgo, explicabilidad, privacidad y seguridad que deben revisarse antes de un uso comercial.
- La licencia OpenMDW 1.1 no es una licencia permisiva estandar: hay que consultar el texto completo y los archivos `LICENSE` y `NOTICE` del repositorio antes de desplegar en produccion.
- La ventana de 1M tokens es el limite del modelo base; el autor no documenta pruebas de rendimiento de esta cuantizacion a contextos cercanos a ese limite, y la cache KV a esas longitudes puede hacer inviable la ejecucion en Macs con poca memoria unificada.
- Benchmarking limitado y autoinformado: solo hay metricas de GSM8K (50 y 200 preguntas) y de divergencia con el modelo BF16; no hay evaluaciones independientes de MMLU, HumanEval o tool calling.
- "LayerFit" es una marca registrada de NetProjects; el paquete no esta afiliado a NVIDIA ni a Sushi.
- Posible riesgo de alucinacion inherente al modelo base y agravado por la cuantizacion agresiva; conviene validacion externa en flujos criticos.
- Repositorio con 233 descargas y 0 likes en el momento de la consulta: ecosistema de uso muy pequeno y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Commit del tokenizer de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/commit/39e6b2a13da5389420ba7d3f1c2eb7200c2f1a1f
- Variante 3-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Variante 2,5-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Variante 2-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Variante 1,75-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Sushi (formato trellis): https://github.com/beamivalice/sushi
- oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Autor del paquete (NetProjects): https://netprojects.com
