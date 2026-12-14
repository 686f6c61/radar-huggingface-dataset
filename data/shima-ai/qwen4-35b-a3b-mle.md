# shima-ai/Qwen4-35B-A3B-MLE

## Resumen

Qwen4-35B-A3B-MLE es un checkpoint especializado en ingenieria de machine learning (MLE) derivado de Qwen4-35B-A3B, un modelo MoE multimodal desarrollado por el equipo Qwen de Alibaba. Lo publica el usuario independiente shima-ai como un merge BF16 completo: el adaptador LoRA de la familia MLE (v3) se ha fusionado de forma exacta en las 40 proyecciones de atencion de las 10 capas de atencion completa del modelo base, dejando intactos los pesos de los expertos MoE y los pesos de vision.

El modelo resuelve un problema concreto: mejorar el rendimiento en tareas de ciencia de datos y competicion (Kaggle, scripts de NumPy, Pandas, PyTorch, SciPy, Scikit-learn) sin degradar el razonamiento matematico general del modelo base. Segun la model card, consigue +11,1 puntos en DS-1000 y multiplica por 4,4 la velocidad de ejecucion en su corpus de test MLE, manteniendo el rendimiento en AIME 2025 y GSM8K.

Es relevante porque demuestra que un ajuste LoRA de solo 1,72 M de parametros entrenables (0,014 % del total), realizado sobre una unica GPU de consumo de 16 GB (RTX 5060 Ti) con Unsloth, puede producir mejoras sustanciales en un dominio tecnico dentro de un MoE de 35B. La nomenclatura del repositorio indica 35B-A3B (35B totales, 3B activos), aunque los metadatos del Hub reportan 56.823.261.843 parametros en los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con 10 capas de atencion completa sobre 40 tensores de proyeccion; vision integrada |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la nomenclatura del modelo indica 35B |
| Parametros activos | 3B (segun denominacion A3B); no disponible el desglose oficial |
| Longitud de contexto | no disponible en la informacion proporcionada (evaluaciones realizadas con presupuestos de hasta 64K tokens) |
| Tipos de cuantizacion | BF16 (este repo); GGUF Unsloth Dynamic 2.0; GGUF GSQ-RCO; IQ2_S usado como objetivo de despliegue en benchmarks; Q8_0 en evaluaciones |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (BF16, repo de 113,7 GB); GGUF en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y capacidad multimodal image-text-to-text. La especializacion MLE se aplico como un adaptador LoRA de solo atencion sobre `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 10 capas de atencion completa (40 tensores), con rango r=8, alpha=16 (escala 2,0), learning rate 4e-5, 200 pasos y max_seq_len de 2048. El adaptador entreno 1,72 M de parametros (0,014 % del total) y la perdida de validacion bajo de 2,3925 a 0,9430. El merge se hizo como delta BF16 exacto (W_merged = W_base + (alpha / r) * (B @ A)) sobre los shards model-00031 a model-00033, sin tocar los pesos de los expertos MoE ni los de vision.

El dataset de entrenamiento consta de 4.501 ejemplos SFT de MLE curados y verificados para licencias permisivas y contaminacion: 2.001 ejemplos de knowledge distillation verificados en sandbox, 2.000 ejemplos de codigo estrictamente limpios y 500 bundles de ablacion/razonamiento de competiciones Kaggle ganadoras (Grandmaster). El entrenamiento se realizo con Unsloth sobre una RTX 5060 Ti de 16 GB, aprovechando el fine-tuning LoRA directo a GGUF. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (Reasoning ON en las evaluaciones), con etiquetas think.
- Generacion de codigo de ciencia de datos: scripts de NumPy, Pandas, PyTorch, SciPy y Scikit-learn, con especial rendimiento en DS-1000.
- Razonamiento matematico: AIME 2024/2025 y GSM8K evaluados; el modelo base mantiene niveles altos (90 % en AIME 2025, 98 % en GSM8K).
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text), aunque los pesos de vision no se han modificado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo reasoning esta activo.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Especializacion en MLE: resolucion de problemas de Kaggle, ablaciones y analisis de datos.

## Casos de uso

- Generacion de scripts de analisis de datos: el modelo produce codigo ejecutable de Pandas y NumPy para pipelines de limpieza y feature engineering, con un 100 % de acierto en DS-1000 para NumPy y PyTorch.
- Automatizacion de competiciones Kaggle: genera y evalua variantes de modelos y ablaciones a partir de bundles de razonamiento de soluciones ganadoras, reduciendo el tiempo de iteracion.
- Asistente de notebooks en produccion: integrado en entornos Jupyter para autocompletar celdas de codigo cientifico con validacion AST (87,66 % de validez sintactica en su corpus de test).
- Migracion entre librerias cientificas: traduccion de codigo entre NumPy, SciPy y PyTorch, aprovechando el conocimiento especifico del dominio.
- Razonamiento matematico asistido: resolucion de problemas de competicion (AIME, GSM8K) con modo reasoning activado y presupuestos de hasta 64K tokens.
- Analisis multimodal de documentacion tecnica: al conservar los pesos de vision del modelo base, puede procesar capturas de notebooks o diagramas junto con texto.
- Despliegue en hardware limitado: la variante IQ2_S permite ejecutar el modelo con latencia de 13 s por evaluacion en el corpus MLE, adecuada para entornos con VRAM reducida.

## Benchmarks y rendimiento

Resultados publicados en la model card (16K sin podar, Reasoning ON, 3 semillas 42/1337/2026, temperatura 0,6, top_p 0,95, max_tokens 16384, objetivo de despliegue IQ2_S):

| Modelo | DS-1000 Pass@1 | corpus_test Exec Pass | corpus_test AST Valid | Latencia media (corpus_test) |
|---|---:|---:|---:|---:|
| Qwen4-35B-A3B Base (IQ2_S) | 75,55 % ± 5,66 % | 11,11 % ± 3,02 % | 62,96 % | 57,8 s/eval |
| Qwen4-35B-A3B-MLE v3 (IQ2_S) | 86,67 % ± 2,72 % | 28,40 % ± 3,49 % | 87,66 % | 13,0 s/eval (4,4x mas rapido) |

Desglose DS-1000 por libreria (v3): NumPy 100,0 %, PyTorch 100,0 %, Scikit-learn 88,9 %, Pandas 72,2 %, SciPy 72,2 %.

Retencion de matematicas y razonamiento (Reasoning ON, temperatura 0,6, top_p 0,95, seed 42):

| Benchmark | Precision de evaluacion | Base | MLE v3 | Delta |
|---|---|---:|---:|---:|
| AIME 2025 (n=30, 64K) | Q8_0 | 90,00 % (27/30) | 90,00 % (27/30) | 0,00 pp |
| AIME 2024 (n=30, 64K) | Q8_0 | 96,67 % (29/30) | 86,67 % (26/30) | -10,00 pp |
| GSM8K (n=50) | IQ2_S | 98,00 % (49/50) | 98,00 % (49/50) | 0,00 pp (12 % menos tokens) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB de pesos, por lo que requiere multiples GPU (2x H100 80 GB o 4x A100 80 GB) o descarga por capas.
- Cuantizaciones GGUF disponibles (Unsloth Dynamic 2.0, GSQ-RCO, IQ2_S) que reducen el requisito de VRAM de forma significativa; la variante IQ2_S es el objetivo de despliegue declarado para benchmarks.
- GPU recomendadas: H100, A100 80 GB para BF16; RTX 4090 (24 GB) o RTX 5090 para cuantizaciones agresivas; el entrenamiento se realizo en una RTX 5060 Ti de 16 GB con Unsloth.
- Cabe en GPU de consumo con cuantizacion IQ2_S o similar, aunque con degradacion de calidad respecto a BF16.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama para GGUF, vLLM y TGI para safetensors; endpoints_compatible segun los tags del Hub.
- Latencia y throughput: 13,0 s por evaluacion en corpus_test con IQ2_S frente a 57,8 s del base (4,4x mas rapido); no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DS-1000 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLE | 35B (3B activos) | no disponible | 86,67 % | apache-2.0 | Hugging Face (BF16, GGUF, LoRA) |
| Qwen4-35B-A3B Base | 35B (3B activos) | no disponible | 75,55 % | apache-2.0 | Hugging Face |
| Alternativas MLE de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos especializados en MLE en la informacion proporcionada para una comparacion directa.

## Limitaciones y advertencias

- El ajuste LoRA se aplico unicamente sobre las proyecciones de atencion; los expertos MoE y los pesos de vision no se han modificado, por lo que la especializacion MLE no afecta a las rutas de vision.
- Caida de 10 puntos porcentuales en AIME 2024 respecto al base (86,67 % frente a 96,67 %), lo que indica cierta degradacion del razonamiento matematico de competicion.
- Rendimiento irregular entre librerias: Pandas y SciPy se quedan en 72,2 % en DS-1000, frente al 100 % de NumPy y PyTorch.
- Solo soporta ingles segun la model card; no se declaran capacidades multilingues.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en tareas de codigo donde el modelo puede producir APIs inexistentes; se recomienda validacion en sandbox.
- La licencia apache-2.0 permite uso comercial, pero el autor declara que los datos de entrenamiento se filtraron a licencias permisivas; no se aporta auditoria independiente.
- El checkpoint se publico el 13 de diciembre de 2026 y no tiene descargas ni likes, por lo que carece de validacion comunitaria.
- La longitud de contexto no se especifica en la model card; las evaluaciones usan presupuestos de hasta 64K tokens, pero no se confirma el maximo soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-LoRA
- GGUF Unsloth Dynamic 2.0: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GGUF
- GGUF GSQ-RCO: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GSQ-RCO
- Coleccion de la familia: https://huggingface.co/collections/shima-ai/qwen4-35b-a3b-mle-specialist-6b1ed3fce518af92e688a1ff
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
