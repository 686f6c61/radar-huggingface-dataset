# zymatrix/Sharpen-OPSD-Wenbin-Checkpoints

## Resumen

Sharpen-OPSD-Wenbin-Checkpoints es una coleccion de checkpoints nativos de Transformers resultantes de los experimentos Sharpen-OPSD completados sobre el modelo Wenbin, un procedimiento de destilacion o auto-destilacion (OPSD, presumiblemente on-policy self-distillation) aplicado sobre la familia Qwen3-Base. El autor, zymatrix, publica los pesos organizados por grupo de experimento, run ID y paso del optimizador, lo que lo convierte en un artefacto de investigacion mas que en un modelo listo para produccion.

El modelo base es Qwen3 en dos variantes: Qwen3-1.7B-Base y Qwen3-4B-Base, empleadas como estudiantes y, en algunos runs, como profesores cruzados (por ejemplo, estudiante de 1.7B con profesor de 4B). Los experimentos exploran escalado del profesor, numero de prompts de entrenamiento (1.000 frente a 2.000), seleccion A2 y distintas semillas, con parametros como alpha=4.

Su relevancia es metodologica: permite reproducir y auditar los resultados de Sharpen-OPSD sobre modelos pequenos de la familia Qwen3, con manifiestos SHA-256 por fichero. El repositorio ocupa 286,1 GB, lo que refleja la acumulacion de multiples checkpoints completos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-Base) |
| Parametros totales | 1,7B (Qwen3-1.7B-Base) y 4B (Qwen3-4B-Base) segun el checkpoint |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nativos de Transformers, con tokenizer incluido) |

## Arquitectura y entrenamiento

Los checkpoints derivan de la arquitectura Qwen3-Base, un transformer decoder-only con atencion por grupos y RoPE, en tamanos de 1,7B y 4B parametros. El procedimiento Sharpen-OPSD se aplica como fase de ajuste posterior sobre esos pesos base; la model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens consumidos.

Los runs documentados cubren varias configuraciones: `qwen3_4b_analysis` con estudiante 4B y N=8, con 1.000 y 2.000 prompts de entrenamiento, y runs de seleccion A2 con dos semillas; `qwen3_1p7b_teacher_scaling` con estudiante 1.7B y profesor 1.7B o 4B con alpha=4; y un smoke run de una sola actualizacion con profesor cruzado. Cada carpeta `student_stepNNN` incluye pesos safetensors originales, tokenizer y un `checkpoint_manifest.json` con tamano y SHA-256 de cada fichero. No se documentan tecnicas como RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva heredada de Qwen3-Base.
- Razonamiento y codigo en la medida en que lo soporte el modelo base Qwen3-Base (no se documentan evaluaciones especificas).
- Soporte multilingue presumiblemente heredado de Qwen3, aunque no se declara en la model card.
- Capacidad de servir como estudiante o profesor en pipelines de destilacion OPSD.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito en estos checkpoints.

## Casos de uso

- Reproduccion de experimentos OPSD: cargar cada carpeta `student_stepNNN` como subfolder de Transformers para replicar las curvas de entrenamiento de Sharpen-OPSD sobre Qwen3-1.7B y 4B.
- Auditoria de integridad de pesos: usar `checkpoint_manifest.json` con los SHA-256 para verificar que los safetensors descargados coinciden con los publicados antes de ejecutar inferencia.
- Estudio de escalado profesor-estudiante: comparar los runs `e15_s1p7b_t1p7b_a4` y `e15_s1p7b_t4b_a4` para analizar el efecto de usar un profesor de 4B frente a uno de 1.7B con alpha=4.
- Analisis de sensibilidad a datos: contrastar `e13_p1000` y `e13_p2000` para medir el impacto de duplicar el numero de prompts de entrenamiento en el estudiante de 4B.
- Validacion de seleccion A2: comparar `e4_a2_s1` y `e4_a2_s2` para evaluar la varianza entre semillas del criterio de seleccion.
- Smoke testing de infraestructura: emplear `stage4_s1p7b_t4b_1update` como caso minimo de una actualizacion para validar pipelines de carga y evaluacion antes de lanzar runs completos.
- Fine-tuning posterior: partir de un checkpoint intermedio como inicializacion para tareas especificas sobre Qwen3-Base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,5 GB en fp16 para el estudiante de 1,7B y unos 8 GB en fp16 para el de 4B, mas overhead de activaciones y KV cache (estimacion a partir del numero de parametros; no confirmada por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion por lotes; RTX 4090 o RTX 3090 suficientes para inferencia en fp16 de ambos tamanos.
- Cabe en GPU de consumo: si, tanto el 1,7B como el 4B en fp16 en tarjetas de 8 GB o mas; con cuantizacion a 4 bits (no publicada, pero aplicable a posteriori) cabria en GPUs de 6 GB.
- Opciones de despliegue: Transformers (cargando la carpeta del checkpoint como subfolder), vLLM y TGI para servir los pesos safetensors; llama.cpp u Ollama requeririan conversion previa a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sharpen-OPSD Wenbin (Qwen3-1.7B-Base) | 1,7B | no disponible | sin benchmarks publicados | Apache 2.0 | HF, coleccion de checkpoints |
| Sharpen-OPSD Wenbin (Qwen3-4B-Base) | 4B | no disponible | sin benchmarks publicados | Apache 2.0 | HF, coleccion de checkpoints |
| Qwen3-1.7B-Base | 1,7B | no disponible en esta ficha | benchmarks publicados por Qwen | Apache 2.0 | HF oficial |
| Qwen3-4B-Base | 4B | no disponible en esta ficha | benchmarks publicados por Qwen | Apache 2.0 | HF oficial |

## Limitaciones y advertencias

- Son checkpoints de investigacion intermedios por paso de optimizador, no modelos finales ajustados para instrucciones; el comportamiento en tareas de usuario puede ser deficiente.
- No se declaran idiomas soportados ni evaluaciones de sesgo o alucinacion.
- El repositorio ocupa 286,1 GB por la acumulacion de multiples runs; descargar el conjunto completo es costoso en almacenamiento y ancho de banda.
- La licencia Apache 2.0 permite uso comercial, pero los checkpoints derivan de Qwen3-Base y conviene revisar las condiciones del modelo base.
- No hay garantia de que los runs `smoke` o de una sola actualizacion sean utiles mas alla de validar infraestructura.
- La model card no documenta hiperparametros completos ni datos de entrenamiento, lo que limita la reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/zymatrix/Sharpen-OPSD-Wenbin-Checkpoints
- Modelo base Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
