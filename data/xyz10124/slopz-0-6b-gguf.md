# XYZ10124/slopz-0.6b-GGUF

## Resumen

slopz-0.6b es un modelo de lenguaje ultraligero especializado en transferencia de estilo sobre texto en chino. Lo desarrolla el usuario XYZ10124 y se construye mediante fine-tuning del modelo base Qwen3-0.6B-Base, un transformer decoder-only de aproximadamente 596 millones de parametros. Su proposito es muy concreto: transformar texto entre dos registros, un registro "inflado" que imita el estilo de relleno y formulas vacias tipicas de asistentes GPT (denominado "slop" o "叠甲" en la model card) y un registro "deshidratado" o directo, que elimina la verborrea y va al grano.

El modelo resuelve un problema de nicho pero practico: la deteccion y reescritura de texto generado por IA con muletillas y circumloquios, y la conversion de ese texto en lenguaje claro. Funciona como un enrutador de prefijos de texto plano, con tres modos: atenuacion ligera, atenuacion maxima y deshidratacion. Se distribuye unicamente en formato GGUF cuantizado para inferencia en CPU con llama.cpp, lo que lo hace apto para dispositivos de borde y portatiles sin GPU.

Su relevancia actual radica en el tamano (378 MB en Q4_K_M) y en el entrenamiento especifico con SFT y DPO sobre un dataset propio de 75.000 ejemplos, orientado a un unico idioma (chino) y a una unica tarea. No es un modelo de proposito general, sino una herramienta de postprocesado de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (con imatrix), Q8_0 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer decoder-only de 596 millones de parametros. El fine-tuning se realizo en dos fases sobre el modelo completo (no mediante adaptadores): una primera fase de SFT con 75.000 ejemplos de entrenamiento y 2.000 de validacion, a tasa de aprendizaje 3e-5 durante 1 epoch, y una segunda fase de DPO con 20.000 pares de preferencia y 800 de validacion, con pref_beta=0.1 y tasa 5e-7 durante 1 epoch. El dataset de entrenamiento es XYZ10124/slopz-dataset, compuesto por datos sinteticos que cubren siete arquetipos de estilo "GPT-6/6.2/Codex", incluyendo un 15,4% de frases ultracortas (4-15 caracteres) para estabilizar la salida en el modo de deshidratacion.

La innovacion tecnica principal es el enrutamiento por prefijo de texto plano en lugar de plantilla de chat: el modelo no usa ChatML ni etiquetas de dialogo, sino que se invoca con un prefijo como "【叠甲·轻度】", "【叠甲·满级】" o "【脱水说人话】" seguido de "原文：" y "输出：", y termina con el token de fin de texto. Esto elimina el coste de razonamiento asociado a las etiquetas think del modelo base. La cuantizacion Q4_K_M se calibro con una importance matrix de 64 chunks sobre 500 muestras reales de los tres prefijos.

## Capacidades

- Transferencia de estilo bidireccional en chino: inflado de texto (modos ligero y maximo) y deshidratacion a lenguaje directo.
- Generacion de texto por continuacion pura, sin plantilla conversacional.
- Preservacion de entidades y cifras: la model card reporta una tasa de fidelidad de numeros y entidades del 97,45% en el conjunto de validacion de 2.000 casos.
- Eliminacion de formulas vacias y jerga burocratica en el modo de deshidratacion, con una tasa de cero residuos del 100% sobre entradas ya infladas.
- Modo de identidad para frases humanas puras: conserva la entrada sin alterarla en el 98,4% de los casos (segun similitud fuzzy >= 92).
- Capacidad multilingue limitada: solo chino.
- Sin soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Limpieza de textos generados por IA en chino: pasar articulos, correos o respuestas de chatbot por el modo "脱水说人话" para eliminar relleno y muletillas antes de publicarlos.
- Deteccion y humanizacion de contenido: generar variantes infladas con fines de aumento de datos para entrenar clasificadores de texto generado por IA.
- Preprocesado en pipelines de moderacion: normalizar textos inflados a un registro directo para reducir la longitud y el ruido antes de pasarlos a un modelo mayor.
- Edicion asistida en herramientas de escritura: ofrecer un boton de "simplificar" o "estilizar" en editores de texto chinos, ejecutado en CPU con latencia de aproximadamente 1,5 s por inferencia en Q4_K_M.
- Prototipado de transformaciones de estilo en investigacion: servir como modelo de referencia barato para estudiar transferencia de estilo y RLHF/DPO en modelos por debajo de 1.000 millones de parametros.
- Despliegue en dispositivos de borde: integracion en portatiles o entornos sin GPU para tareas de reescritura de texto en local, dado que el archivo Q4_K_M ocupa 378 MB.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Reporta una validacion propia sobre 2.000 casos:

