# shima-ai/Qwen4-35B-A3B-MLE-GGUF

## Resumen

Qwen4-35B-A3B-MLE-GGUF es la distribucion en formato GGUF de Qwen4-35B-A3B-MLE, un modelo de la familia Qwen4 en configuracion MoE (35B parametros totales, 3B activos, segun la nomenclatura del ID) especializado mediante un LoRA de atencion sobre el modelo base. El autor del repositorio es shima-ai, que publica las cuantizaciones Unsloth Dynamic 2.0 del modelo fusionado, con cuatro variantes (`UD-IQ2_S`, `UD-IQ3_XXS`, `UD-IQ4_XS` y `UD-Q4_K_M`) orientadas a GPUs de 16 GB y 24 GB.

El valor diferencial del modelo es el ajuste MLE (LoRA de rango 8 que modifica unicamente 40 tensores de proyeccion de atencion completa: `q_proj`, `k_proj`, `v_proj` y `o_proj` en las capas 3, 7, ..., 39), que mejora el rendimiento en tareas de codigo cientifico y reduce el numero de tokens generados, manteniendo casi intactas las capacidades de razonamiento matematico del modelo base. El repositorio tiene 88,0 GB y 4.770 descargas en el momento de la consulta.

Es relevante porque demuestra una tecnica de ajuste quirurgico (merge sin perdida limitado a tensores de atencion) sobre un MoE cuantizado, con evaluaciones reproducibles en DS-1000, AIME y GSM8K, y porque ofrece variantes que caben en GPUs de consumo de 16 GB y 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura del ID: 35B totales, 3B activos); 40 tensores de atencion completa en capas 3, 7, ..., 39 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el ID indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del ID) |
| Longitud de contexto | No disponible (las evaluaciones usan presupuestos de 16K, 32K y 64K tokens) |
| Tipos de cuantizacion | Unsloth Dynamic 2.0: `UD-IQ2_S`, `UD-IQ3_XXS`, `UD-IQ4_XS`, `UD-Q4_K_M` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen4-35B-A3B-GGUF` y aplica un LoRA MLE de rango 8 (`r=8`) entrenado directamente sobre GGUF empaquetado (`gguf_packed=True`) con Unsloth. El merge es "lossless attention-only": solo se fusionan en FP32→BF16 los 40 tensores de proyeccion de atencion completa (`q_proj`, `k_proj`, `v_proj`, `o_proj` en las capas 3, 7, ..., 39); el resto de tensores, incluidos todos los expertos MoE y los bloques de cuantizacion Dynamic 2.0, se conservan byte a byte sin tocar. El adaptador LoRA companion ocupa 3,3 MiB en GGUF y 6,9 MB en PEFT.

El entrenamiento se centra en tareas de codigo cientifico (dominios NumPy, Pandas, PyTorch, SciPy y Scikit-Learn, segun las evaluaciones), con una suite held-out aislada por grupos (`corpus_test`, 27 tareas en 9 dominios). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el merge selectivo de solo los tensores de atencion, que permite mejorar el dominio objetivo sin degradar los expertos MoE ni la cuantizacion subyacente.

## Capacidades

- Generacion de texto conversacional en ingles (`conversational` en los tags).
- Razonamiento matematico con modo de razonamiento activable (Reasoning ON), evaluado en AIME 2024, AIME 2025, AIME 2026 y GSM8K.
- Generacion de codigo cientifico en Python para NumPy, Pandas, PyTorch, SciPy y Scikit-Learn (evaluado en DS-1000).
- Capacidad de razonamiento multi-paso con presupuestos de hasta 64K tokens.
- Compatible con endpoints (`endpoints_compatible` en los tags).
- Soporte de cuantizacion con `imatrix` (importancia matricial) para preservar calidad en cuantizaciones bajas.
- No se mencionan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Generacion de codigo cientifico en Python: el modelo alcanza un 86,67% de Execution Pass@1 en DS-1000 (frente al 75,55% del base `IQ2_S`), lo que lo hace adecuado para asistir en scripts de analisis de datos con NumPy, Pandas, PyTorch, SciPy y Scikit-Learn en entornos de ciencia de datos y notebooks tipo Kaggle (tag `kaggle`).
- Asistente de analisis de datos en GPU de consumo: la variante `UD-IQ2_S` esta pensada para GPUs de 16 GB con contexto largo, permitiendo desplegar un MoE de 35B en hardware asequible para tareas de generacion de codigo y analisis exploratorio.
- Automatizacion de pipelines de ciencia de datos: la reduccion de tokens generados (2.317 de media frente a 8.394 del base en la suite MLE `corpus_test`) y la mejora de velocidad de evaluacion (13,0s frente a 57,8s, 4,4x mas rapido) lo hacen adecuado para entornos donde el coste por consulta y la latencia importan.
- Razonamiento matematico asistido: mantiene el 98,00% en GSM8K y el 90,00% en AIME 2025 respecto al base, por lo que sirve para resolver problemas matematicos con modo de razonamiento activado en presupuestos de hasta 64K tokens.
- Despliegue local con llama.cpp u Ollama: al distribuirse en GGUF con cuantizaciones Dynamic 2.0, puede ejecutarse en estaciones de trabajo sin infraestructura de servidor dedicada, integrandose en flujos de desarrollo locales.
- Evaluacion comparativa de tecnicas de ajuste: el repositorio incluye evaluaciones reproducibles con 3 semillas (42, 1337, 2026) y suites aisladas, util como referencia para investigadores que estudian merges selectivos de LoRA sobre modelos MoE cuantizados.
- Servicio de generacion de texto via endpoints compatibles: el tag `endpoints_compatible` indica que puede exponerse a traves de APIs compatibles con el ecosistema de inferencia estandar.

## Benchmarks y rendimiento

### DS-1000 (30 tareas estratificadas x 3 semillas = 90 evaluaciones por modelo, presupuesto 16K, Reasoning ON)

| Modelo | Execution Pass@1 | NumPy | Pandas | PyTorch | SciPy | Scikit-Learn |
|---|---:|---:|---:|---:|---:|---:|
| Base (`IQ2_S`) | 75,55% ± 5,66% (68/90) | 77,8% | 72,2% | 88,9% | 55,6% | 83,3% |
| Qwen4-35B-A3B-MLE (v3) | 86,67% ± 2,72% (78/90) | 100,0% | 72,2% | 100,0% | 72,2% | 88,9% |

### Suite MLE held-out `corpus_test` (27 tareas / 9 dominios x 3 semillas = 81 evaluaciones por modelo)

| Modelo | Sandbox Passed | AST Valid | Leakage-Free | Avg Tokens | Avg Eval Time |
|---|---:|---:|---:|---:|---:|
| Base (`IQ2_S`) | 11,11% ± 3,02% (9/81) | 79,01% | 96,30% | 8.394 | 57,8s |
| Qwen4-35B-A3B-MLE (v3) | 28,40% ± 3,49% (23/81) | 87,66% | 98,77% | 2.317 | 13,0s (4,4x mas rapido) |

### Retencion matematica (32K, Reasoning ON, `IQ2_S`, temperature=0,6, top_p=0,95, seed=42)

| Modelo (`IQ2_S`) | AIME 2024 (n=30) | Truncamientos AIME 32K | GSM8K (n=50) | GSM8K Avg Tokens |
|---|---:|---:|---:|---:|
| Qwen4-35B-A3B Base | 90,00% (27/30) | 3 | 98,00% (49/50) | 228,1 |
| Qwen4-35B-A3B-MLE v2 (code-only) | 63,33% (19/30) | 10 | 96,00% (48/50) | 223,4 |
| Qwen4-35B-A3B-MLE v3 | 76,67% (23/30) | 6 | 98,00% (49/50) | 199,9 |

### Retencion matematica (Reasoning ON, AIME a Q8_0 con 64K, GSM8K a IQ2_S)

| Benchmark | Precision | Base | MLE v3 | Delta |
|---|---|---:|---:|---:|
| AIME 2026 (n=30, 64K) | `Q8_0` | 100,00% (30/30) | 80,00% (24/30) | -20,00 pp (23/25 = 92% no truncados) |
| AIME 2025 (n=30, 64K) | `Q8_0` | 90,00% (27/30) | 90,00% (27/30) | 0,00 pp |
| AIME 2024 (n=30, 64K) | `Q8_0` | 96,67% (29/30) | 86,67% (26/30) | -10,00 pp |
| GSM8K (n=50) | `IQ2_S` | 98,00% (49/50) | 98,00% (49/50) | 0,00 pp (12% menos tokens) |

## Requisitos de hardware

- VRAM estimada segun la variante publicada: `UD-IQ2_S` para GPU de 16 GB (inferencia all-GPU con contexto largo); `UD-IQ3_XXS` para GPU de 16 GB (punto dulce de calidad); `UD-IQ4_XS` para GPU de 24 GB con contexto largo; `UD-Q4_K_M` para GPU de 24 GB (calidad estandar).
- GPUs recomendadas: RTX 4090 (24 GB) para `UD-IQ4_XS` y `UD-Q4_K_M`; GPUs de 16 GB (por ejemplo RTX 4080 o similares) para `UD-IQ2_S` y `UD-IQ3_XXS`.
- Cabe en GPU de consumo: si, en GPUs de 16 GB y 24 GB segun la variante elegida.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama y servidores compatibles con endpoints (`endpoints_compatible`). El autor menciona Unsloth para el entrenamiento y la cuantizacion.
- Latencia y throughput: no se publican cifras de throughput de inferencia; en la suite MLE `corpus_test`, el tiempo medio de evaluacion fue de 13,0s frente a 57,8s del base (4,4x mas rapido), con una media de 2.317 tokens generados frente a 8.394 del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DS-1000 Pass@1 | GSM8K | AIME 2025 | Licencia |
|---|---|---:|---:|---:|---:|---|
| Qwen4-35B-A3B Base (`IQ2_S`) | 35B-A3B (nomenclatura) | No disponible | 75,55% | 98,00% | 90,00% | No disponible |
| Qwen4-35B-A3B-MLE v2 (code-only) | 35B-A3B (nomenclatura) | No disponible | No disponible | 96,00% | No disponible | No disponible |
| Qwen4-35B-A3B-MLE v3 (este) | 35B-A3B (nomenclatura) | No disponible | 86,67% | 98,00% | 90,00% | No disponible |

No se dispone de datos de modelos externos a la familia Qwen4-35B-A3B en la informacion proporcionada para establecer una comparativa con alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el modelo mantiene comportamiento de generacion de codigo y matematicas, con riesgo inherente en tareas generativas.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles (`en`); no se especifica la longitud de contexto oficial, aunque las evaluaciones usan hasta 64K tokens.
- Restricciones de licencia: la licencia no esta disponible en los metadatos, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- Caveats para produccion: el ajuste MLE reduce el rendimiento en AIME 2024 (-10,00 pp) y AIME 2026 (-20,00 pp) respecto al base en configuracion `Q8_0` a 64K, con truncamientos en algunos problemas; en AIME 2024 a 32K con `IQ2_S` el resultado es 76,67% frente al 90,00% del base. La mejora se concentra en codigo cientifico (DS-1000 y suite MLE), no en razonamiento matematico general.
- El repositorio tiene 0 likes y 4.770 descargas; el autor no detalla la procedencia del dataset de entrenamiento del LoRA ni el numero de tokens empleados.
- El tamano del repo (88,0 GB) implica descargas grandes si se quieren todas las variantes; conviene descargar solo la carpeta de la cuantizacion necesaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GGUF
- Modelo base fusionado: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE
- Adaptador LoRA companion: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-LoRA
- GGUFs GSQ-RCO: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GSQ-RCO
- GGUFs upstream de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Dataset DS-1000: https://huggingface.co/datasets/xlangai/DS-1000
