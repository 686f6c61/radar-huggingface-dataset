# unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.02

## Resumen

`unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.02` es un ajuste fino (fine-tuning) completo del modelo base Qwen/Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. Se trata de un experimento de entrenamiento orientado a razonamiento, cuyo nombre sugiere la combinacion de tecnicas P-DPO (preference optimization con variante DPO) y SFT (supervised fine-tuning) sobre un conjunto de datos de aproximadamente 1.200 ejemplos, con una tasa de aprendizaje de 2e-7 y un parametro beta de 0,02.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B original: 1.720.574.976 parametros (aproximadamente 1,72 mil millones) en formato safetensors, con la libreria transformers y compatible con text-generation-inference. Esta pensado para generacion de texto conversacional en ingles y otros idiomas, aunque los metadatos del Hub no declaran los idiomas soportados.

Su relevancia es limitada y de caracter experimental: no tiene descargas ni likes, el acceso esta restringido (gated) y el autor no ha publicado benchmarks ni una model card detallada. Es util como referencia para quienes investigan recetas de SFT+DPO sobre modelos pequenos de la familia Qwen3, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, derivado de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no declarada) |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 con 1,72 mil millones de parametros. El ajuste se realizo con llama-factory en modo "full" (fine-tuning completo de todos los parametros, no LoRA ni QLoRA), segun las etiquetas del Hub. El nombre del repositorio indica una combinacion de P-DPO (preference optimization) y SFT sobre un dataset de aproximadamente 1.200 muestras, con hiperparametros lr=2e-7 y beta=0,02.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF adicional ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La model card no detalla el proceso de entrenamiento mas alla de lo que sugiere el nombre del repositorio.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento: el nombre del modelo indica un enfoque en tareas de razonamiento, aunque no se documentan capacidades concretas.
- Compatible con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion en investigacion de recetas SFT+DPO: el modelo sirve como punto de partida para reproducir o comparar ajustes de razonamiento sobre Qwen3-1.7B con hiperparametros concretos (lr=2e-7, beta=0,02).
- Generacion de texto conversacional ligera: al derivar de Qwen3-1.7B, puede usarse en prototipos de chatbots de bajo coste computacional, siempre que se acepten las condiciones de acceso restringido.
- Evaluacion comparativa de fine-tunings: util como baseline en estudios que miden el efecto de P-DPO frente a SFT puro en modelos de ~1,7B.
- Pruebas de integracion con text-generation-inference: el modelo declara compatibilidad con TGI y endpoints, por lo que puede servir para validar pipelines de despliegue.
- Docencia y formacion: ejemplo practico de como se nombra y publica un experimento de fine-tuning completo en Hugging Face.
- Analisis de licencias y acceso restringido: caso de estudio sobre modelos gated con licencia "other" en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una entrada vacia (`"results": []`), por lo que no hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa, no publicada por el autor).
- VRAM estimada en cuantizacion 4-bit: alrededor de 1-1,5 GB para pesos, segun el esquema de cuantizacion elegido (no declarado).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) deberia poder ejecutar el modelo en fp16 o cuantizado; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB o superiores.
- Opciones de despliegue: transformers, text-generation-inference (declarado compatible), y previsiblemente llama.cpp/Ollama tras conversion a GGUF (no confirmado en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (fine-tune de Qwen3-1.7B) | 1,72B | No disponible | other | Gated |
| Qwen/Qwen3-1.7B (base) | 1,72B | No disponible en esta ficha | No disponible en esta ficha | Publico en Hugging Face |
| Otros fine-tunes de Qwen3-1.7B | ~1,72B | No disponible | Variable | Variable |

No se dispone de datos de rendimiento comparativo porque el autor no publico benchmarks. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia "other": no se especifican los terminos; es necesario revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base Qwen3-1.7B.
- Sin model card detallada: no se documentan datos de entrenamiento, composicion del dataset ni posibles sesgos.
- Riesgo de alucinacion inherente a modelos de 1,7B sin evaluacion publicada.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue.
- Contexto no disponible: no se conoce la longitud maxima de ventana.
- Modelo experimental con 0 descargas y 0 likes: no hay validacion de la comunidad.
- El nombre del repositorio sugiere un experimento de investigacion, no un modelo optimizado para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.02
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
