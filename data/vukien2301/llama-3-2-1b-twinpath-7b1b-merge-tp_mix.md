# vukien2301/Llama-3.2-1B-twinpath-7b1b-merge-tp_mix

## Resumen

Llama-3.2-1B-twinpath-7b1b-merge-tp_mix es un checkpoint experimental de destilacion de conocimiento cruzada entre tokenizadores (cross-tokenizer knowledge distillation) sobre la base de Llama-3.2-1B. Lo publica el usuario vukien2301 en Hugging Face como parte de una ejecucion denominada TwinPath, en la que un profesor Qwen2.5-7B-Instruct (revision a09a35458c70) transfiere conocimiento a un estudiante Llama-3.2-1B previamente ajustado con SFT (vukien2301/llama-3.2-1b-deita-sft-student, revision 5900e0a4fa80). El checkpoint concreto corresponde a la mezcla de pesos `tp_mix` del run `7b1b-merge`, con semilla 0.

El modelo resuelve un problema tecnico concreto: alinear las distribuciones de un profesor de 7B con un estudiante de 1B cuyos tokenizadores son distintos (Qwen2.5 frente a Llama 3.2), combinando rutas de destilacion por pares y por tokens. La mezcla final suma al estudiante SFT los deltas de `pair_student` (peso 0.5), `ctpd_nll` (peso 0.5), `tp_main` (peso 0.25) y `tp_kd` (peso 0.25), con pesos elegidos sobre preguntas de desarrollo. Es relevante como artefacto de investigacion reproducible para quienes estudian destilacion cross-tokenizer y optimizacion de preferencias, no como un modelo listo para produccion.

El checkpoint tiene 1.235.814.400 parametros en bfloat16, ocupa 2.5 GB en el repositorio y se distribuye en formato safetensors compatible con transformers. No hay datos publicados de benchmarks, licencia explicita ni lista de idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 1B) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sujeta a la licencia del estudiante SFT y de Meta Llama) |
| Formato de pesos | safetensors (bfloat16), con tokenizer incluido |
| Libreria | transformers |
| Pipeline | text-generation |
| Dataset citado | HuggingFaceH4/ultrafeedback_binarized |
| Modelo base | vukien2301/llama-3.2-1b-deita-sft-student |
| Profesor | Qwen/Qwen2.5-7B-Instruct (rev. a09a35458c70) |
| Run / semilla | 7b1b-merge / seed 0 |
| Tamano del repo | 2.5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B, un transformer decoder-only denso de 1.235.814.400 parametros. Sobre esa base se aplica un procedimiento TwinPath que combina dos rutas de transferencia desde Qwen2.5-7B-Instruct: una ruta por pares (`pair_student`, `ctpd_nll`) que aborda la discrepancia entre tokenizadores del profesor y del estudiante, y una ruta por tokens (`tp_main`, `tp_kd`) de destilacion clasica. El checkpoint publicado no es el resultado de un entrenamiento desde cero, sino una mezcla ponderada de deltas sobre el estudiante SFT `llama-3.2-1b-deita-sft-student`.

