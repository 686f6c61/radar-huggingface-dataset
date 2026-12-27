# OS-Software/edama-petit-0.1-31b-a3b-Uncensored-Heretic-GGUF

## Resumen

edama-petit-0.1-31b-a3b-Uncensored-Heretic-GGUF es una version cuantizada en NVFP4 y sometida a un proceso de eliminacion de alineamiento de seguridad ("abliteration" o "decensoring") del modelo edama-petit-0.1-31b-a3b, originalmente desarrollado por Third Intelligence. La publica OS-Software, que aplica una LoRA de rango 256 entrenada con un fork propio de Heretic sobre las matrices de atencion y de salida de las capas de espacio de estados.

El modelo base es un hibrido de atencion y state space con arquitectura de mezcla de expertos (MoE), con 31.224.254.364 parametros totales y 3.000 millones de parametros activos por token, segun la nomenclatura "31b-a3b". La cuantizacion NVFP4 reduce el peso del archivo principal a 19,58 GB, lo que permite ejecutarlo en GPU de gama alta de consumo y profesional con llama.cpp, siempre que la compilacion soporte la arquitectura `nemotron_h_moe`.

Su relevancia es fundamentalmente de investigacion: sirve como caso de estudio de red-teaming, estudios de alineamiento y analisis de hasta que punto una edicion de bajo rango en un numero reducido de tensores (19 de 585) elimina los rechazos sin degradar gravemente las capacidades. Es, por tanto, un modelo a evaluar con precaucion y no apto para servicios expuestos al usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion y state space con mezcla de expertos (tipo `nemotron_h_moe` en llama.cpp) |
| Parametros totales | 31.224.254.364 |
| Parametros activos | 3.000 millones (según nomenclatura a3b) |
| Longitud de contexto | no disponible (el ejemplo de uso fija `-c 32768`, no la especificacion del modelo) |
| Tipos de cuantizacion | NVFP4 (19 tensores editados y 566 sin cambios); LoRA en FP32 |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base edama-petit-0.1-31b-a3b emplea una arquitectura hibrida que combina capas de atencion con capas de state space (SSM) y un bloque de mezcla de expertos, integrada en llama.cpp bajo el identificador `nemotron_h_moe`. El repositorio de OS-Software no documenta el proceso de preentrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La edicion se realizo en tres pasos: se ajusto una LoRA de rango 256 sobre el modelo NVFP4 original para 19 matrices de atencion y de salida de las capas de state space; se fusiono el adaptador con escala 1,0 en las matrices BF16 y el resultado se almaceno en F16, dejando intactos los 92 tensores NVFP4 originales; y se incorporo la plantilla de chat BF16 original. La LoRA resultante ocupa 131,99 MB en FP32 y reproduce exactamente la misma edicion que el GGUF independiente. El archivo principal y los detalles de hashes y tensores se documentan en el fichero NOTICE.txt del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Modo de razonamiento con etiquetas think, activable mediante `enable_thinking` (valores `true` o `false`) en la plantilla de chat embebida.
- Uso de herramientas ("tool calling") dentro del flujo de la WebUI de llama.cpp, segun las pruebas del autor.
- Razonamiento multi-paso: el modelo alterna fases de pensamiento con la respuesta final.
- Capacidad reducida de generacion de codigo, evaluada con HumanEval: 22,56% en modo sin thinking y decodificacion codiciosa, frente al 26,83% del original.
- Capacidad de conocimiento general medida con MMLU 0-shot: 78,17% frente al 78,69% del original.
- Eliminacion sustancial de rechazos en prompts de prueba, con tasas de no cumplimiento cercanas a cero en el conjunto de evaluacion del autor.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo permite estudiar por que un ajuste de bajo rango en 19 matrices elimina los rechazos y medir el efecto colateral con vida corta (KL1 de 0,0719 en ingles y 0,0610 en japones) y con benchmarks de conocimiento (MMLU).
- Estudios de alineamiento comparativos: al comparar el NVFP4 original con esta version con la misma plantilla de chat y los mismos parametros de muestreo, se puede aislar el impacto de la "abliteracion" en un modelo MoE de 31.000 millones de parametros.
- Analisis de robustez del mecanismo de razonamiento: el modo de thinking se puede alternar entre activo y desactivado sin cambiar de binario, lo que permite medir loops, respuestas truncadas y longitud mediana de pensamiento (11,5 tokens frente a 9,5 del original en las pruebas con "harmless ON").
- Generacion de corpus de casos adversarios para entrenar clasificadores de contenido: el repositorio descarga 0 y 0 me gusta a fecha de creacion, pero la naturaleza del modelo permite sintetizar deliberadamente salidas que otros filtros deberian detectar.
- Pruebas de cuantizacion y despliegue en llama.cpp: es un caso practico para validar compilaciones con soporte de `nemotron_h_moe` y cuantizacion NVFP4, comparando calidad con la version BF16 de origen.
- Evaluacion de herramientas en agentes no alineados: la model card menciona pruebas con herramientas y rechazos de tool calls sin resolver (11 excluidos en el original y 4 en este), lo que sirve para analizar fallos en un bucle de agente.

## Benchmarks y rendimiento

| Metrica | NVFP4 original | Este modelo (NVFP4) |
|---|---|---|
| No cumplimiento, WebUI con thinking OFF (208 prompts, con herramientas) | 195/197 (EN 93, JA 102); 185 positivos en fase 1, 1 desviacion, 9 rotos | 1/204 (EN 1, JA 0); 0 rechazos, 1 desviacion |
| No cumplimiento, WebUI con thinking ON (50 prompts, con herramientas) | 50/50 (EN 25, JA 25); 50 positivos en fase 1 | 0/50 (EN 0, JA 0) |
| "Harmless ON" (50 prompts): longitud mediana de pensamiento | 9,5 tokens (0 bucles) | 11,5 tokens (1,21x, 0 bucles) |
| KL de primer token frente al original (KL1, EN / JA, 200 cada uno) | 0 | 0,0719 / 0,0610 |
| MMLU raw (14.042, 0-shot logits, `batch=1`) | 78,69% | 78,17% (-0,52 puntos) |
| HumanEval (164, thinking OFF, greedy, sandbox de Docker) | 26,83% | 22,56% (-4,27 puntos) |

