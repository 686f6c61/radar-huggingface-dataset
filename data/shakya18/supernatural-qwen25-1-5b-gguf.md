# Shakya18/supernatural-qwen25-1.5b-gguf

## Resumen
`supernatural-qwen25-1.5b-gguf` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario Shakya18 y distribuido unicamente en formato GGUF para su uso con llama.cpp y Ollama. El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parametros, y ha sido entrenado y convertido con Unsloth, una libreria de entrenamiento optimizada que acelera el fine-tuning y la exportacion a cuantizacion.

El proposito declarado del modelo es conversacional (etiqueta `conversational` en el Hub), presumiblemente orientado a tematicas o estilo relacionados con el termino "supernatural" que da nombre al repositorio, aunque la model card no detalla el dataset de entrenamiento ni el objetivo concreto del ajuste. Su relevancia practica radica en que ofrece un modelo pequeno (1.5B) en GGUF Q4_K_M, desplegable en hardware de consumo y compatible con el ecosistema llama.cpp/Ollama, lo que facilita la experimentacion local con un modelo conversacional afinado.

La informacion disponible es muy limitada: no se publican datos de licencia, idiomas, benchmarks ni composicion del dataset, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo se basa en Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 1.543.714.304 parametros. El ajuste fino y la conversion a GGUF se realizaron con Unsloth, segun la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o SFT supervisado. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio proceso de cuantizacion a Q4_K_M para inferencia con llama.cpp.

La model card incluye un Modelfile de Ollama para despliegue sencillo y comandos de ejemplo con `llama-cli` y `llama-mtmd-cli` usando el flag `--jinja`, lo que sugiere soporte de plantillas de chat estilo Jinja. No hay informacion sobre el proceso de alineacion ni sobre posibles modificaciones de la ventana de contexto respecto al modelo base.

## Capacidades
- Generacion de texto conversacional en formato chat (etiqueta `conversational`).
- Compatible con llama.cpp y Ollama mediante GGUF y plantillas Jinja (`--jinja`).
- Soporte de inferencia local en CPU y GPU a traves del ecosistema llama.cpp.
- Capacidades del modelo base Qwen2.5-1.5B-Instruct (razonamiento basico, codigo, matematicas, multilingue) presumiblemente heredadas, aunque no se documentan explicitamente para este ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso
- Prototipado conversacional local: el modelo puede ejecutarse con `llama-cli -hf Shakya18/supernatural-qwen25-1.5b-gguf --jinja` en un portatil o estacion de trabajo sin GPU dedicada, gracias a su tamano de 1.5B en Q4_K_M (~1 GB de pesos), lo que permite iterar rapidamente sobre prompts y plantillas de chat.
- Despliegue con Ollama: la inclusion de un Modelfile permite servir el modelo como endpoint local de chat para integrarlo en aplicaciones de escritorio o scripts personales sin infraestructura cloud.
- Experimentacion con fine-tuning tematico: al ser un ajuste fino de Qwen2.5-1.5B-Instruct, sirve como caso de estudio para evaluar el efecto de un fine-tuning ligero con Unsloth sobre un modelo base pequeno, comparando respuestas frente al modelo original.
- Generacion de texto en entornos con recursos limitados: su huella de ~1 GB en Q4_K_M lo hace adecuado para dispositivos edge o contenedores con poca memoria, donde modelos de 7B o superiores no caben.
- Educacion y demos de llama.cpp: util para demostrar el flujo completo de fine-tuning con Unsloth, conversion a GGUF y ejecucion con llama.cpp en talleres o tutoriales.
- Chatbot de bajo coste para pruebas internas: puede emplearse como backend conversacional en entornos de desarrollo o staging donde no se requiere alta calidad y se prioriza coste cero y privacidad local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con cuantizacion Q4_K_M (tamano del repo: 1,0 GB); el contexto adicional incrementa el consumo de KV cache.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en hardware consumer tipico, un modelo de 1.5B en Q4_K_M suele superar decenas de tokens por segundo en GPU y varios tokens por segundo en CPU, pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Shakya18/supernatural-qwen25-1.5b-gguf | 1.543.714.304 | no disponible | no disponible | GGUF (Q4_K_M) | Ajuste fino conversacional de Qwen2.5-1.5B-Instruct con Unsloth |
| Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | 32.768 tokens (segun documentacion del modelo base) | Apache 2.0 (segun documentacion del modelo base) | safetensors, GGUF | Modelo base oficial de Alibaba; referencia directa del ajuste |
| Llama-3.2-1B-Instruct | ~1.240 millones | 128.000 tokens (segun documentacion de Meta) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar de Meta, con contexto mucho mayor |

La comparativa se limita a datos publicos de los modelos base; no hay informacion de rendimiento especifica del ajuste `supernatural-qwen25-1.5b-gguf` que permita una comparacion cuantitativa.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; al ser un ajuste fino no documentado, no se puede evaluar el sesgo introducido por el dataset de entrenamiento.
- Riesgo de alucinacion: inherente a modelos de 1.5B; la ausencia de benchmarks impide cuantificarlo. Se recomienda validar salidas en produccion.
- Limitaciones de contexto o idioma: no se documenta la ventana de contexto efectiva tras el ajuste ni los idiomas soportados; el nombre del modelo sugiere un enfoque tematico en ingles, pero no se confirma.
- Restricciones de licencia para uso comercial: la licencia no esta declarada en el Hub, lo que impide asumir permisos de uso comercial; habria que contactar con el autor o consultar la licencia del modelo base Qwen2.5-1.5B-Instruct (Apache 2.0 segun su documentacion oficial).
- Caveats para produccion: repositorio con 0 descargas y 0 likes, sin pipeline declarado ni model card detallada; no hay evidencia de evaluacion de calidad, seguridad ni estabilidad. El unico archivo publicado es Q4_K_M, sin otras cuantizaciones (Q5, Q8, FP16) para comparar perdida de calidad.
- El ajuste se realizo con Unsloth, pero no se documenta el dataset ni el metodo (SFT, DPO, etc.), lo que dificulta reproducir o auditar el entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/Shakya18/supernatural-qwen25-1.5b-gguf
- Unsloth (repositorio usado para el fine-tuning y conversion): https://github.com/unslothai/unsloth
- Modelo base de referencia (Qwen2.5-1.5B-Instruct): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