| Dimension | Modo | Resultado | Umbral |
|---|---|---|---|
| Fidelidad de numeros y entidades | -1 / -9 / -d | 97,45% (1949/2000) | >= 97,0% |
| Riqueza y diversidad de estilo inflado | 叠甲·满级 | media 5,20 caracteristicas; Distinct-4 = 0,550 | media 4-10; Distinct-4 >= 0,70 |
| Tasa de limpieza y compresion | 脱水说人话 | cero residuos 100,00%; reduccion de longitud 76,2% | cero residuos >= 94,0%; reduccion 50%-80% |
| Preservacion de frases humanas | 脱水说人话 | 98,40% (fuzz.ratio >= 92) | >= 88,0% |

Nota: el umbral de Distinct-4 (>= 0,70) no se alcanza segun el propio dato reportado (0,550).

## Requisitos de hardware

- VRAM estimada: el modelo cabe en CPU; en GPU, Q4_K_M requiere aproximadamente 0,5 GB y Q8_0 alrededor de 0,8 GB, mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas (GTX 1050, RTX 3050, RTX 4090); no requiere GPU de datacenter.
- Cabe en GPU consumer y en CPU: la model card indica inferencia en CPU de portatil en aproximadamente 1,5 s por pasada con Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli con --no-cnv), CLI slopz, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no se reportan cifras de throughput; solo el dato de 1,5 s por inferencia en CPU para Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| slopz-0.6b | 596 M | no disponible | zh | Apache 2.0 | GGUF |
| Qwen3-0.6B-Base | 596 M | no disponible | multilingue | Apache 2.0 | safetensors, GGUF |
| Qwen3-0.6B (instruct) | 596 M | no disponible | multilingue | Apache 2.0 | safetensors, GGUF |

La comparativa se limita al modelo base y su variante instruct, ya que no se dispone de informacion sobre otros modelos especializados en transferencia de estilo en chino de tamano comparable. slopz-0.6b se diferencia por su especializacion en una unica tarea y su distribucion exclusiva en GGUF.

## Limitaciones y advertencias

- Solo soporta chino; no se ha entrenado ni validado para otros idiomas.
- No es un modelo de proposito general: no responde preguntas, no razona y no sigue instrucciones fuera del enrutamiento por prefijo.
- Requiere invocacion en modo de continuacion pura (--no-cnv); usar plantilla ChatML produce resultados incorrectos.
- Riesgo de alucinacion en la preservacion de entidades: aunque la tasa reportada es del 97,45%, existe un 2,55% de casos con perdida o alteracion de cifras y nombres.
- El umbral de diversidad Distinct-4 declarado no se cumple segun los propios datos del autor, lo que sugiere menor variedad estilistica de la esperada en el modo de atenuacion maxima.
- Entrenado sobre datos sinteticos de arquetipos concretos; puede no generalizar a estilos de relleno no representados en el dataset.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B-Base tiene su propia licencia que conviene verificar.
- Sin garantias de calidad en produccion: el autor no publica evaluaciones independientes ni comparaciones con lineas base externas.

## Enlaces

- Hugging Face: https://huggingface.co/XYZ10124/slopz-0.6b-GGUF
- Dataset: https://huggingface.co/datasets/XYZ10124/slopz-dataset
- Repositorio GitHub y CLI: https://github.com/XYZ1024-alt/slopz
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
