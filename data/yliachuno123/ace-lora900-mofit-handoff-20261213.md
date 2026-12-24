# yliachuno123/ace-lora900-mofit-handoff-20261213

## Resumen

ACE-Step 1.5 LoRA-900 es un paquete de reproducibilidad y evaluacion que combina adaptadores LoRA de rango 64 (alpha 128) entrenados sobre ACE-Step 1.5 Base con 900 pistas de audio, junto con un conjunto de scripts y datos para ejecutar cinco metodos de inferencia de pertenencia a partir de pares de audio (member y nonmember). El repositorio, publicado por el usuario yliachuno123, no contiene una model card al uso: es un "handoff" de investigacion con instrucciones de ejecucion, ficheros de datos en formato PyTorch (.pt) y resultados de referencia en CSV.

El auge de este tipo de artefactos responde a la necesidad de auditar modelos generativos de audio: determinar si una pista concreta se uso en el entrenamiento de un modelo de difusion o de flujo rectificado (rectified flow) es relevante para derechos de autor, privacidad y gobernanza de datasets. El paquete incluye 300 pares iniciales (FMA, FreeSound y MusicBench, 100 por fuente) y una ampliacion de 200 pares adicionales (400 clips), con condiciones de texto generadas por Music Flamingo y condiciones vacias mediante `null_condition_emb`.

El tamano del repositorio es de 13,5 GB, con pesos en safetensors y la libreria diffusers como dependencia principal. La licencia no esta declarada y no se especifican idiomas soportados. El pipeline de Hugging Face no esta asignado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACE-Step 1.5 Base (modelo de audio con flujo rectificado) con adaptadores LoRA (rank 64, alpha 128); todos los parametros base congelados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (las entradas de audio se truncan a 10 segundos a 48 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers); datos de entrada en ficheros .pt de PyTorch |

## Arquitectura y entrenamiento

El componente generativo es ACE-Step 1.5 Base, un modelo de audio que emplea formulacion de flujo rectificado (rectified flow): dado un latent limpio z y ruido gaussiano estandar n, la mezcla hacia delante es x(t) = (1-t)z + t n, con objetivo de velocidad n - z. El modelo predice v y la estimacion limpia se obtiene como x(t) - t v, mientras que la estimacion de ruido es x(t) + (1 - t) v. Entre los detalles de inferencia descritos se incluye un decoder en FP32 y el uso de BF16 para el codificador de texto CLiD (Qwen3-Embedding-0.6B).

Sobre la base se aplica un LoRA entrenado con 900 pistas de audio, en su version epoch 500 ("final"), con rank 64 y alpha 128. La informacion disponible no detalla el numero de tokens, la composicion del dataset de entrenamiento, el regimen de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa. El paquete incluye el conjunto de evaluacion con condiciones derivadas de captions de Music Flamingo y placeholders de letra `[Instrumental]`; el codificador de condiciones de ACE calcula tres condiciones de texto truncado (primer, medio y ultimo tercio) a partir de Qwen3-Embedding-0.6B.

## Capacidades

- Generacion y modelado de audio musical a 48 kHz en estereo (hasta 10 segundos por clip en los datos de evaluacion).
- Soporte de control por condicionamiento de texto mediante captions y embeddings de condicion de ACE.
- Evaluacion de inferencia de pertenencia a partir de pares member/nonmember con cinco metodos: MoFit, Loss, SecMI, PIA y CLiD.
- Implementacion de MoFit en dos fases (optimizacion de forma de onda de 1.000 pasos y optimizacion de condicion de 300 pasos) con semillas fijas (1234 para ruido y 1241 para perturbacion inicial).
- Integracion con Slurm, ejecucion multi-GPU y scripts de verificacion, recuperacion y agregacion de resultados.
- No se documentan capacidades de tool calling, agentes, vision ni audio general fuera del dominio de generacion musical.

## Casos de uso

- Auditoria de dataset de entrenamiento: ejecutar los cinco metodos de inferencia de pertenencia sobre pares de clips del conjunto de 300 (o de la ampliacion de 200) para estimar si una pista estaba en el entrenamiento del LoRA, mediante AUC y TPR@1% FPR.
- Investigacion en privacidad de modelos generativos de audio: usar `results/scores_100.csv` y `metrics_100.csv` para comparar el comportamiento de MoFit frente a Loss, SecMI, PIA y CLiD sobre el subconjunto de 100 pares con experimento ya completado en cuatro direcciones.
- Reproducibilidad de experimentos academicos: el paquete fija versiones (Python 3.11, PyTorch 2.10.0 con CUDA 12.8, BF16) y hashes de verificacion (`SHA256SUMS`, `SHA256SUMS200`), lo que permite reejecutar exactamente el protocolo en un entorno controlado.
- Puesta en produccion de pipelines de evaluacion en cluster: los scripts `submit_all.sh`, `slurm200.sh` y `run200_all.sh` permiten lanzar particiones sobre Slurm con 8 shards, 4 CPU y 64 GB de RAM por tarea, con reanudacion atomica por clip.
- Analisis forense de derechos de autor musical: combinar los pares con etiquetas de fuentes (FMA, FreeSound, MusicBench) para evaluar si el modelo tuvo un uso diferencial de fuentes publicas frente a privadas.
- Calibracion de scores: la agregacion de los 300 y 200 pares en 500 y su normalizacion documentada permiten construir un prototipo de detector de pertenencia escalable a nuevos lotes de audio.
- Validacion de robustez de metodos ante diferencias de condicionamiento (captions truncadas a un tercio, condiciones vacias `null_condition_emb`).