Los pesos de mezcla son `pair_student` x 0.5, `ctpd_nll` x 0.5, `tp_main` x 0.25 y `tp_kd` x 0.25, seleccionados sobre un conjunto de preguntas de desarrollo. El autor indica que el checkpoint se encuentra "antes del ranking de sus propias respuestas", es decir, antes de una etapa de optimizacion de preferencias sobre las salidas del propio modelo; los prompts de preferencia del pipeline provienen de HuggingFaceH4/ultrafeedback_binarized. La receta completa de la mezcla se almacena en el archivo `training.json` del repositorio. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO completas.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas heredados de Llama 3.2 (lista concreta no disponible).
- Razonamiento y respuesta a instrucciones, heredados del estudiante SFT y reforzados por la destilacion del profesor Qwen2.5-7B-Instruct.
- Destilacion cross-tokenizer: el checkpoint incorpora senales de un profesor con tokenizador distinto, lo que puede mejorar la alineacion de respuestas frente al estudiante SFT original.
- Soporte de `transformers` con carga directa en bfloat16 y tokenizer incluido.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en destilacion cross-tokenizer: el checkpoint sirve como punto de comparacion reproducible (run `7b1b-merge`, seed 0) para medir el efecto de las rutas `pair_student`, `ctpd_nll`, `tp_main` y `tp_kd` frente al estudiante SFT base, cargando los pesos en bfloat16 con transformers.
- Estudio de mezcla de pesos (weight merging): al publicarse la receta en `training.json`, se puede reproducir la combinacion de deltas y analizar la sensibilidad a los coeficientes 0.5/0.5/0.25/0.25 sobre preguntas de desarrollo.
- Experimentos de optimizacion de preferencias: el checkpoint se posiciona antes del ranking de respuestas propias, por lo que es un punto de partida adecuado para pipelines que usen HuggingFaceH4/ultrafeedback_binarized como fuente de prompts de preferencia.
- Evaluacion comparativa de modelos pequenos: con 1.235.814.400 parametros y 2.5 GB en bfloat16, cabe en una GPU consumer y permite ejecutar barridos de evaluacion de bajo coste frente a Llama-3.2-1B-Instruct o al estudiante SFT.
- Prototipado de asistentes conversacionales ligeros: el pipeline text-generation y la compatibilidad con TGI permiten desplegar el modelo en entornos de prueba para validar respuestas conversacionales antes de adoptar un modelo mayor.
- Analisis de transferencia de conocimiento 7B a 1B: util para estudiar cuanto del comportamiento de Qwen2.5-7B-Instruct se retiene en un estudiante Llama de 1B cuando los tokenizadores no coinciden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2.5 GB de pesos mas overhead de activaciones y KV cache; en la practica, entre 3 y 4 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1.3 a 1.6 GB; en 4 bits, alrededor de 0.8 a 1.0 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en datacenter, A100, H100 o L4 sobran para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (forma documentada por el autor), text-generation-inference (tag `endpoints_compatible`), y previsiblemente llama.cpp, Ollama o vLLM tras convertir los pesos a los formatos correspondientes (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-twinpath-7b1b-merge-tp_mix | 1.235.814.400 | no disponible | no disponible (sujeta a Llama) | Hugging Face, 0 descargas | Checkpoint experimental de destilacion cross-tokenizer |
| Llama-3.2-1B-Instruct | 1.235.814.400 | 128K (segun Meta) | Llama 3.2 Community License | Ampliamente disponible | Modelo oficial de Meta, con benchmarks publicados |
| vukien2301/llama-3.2-1b-deita-sft-student | 1.235.814.400 | no disponible | no disponible | Hugging Face | Estudiante SFT base sobre el que se aplica la mezcla TwinPath |
| Qwen2.5-7B-Instruct | 7.6B (aprox.) | 128K (segun Qwen) | Qwen License | Ampliamente disponible | Profesor usado en la destilacion; 6x mas parametros |

La comparativa se limita a los datos disponibles: no hay benchmarks publicados para el checkpoint TwinPath, por lo que la comparacion de rendimiento con Llama-3.2-1B-Instruct o con el estudiante SFT no puede establecerse con numeros.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de preferencia publicadas, por lo que no se puede verificar la mejora frente al estudiante SFT.
- Licencia no disponible de forma explicita: el autor remite a la licencia de `vukien2301/llama-3.2-1b-deita-sft-student` y de Meta Llama, lo que introduce incertidumbre para uso comercial; conviene revisar ambas antes de desplegar.
- Modelo experimental de investigacion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Checkpoint intermedio: el autor indica que esta antes del ranking de sus propias respuestas, por lo que no incorpora la etapa completa de optimizacion de preferencias.
- Riesgo de alucinacion propio de un modelo de 1.235.814.400 parametros, agravado por la falta de evaluaciones publicadas.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue mas alla del heredado de Llama 3.2.
- Longitud de contexto no documentada; no se debe asumir la ventana de 128K de Llama 3.2 sin verificacion empirica.
- Sesgos conocidos: no documentados por el autor; los sesgos de Llama 3.2 y de los datos de ultrafeedback_binarized pueden persistir.
- La mezcla de pesos con coeficientes elegidos sobre preguntas de desarrollo puede sobreajustar a ese conjunto de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/vukien2301/Llama-3.2-1B-twinpath-7b1b-merge-tp_mix
- Modelo base (estudiante SFT): https://huggingface.co/vukien2301/llama-3.2-1b-deita-sft-student
- Profesor: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de prompts de preferencia: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Receta de mezcla: archivo `training.json` en el repositorio del modelo
