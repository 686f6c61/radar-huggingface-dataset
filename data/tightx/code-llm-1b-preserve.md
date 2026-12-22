# TightX/code-llm-1b-preserve

## Resumen

CodeLLM 1B · preserve es un modelo de lenguaje decoder-only de 1.095.845.888 paramentos, entrenado desde cero por TightX para completado de codigo Python. Se publica como checkpoint de investigacion en precision BF16 (143 tensores) tras un ajuste fino supervisado realizado sobre una unica RTX 5090. El modelo deriva del checkpoint base `TightX/code-llm-1b-base` y su padre directo es el checkpoint CN en el paso 80, con 146 actualizaciones finales adicionales.

La relevancia del modelo es metodologica mas que de rendimiento bruto: documenta de forma transparente un pipeline completo de preentrenamiento y SFT desde cero con 30.977.679.360 tokens, incluyendo evaluacion por ejecucion real de codigo, ablaciones de requisitos emparejados y una perdida de retencion para mitigar el olvido catastrofico. Su contexto de 1.024 tokens y su tokenizador BPE de 32K lo sitúan en la gama baja de modelos de completado local.

No es un modelo de proposito general: no dispone de plantilla de chat, no tiene mapeo en Transformers AutoModel y requiere la implementacion propia `CodeLLM` del repositorio del autor para su inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (20 bloques, SwiGLU, RoPE, pre-RMSNorm) |
| Parametros totales | 1.095.845.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | BF16 (export oficial); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (143 tensores, BF16) |
| Ancho oculto / cabezas de atencion | 2.048 / 16 |
| Ancho intermedio SwiGLU | 5.120 |
| Tokenizador | BPE byte-level de 32K |
| Posicionamiento / normalizacion | RoPE con theta 500.000 / pre-RMSNorm |
| Tamano del repositorio | 2,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 20 bloques con ancho oculto de 2.048, 16 cabezas de atencion, capa intermedia SwiGLU de 5.120 y normalizacion pre-RMSNorm. El posicionamiento usa RoPE con theta de 500.000, lo que permite una ventana de contexto de 1.024 tokens con el tokenizador BPE byte-level de 32K. No emplea atencion lineal ni decodificacion especulativa; es una arquitectura densa convencional.

El preentrenamiento del modelo base consumio 30.977.679.360 tokens de codigo Python procedente de CodeParrot, The Stack (deduplicado) y StarCoderData. El ajuste fino supervisado posterior uso `nvidia/OpenCodeInstruct` y `OpenCoder-LLM/opc-sft-stage2`. Las 146 actualizaciones finales, que definen la variante `preserve`, emplearon tres combinaciones de dos reglas independientes por grupo de entrenamiento con una perdida de retencion sobre ejemplos previos: 48 ejemplos supervisados y 16 contextos de retencion por actualizacion (incluyendo seis pares de entrenamiento anterior), tasa de aprendizaje 2e-6, coeficiente de retencion 0,35 y semilla de entrenamiento 64419. El objetivo de `preserve` es reducir el olvido de capacidades adquiridas durante el SFT.

## Capacidades

- Completado de codigo Python a partir de un prefijo (hasta el cursor), respetando indentacion y saltos de linea.
- Generacion de funciones Python sencillas y familiares (el autor cita 11 funciones de referencia en su suite de evaluacion).
- Razonamiento de un solo paso sobre requisitos de programacion; el autor advierte de fallos frecuentes en requisitos multistep.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso fiable.
- Capacidad multilingue limitada al ingles (etiqueta `en`); no se documentan otros idiomas.
- Sin modo de pensamiento (etiquetas think), sin vision, sin audio y sin plantilla de chat.
- Inferencia determinista reproducible con semilla fija (el autor verifica paridad de logits y continuaciones muestreadas en tres sondas de CPU).

## Casos de uso

- Autocompletado local en editores: el modelo puede integrarse en un plugin que envie el codigo Python hasta el cursor como prefijo y muestre la continuacion generada, con 1.024 tokens de contexto suficientes para funciones y clases pequenas.
- Generacion de utilidades Python de un solo paso: funciones de manipulacion de cadenas, listas o diccionarios, donde el modelo ha demostrado 36/55 aciertos en la suite del proyecto con decodificacion BF16 y temperatura 0,2.
- Evaluacion de pipelines de SFT desde cero: el checkpoint sirve como referencia reproducible para investigadores que quieran medir el efecto de perdidas de retencion y combinaciones de reglas en un modelo de 1B entrenado en una sola GPU de consumo.
- Docencia y experimentacion en entrenamiento de LLM: el repositorio `Simple_Code_LLM` incluye codigo de entrenamiento e inferencia que permite reproducir el pipeline completo con 30.977.679.360 tokens y un ajuste fino en RTX 5090.
- Pruebas de paridad de exportacion: el autor compara cada tensor almacenado con el parametro nativo casteado a BF16, lo que convierte al checkpoint en un caso de prueba para validar herramientas de conversion y carga de safetensors.
- Generacion de codigo en entornos aislados: el modelo puede usarse para producir borradores de funciones que se revisan y ejecutan en sandbox, dado que el autor recomienda explicitamente revisar los programas generados antes de ejecutarlos.

