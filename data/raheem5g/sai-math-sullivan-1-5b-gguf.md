# RAHEEM5g/sai-math-sullivan-1.5b-gguf

## Resumen

`sai-math-sullivan-1.5b-gguf` es un modelo de lenguaje conversacional especializado en matematicas, derivado de Qwen2.5-Math-1.5B-Instruct y publicado por el usuario RAHEEM5g en Hugging Face. El autor ha realizado un ajuste fino (finetuning) y posteriormente ha convertido los pesos al formato GGUF mediante Unsloth, con el objetivo de facilitar su despliegue en entornos locales con llama.cpp y Ollama.

El modelo cuenta con aproximadamente 1.543 millones de parametros (1,5B), una arquitectura Qwen2 (transformer denso) y esta orientado a tareas de razonamiento matematico y conversacion. Su principal relevancia practica reside en que, al distribuirse ya cuantizado en Q4_K_M, puede ejecutarse en equipos de consumo con recursos modestos, sin necesidad de GPU dedicada.

La informacion publicada por el autor es muy limitada: metadatos minimos, una model card breve y un unico archivo GGUF. Aspectos como licencia, idiomas soportados, datos de entrenamiento o resultados de benchmarks no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF, safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de su base, Qwen2.5-Math-1.5B-Instruct, que es un transformer decoder-only denso con aproximadamente 1,5B de parametros. Segun la model card, el ajuste fino y la conversion a GGUF se realizaron con Unsloth, una libreria optimizada para finetuning eficiente de modelos grandes en VRAM limitada.

No se han publicado detalles sobre el conjunto de datos utilizado para el finetuning, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del proceso de cuantizacion a Q4_K_M para su uso con llama.cpp y Ollama.

## Capacidades

- Generacion de texto conversacional en castellano e ingles (idiomas no confirmados oficialmente).
- Razonamiento matematico y resolucion de problemas numericos, heredado de la base Qwen2.5-Math-Instruct.
- Soporte de plantilla de chat estilo Qwen (requiere `--jinja` en llama-cli).
- Integracion con llama.cpp (`llama-cli -hf RAHEEM5g/sai-math-sullivan-1.5b-gguf --jinja`).
- Despliegue sencillo mediante Ollama, con Modelfile incluido en el repositorio.
- Capacidad multimodal no confirmada (la model card menciona `llama-mtmd-cli` como opcion generica, pero el modelo es de texto).
- No se documenta soporte explicito de tool calling ni modo thinking.

## Casos de uso

- **Resolucion de problemas matematicos en local:** el modelo puede utilizarse en cuadernos o scripts para resolver ejercicios de algebra, aritmetica y calculo basico, ejecutandose en CPU gracias a la cuantizacion Q4_K_M.
- **Asistente de estudio offline:** integrado en aplicaciones de escritorio o web locales, permite a estudiantes resolver dudas matematicas sin conexion a internet.
- **Generacion de explicaciones paso a paso:** su base Qwen2.5-Math-Instruct esta orientada a mostrar razonamientos encadenados, util para tutoria educativa.
- **Prototipado rapido de asistentes conversacionales:** al incluir Modelfile para Ollama, sirve como punto de partida para experimentar con agentes conversacionales antes de pasar a modelos mayores.
- **Validacion de pipeline de cuantizacion GGUF:** util para desarrolladores que quieran probar el flujo completo Unsloth -> GGUF -> llama.cpp con un modelo pequeno.
- **Evaluacion comparativa de modelos matematicos pequenos:** puede emplearse como baseline en pruebas internas sobre problemas aritmeticos o algebraicos.
- **Uso en entornos con recursos restringidos:** su tamano (~1 GB en Q4_K_M) permite desplegarlo en Raspberry Pi o portatiles sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** no disponible para el autor; segun el tamano (1,5B) y la cuantizacion Q4_K_M, se estima entre 1 y 2 GB de RAM/VRAM para inferencia.
- **GPU recomendadas:** no especificadas por el autor. Por tamano, funciona en GPUs consumer como RTX 3060, RTX 4060 o superiores; tambien en Apple Silicon (M1/M2/M3) y CPUs modernas.
- **Cabe en consumer GPU:** si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, y tambien en CPU.
- **Opciones de despliegue:** llama.cpp (`llama-cli` con `--jinja`), Ollama (Modelfile incluido).
- **Latencia y throughput estimados:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| sai-math-sullivan-1.5b-gguf | 1,5B | no disponible | no disponible | GGUF | Hugging Face (0 descargas) |
| Qwen2.5-Math-1.5B-Instruct (base) | 1,5B | no disponible en la info | Apache 2.0 (segun documentacion publica de Qwen) | safetensors | Hugging Face |
| DeepSeek-Math-1.3B | 1,3B | no disponible en la info | no disponible en la info | safetensors | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128k (segun documentacion oficial) | Llama 3.2 License | safetensors, GGUF | Hugging Face |

## Limitaciones y advertencias

- **Licencia no documentada:** el autor no especifica licencia en la model card; si hereda la de Qwen2.5-Math, seria Apache 2.0, pero debe confirmarse antes de uso comercial.
- **Riesgo de alucinacion en matematicas:** los modelos pequenos de 1,5B tienden a producir razonamientos plausibles pero incorrectos en problemas complejos; se recomienda validacion.
- **Idiomas no confirmados:** aunque la base Qwen2.5 soporta multiples idiomas, la model card no detalla el multilingue real tras el finetuning.
- **Longitud de contexto no documentada:** no se indica la ventana maxima, por lo que no deberia asumirse la de la base.
- **Modelo recien publicado:** cero descargas y cero likes en el momento de la consulta, sin validacion comunitaria.
- **Model card minima:** faltan datos de entrenamiento, benchmarks y limitaciones conocidas.
- **Uso multimodal dudoso:** la referencia a `llama-mtmd-cli` en la model card parece una plantilla generica; el modelo no es multimodal segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RAHEEM5g/sai-math-sullivan-1.5b-gguf
- Unsloth (repositorio usado para finetuning y conversion): https://github.com/unslothai/unsloth
- Qwen2.5-Math-1.5B-Instruct (base presumible): https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
