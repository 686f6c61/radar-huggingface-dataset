# openmodelkit/Ternary-Bonsai-2.5-27B-PQ2_0

## Resumen

Ternary-Bonsai-2.5-27B-PQ2_0 es un paquete distribuido por openmodelkit (kit `omk`) que empaqueta los pesos GGUF cuantizados en formato PQ2_0 del modelo Ternary-Bonsai-2.5-27B, desarrollado por Prism ML a partir de Qwen3.8-27B de Alibaba Qwen, junto con el motor de inferencia exacto con el que fue validado (un fork de llama.cpp de Prism ML) y la receta de ejecucion.

El modelo es un transformer denso de 26.895.998.464 parametros (aproximadamente 27B) con capacidades declaradas de vision, uso de herramientas (tool calling) y razonamiento. La cuantizacion PQ2_0 reduce el peso de los pesos a 7,3 GB, a lo que se suma un proyector de vision de 931,1 MB, para un total de repositorio de 8,2 GB.

Su relevancia practica es que demuestra que un modelo de 27B con vision y razonamiento puede ejecutarse en un portatil Apple Silicon de 32 GB con un pico de memoria de 9,7 GB, lo que lo situa en el rango de equipos de consumo. La licencia es Apache 2.0 y el formato es GGUF, compatible con llama.cpp y con endpoints de la API de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen3.8-27B de Alibaba Qwen, segun creditos de la model card); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (aprox. 27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens segun la receta de ejecucion; no se documenta la ventana nativa maxima del modelo base |
| Tipos de cuantizacion | PQ2_0 (cuantizacion de Prism ML, pesos de 7,3 GB); no se enumeran otras variantes en esta ficha |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | Apache 2.0 (modelo); la licencia del motor esta en el archivo de su release |
| Formato de pesos | GGUF (llama.cpp), mas proyector de vision de 931,1 MB |
| Capacidades declaradas | Vision, tools, reasoning |
| Motor validado | llama.cpp (fork PrismML) `prism-b12368-cefef7c` |
| Requisito minimo declarado | Apple Silicon, 16 GB+, macOS 14+ |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de identificarlo como un transformer denso de ~27B derivado de Qwen3.8-27B. No se especifican el numero de capas, la dimension del modelo, el tipo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Lo que si se indica es que el modelo incorpora un proyector de vision (931,1 MB) y que soporta razonamiento con niveles configurables (`medium`, `none`, `xhigh`, por defecto `medium`), lo que sugiere un modo de razonamiento extendido con etiquetas think. La cuantizacion PQ2_0 es una innovacion de Prism ML orientada a reducir el peso de los pesos a ~2 bits por parametro efectivo manteniendo el funcionamiento en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- Razonamiento con niveles configurables (`none`, `medium`, `xhigh`; por defecto `medium`), con etiquetas think en la salida.
- Vision: procesamiento de imagenes mediante el proyector de 931,1 MB incluido en el kit.
- Tool calling / function calling, segun la capacidad `tools` declarada.
- Uso en agentes y razonamiento multi-paso, derivado de la combinacion de tools y reasoning.
- Multilingue: no se documentan los idiomas soportados.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Asistente local en portatil Apple Silicon: el kit se ejecuta con `omk run` en un M2 Pro de 32 GB con 9,7 GB de pico de memoria, lo que permite un asistente conversacional privado sin conexion a la nube.
- Analisis de documentos con imagenes: la combinacion de vision y 16.384 tokens de contexto permite extraer informacion de capturas, graficos o paginas escaneadas y resumirlas en una misma conversacion.
- Automatizacion de tareas con herramientas: la capacidad de tool calling permite conectar el modelo a funciones locales (calendario, ficheros, APIs) en flujos de agente de varios pasos.
- Razonamiento asistido en desarrollo: el nivel `xhigh` de razonamiento es adecuado para depuracion de codigo y analisis de causas raiz, aunque no se documentan benchmarks de codigo.
- Prototipado rapido de aplicaciones de IA: al ser GGUF y estar empaquetado con su motor y receta, permite validar una idea en minutos en un equipo de consumo antes de pasar a infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: el kit incluye las mediciones de throughput (19,4 tok/s de generacion con prompt de 130 tokens), lo que sirve como referencia reproducible para comparar PQ2_0 con otras cuantizaciones del mismo modelo.
- Despliegue en entornos con restricciones de memoria: 8,2 GB de kit y 9,7 GB de pico lo hacen viable en maquinas con 16 GB de RAM unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas mediciones son de rendimiento de inferencia:

| Maquina | Motor | Prompt 130 / 4K / 14K tokens (tok/s) | Generacion (tok/s) | Pico de memoria | Fecha |
|---|---|---|---|---|---|
| Apple M2 Pro, 32 GB | `prism-b12368-cefef7c` | 59,4 / 82,2 / 78 | 19,4 / 18,1 / 16 | 9,7 GB | 2026-12-12 |

Medido con `omk test`: tres prompts, motor reiniciado entre cada uno, 512 tokens de salida.

## Requisitos de hardware

- Memoria: pico medido de 9,7 GB en Apple M2 Pro de 32 GB; requisito minimo declarado de 16 GB+ en Apple Silicon.
- Peso en disco: 8,2 GB de kit (7,3 GB de pesos PQ2_0 + 931,1 MB de proyector de vision).
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o mas (macOS 14+). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 16 GB+; no hay datos para RTX 4090 u otras GPU dedicadas.
- Opciones de despliegue: llama.cpp (fork PrismML `prism-b12368-cefef7c`, release oficial), kit `omk` de openmodelkit, y endpoints compatibles de Hugging Face. Argumentos de ejecucion: `-ngl 99 -fa on`.
- Receta de muestreo: contexto 16384, `min_p 0`, `presence_penalty 0`, `repeat_penalty 1`, `temperature 1`, `top_k 20`, `top_p 0.95`.
- Latencia y throughput: 59,4 a 82,2 tok/s de prompt y 16 a 19,4 tok/s de generacion en M2 Pro de 32 GB segun longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-PQ2_0 (esta ficha) | 26,9B denso | 16.384 (receta) | GGUF PQ2_0 | Apache 2.0 | Kit omk + repo HF |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 26,9B denso | No disponible | GGUF | No disponible en esta ficha | Repo HF de Prism ML |
| Qwen3.8-27B (modelo base citado) | ~27B | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha |

No se dispone de datos de benchmarks ni de contexto nativo de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al derivar de Qwen3.8-27B hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad ni de tasas de alucinacion publicadas.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera del idioma de entrenamiento no documentado.
- Contexto limitado a 16.384 tokens en la receta probada; no se documenta la ventana nativa maxima del modelo base.
- La cuantizacion PQ2_0 es agresiva (~2 bits efectivos); no se han publicado comparativas de perdida de calidad frente a cuantizaciones mayores.
- El motor validado es un fork especifico de llama.cpp (`prism-b12368-cefef7c`); otras versiones de llama.cpp pueden no soportar el formato PQ2_0.
- La licencia del motor de inferencia es independiente de la Apache 2.0 del modelo y debe revisarse en el archivo del release.
- Solo se ha validado en Apple Silicon (M2 Pro, 32 GB); no hay datos de rendimiento en GPU dedicadas.
- El repositorio tiene 0 likes y 3.284 descargas en el momento de la consulta: la validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/openmodelkit/Ternary-Bonsai-2.5-27B-PQ2_0
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Revision concreta del modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf
- Repositorio Open Model Kit: https://github.com/openmodelkit/openmodelkit
- Release del motor llama.cpp (fork PrismML): https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12368-cefef7c
- Script de instalacion: https://raw.githubusercontent.com/openmodelkit/openmodelkit/main/install.sh
