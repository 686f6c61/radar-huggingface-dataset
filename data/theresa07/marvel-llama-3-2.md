# theresa07/marvel-llama-3.2

## Resumen

marvel-llama-3.2 es un ajuste fino (finetune) del modelo Llama-3.2-3B-Instruct de Meta, publicado por el usuario theresa07 en Hugging Face y distribuido exclusivamente en formato GGUF cuantizado (Q4_K_M) para su uso con llama.cpp y Ollama. El modelo fue entrenado y convertido con Unsloth, una libreria que acelera el ajuste fino de LLM y reduce el consumo de memoria, y cuenta con 3.212.749.888 parametros totales segun los metadatos del Hub.

El repositorio tiene un tamano de 2,0 GB y contiene un unico archivo de pesos `Llama-3.2-3B-Instruct.Q4_K_M.gguf`, ademas de un Modelfile de Ollama para despliegue sencillo. La model card indica que el comportamiento del token BOS se ajusto para garantizar la compatibilidad con GGUF, un detalle relevante porque los modelos Llama 3.2 suelen requerir tratamiento especial del token de inicio de secuencia al convertirse a este formato.

Su relevancia es limitada: se trata de un modelo derivado de un base ampliamente conocido (Llama 3.2 3B Instruct), con cero descargas y cero likes en el momento de la consulta, sin licencia ni idiomas declarados en el Hub y sin datos publicados sobre el dataset de ajuste fino ni sobre su rendimiento. Es util como ejemplo de flujo de trabajo Unsloth + GGUF, pero no hay evidencia publicada que permita recomendarlo frente al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama-3.2-3B-Instruct); detalles de capas y atencion no disponibles |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B soporta 128K tokens, pero no se confirma para este finetune) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp); compatible con Ollama mediante Modelfile incluido |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.200 millones de parametros aproximados con atencion por grupos (GQA), segun la arquitectura publica de la familia Llama 3.2. Sobre esa base se aplico un ajuste fino supervisado (fine-tuning) cuyo dataset, numero de tokens, metodo de alineacion (RLHF, DPO u otro) y hiperparametros no se detallan en la model card.

La unica innovacion tecnica documentada es el uso de Unsloth para el entrenamiento y la conversion a GGUF, que la model card describe como "2x faster" respecto a un flujo estandar. Tambien se menciona un ajuste del comportamiento del token BOS para compatibilidad con GGUF. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras tecnicas.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno, segun la etiqueta "conversational" del Hub.
- Razonamiento y generacion de codigo heredados del modelo base Llama-3.2-3B-Instruct, aunque no hay evaluaciones publicadas que lo confirmen para este finetune.
- Soporte de plantilla de chat mediante la bandera `--jinja` de llama.cpp, necesaria para aplicar correctamente el chat template.
- Compatibilidad con endpoints de tipo OpenAI (etiqueta `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio, tool calling y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado local de asistentes conversacionales: el archivo Q4_K_M de 2,0 GB cabe en GPUs de consumo de 6-8 GB de VRAM y permite ejecutar un chat con llama.cpp o Ollama en portatiles y estaciones de trabajo sin infraestructura en la nube.
- Pruebas de pipelines de ajuste fino: sirve como referencia reproducible del flujo Unsloth -> GGUF, util para validar scripts de conversion, cuantizacion y despliegue antes de aplicarlos a modelos mayores.
- Despliegue en entornos con recursos muy limitados: al ser un modelo de 3B cuantizado a Q4_K_M, puede ejecutarse en CPU con llama.cpp, lo que permite integrarlo en dispositivos sin GPU para tareas de generacion de texto de baja latencia.
- Evaluacion comparativa de finetunes: al derivar de Llama-3.2-3B-Instruct, puede compararse directamente contra el modelo base en tareas de chat para medir el efecto del ajuste, siempre que se construya un conjunto de evaluacion propio.
- Integracion en aplicaciones con cliente compatible con OpenAI: la etiqueta `endpoints_compatible` sugiere que puede servirse a traves de un endpoint compatible con la API de OpenAI, facilitando sustituir un backend en pruebas de integracion.
- Educacion y demostraciones: el Modelfile de Ollama incluido simplifica mostrar el ciclo completo de publicacion de un modelo en Hugging Face en talleres o documentacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con cuantizacion Q4_K_M, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100). El modelo no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM; tambien puede ejecutarse en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf theresa07/marvel-llama-3.2 --jinja`), Ollama mediante el Modelfile incluido, y servidores compatibles con la API de OpenAI. vLLM y TGI no estan documentados para este repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marvel-llama-3.2 (theresa07) | 3,21B | No disponible | GGUF Q4_K_M | No disponible | Hugging Face, 0 descargas |
| Llama-3.2-3B-Instruct (Meta) | 3,21B | 128K tokens (segun model card publica de Meta) | Safetensors, GGUF oficial | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct (Alibaba) | ~3,1B | 32K tokens (segun model card publica) | Safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita a datos publicos de los modelos base; no hay benchmarks del finetune marvel-llama-3.2 que permitan afirmar mejoras o degradaciones frente a Llama-3.2-3B-Instruct. La ventaja practica del repo es la disponibilidad inmediata en GGUF Q4_K_M y el Modelfile de Ollama; su desventaja es la ausencia de licencia declarada, de idiomas y de cualquier evaluacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Llama 3.2 hereda los sesgos del modelo base, pero no se documenta ningun analisis.
- Riesgo de alucinacion: presente como en cualquier LLM de 3B; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas no estan declarados en el Hub; no se debe asumir el contexto de 128K del modelo base sin verificarlo.
- Restricciones de licencia: la licencia no esta declarada en el Hub. Al derivar de Llama-3.2-3B-Instruct, es probable que apliquen los terminos de la Llama 3.2 Community License de Meta, pero el autor no lo confirma; antes de un uso comercial conviene contactar con el autor o asumir la licencia del modelo base.
- Caveat de produccion: el repo tiene 0 descargas y 0 likes, y no incluye dataset, hiperparametros ni evaluaciones; no hay evidencia de que el finetune mejore al modelo base.
- Ajuste del token BOS: la model card advierte de que se modifico el comportamiento del BOS para GGUF; conviene verificar la calidad de las respuestas con la plantilla de chat aplicada mediante `--jinja`.
- Unico archivo publicado: solo existe Q4_K_M; no hay variantes Q8_0, Q5_K_M ni F16 para comparar perdida de calidad por cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/theresa07/marvel-llama-3.2
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Modelo base de referencia: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
