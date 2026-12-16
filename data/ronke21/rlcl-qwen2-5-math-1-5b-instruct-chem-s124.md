# ronke21/rlcl-Qwen2.5-Math-1.5B-Instruct-chem-s124

## Resumen

`rlcl-Qwen2.5-Math-1.5B-Instruct-chem-s124` es un ajuste fino (fine-tune) del modelo Qwen2.5-Math-1.5B-Instruct, publicado por el usuario ronke21 en Hugging Face. El nombre del repositorio indica que se trata de un experimento de aprendizaje continuo con regularizacion (RLCL, probablemente *Replay-based Continual Learning* o una variante similar) orientado al dominio de quimica ("chem"), con un paso o semilla identificado como "s124". Los tags del repositorio incluyen "rlcl", "forgetting" y "lora-merged", lo que sugiere que se aplico un LoRA que posteriormente se fusiono con los pesos base para mitigar el olvido catastrofico al adaptar el modelo a un dominio especifico.

El modelo hereda la arquitectura Qwen2 de 1.543.714.304 parametros (aproximadamente 1.5B) del checkpoint base, con soporte para generacion de texto conversacional y compatibilidad con `text-generation-inference` y endpoints de Hugging Face. Su relevancia es principalmente experimental: sirve como caso de estudio de tecnicas de ajuste continuo sobre modelos matematicos pequenos, aunque su adopcion en produccion es limitada por la ausencia de documentacion, licencia explicita y datos de evaluacion publicados.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Math-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3.1 GB |
| Modelo base | Qwen/Qwen2.5-Math-1.5B-Instruct |
| Metodo de ajuste | LoRA fusionado (lora-merged) con tecnica RLCL |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Math-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con atencion por query-key-value agrupada (GQA), normalizacion RMSNorm y embeddings rotatorios (RoPE). El checkpoint base esta especializado en razonamiento matematico y fue entrenado por Alibaba Qwen con datos matematicos y de instrucciones.

Sobre ese base, el autor aplico un ajuste fino supervisado en el dominio de quimica mediante LoRA, que despues se fusiono en los pesos del modelo (de ahi el tag `lora-merged`). Los tags `rlcl` y `forgetting` indican que el entrenamiento incorporo alguna forma de regularizacion o replay para reducir el olvido catastrofico de las capacidades matematicas originales al especializar el modelo en quimica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de quimica, ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato instruct (hereda el formato de chat de Qwen2.5).
- Razonamiento matematico y resolucion de problemas numericos (capacidad heredada del base Qwen2.5-Math-1.5B-Instruct, potencialmente degradada por el ajuste).
- Razonamiento y respuesta en el dominio de quimica, segun el proposito declarado del ajuste.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada (el base Qwen2.5 lo soporta, pero no hay evidencia de que se haya preservado).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion en aprendizaje continuo: el modelo sirve como banco de pruebas para medir el olvido catastrofico al adaptar un modelo matematico a un dominio nuevo (quimica) con tecnicas RLCL y LoRA fusionado.
- Experimentos academicos de dominio especifico: util para comparar estrategias de replay o regularizacion en modelos de 1.5B frente a ajustes completos.
- Prototipado de asistentes de quimica educativa: el modelo puede generar explicaciones y resolver ejercicios basicos de quimica en un entorno de bajo coste computacional, siempre que se valide su calidad con evaluaciones propias.
- Generacion de texto tecnico en quimica a pequena escala: integrable en pipelines de generacion de resumenes o preguntas de laboratorio, con revision humana obligatoria.
- Evaluacion comparativa de checkpoints: util para estudiar el efecto de la fusion de LoRA en las capacidades matematicas residuales del base.
- Despliegue en entornos con recursos limitados: al ser un modelo de ~1.5B, puede ejecutarse en GPU consumer para demos y pruebas de concepto.
- Base para nuevos ajustes: punto de partida para experimentos de fine-tuning adicional en dominios cientificos relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3.1 GB de pesos mas overhead de activaciones y KV cache, en torno a 4-5 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1.6-2 GB.
- VRAM estimada en cuantizacion de 4 bits (si se genera GGUF): aproximadamente 0.9-1.2 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en FP16 y en tarjetas con 4 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (compatible segun tags), vLLM (sujeto a validacion), llama.cpp/Ollama solo si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-Math-1.5B-Instruct-chem-s124 | ~1.5B | no disponible | no disponible | gated | Ajuste experimental en quimica con RLCL y LoRA fusionado |
| Qwen/Qwen2.5-Math-1.5B-Instruct | ~1.5B | 32.768 tokens (segun documentacion del base) | Qwen Research License (segun el base) | publica | Modelo base matematico, sin especializacion en quimica |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.5B | 32.768 tokens (segun documentacion del base) | Apache 2.0 (segun el base) | publica | Instruct generalista, sin foco matematico |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1.5B | 32.768 tokens (segun documentacion del base) | MIT (segun el base) | publica | Razonamiento matematico con destilacion de R1 |

Nota: los datos de licencia y contexto de los modelos comparables provienen de la documentacion publica de sus respectivos repositorios base y no de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no hay descripcion de datos de entrenamiento, hiperparametros, evaluaciones ni uso previsto.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el acceso gated implica condiciones adicionales que deben revisarse antes de cualquier despliegue.
- Riesgo de olvido catastrofico: el propio tag `forgetting` sugiere que el ajuste puede degradar capacidades matematicas del base; no hay evaluaciones que cuantifiquen esta perdida.
- Riesgo de alucinacion: como todo modelo de 1.5B ajustado en un dominio estrecho, puede generar contenido quimico incorrecto con alta confianza.
- Idiomas no confirmados: no hay evidencia de soporte multilingue preservado.
- Sin cuantizaciones publicadas: el despliegue en hardware limitado requiere generar GGUF o AWQ por cuenta propia.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- No apto para uso clinico, farmaceutico ni de laboratorio sin revision experta.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-Math-1.5B-Instruct-chem-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
