# UraionLabs/MiniCPM5-2B-oQ4e

## Resumen

MiniCPM5-2B-oQ4e es una cuantizacion de precision mixta en formato MLX del modelo OpenBMB/MiniCPM5-2B, publicada por Uraion Labs. Se trata de una variante de 4 bits (con capas elevadas a 5 y 6 bits) pensada para inferencia local en Macs con Apple Silicon, compatible de forma directa con los runtimes oMLX y mlx-lm. El modelo resuelve el problema de ejecutar un LLM de 2.500 millones de parametros con ventana de contexto de 131.072 tokens en hardware de consumo, reduciendo el peso de los pesos de aproximadamente 5 GB en BF16 a 1,38 GB.

El modelo base, desarrollado por OpenBMB como parte de la familia MiniCPM5, emplea una arquitectura LlamaForCausalLM estandar con Grouped-Query Attention (16 cabezas de consulta y 2 de clave/valor, dimension de cabeza 128) y 42 capas. Su entrenamiento se apoya en el curriculo de datos UltraData de OpenBMB, que incluye corpus web filtrados, datos de codigo, matematicas y fases de SFT y RL orientadas a agentes y uso de herramientas.

La relevancia de esta ficha radica en que combina tres factores poco habituales en el segmento de 2B: contexto nativo de 131k tokens, capacidades declaradas de tool calling y generacion de codigo, y una licencia Apache-2.0 sin restricciones comerciales. La cuantizacion oQ4e anade una asignacion de precision guiada por matriz de importancia, con 58 capas a 5 bits y 9 capas a 6 bits, manteniendo el lm_head en 4 bits y una media efectiva de unos 4,4 bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.516.756.480 (~2,52B); 1.981.982.720 sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | oQ4e: base 4 bits con perfil mixto 4/5/6 bits (58 capas a 5 bits, 9 capas a 6 bits), lm_head a 4 bits, grupo de 64, modo affine; tensores no cuantizados en BF16 |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (1,38 GB; repo de 1,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 42 capas con atencion de consultas agrupadas: 16 cabezas de consulta y solo 2 cabezas de clave/valor con dimension de cabeza 128, lo que reduce de forma notable el coste de la cache KV durante la generacion. Emplea la arquitectura LlamaForCausalLM convencional, lo que permite ejecutarlo en runtimes estandar sin kernels personalizados. El contexto nativo alcanza 131.072 tokens sin necesidad de tecnicas de extension.

El entrenamiento del modelo original sigue el curriculo UltraData de OpenBMB, con corpus como Ultra-FineWeb, UltraX-Preview y Ultra-FineWeb-L3 para la fase de preentrenamiento, complementados con UltraData-Math y UltraData-Code para dominios especializados, y fases posteriores de ajuste supervisado y aprendizaje por refuerzo mediante UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La variante oQ4e no reentrena el modelo: aplica un flujo de cuantizacion de precision mixta oMLX oQe con asignacion de sensibilidad guiada por matriz de importancia, calibrado sobre 294 muestras del dataset oqe_code_multilingual, lo que explica que las capas mas sensibles (proyecciones de atencion y MLP) se eleven a 5 y 6 bits mientras el resto permanece a 4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 131.072 tokens.
- Razonamiento y resolucion de problemas, con soporte declarado para tareas de codigo y matematicas por el modelo base.
- Tool calling y function calling: el modelo base esta disenado para generar llamadas estructuradas a funciones con alta precision.
- Flujos agenticos y razonamiento multi-paso, incluyendo generacion de salida estructurada para pipelines de agentes.
- Asistencia de codigo: comprension de repositorios completos y razonamiento sobre codigo gracias al contexto largo.
- Capacidades multilingues limitadas a ingles y chino.
- Inferencia local en Apple Silicon mediante los runtimes oMLX y mlx-lm.
- No se ha documentado soporte de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de codigo en local sobre repositorios completos: con 131k tokens de contexto puede cargar varios ficheros o un arbol de proyecto entero y responder preguntas de arquitectura o refactorizacion sin salir del portatil, algo viable gracias al peso de 1,38 GB.
- Agente de automatizacion con tool calling: el modelo puede emitir llamadas a funciones estructuradas para orquestar APIs, consultas a bases de datos o scripts de sistema, integrándose en frameworks de agentes que consuman el formato de chat de Llama.
- Atencion al cliente en dispositivos: conversaciones multi-turno con historial largo en ingles o chino, desplegadas en una app de escritorio macOS sin coste de API ni envio de datos a la nube.
- Procesamiento de documentos largos en local: resumen y extraccion de informacion de contratos, informes o articulos de hasta ~100.000 palabras, adecuado para entornos con requisitos de privacidad.
- Prototipado rapido en Mac: investigadores que necesiten validar prompts, plantillas de herramientas o estrategias de razonamiento con un modelo de 2B antes de escalar a modelos mayores, con tiempos de carga de segundos.
- Generacion de codigo en pipelines de CI/CD: el modelo puede generar tests unitarios o parches sugeridos a partir del diff y del contexto del repositorio, ejecutandose en runners macOS con Apple Silicon.
- Educacion y tutoria offline: explicaciones paso a paso de matematicas o programacion en un equipo sin conexion, con la ventaja de que el modelo cabe en memoria unificada de 8 GB o mas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo base promedia 53,9 en el conjunto de evaluacion propio de OpenBMB y que es competitivo con modelos de clase 3B y 4B, pero no se aportan cifras por tarea (MMLU, HumanEval, GSM8K u otras) ni mediciones de la variante cuantizada.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 1,4 GB solo para los pesos; con cache KV para 131k tokens y 2 cabezas KV de dimension 128, el overhead adicional puede superar varios GB, por lo que conviene reservar 4-6 GB en total para contextos largos.
- GPU recomendadas: no aplica GPU discreta; el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4 y posteriores).
- Cabe en cualquier Mac con Apple Silicon y 8 GB de memoria unificada para contextos moderados; para aprovechar los 131k tokens se recomienda 16 GB o mas.
- Opciones de despliegue: oMLX (runtime de alto rendimiento para MLX) y mlx-lm; no es compatible con vLLM, TGI, llama.cpp u Ollama en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-oQ4e (esta ficha) | 2,52B | 131.072 | Apache-2.0 | MLX safetensors, 1,38 GB | Cuantizacion mixta 4/5/6 bits para Apple Silicon |
| MiniCPM5-2B-oQ8e (misma familia) | 2,52B | 131.072 | Apache-2.0 | MLX safetensors, 2,49 GB | 8 bits uniforme, mayor fidelidad y tamano |
| MiniCPM5-2B-oQ3e (misma familia) | 2,52B | 131.072 | Apache-2.0 | MLX safetensors, 1,08 GB | 3 bits con lm_head a 3 bits, mayor compresion |
| OpenBMB/MiniCPM5-2B (base) | 2,52B | 131.072 | Apache-2.0 | Safetensors BF16 | Referencia de calidad sin cuantizar |

