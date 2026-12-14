# wongchaerim/LFM3-1.7B-math-stem-philosophy

## Resumen

LFM3-1.7B-math-stem-philosophy es un ajuste fino por LoRA fusionado sobre el checkpoint post-entrenado de LiquidAI/LFM3-1.7B, desarrollado por el usuario independiente wongchaerim. El objetivo declarado es mejorar el razonamiento matematico en formato conversacional, las preguntas de opcion multiple de tipo STEM, la filosofia y la logica formal, manteniendo al mismo tiempo un comportamiento conversacional normal. Se distribuye como un artefacto FP16 ya fusionado, con el adaptador LoRA original incluido en el subdirectorio `adapter/` para reproducibilidad.

El modelo hereda la arquitectura LFM3 de Liquid AI, una familia disenada para despliegue en el borde (edge) con atencion de tipo "liquid" y codigo personalizado que requiere `trust_remote_code=True`. Con aproximadamente 1.700 millones de parametros, el modelo esta pensado para entornos con recursos limitados, y este ajuste concreto anade capacidades de razonamiento matematico y logico sin aumentar el numero de parametros.

La relevancia de esta ficha radica en que documenta un caso de ajuste fino pequeno (3.951 filas de entrenamiento) con ganancias medidas y verificables en benchmarks concretos, asi como sus limitaciones explicitas: MATH-500 no mejora y el MMLU de matematicas de secundaria empeora ligeramente respecto a la base. Es un ejemplo util para evaluar el coste/beneficio de un LoRA de dominio sobre un modelo pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer con atencion de tipo liquid, codigo personalizado) |
| Parametros totales | aproximadamente 1.700 millones (1.7B, segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el artefacto oficial se distribuye en FP16 |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0), con umbral de uso comercial |
| Formato de pesos | safetensors (modelo fusionado) + adaptador LoRA en safetensors (`adapter/`) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, un checkpoint post-entrenado de la familia LFM3 de Liquid AI, que emplea una arquitectura con atencion de tipo liquid y requiere codigo personalizado de Transformers (`trust_remote_code=True`). El ajuste fino se realizo mediante supervisión (SFT) con LoRA de rango 24 y alpha 48, dropout 0.05, sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj`, `out_proj`, `w1`, `w2` y `w3`. El adaptador se fusiono posteriormente en los pesos principales, de modo que el artefacto de nivel superior ya contiene el modelo ajustado.

El conjunto de entrenamiento consta de 3.951 filas con la siguiente composicion: matematicas 1.783, STEM 984, filosofia 800 y habla/instruccion general 384. El entrenamiento se ejecuto en precision FP16 sobre una NVIDIA T4. El autor declara comprobaciones de solapamiento exacto y por subcadena contra los conjuntos de test evaluados, con cero filas contaminadas tras el filtrado, aunque advierte que esto no garantiza una descontaminacion semantica completa. No se menciona uso de RLHF ni DPO; el metodo es exclusivamente SFT con LoRA.

## Capacidades

- Generacion de texto conversacional en ingles, con modo directo y modo de razonamiento oculto (etiquetas think) activable mediante `enable_thinking` en la plantilla de chat.
- Razonamiento matematico en formato conversacional: mejoras notables en GSM8K chat y MMLU math chat.
- Resolucion de preguntas de opcion multiple de tipo STEM.
- Razonamiento filosofico y logica formal, con mejora en MMLU philosophy/logic chat.
- Comportamiento general de opcion multiple (mejora de 12,7 pp en el conjunto ponderado general).
- Preservacion del habla normal: el autor reporta respuestas coherentes y no vacias en 6/6 prompts ordinarios, sin fuga visible de etiquetas think y con terminacion limpia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision y audio: no disponibles.

## Casos de uso

- Tutoria de matematicas en ingles para niveles de secundaria y bachillerato: el modelo puede resolver problemas paso a paso en formato conversacional, aprovechando la mejora de GSM8K chat (55,3% frente a 25,8% de la base en el subconjunto determinista de 264 ejemplos).
- Generacion de preguntas de opcion multiple STEM para plataformas educativas: la mejora de 27,3 pp en el conjunto ponderado STEM lo hace adecuado para crear y validar items de examen de fisica, quimica o biologia basica.
- Asistente de logica formal y filosofia introductoria: puede explicar falacias, distinguir argumentos validos de invalidos y comentar textos filosoficos, con una mejora de 12,8 pp en MMLU philosophy/logic chat.
- Prototipado en dispositivos de borde: al tratarse de un modelo de 1,7B en FP16 (repo de 3,6 GB), es viable desplegarlo en GPUs de consumo o entornos con VRAM limitada para demos y pruebas de concepto.
- Evaluacion comparativa de tecnicas de ajuste fino: el adaptador LoRA incluido y las hashes SHA256 publicadas permiten reproducir el experimento y comparar el efecto de un SFT de dominio sobre un modelo pequeno.
- Chatbot de soporte tecnico en ingles con matices cuantitativos: la mejora en opcion multiple general (66,9% frente a 54,3%) sugiere mejor manejo de preguntas con respuestas cerradas, util en bases de conocimiento tecnicas.
- Filtrado y clasificacion de contenido educativo: puede usarse para etiquetar o validar preguntas de matematicas y STEM en pipelines de curacion de datasets, aunque con supervision humana por el riesgo de error aritmetico.

## Benchmarks y rendimiento

Resultados reportados por el autor, validados con `lm-evaluation-harness` frente al checkpoint base sin modificar. Los porcentajes son exactitud salvo donde se indica.

| Benchmark | Base | Este modelo | Delta |
|---|---:|---:|---:|
| GSM8K chat, subconjunto determinista de 264 ejemplos | 25,8% | 55,3% | +29,5 pp |
| GSM8K completo, finalizacion cruda, 1.319 ejemplos | 58,0% | 59,8% | +1,8 pp |
| MMLU math chat, ponderado | 20,5% | 46,2% | +25,8 pp |
| MMLU philosophy/logic chat, ponderado | 38,7% | 51,5% | +12,8 pp |
| STEM opcion multiple, ponderado | 34,4% | 61,7% | +27,3 pp |
| Opcion multiple general, ponderado | 54,3% | 66,9% | +12,7 pp |
| WikiText-2 perplejidad por palabra (menor es mejor) | 21,40 | 19,10 | -2,31 |
| MATH-500, subconjunto determinista de 63 ejemplos | 38,1% | 36,5% | -1,6 pp |

Notas del autor: el MMLU objetivo en crudo mejoro modestamente (44,2% a 45,0%). Las ganancias mas claras se dan en matematicas nativas de chat, STEM de opcion multiple, filosofia/logica de chat y comportamiento general de opcion multiple. El MMLU de matematicas de secundaria en crudo empeoro (32,6% frente a 36,3% de la base).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: el repo ocupa 3,6 GB, por lo que se necesita aproximadamente 4 GB de VRAM para los pesos, mas memoria para el contexto y el estado de atencion; una estimacion practica es de 5-6 GB en FP16.
- GPU recomendadas: NVIDIA T4 (usada para el entrenamiento y validacion), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100. Cualquier GPU con al menos 6 GB de VRAM deberia poder ejecutarlo en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en FP16; con cuantizacion a 8 o 4 bits cabria en GPUs de 3-4 GB, aunque el autor no publica artefactos GGUF y la cuantizacion de la arquitectura liquid con codigo personalizado no esta documentada en la informacion disponible.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (validado con `transformers==5.20.2`). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada; la dependencia de codigo personalizado hace probable que estos motores requieran adaptaciones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B-math-stem-philosophy (este modelo) | ~1,7B | no disponible | LFM Open License v1.0 | Ajuste fino de dominio sobre LFM3-1.7B; solo ingles; FP16 |
| LiquidAI/LFM3-1.7B (base) | ~1,7B | no disponible | LFM Open License v1.0 | Checkpoint post-entrenado; referencia directa de comparacion en todos los benchmarks |
| Qwen2.5-Math-1.5B | ~1,5B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Especializado en matematicas; contexto largo y licencia permisiva, pero sin capacidades de filosofia/logica declaradas |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | 32.768 tokens (segun documentacion publica) | MIT | Destilado de razonamiento; incluye modo de pensamiento; no comparable directamente en filosofia |

La comparativa con Qwen2.5-Math-1.5B y DeepSeek-R1-Distill-Qwen-1.5B se ofrece como referencia de categoria (modelos pequenos especializados en razonamiento), pero no se dispone de resultados de benchmarks cruzados en la informacion proporcionada, por lo que no se pueden establecer comparaciones numericas directas.

## Limitaciones y advertencias

- MATH-500 no mejora: 36,5% frente a 38,1% de la base en el subconjunto determinista de 63 ejemplos.
- El MMLU de matematicas de secundaria en crudo empeora (32,6% frente a 36,3% de la base).
- La exactitud flexible en GSM8K chat es inferior a la del candidato experimental round7, aunque round8 se selecciono por mejor formato estricto, equilibrio MMLU/filosofia y habla normal.
- Se usaron particiones de entrenamiento publicas de estilo benchmark; el filtrado por solapamiento exacto y por subcadena no garantiza una descontaminacion semantica completa.
- Modelo pequeno de 1,7B: puede alucinar, cometer errores aritmeticos y producir distinciones filosoficas incorrectas.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El artefacto fusionado esta en FP16 porque se entreno y valido en una NVIDIA T4; no se ofrecen variantes cuantizadas oficiales.
- Requiere `trust_remote_code=True` y una version reciente de Transformers compatible con el codigo personalizado de LFM3 (validado con 5.20.2), lo que limita la portabilidad a otros motores de inferencia.
- Licencia LFM Open License v1.0 con umbral de uso comercial: es necesario revisar `LICENSE` y `NOTICE.md` antes de cualquier uso comercial.
- El ajuste es independiente y no esta afiliado ni respaldado por Liquid AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wongchaerim/LFM3-1.7B-math-stem-philosophy
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: disponible en el archivo `LICENSE` del repositorio
- Atribucion: disponible en el archivo `NOTICE.md` del repositorio
- Adaptador LoRA: subdirectorio `adapter/` del repositorio
- Imagen de benchmarks: `assets/lfm3_round8_benchmarks.png` en el repositorio
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
