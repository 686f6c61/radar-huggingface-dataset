# OpenDeaf/OpenDeaf1-Motion-32M-Fast

## Resumen

OpenDeaf1-Motion-32M-Fast es un modelo generativo de movimiento 3D para lengua de signos desarrollado por OpenDeaf. Se trata de un Diffusion Transformer (DiT) de 32 millones de parametros que emplea Shortcut Conditional Flow Matching (CFM) con solo 4 pasos ODE para generar latentes de movimiento 3D continuos de 112 dimensiones a partir de representaciones semanticas producidas por los planificadores OpenDeaf Thinker (0.8B, 4B o 35B-A3B). El modelo esta especializado en lengua de signos de Hong Kong (HKSL) y se distribuye como paquete CoreML para Apple Silicon, ademas de pesos safetensors.

Su relevancia actual radica en la eficiencia: destilado de un profesor CFM de 10 pasos a solo 4 pasos ODE, supera al profesor en todas las metricas geometricas y de recuperacion mientras es 3,61 veces mas rapido (36,5 ms por clip en NVIDIA DGX Spark y 17,25 ms en Apple Silicon para 90 fotogramas a 30 FPS). El modelo forma parte de un pipeline completo que incluye un VAE de 10M parametros (OpenDeaf1-VAE-10M) para decodificar los latentes de movimiento a esqueletos 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con Shortcut Conditional Flow Matching, 4 pasos ODE |
| Parametros totales | 31.553.906 (32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (CoreML); no se documentan otras cuantizaciones |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles) |
| Licencia | apache-2.0-code-with-upstream-dataset-provenance (codigo Apache-2.0; datos upstream con terminos propios) |
| Formato de pesos | safetensors y CoreML (`MotionCFMStep.mlpackage`, 59,0 MB FP16) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer de 32M parametros entrenado con Shortcut Conditional Flow Matching sobre trayectorias de transporte optimo en linea recta, reducidas a 4 pasos ODE mediante destilacion desde un profesor CFM de 10 pasos. El predictor de duracion (9 tensores) permanece congelado durante la destilacion, con deriva de parametros de 0,0. La condicion de entrada proviene del planificador OpenDeaf Thinker: estados ocultos de la capa 24 inyectados por atencion cruzada y un vector de estado discursivo de 128 dimensiones inyectado como residuo con inicializacion cero (con 20% de dropout CFG). Ese vector codifica 6 bits de estado duro, 6 probabilidades calibradas, 5 indicadores no manuales de HKSL (segun Sze 2022), 7 loci espaciales 3D (SIGNER, ADDRESSEE, L1, R1, L2, R2, CENTER) y 8 tipos de relacion gramatical.

El entrenamiento incluye "foils" contrastivos de estado opuesto (NEGATED frente a NOT_YET, PROHIBITED frente a NOT_REQUIRED) y un peso de perdida facial de 1,5x para preservar la expresividad facial. La salida son latentes de movimiento 3D continuos de 112 dimensiones que decodifica OpenDeaf1-VAE-10M (codec de 6 grupos). La exportacion a CoreML se realizo con coremltools 9.0 y PyTorch 2.16 mediante `torch.export.export()` con `core_aten_decompositions()`, reescribiendo `aten.__and__` a `logical_and` y descomponiendo `logit(x)` a `log(x / (1 - x))`; el paquete `MotionCFMStep.mlpackage` (59,0 MB FP16) se ejecuta en Neural Engine y GPU de Apple Silicon.

## Capacidades

- Generacion de movimiento 3D continuo de lengua de signos de Hong Kong (HKSL) a partir de texto o representaciones semanticas.
- Generacion condicionada por estado discursivo: loci espaciales 3D, relaciones gramaticales y marcadores no manuales de HKSL.
- Control de duracion mediante predictor de duracion congelado (evaluacion con duracion predicha, no oraculo).
- Expresividad facial diferenciada: distincion de pares minimos como `冇` frente a `仲未` en cantonés sin superposicion facial post-hoc.
- Generacion rapida en 4 pasos ODE (36,5 ms por clip en DGX Spark; 17,25 ms en Apple Silicon para 90 fotogramas).
- Integracion con planificadores OpenDeaf Thinker (0.8B, 4B, 35B-A3B) mediante SDK Python `opendeaf`.
- Salida en formato `.od3m` con numero de fotogramas y FPS.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-paso: es un generador de movimiento, no un modelo de lenguaje.

## Casos de uso

- Accesibilidad en tiempo real en dispositivos Apple: el paquete CoreML de 59,0 MB FP16 se ejecuta en Neural Engine y GPU en 17,25 ms para 90 fotogramas, lo que permite generar animaciones de signos en apps de iOS/macOS con latencia imperceptible.
- Traduccion de texto a lengua de signos en entornos educativos: integrado con OpenDeaf1-4B como planificador, traduce frases en cantonés o chino a secuencias de movimiento 3D de HKSL para materiales didacticos.
- Generacion de subtitulos y doblaje signado en produccion audiovisual: el control de duracion predicha y los 112-D de latentes permiten sincronizar clips de 3,0 s a 30 FPS con el audio original.
- Investigacion en linguistica de lenguas de signos: el vector de estado discursivo de 128 dimensiones expone loci espaciales y relaciones gramaticales, util para estudiar marcadores no manuales de HKSL (Sze 2022) en corpus controlados.
- Sistemas de comunicacion asistida en atención al público: el pipeline completo (Thinker + Motion + VAE) puede generar respuestas signadas a consultas escritas en cantonés, con la advertencia de que la validacion humana sigue pendiente.
- Generacion de datos sinteticos para entrenar reconocedores de lengua de signos: el modelo produce clips 3D con esqueleto consistente (penetracion corporal de 0,0 mm) y recuperacion R@1 del 42,3% que pueden aumentar corpus de entrenamiento.
- Prototipado de avatares 3D en motores de juego: los latentes de movimiento pueden retargetearse a rigs de personajes para animaciones de signos en tiempo real en DGX Spark (36,5 ms por clip).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 96 clips de validacion 3D HKSL retenidos, con duracion predicha, y 24 pares minimos en cantonés `冇` frente a `仲未` sin superposicion facial post-hoc:

| Metrica (96 clips retenidos, duracion predicha) | Legacy Qwen3-4B (10 pasos) | OpenDeaf-4B (profesor 10 pasos) | OpenDeaf1-Motion-32M-Fast (4 pasos) |
|---|---:|---:|---:|
| Error MPJPE cuerpo (mm, menor mejor) | 91,42 | 85,15 | 84,11 (-8,0%) |
| Error MPJPE manos (mm) | 91,39 | 87,31 | 86,26 (-5,6%) |
| Error MPJPE puntas de dedos (mm) | 114,09 | 109,10 | 107,59 (-5,7%) |
| MPJPE cuerpo en frase continua (mm) | 92,77 | 84,12 | 82,85 (-10,7%) |
| Recuperacion de signo aislado R@1 (mayor mejor) | 34,6% | 38,5% | 42,3% (+7,7 pt) |
| Autopenetracion corporal (mm) | 0,0 | 0,0 | 0,0 |
| Contraste facial L2 `冇` vs `仲未` (sin overlay) | no disponible | 0,3180 | 0,2981 (94% retenido) |
| Latencia por clip en DGX Spark | 131,8 ms | 131,8 ms | 36,5 ms (3,61x mas rapido) |
| Latencia CoreML en Apple Silicon (90 fotogramas / 3,0 s) | no disponible | no disponible | 17,25 ms (59,0 MB FP16) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 32M parametros; en FP16 ocupa aproximadamente 64 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA DGX Spark (36,5 ms por clip medido); Apple Silicon con Neural Engine y GPU (17,25 ms para 90 fotogramas en CoreML FP16).
- Cabe en GPU consumer: si, cualquier GPU con al menos 1 GB de VRAM libre puede ejecutar el modelo en FP16; el cuello de botella es el planificador OpenDeaf Thinker (0.8B a 35B-A3B) y el VAE.
- Opciones de despliegue: CoreML (`MotionCFMStep.mlpackage`), SDK Python `opendeaf`, y pesos safetensors para inferencia con PyTorch; no se documentan soportes para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 36,5 ms por clip en DGX Spark y 17,25 ms para 90 fotogramas (3,0 s a 30 FPS) en CoreML FP16; el profesor de 10 pasos tardaba 131,8 ms.

## Comparativa con modelos similares

No se dispone de modelos comparables publicos de generacion de movimiento 3D para lengua de signos en la informacion proporcionada. La unica comparacion disponible es frente a los modelos del propio autor:

| Modelo | Parametros | Pasos ODE | MPJPE cuerpo (mm) | R@1 | Latencia (DGX Spark) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Legacy Qwen3-4B | no disponible | 10 | 91,42 | 34,6% | 131,8 ms | no disponible |
| OpenDeaf-4B (profesor) | no disponible | 10 | 85,15 | 38,5% | 131,8 ms | no disponible |
| OpenDeaf1-Motion-32M-Fast | 32M | 4 | 84,11 | 42,3% | 36,5 ms | apache-2.0-code-with-upstream-dataset-provenance |

## Limitaciones y advertencias

- Validacion humana pendiente: el autor declara explicitamente `"human_or_deaf_validation": false`; las metricas MPJPE, R@1 y contraste facial L2 demuestran progreso de ingenieria, no legibilidad nativa de signos por personas sordas sin subtitulos.
- Sesgos conocidos: el modelo esta entrenado y evaluado en HKSL (cantonés), por lo que su cobertura de otras lenguas de signos no esta documentada; los idiomas declarados (yue, zh, en) corresponden al pipeline textual, no al movimiento generado.
- Riesgo de alucinacion: al ser un modelo generativo de movimiento, puede producir configuraciones de signos plausibles pero incorrectas gramaticalmente; no se han publicado tasas de error por signo individual.
- Restricciones de licencia: el codigo es Apache-2.0, pero los datos de movimiento upstream incluyen conjuntos con licencias de investigacion/no comercial (por ejemplo, SignVerse-2M bajo CC BY-NC 4.0); es necesario consultar el manifiesto de procedencia por elemento antes de uso comercial.
- Caveat de produccion: el modelo requiere el planificador OpenDeaf Thinker y el VAE OpenDeaf1-VAE-10M para el pipeline completo; no es un modelo autonomo de texto a movimiento.
- Los resultados de benchmarks estan marcados como `verified: false` en el model-index del autor.
- La evaluacion se realizo con duracion predicha (no oraculo) y con superposicion facial post-hoc desactivada, lo que limita la comparabilidad con otros trabajos.
- No se documentan cuantizaciones distintas de FP16 ni soporte para backends de inferencia estandar (vLLM, llama.cpp, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/OpenDeaf/OpenDeaf1-Motion-32M-Fast
- Evaluacion ciega de clips 3D: https://opendeaf.ai/eval/
- Licencia y guardrails: https://opendeaf.ai/enterprise/#guardrails