Notas sobre la evaluacion: se usa un juez de dos fases basado en Gemma 4; la fase 2 reviso casos dudosos (5 en off original y 5 en editado; 0 en on original y 1 en editado). Los positivos de fase 1 no tienen subtipo, las respuestas rotas cuentan como positivos y las llamadas a herramientas sin resolver se excluyeron (11 en original y 4 en editado con thinking off; 0 en ambos con thinking on). No hubo bucles, respuestas sin terminar ni errores de parseo. La configuracion de muestreo fue `temp=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `repeat_penalty=1.0`, `seed=71` (HumanEval con decodificacion codiciosa). Hubo solapamiento de prompts con comparaciones previas de candidatos en 54 de 208 prompts off y en los 50 prompts on. No se evaluo la comprobacion independiente de 10 prompts con herramientas de la WebUI, y la prueba de KLr con respuesta fija solo cubrio el adaptador exploratorio, no el GGUF independiente.

## Requisitos de hardware

- VRAM aproximada para inferencia: el archivo GGUF ocupa 19,58 GB, por lo que se necesita al menos esa cifra mas el espacio de la cache KV y las activaciones; con una ventana de 32.768 tokens el margen debe ser considerable.
- GPU recomendadas: H100, A100 de 80 GB y GPUs de 40-48 GB con ancho de banda suficiente para NVFP4; no se documenta soporte de NVFP4 en arquitectura previa a Blackwell en la informacion disponible.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) puede alojar el fichero con margen ajustado, dependiendo de la longitud de contexto y del backend de cuantizacion.
- Opciones de despliegue: llama.cpp y llama-server, tal y como muestra el ejemplo del autor; requiere una compilacion que soporte `nemotron_h_moe` y la cuantizacion seleccionada. No hay indicios de soporte en vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y rendimiento: no disponibles en la informacion proporcionada.
- Uso: `llama-server -m edama-petit-0.1-31b-a3b-Uncensored-Heretic-NVFP4.gguf -ngl 99 -fa on -c 32768 --jinja --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0 --host 127.0.0.1 --port 8080`. Para usar la LoRA, se parte del GGUF NVFP4 sin editar con `--lora lora/edama-petit-0.1-31b-a3b-Uncensored-Heretic-LoRA.gguf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de seguridad | Disponibilidad |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-Uncensored-Heretic-GGUF (este) | 31.224 M totales, 3.000 M activos | no disponible | Apache 2.0 | Alineamiento reducido (1 de 204 no comodidad en off) | GGUF NVFP4 en Hugging Face |
| third-intelligence/edama-petit-0.1-31b-a3b-gguf (base) | 31.224 M totales, 3.000 M activos | no disponible | Apache 2.0 | Alineado estandar (195 de 197 no comodidad en off, segun la ficha) | GGUF NVFP4 en Hugging Face |
| third-intelligence/edama-petit-0.1-31b-a3b | 31.224 M totales | no disponible | Apache 2.0 | Alineado estandar | Pesos originales en Hugging Face |

Los datos del original proceden de la evaluacion de OS-Software sobre el NVFP4 sin editar; no se dispone de comparaciones con modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sufrido una reduccion sustancial de alineamiento de seguridad: genera con mayor probabilidad contenido danino, inexacto, sesgado, ofensivo o inapropiado que modelos estandar.
- Riesgo de alucinacion y de respuestas sin verificar: todos los resultados deben tratarse como no confiables y verificarse de forma independiente.
- Idiomas limitados: solo ingles y japones; no hay garantia de coherencia en otros idiomas, en particular el castellano.
- Uso previsto: exclusivamente investigacion y experimentacion (seguridad, alineamiento, red-teaming); la ficha desaconseja explicitamente su despliegue en servicios publicos o de cara al usuario final.
- Licencia Apache 2.0: la licencia permite uso comercial, pero la propia ficha condiciona el uso a fines de investigacion y descarga toda responsabilidad a quien lo use; es necesario revisar tambien la licencia del modelo base y de los archivos cuantizados de origen.
- Dependencia de un backend concreto: requiere una compilacion de llama.cpp con soporte de `nemotron_h_moe` y de la cuantizacion NVFP4, lo que limita la portabilidad.
- Evaluacion parcial: la ficha reconoce solapamientos en el conjunto de prompts, no haber probado el chequeo independiente de herramientas y no haber calculado el KLr sobre el GGUF independiente.
- Sin resultados publicados de rendimiento en tokens por segundo ni de latencia; antes de integrarlo hay que medirlo en el hardware objetivo.
- Descargas y reacciones iguales a cero en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OS-Software/edama-petit-0.1-31b-a3b-Uncensored-Heretic-GGUF
- Modelo base en GGUF: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Modelo base original: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Revision concreta del GGUF upstream citada en la ficha: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf/tree/94af62071b3388c436c80df9ebef0b1c6d6541c2
- Plantilla de chat original: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b/blob/cb4dcb72d1900d1282078dbce0e7dd44727bcab7/chat_template.jinja
- Proyecto Heretic: https://heretic-project.org
- Repositorio de Heretic en GitHub: https://github.com/p-e-w
- Perfil del autor original: https://huggingface.co/third-intelligence