## Benchmarks y rendimiento

| Modelo | Completados proyecto /55 | HumanEval original /164 | Intentos combinados /219 |
|---|---:|---:|---:|
| mix42 | 31 | 0 | 31 |
| CN, paso 80 | 35 | 31 | 66 |
| preserve, paso 146 | 36 | 31 | 67 |

| Prueba adicional | Aprobados |
|---|---:|
| Tareas del proyecto con instrucciones completas en ingles | 42/55 |
| Pares de desarrollo originales, ambos programas correctos | 86/396 |
| Peticiones escritas por separado, programas individuales | 23/196 |
| Mismas peticiones, ambos programas del par | 4/98 |
| Panel ciego separado de 20 familias, intentos individuales | 24/720 |
| Mismo panel ciego, ambos programas correctos | 0/360 |

La suite del proyecto usa 11 funciones familiares con cinco semillas por funcion; HumanEval usa semilla 0 una vez por prompt original, sin envoltorio de chat ni indentacion extra. La decodificacion empleo BF16, temperatura 0,2, top-k 50, min-p 0,05, penalizacion de repeticion 1,2 y hasta 256 tokens generados. `preserve` obtuvo el mayor recuento combinado de ejecuciones entre 25 checkpoints del proyecto, con una ganancia neta nula en HumanEval (cuatro tareas ganadas y cuatro perdidas frente a CN).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB para los pesos mas el overhead de activaciones y cache KV, que con 1.024 tokens de contexto y 20 bloques es reducido; en la practica cabe en cualquier GPU con 4 GB o mas.
- GPU recomendadas: el modelo se entrena y evalua en una RTX 5090; para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de VRAM en BF16; en cuantizacion de 8 bits o 4 bits cabria en GPUs con 2-3 GB, aunque el autor no publica cuantizaciones oficiales.
- Opciones de despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI. El autor proporciona un script de inferencia propio en `ablation/eval_cross_models.py` que carga los tensores con `safetensors.torch.load_file` y ejecuta `CodeLLM` en CPU o GPU.
- Latencia y throughput: no disponibles. El autor solo documenta que la generacion de ejemplo se ejecuto en CPU con `torch.set_num_threads(4)` y `max_new=128`, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| TightX/code-llm-1b-preserve | 1,10B | 1.024 | 31/164 | MIT | Hugging Face, repo propio |
| TightX/code-llm-1b-base | 1,10B | 1.024 | no disponible | MIT | Hugging Face |
| TightX/code-llm-1b-sft (mix42) | 1,10B | 1.024 | 0/164 | MIT | Hugging Face |

No se dispone de datos comparativos frente a modelos externos de la misma categoria (por ejemplo, modelos de completado de codigo de 1B de otros autores) en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que los cambios pequenos en la formulacion de la peticion alteran el resultado; no hay garantia de robustez ante variaciones de prompt.
- El modelo falla a menudo en requisitos multistep y en tareas poco familiares; el panel ciego de 20 familias dio 24/720 intentos individuales y 0/360 pares correctos.
- Las evaluaciones no establecen fiabilidad para ingenieria de software general; el uso en produccion debe limitarse a asistencia con revision humana.
- Contexto muy corto (1.024 tokens), lo que impide completar archivos grandes o mantener conversaciones multi-turno.
- Solo ingles; no se documenta soporte de otros idiomas.
- Sin plantilla de chat ni mapeo en Transformers AutoModel: requiere el codigo del repositorio `Simple_Code_LLM` y Python 3.12 con PyTorch.
- Licencia MIT: permite uso comercial, pero el modelo se publica como checkpoint de investigacion y el autor no ofrece garantias.
- Riesgo de alucinacion en APIs inexistentes y de generar codigo que no ejecuta correctamente; el autor recomienda revisar los programas generados y ejecutarlos en un entorno aislado.
- Las ediciones de pesos del 20-21 de diciembre se realizaron sobre otros checkpoints, no sobre esta variante.
- El modelo no ha sido sometido a evaluaciones de seguridad, sesgo ni toxicidad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TightX/code-llm-1b-preserve
- Modelo base: https://huggingface.co/TightX/code-llm-1b-base
- Checkpoint SFT de octubre (mix42): https://huggingface.co/TightX/code-llm-1b-sft
- Codigo de entrenamiento: https://github.com/TightXu/Simple_Code_LLM
- Implementacion de referencia para evaluacion: https://github.com/TightXu/Simple_Code_LLM/blob/62c8842c166d648e418d5a717d7daa0db31c173c/ablation/eval_cross_models.py
- Notas de datos: https://github.com/TightXu/Simple_Code_LLM/blob/main/data/README.md
- Hashes de ficheros: SHA256SUMS.txt (en el repositorio de Hugging Face)
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset opc-sft-stage2: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2
- Dataset The Stack deduplicado: https://huggingface.co/datasets/bigcode/the-stack-dedup
- Dataset StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
