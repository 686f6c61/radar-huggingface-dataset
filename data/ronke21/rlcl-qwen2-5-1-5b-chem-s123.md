# ronke21/rlcl-Qwen2.5-1.5B-chem-s123

## Resumen

`ronke21/rlcl-Qwen2.5-1.5B-chem-s123` es un ajuste fino (fine-tune) del modelo base Qwen2.5-1.5B, publicado por el usuario ronke21 en Hugging Face. Los tags del repositorio indican que se trata de un experimento de aprendizaje continuo con regularizacion del olvido catastrofico (las siglas RLCL y el tag `forgetting` apuntan a una variante de continual learning con replay o regularizacion) aplicado sobre un dominio de quimica, segun el sufijo `chem` del identificador.

El modelo conserva la arquitectura Qwen2 (transformer decoder-only) y el tamano de 1.543.714.304 parametros del checkpoint original, con los adaptadores LoRA ya fusionados en los pesos (`lora-merged`). El repositorio ocupa 3,1 GB y esta marcado como acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es principalmente metodologica: sirve como artefacto reproducible para estudiar como un ajuste especifico de dominio afecta a las capacidades generales de un modelo pequeno de 1,5B, y no como un modelo listo para produccion. No hay model card publica con detalles de entrenamiento, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens, pero no se confirma en este fine-tune) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admisible cuantizacion posterior a GGUF/AWQ/BnB, no documentada) |
| Idiomas soportados | No disponibles en la ficha del repositorio |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Tamano del repositorio | 3,1 GB |
| Acceso | Restringido (gated) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only denso con atencion por grupos de consultas (GQA), RoPE y normalizacion RMSNorm, preentrenado por Alibaba Qwen con un corpus multilingue de gran escala. Sobre esa base se ha aplicado un ajuste fino supervisado con LoRA, cuyos adaptadores se han fusionado en los pesos finales, de modo que el checkpoint resultante se carga como un modelo estandar de transformers sin necesidad de cargar el adaptador por separado.

Los tags `rlcl`, `forgetting` y `chem-s123` sugieren un experimento de regularizacion frente al olvido catastrofico (posiblemente con repeticion de ejemplos o regularizacion tipo KL) sobre un subconjunto de datos de quimica, con una semilla o configuracion identificada como `s123`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros del LoRA (rango, alpha, tasa de aprendizaje). Tampoco se documenta ninguna innovacion tecnica adicional en la model card.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Qwen2.5-1.5B.
- Razonamiento basico y respuesta a preguntas, con especializacion probable en contenidos de quimica (deducida del identificador, no documentada).
- Generacion de codigo y matematicas a nivel de modelo de 1,5B, segun las capacidades del base.
- Soporte de tool calling y function calling heredado del formato de chat de Qwen2.5 (no verificado en este fine-tune).
- Capacidad multilingue del base (Qwen2.5 cubre mas de 29 idiomas), aunque no se confirma que el ajuste la preserve.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como punto de comparacion frente al Qwen2.5-1.5B original para medir cuanto se degradan tareas generales (MMLU, GSM8K) tras el ajuste en quimica.
- Evaluacion de tecnicas de continual learning: permite reproducir el pipeline RLCL con la configuracion `s123` y contrastarlo con otras semillas o metodos.
- Prototipado de asistentes de quimica en entornos academicos: con 1,5B de parametros cabe en una GPU de consumo y permite iterar rapidamente sobre preguntas de quimica basica.
- Generacion de respuestas en formato conversacional para demos de Hugging Face Spaces o endpoints compatibles con TGI, dado el tag `endpoints_compatible`.
- Base para experimentos de destilacion o merging: al estar los LoRA fusionados, puede combinarse con otros checkpoints del mismo linaje Qwen2.5-1.5B mediante tecnicas como SLERP o TIES.
- Banco de pruebas de cuantizacion: util para medir la perdida de calidad al convertir a GGUF Q4/Q8 en un modelo pequeno ya especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y KV cache; unos 4-5 GB en total para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 0,9-1 GB de pesos.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias y resultarian sobredimensionadas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 6GB, RTX 4060 8GB, RTX 4070 o superiores; tambien en Apple Silicon con 8 GB unificados.
- Opciones de despliegue: transformers, vLLM, llama.cpp (tras conversion a GGUF), Ollama, TGI (el tag `text-generation-inference` y `endpoints_compatible` lo indican).
- Latencia y throughput: no disponibles; en una RTX 4090 con FP16 se esperaria un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-1.5B-chem-s123 | 1,54B | No disponible | No disponible | Gated |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 tokens | Apache 2.0 (Qwen) | Publico |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 (Qwen) | Publico |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Publico |

El fine-tune de ronke21 no aporta ventajas documentadas frente al Qwen2.5-1.5B-Instruct en tareas generales; su interes es experimental. Frente a SmolLM2-1.7B-Instruct, el linaje Qwen2.5 ofrece mayor ventana de contexto en el modelo base, aunque no se confirma que este checkpoint la conserve.

## Limitaciones y advertencias

- Ausencia de model card: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion, lo que impide validar su comportamiento en produccion.
- Licencia no especificada: al derivar de Qwen2.5-1.5B (Apache 2.0), cabria esperar compatibilidad, pero el repositorio no declara licencia, por lo que el uso comercial queda en incertidumbre legal.
- Acceso restringido: requiere solicitud y aceptacion de condiciones en Hugging Face, lo que anade friccion a cualquier pipeline automatizado.
- Riesgo de olvido catastrofico: el propio tag `forgetting` sugiere que el ajuste en quimica puede haber degradado capacidades generales del base; no hay mediciones que lo cuantifiquen.
- Sesgos y alucinaciones: hereda los sesgos del corpus de Qwen2.5 y, al ser un modelo de 1,5B especializado en un dominio tecnico, el riesgo de respuestas incorrectas en quimica es alto sin verificacion externa.
- Idiomas no declarados: no se confirma que el multilingueismo del base se mantenga tras el ajuste.
- Sin resultados de benchmarks: no es posible comparar objetivamente con alternativas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-chem-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Variante instruct del base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