No se dispone de datos de rendimiento comparado entre estas variantes ni frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits con perfil mixto introduce perdida de calidad respecto al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- El modelo solo soporta ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a un modelo de 2B: puede inventar APIs, hechos o referencias, especialmente en contextos muy largos donde la recuperacion de informacion se degrada.
- Sesgos presentes en los corpus de entrenamiento web (Ultra-FineWeb y derivados) que no han sido documentados ni mitigados de forma explicita en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden estar sujetos a terminos adicionales de OpenBMB no detallados aqui.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon: no es desplegable en CUDA, ROCm ni CPU x86 sin conversion previa.
- El contexto de 131k tokens es nominal; el rendimiento real en tareas de recuperacion sobre ventanas muy largas no esta medido en la informacion disponible.
- El calibrado de la cuantizacion se realizo con 294 muestras de un dataset orientado a codigo multilingue, lo que puede sesgar la asignacion de precision hacia ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ4e
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variante oQ8e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ8e
- Variante oQ6e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ6e
- Variante oQ5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ5e
- Variante oQ3.5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3.5e
- Variante oQ3e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3e
- Variante oQ2.7e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2.7e
- Variante oQ2e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2e
- Runtime oMLX: https://github.com/jundot/omlx
- Runtime mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm
- Paper referenciado (arXiv 2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
