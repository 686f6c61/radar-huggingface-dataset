# Rahimiqbal/ALLaM-7B-Zero-GRPO

## Resumen

ALLaM-7B-Zero-GRPO es un adaptador LoRA publicado por el usuario Rahimiqbal sobre el modelo base humain-ai/ALLaM-7B-Instruct-preview (7B, de Humain, orientado a arabe e ingles). El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization) puro on-policy, sin SFT ni destilacion, usando recompensas verificables procedentes de un gimnasio de verificadores procedurales denominado ArabRLVR. El objetivo es mejorar el rendimiento en razonamiento matematico en arabe sin degradar capacidades generales del modelo base.

El repositorio contiene unicamente los pesos del adaptador (formato PEFT/safetensors, unos 0,2 GB), no un checkpoint completo. El entrenamiento reportado emplea 720 rollouts puntuados por verificadores en vivo, con surrogate recortado y penalizacion KL K3 con beta=0.04. El autor publica tambien un checkpoint fusionado generalista (ALLaM-7B-ArabRLVR-v1) con resultados reportados de 61,0% en Arabic-GSM8K y 55,49% en OALL/Arabic_EXAMS.

La relevancia actual radica en que es un ejemplo reproducible de RLVR (Reinforcement Learning with Verifiable Rewards) aplicado a un modelo arabe de 7B, con codigo y ablacion de 6 vias publicados en GitHub, y con evaluacion out-of-distribution sobre benchmarks publicos de matematicas en arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base ALLaM-7B-Instruct-preview) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; tamano del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre ALLaM-7B-Instruct-preview (version interna 7b-alpha-v2.33.0.30), un transformer decoder-only de 7.000 millones de parametros. El entrenamiento es GRPO puro on-policy: no hay fase de SFT ni destilacion previa. Se emplea un surrogate recortado (clipped surrogate) con penalizacion KL K3 y beta=0.04, y 720 rollouts puntuados en vivo por verificadores procedurales del gimnasio ArabRLVR. Las recompensas son verificables (RLVR), lo que permite optimizar directamente sobre tareas con respuesta comprobable, en este caso matematicas en arabe.

El autor publica el codigo y una ablacion de 6 vias en el repositorio de GitHub arab-rlvr, asi como un checkpoint fusionado generalista (ALLaM-7B-ArabRLVR-v1). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros adicionales del LoRA (rango, alpha, modulos objetivo).

## Capacidades

- Generacion de texto conversacional en arabe e ingles.
- Razonamiento matematico en arabe, con mejora reportada sobre el modelo base en benchmarks de matematicas.
- Resolucion de problemas de tipo GSM8K en version arabe.
- Respuesta a examenes academicos en arabe (benchmark OALL/Arabic_EXAMS).
- Capacidad de razonamiento paso a paso (el modelo base es instruct; el adaptador refuerza el razonamiento verificable).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el entrenamiento RLVR con verificadores implica razonamiento multi-paso en matematicas.
- Capacidades multilingues: limitadas a arabe e ingles segun los metadatos.
- Capacidades especiales: no se reportan vision, audio ni modo thinking explicito.

## Casos de uso

- Tutoria de matematicas en arabe: el adaptador mejora el rendimiento en arMath (+5,50 pp) y Arabic-GSM8K (+2,00 pp) respecto al base, por lo que es adecuado para asistencia educativa en problemas aritmeticos y de razonamiento en arabe.
- Evaluacion de examenes academicos en arabe: con un rendimiento de 54,75% en OALL/Arabic_EXAMS sin degradacion respecto al base, puede usarse como asistente de resolucion de preguntas tipo examen en arabe.
- Investigacion en RLVR: el repositorio y el codigo asociado permiten reproducir y extender el entrenamiento GRPO con verificadores procedurales sobre modelos arabes de 7B.
- Punto de partida para fine-tuning adicional: al ser un adaptador LoRA ligero (0,2 GB), se puede cargar sobre el base y combinar con otros adaptadores o continuar el entrenamiento con nuevos verificadores.
- Generacion de datos sinteticos de matematicas en arabe: el modelo puede producir soluciones paso a paso que luego se filtran con verificadores, util para construir datasets de entrenamiento.
- Despliegue en entornos con recursos limitados: al requerir solo el adaptador sobre un base de 7B, puede servirse con cuantizacion del base en GPUs de consumo (sujeto a la cuantizacion disponible del base, no del adaptador).
- Asistencia conversacional bilingue arabe-ingles en dominios tecnicos: el base es instruct y el adaptador no degrada capacidades generales segun el benchmark OALL.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 937 items publicos out-of-distribution:

| Benchmark | Base ALLaM-7B-Instruct | ALLaM-7B-Zero-GRPO | Delta |
|---|---|---|---|
| khalidalt/arMath (n=200, test, 100% OOD) | 165/200 (82,50%) | 176/200 (88,00%) | +5,50 pp (p=0,052) |
| IFM/Arabic-gsm8k_verified (n=200, main_test) | 111/200 (55,50%) | 115/200 (57,50%) | +2,00 pp |
| OALL/Arabic_EXAMS (n=537, test, 100% OOD) | 293/537 (54,56%) | 294/537 (54,75%) | +0,19 pp |

El checkpoint fusionado generalista ALLaM-7B-ArabRLVR-v1 reporta 61,0% en Arabic-GSM8K y 55,49% en OALL/Arabic_EXAMS segun la model card del adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade un coste minimo sobre el base de 7B. En bfloat16, el base requiere aproximadamente 14-16 GB de VRAM; con cuantizacion 4-bit del base, aproximadamente 5-6 GB. La cuantizacion del adaptador no se detalla.
- GPU recomendadas: A100 40/80 GB, H100 para inferencia en bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16; GPUs de consumo con 8-12 GB si se cuantiza el base a 4-bit.
- Cabe en consumer GPU: si, en RTX 4090 con bfloat16 y en GPUs de 8-12 GB con cuantizacion del base (sujeto a soporte de cuantizacion del base ALLaM).
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), vLLM o TGI tras fusionar el adaptador con el base, llama.cpp/Ollama si existe conversion GGUF del base. No se documentan opciones especificas para el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matematico arabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALLaM-7B-Zero-GRPO (adaptador) | 7B base + LoRA | no disponible | arMath 88,00%; Arabic-GSM8K 57,50% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| humain-ai/ALLaM-7B-Instruct-preview (base) | 7B | no disponible | arMath 82,50%; Arabic-GSM8K 55,50% | no disponible en esta ficha | Hugging Face |
| ALLaM-7B-ArabRLVR-v1 (fusionado del mismo autor) | 7B | no disponible | Arabic-GSM8K 61,0%; OALL 55,49% | no disponible en esta ficha | Hugging Face |

No se dispone de datos de otros modelos comparables de 7B orientados a arabe en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; es obligatorio cargar el modelo base humain-ai/ALLaM-7B-Instruct-preview para su uso.
- La mejora en arMath tiene p=0,052, ligeramente por encima del umbral convencional de significacion estadistica; la mejora en Arabic-GSM8K es de +2,00 pp y en OALL de +0,19 pp, modesta.
- El entrenamiento se limita a 720 rollouts y a un gimnasio de verificadores procedurales; el riesgo de sobreajuste al dominio matematico y de alucinacion fuera de el no esta cuantificado.
- Idiomas limitados a arabe e ingles; no se reporta soporte para castellano ni otros idiomas.
- No se documentan sesgos conocidos, longitud de contexto, ni hiperparametros del LoRA.
- La licencia Apache 2.0 se declara en el adaptador, pero la licencia del modelo base debe verificarse por separado antes de uso comercial.
- El autor no publica datos de latencia, throughput ni requisitos de hardware especificos para el adaptador.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Rahimiqbal/ALLaM-7B-Zero-GRPO
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Checkpoint fusionado generalista: https://huggingface.co/Rahimiqbal/ALLaM-7B-ArabRLVR-v1
- Codigo y ablacion 6 vias: https://github.com/abdulrahimiqbal/arab-rlvr
- Benchmark arMath: https://huggingface.co/datasets/khalidalt/arMath
- Benchmark Arabic-gsm8k_verified: https://huggingface.co/datasets/IFM/Arabic-gsm8k_verified
- Benchmark OALL/Arabic_EXAMS: https://huggingface.co/datasets/OALL/Arabic_EXAMS