## Benchmarks y rendimiento

La informacion disponible no publica resultados numericos de benchmarks (MMLU, HumanEval, GSM8K ni metricas de audio como FAD o CLAP), solo describe el protocolo de evaluacion (AUC y TPR@1% FPR sobre 300 y 100 pares) y los nombres de los ficheros donde se almacenaran. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor recomienda GPUs con 48 GB o mas para el smoke test inicial. El repo pesa 13,5 GB.
- GPUs recomendadas: cualquier GPU NVIDIA con soporte BF16, segun la documentacion; no se nombran modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada; un modelo base de tipo ACE-Step 1.5 puede requerir memoria superior a la de una RTX 4090 dependiendo del checkpoint y la precision, pero el dato no esta en la informacion proporcionada.
- Despliegue: ejecucion via scripts `setup.sh`, `run_all.sh`, `run200_all.sh`, `submit_all.sh` y `slurm200.sh`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta una mediana de 492 segundos por audio (aprox. 8 minutos) y 55 GPU-horas para los 400 clips del lote adicional; en 8 GPUs estima 7 horas. Los tiempos de cada metodo individual no se detallan.
- Entorno: Linux, Python 3.11, PyTorch 2.10.0 CUDA 12.8; por shard se solicitan 1 GPU, 4 CPU y 64 GB de RAM; `MOFIT_TIME` por defecto 48 horas y `OTHER_TIME` 6 horas en Slurm.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 LoRA-900 (este repo) | LoRA sobre ACE-Step 1.5 Base + scripts de MIA | no disponible | no disponible | no disponible | 13,5 GB en HF, 0 descargas |
| ACE-Step 1.5 Base | Modelo de generacion musical | no disponible | no disponible | no disponible | no disponible en la informacion |
| MusicFlamingo | Generador de captions musicales (usado como preprocesado) | no disponible | no disponible | no disponible | no disponible en la informacion |
| Qwen3-Embedding-0.6B | Codificador de texto | 0,6 B | no disponible | no disponible | incluido en el paquete |

La informacion disponible no permite establecer una comparativa cuantitativa (parametros, contexto, benchmarks, licencia ni disponibilidad) frente a alternativas como Stable Audio Open, MusicGen o AudioLDM; dichos datos no aparecen en el paquete.

## Limitaciones y advertencias

- Licencia no declarada: el uso comercial, la redistribucion y el entrenamiento derivado no estan autorizados explicitamente; es obligatorio consultar al autor antes de reutilizar el codigo, los datos o los pesos.
- Los datos de audio provienen de un "proyecto de investigacion" y el autor pide usarlos solo dentro del ambito autorizado; FMA, FreeSound y MusicBench tienen sus propias licencias que no se detallan aqui.
- Sesgos conocidos no disponibles: no se documentan analisis de sesgo de genero, genero musical, idioma ni estilo.
- Riesgo de alucinacion no aplicable en el sentido de LLM, pero si en la evaluacion: los metodos de inferencia de pertenencia pueden producir falsos positivos (los propios TPR@1% FPR documentados lo cuantifican en produccion).
- Limitacion de contexto: los clips de audio se truncan a los 10 primeros segundos a 48 kHz, lo que puede sesgar la pertenencia para pistas largas.
- Idiomas soportados: no disponibles; las condiciones de texto se generan con Music Flamingo y el placeholder de letra es `[Instrumental]`, por lo que pistas con voz cantada pueden quedar mal condicionadas.
- No se debe descartar muestras fallidas, cambiar etiquetas ni sustituir captions vacias, segun las advertencias del autor; hacerlo invalida el protocolo.
- El repositorio funciona como paquete de tareas para un colaborador concreto (Slurm y GPU asignadas); sin esa infraestructura, los scripts no producen resultados equivalentes.
- El tamano de 13,5 GB y el requisito de 48 GB de VRAM hacen inviable su ejecucion en portatiles o GPUs de consumo con 8-12 GB sin adaptaciones no documentadas.
- Los tiempos reportados por el autor (492 s de mediana por audio) dependen del hardware y no son reproducibles sin especificar modelo de GPU.

## Enlaces

- Hugging Face: https://huggingface.co/yliachuno123/ace-lora900-mofit-handoff-20261213
- No se han encontrado en la busqueda web enlaces adicionales (paper, blog, repositorio de codigo, demo) asociados a este paquete.
