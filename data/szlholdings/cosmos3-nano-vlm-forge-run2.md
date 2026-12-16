# SZLHOLDINGS/cosmos3-nano-vlm-forge-run2

## Resumen

Cosmos3-Nano-VLM Forge Run2 es un modelo de vision-lenguaje (VLM) de tipo image-text-to-text desarrollado por SZLHOLDINGS, construido sobre una base Cosmos3-Nano-VLM que fusiona Qwen3-VL-8B (750 tensores). El modelo se ha sometido a un ajuste supervisado (SFT) sobre un conjunto de datos limpio propio de la organizacion ("SZL forge clean set") de 4.970 filas, entrenando unicamente la cola del modelo de lenguaje (capas 28-36) con la torre de vision y las capas iniciales congeladas.

El modelo cuenta con aproximadamente 8.770 millones de parametros y se distribuye en 5 shards de safetensors con un tamano total de 17,53 GB. Es relevante principalmente como artefacto de trazabilidad e investigacion: la propia model card declara un veredicto de evaluacion "RED", indicando que el ajuste degrada el rendimiento de validacion en texto respecto al modelo base (perdida de validacion de 2,0062 frente a 1,8540 del base, una mejora negativa de -0,1522). Por tanto, se publica por transparencia y procedencia, no como una mejora desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3-VL-8B (tag `qwen3_vl`), con torre de vision y cola LM |
| Parametros totales | 8.767.123.696 (~8,77 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (5 shards, 17,53 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer multimodal del tipo Qwen3-VL, con una torre de vision y un modelo de lenguaje acoplados. La base es un merge de Qwen3-VL-8B con 750 tensores. El ajuste supervisado (SFT) se realizo durante 2 epocas sobre 4.970 filas del conjunto limpio de la organizacion, lo que equivale a 2.485 pasos de optimizador con acumulacion de gradiente 4, micro-batch 1 y contexto de 8192 tokens. Se utilizo bf16 con Adam fusionado y maestro en fp32, tasa de aprendizaje 2e-5 con decaimiento coseno, warmup 2 y semilla 0.

Solo se entrenaron las capas 28-36 (cola del modelo de lenguaje); la torre de vision y las capas iniciales permanecieron congeladas. La perdida final de entrenamiento fue 0,1153. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal. El entrenamiento se ejecuto en una GPU Blackwell del entorno de la organizacion.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline image-text-to-text).
- Comprension de imagenes y texto combinados (VLM).
- Conversacion multi-turno (tag `conversational`).
- Razonamiento multimodal y descripcion de contenido visual.
- Capacidad de world-model segun los tags del modelo.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion de trazabilidad de artefactos: el modelo sirve como referencia reproducible de un experimento de SFT fallido (veredicto RED), util para estudiar por que el ajuste degrada la validacion en texto.
- Analisis de fusion de modelos: permite estudiar el efecto de fusionar Qwen3-VL-8B con una base Cosmos3-Nano-VLM (750 tensores) y el impacto de congelar capas.
- Evaluacion comparativa de tecnicas de SFT: sirve como caso de control negativo frente a intentos posteriores (forge_bf1) en la misma organizacion.
- Experimentos academicos de vision-lenguaje: util como punto de partida para estudiar el comportamiento de VLMs tras SFT parcial en la cola LM.
- Auditoria de gobernanza de modelos: el modelo y su model card documentan procedencia, hashes y estado de evaluacion, util para practicas de governance de IA.
- Pruebas de pipelines de conversion a safetensors: el artefacto verifica un mapeo exacto de 750/750 claves y roundtrip de tensores, util como caso de prueba de herramientas de conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion documentada es de perdida de validacion en texto:

| Metrica | Base | Run2 |
|---|---|---|
| Perdida de validacion (texto) | 1,8540 | 2,0062 |
| Perdida de entrenamiento (Run2) | no disponible | 2,1708 |
| Mejora de validacion | — | -0,1522 (negativa) |

Veredicto declarado: RED (degradacion respecto al base).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~8,77 mil millones de parametros en bf16 se requeririan aproximadamente 17,5 GB solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una GPU Blackwell del entorno de la organizacion.
- Cabe en GPU de consumo: no disponible de forma explicita; en cuantizacion de 4 bits (no documentada) podria caber en GPUs de 24 GB, pero no se confirma.
- Opciones de despliegue: transformers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Cosmos3-Nano-VLM Forge Run2 | ~8,77B | 8192 | other | Publicado, veredicto RED |
| Qwen3-VL-8B (base) | ~8B | no disponible | no disponible | Base de la fusion |
| Cosmos3-Nano-VLM (base) | no disponible | no disponible | no disponible | Referencia retenida |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo degrada el rendimiento de validacion en texto respecto al base (mejora negativa de -0,1522); no debe usarse como mejora desplegable.
- La evaluacion se limito a una muestra de texto (100 filas de validacion y 100 de entrenamiento); no hay evaluacion multimodal publicada.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; inherente a modelos de lenguaje.
- Idiomas soportados: no disponibles.
- Licencia "other": restricciones de uso comercial no especificadas; revisar terminos antes de produccion.
- El modelo se publica por transparencia y procedencia, no como artefacto listo para produccion.
- El contexto de entrenamiento es de 8192 tokens; no se documenta soporte de contexto extendido.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/cosmos3-nano-vlm-forge-run2
- Indice de gobernanza: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio de la organizacion: https://github.com/szl-holdings
