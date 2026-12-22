# Shakya18/supernatural-qwen25-3b-gguf

## Resumen

`Shakya18/supernatural-qwen25-3b-gguf` es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, distribuido en formato GGUF y orientado a su despliegue con llama.cpp y Ollama. Lo publica el usuario Shakya18 en Hugging Face y, segun la model card, el entrenamiento y la conversion a GGUF se realizaron con Unsloth. El nombre sugiere una especializacion tematica en la franquicia "Supernatural", aunque la ficha del autor no documenta el dataset ni el objetivo concreto del ajuste.

El modelo hereda la base arquitectonica de Qwen2.5-3B-Instruct (transformer decoder-only de 3.085.938.688 parametros) y se ofrece unicamente en una cuantizacion Q4_K_M, con un tamano de repositorio de 1,9 GB. Su relevancia practica es limitada pero clara: permite ejecutar un modelo conversacional de 3B en hardware de consumo mediante llama.cpp u Ollama, con soporte de plantilla Jinja y compatibilidad con endpoints.

La informacion publicada es muy escasa: no se detallan licencia, idiomas, datos de entrenamiento ni resultados de evaluacion, por lo que cualquier uso en produccion requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.086 millones de parametros con atencion causal estandar y RoPE. Sobre esa base se aplico un ajuste fino supervisado cuyo dataset, numero de tokens, composicion y posible uso de RLHF o DPO no se documentan en la model card.

La unica innovacion tecnica mencionada es el uso de Unsloth para acelerar el entrenamiento (el autor afirma "2x faster") y para la conversion a GGUF. El repositorio incluye un unico archivo `Qwen2.5-3B-Instruct.Q4_K_M.gguf` y un Modelfile de Ollama. No se documenta ninguna tecnica adicional como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno, heredada de Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a instrucciones, sujeto a la degradacion propia de un modelo de 3B.
- Generacion de codigo y matematicas a nivel introductorio, sin garantias de fiabilidad.
- Soporte de plantilla Jinja (`--jinja` en llama-cli), lo que habilita el formato de chat de Qwen2.5.
- Compatibilidad con endpoints compatibles con la API de chat (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles de forma explicita; se asumen las de la base Qwen2.5, pero no estan verificadas en este ajuste.
- Tool calling y function calling: no documentados en la model card.
- Modo thinking, vision y audio: no disponibles.

## Casos de uso

- Prototipado local de chatbots conversacionales: el modelo puede cargarse con `llama-cli -hf Shakya18/supernatural-qwen25-3b-gguf --jinja` en un portatil con GPU de consumo y servir como base para experimentar con la plantilla de chat de Qwen2.5.
- Despliegue rapido con Ollama: el repositorio incluye un Modelfile, por lo que se puede levantar un endpoint local en minutos para pruebas internas o demos.
- Generacion de texto creativo tematico: por el nombre del ajuste, es plausible su uso en narrativa o roleplay relacionado con la franquicia "Supernatural", aunque no hay evaluacion publicada que lo respalde.
- Asistente de codigo ligero en entornos sin acceso a la nube: al ser un Q4_K_M de 3B, cabe en GPUs de 6-8 GB y puede integrarse en editores o scripts para autocompletado y explicaciones sencillas.
- Clasificacion y extraccion de informacion en pipelines de bajo coste: con prompts bien disenados y validacion posterior, puede etiquetar textos cortos en entornos con recursos limitados.
- Base para nuevos ajustes finos: al estar en GGUF no es ideal para reentrenar, pero sirve como referencia de comportamiento del ajuste "supernatural" antes de reproducirlo sobre la base en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra suite, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5-3 GB para el archivo Q4_K_M de 1,9 GB, mas overhead de contexto KV (dependiente de la longitud de contexto configurada, no documentada).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; encajan RTX 3050 6GB, RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque en estas ultimas el modelo queda muy sobredimensionado en hardware.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-6 GB de VRAM, y tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja`), Ollama (Modelfile incluido), y servidores compatibles con endpoints de chat. vLLM y TGI no estan documentados para este repo GGUF.
- Latencia y throughput estimados: no disponibles. En una GPU de consumo media con Q4_K_M es razonable esperar decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Shakya18/supernatural-qwen25-3b-gguf | 3,09B | no disponible | no disponible | GGUF (Q4_K_M) | Ajuste comunitario sin benchmarks |
| Qwen2.5-3B-Instruct (base) | 3,09B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 (segun Qwen) | safetensors, GGUF | Base oficial con evaluaciones publicadas |
| Llama 3.2 3B Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto largo |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | safetensors, GGUF | Mas parametros, buena relacion rendimiento/tamano |

La comparativa se basa en datos publicos de los modelos de referencia; el ajuste de Shakya18 no aporta metricas propias que permitan situarlo con rigor frente a ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Qwen2.5-3B-Instruct, arrastra los sesgos de su dataset de entrenamiento, pero no hay analisis especifico.
- Riesgo de alucinacion: alto, como corresponde a un modelo de 3B con ajuste fino no evaluado.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada en la model card; los idiomas soportados tampoco. No asumir multilingue sin validar.
- Restricciones de licencia: la licencia no esta indicada en el repositorio, lo que impide confirmar si el uso comercial es viable. Conviene consultar la licencia de Qwen2.5-3B-Instruct (Apache 2.0 segun Qwen) y contactar con el autor antes de usarlo en produccion.
- El ajuste "supernatural" no incluye dataset, hiperparametros ni evaluacion, por lo que su comportamiento real frente a la base es desconocido.
- Al publicarse solo en GGUF Q4_K_M, no hay versiones en safetensors ni otras cuantizaciones (Q5, Q8, FP16) en el repositorio.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere ausencia de validacion comunitaria.
- No se documenta soporte de tool calling ni de agentes multi-paso; no asumirlo en integraciones que lo requieran.

## Enlaces

- Hugging Face: https://huggingface.co/Shakya18/supernatural-qwen25-3b-gguf
- Unsloth (herramienta usada para el ajuste y la conversion): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
