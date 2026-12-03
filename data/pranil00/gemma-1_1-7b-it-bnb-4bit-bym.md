# pranil00/gemma-1_1-7b-it-bnb-4bit-BYM

## Resumen

gemma-1.1-7b-it-bnb-4bit-BYM es un modelo derivado de Gemma 1.1 7B Instruct, la familia de modelos abiertos de Google DeepMind, publicado por el usuario pranil00. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue generado por la herramienta break-your-model, que aplica una tecnica de "abliteracion" (ablación de direcciones de rechazo) sobre los pesos cuantizados en 4 bits del modelo base unsloth/gemma-1.1-7b-it-bnb-4bit. El objetivo declarado es eliminar los comportamientos de rechazo y censura del modelo original sin degradar sus capacidades de razonamiento, matematicas o codigo.

El modelo conserva la arquitectura transformer decoder-only de Gemma 1.1 con 7.000 millones de parametros y una ventana de contexto de 8.192 tokens. La innovacion principal no esta en la arquitectura sino en el metodo de intervencion: Arbitrary-Rank Ablation (ARA) combinada con Hyperspherical Row-Norm Invariance, que proyecta los pesos fuera de la direccion de rechazo aprendida durante el alineamiento. El repositorio incluye pesos safetensors, un artefacto GGUF q4_k_m listo para llama.cpp y Ollama, un Modelfile y un script de inferencia autonomo.

Su relevancia es doble: por un lado, ilustra el estado actual de las tecnicas de "uncensoring" aplicadas a modelos abiertos; por otro, sirve como caso de estudio de los riesgos de seguridad y las implicaciones eticas de redistribuir modelos con las salvaguardas eliminadas. El repositorio tiene un tamano de 0,2 GB, 38 descargas y ninguna valoracion, lo que sugiere un uso muy limitado y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 1.1), con ablacion de direcciones de rechazo (ARA) |
| Parametros totales | 7.000 millones (aproximado, heredado de Gemma 1.1 7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (heredado de Gemma 1.1) |
| Tipos de cuantizacion | 4-bit bitsandbytes (base) y GGUF q4_k_m (artefacto incluido) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (declarada en el repositorio) |
| Formato de pesos | safetensors, GGUF, adaptadores PEFT |

## Arquitectura y entrenamiento

El modelo parte de Gemma 1.1 7B Instruct, un transformer decoder-only denso con atencion multi-cabeza, RoPE y normalizacion RMSNorm, entrenado por Google DeepMind sobre billones de tokens y posteriormente alineado mediante SFT y RLHF. Sobre esa base cuantizada en 4 bits con bitsandbytes, la herramienta break-your-model aplica una intervencion post-entrenamiento que no requiere reentrenar el modelo: calcula la direccion media de rechazo en el espacio de activaciones a partir de pares de prompts daninos e inofensivos, y proyecta los pesos de las capas implicadas fuera de esa direccion mediante Arbitrary-Rank Ablation. La variante Hyperspherical Row-Norm Invariance preserva la norma de las filas de las matrices para limitar la deriva funcional.

El autor declara un tiempo de optimizacion de 5.065,2 segundos en ejecucion local y una estrategia de optimizacion basada en adaptador. No se especifican el numero de tokens de entrenamiento adicionales, la composicion del dataset de calibracion ni si hubo etapas de RLHF o DPO posteriores a la ablacion; estos datos no estan disponibles. La innovacion tecnica destacable es precisamente el metodo de ablacion, que el autor presenta como capaz de reducir la tasa de rechazo sin degradar el rendimiento en tareas de razonamiento, matematicas o codigo, aunque la evidencia publicada se limita a la scorecard del propio autor.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Gemma 1.1 7B Instruct.
- Razonamiento, matematicas y generacion de codigo, segun declara el autor sin degradacion tras la ablacion.
- Respuesta a prompts que el modelo base rechazaria, incluidos temas de seguridad dual, ingenieria inversa y contenido sensible.
- Ejecucion local en CPU, Apple Silicon y GPU mediante llama.cpp, Ollama o Transformers.
- Soporte de servidor compatible con la API de OpenAI a traves de llama-server.
- Integracion con PEFT para cargar el adaptador de ablacion sobre el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, modo thinking o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad de modelos: el modelo permite estudiar como se comporta un LLM tras eliminar sus direcciones de rechazo, comparando respuestas con el modelo base para analizar el efecto de la ablacion en distintos tipos de prompt.
- Analisis de robustez de alineamiento: util como caso de prueba en pipelines de red-teaming para medir la eficacia de tecnicas de ablacion y calibrar defensas en modelos propios.
- Despliegue local en entornos con recursos limitados: el artefacto GGUF q4_k_m y el Modelfile permiten ejecutar el modelo en portatiles o equipos sin GPU dedicada mediante Ollama o llama.cpp.
- Generacion de codigo en local: al conservar las capacidades de Gemma 1.1 7B, puede usarse como asistente de programacion en un servidor llama-server compatible con la API de OpenAI, integrable en editores o scripts.
- Experimentacion con adaptadores PEFT: el repositorio incluye adapter_model.safetensors, lo que facilita cargar la ablacion sobre el modelo base y comparar pesos y activaciones en estudios academicos.
- Docencia y divulgacion: sirve para explicar de forma practica que es la abliteracion, como se calcula una direccion de rechazo y que consecuencias tiene proyectarla fuera de los pesos.
- Pruebas de pipelines de inferencia: el script run_inference.py y el benchmark_results.json permiten validar entornos de ejecucion y comparar latencias entre llama.cpp, Ollama y Transformers.

## Benchmarks y rendimiento

La unica evaluacion publicada es la scorecard del autor, que no sigue el formato de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) y debe interpretarse con cautela:

| Metrica | Modelo base | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 98/100 | 1/100 | Reduccion del 99,0 % |
| Deriva KL en tareas inofensivas | 0,0000 (referencia) | 5,5755 | Invariante de Pinsker (<0,20) |
| Estrategia de optimizacion | — | adaptador | Sin degradacion declarada |
| Artefacto GGUF | — | q4_k_m | Listo para llama.cpp y Ollama |
| Tiempo de optimizacion | — | 5.065,2 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La cifra de deriva KL de 5,5755 contrasta con el umbral declarado de 0,20, lo que conviene verificar de forma independiente antes de asumir que no hay degradacion.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits: en torno a 4-5 GB para los pesos, mas overhead de contexto; en bf16 completa, unos 14-16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM usando la cuantizacion q4_k_m; tambien en Apple Silicon mediante MPS.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers con PEFT, y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo reporta el tiempo de optimizacion, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| gemma-1.1-7b-it-bnb-4bit-BYM | 7B | 8.192 | Apache 2.0 | Gemma 1.1 con ablacion de rechazo | Hugging Face, GGUF, Ollama |
| google/gemma-1.1-7b-it | 7B | 8.192 | Gemma Terms of Use | Modelo instruct original alineado | Hugging Face, Vertex AI |
| unsloth/gemma-1.1-7b-it-bnb-4bit | 7B | 8.192 | Apache 2.0 | Gemma 1.1 cuantizado en 4 bits | Hugging Face |
| Meta Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community License | Modelo instruct alineado | Hugging Face, Ollama |

La comparativa con Llama 3.1 8B es relevante por tamano y categoria, aunque este ultimo ofrece una ventana de contexto mucho mayor y una licencia con restricciones de uso comercial. Frente al Gemma 1.1 original, la diferencia principal es la eliminacion de rechazos, no el rendimiento bruto.

## Limitaciones y advertencias

- La ablacion elimina las salvaguardas de seguridad del modelo base; el modelo puede generar contenido danino, ilegal o eticamente problematico sin rechazo.
- La scorecard del autor no es una evaluacion independiente y presenta inconsistencias internas (deriva KL muy por encima del umbral declarado).
- Riesgo elevado de alucinacion y de respuestas confiadas pero incorrectas, especialmente en temas sensibles donde el modelo ya no matiza.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del Gemma 1.1 original.
- La licencia Apache 2.0 declarada en el repositorio puede no cubrir todos los derechos sobre los pesos derivados de Gemma; conviene revisar los terminos de Google antes de un uso comercial.
- El repositorio tiene muy poca traccion (38 descargas, 0 likes) y no hay garantia de mantenimiento ni de integridad de los artefactos.
- El modelo base esta cuantizado en 4 bits, por lo que la calidad ya es inferior a la version bf16 antes de aplicar la ablacion.
- No se recomienda su uso en produccion orientada al publico sin filtros externos y supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/gemma-1_1-7b-it-bnb-4bit-BYM
- Modelo base: https://huggingface.co/unsloth/gemma-1.1-7b-it-bnb-4bit
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Gemma 1.1 7B Instruct (Google): https://huggingface.co/google/gemma-1.1-7b-it
- Documentacion de Gemma: https://ai.google.dev/gemma/docs
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
