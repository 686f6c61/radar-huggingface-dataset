# reaperdoesntknow/Qwen3.5-4B-Opus-Distil

## Resumen

Qwen3.5-4B-Opus-Distil es un modelo de lenguaje y vision (vision-language model) de aproximadamente 4.205 millones de parametros, publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un ajuste fino (finetune) sobre una base Qwen3.5 de 4B, destilado a partir de un modelo de referencia denominado "project-opus-distil" segun la nomenclatura de los archivos. El autor lo ha convertido a formato GGUF mediante Unsloth y lo distribuye exclusivamente en ese formato, orientado a su uso con llama.cpp.

El modelo se presenta como compatible con endpoints y con capacidades conversacionales, e incluye un proyector multimodal (mmproj) en BF16, lo que indica soporte de entrada de imagenes ademas de texto. La relevancia actual radica en que ofrece un modelo pequeno y ejecutable en local, con cuantizacion Q4_K_M, pensado para entornos donde no se dispone de GPU de datacenter ni de acceso a APIs propietarias.

La informacion publicada es escasa: no se detalla la licencia, los idiomas soportados, la composicion del dataset de entrenamiento ni resultados de benchmarks. Esta ficha recoge unicamente los datos verificables a partir de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con proyector multimodal (vision-language model); familia Qwen3.5 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y BF16 (proyector mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (unico formato publicado) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3.5 de 4B parametros, una arquitectura transformer decoder-only propia de la familia Qwen. Sobre esa base se ha realizado un ajuste fino de destilacion a partir de un modelo profesor denominado "project-opus-distil", segun se deduce del nombre de los archivos publicados. El resultado se ha convertido a GGUF con Unsloth, que el autor indica que entreno "2x mas rapido" con su toolchain.

La publicacion incluye dos artefactos: un archivo cuantizado Q4_K_M para el modelo de lenguaje y un archivo BF16-mmproj que actua como proyector visual para el modo multimodal. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja`).
- Procesamiento de imagenes (vision-language model) mediante el proyector mmproj en BF16 y la herramienta `llama-mtmd-cli`.
- Razonamiento multi-turno orientado a dialogo, segun la etiqueta "conversational".
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no documentado.

## Casos de uso

- Asistente conversacional local: al ejecutarse en formato GGUF Q4_K_M con llama.cpp, puede desplegarse en un portatil o estacion de trabajo sin GPU dedicada para mantener conversaciones multi-turno con contexto gestionado por la plantilla Jinja.
- Descripcion y analisis de imagenes en local: el proyector mmproj permite pasar imagenes a `llama-mtmd-cli` para tareas de captioning, extraccion de texto de capturas o interpretacion de diagramas sin enviar datos a la nube.
- Prototipado rapido de aplicaciones de IA: al ser un modelo de 4B cuantizado a Q4_K_M, cabe en memoria de sistemas modestos y sirve para validar pipelines de chat antes de escalar a modelos mayores.
- Procesamiento de documentos con imagenes embebidas: combinando texto e imagen, puede resumir capturas de pantalla, graficos o formularios en flujos de trabajo internos.
- Educacion y experimentacion: util para investigadores que quieran estudiar el comportamiento de un modelo destilado pequeno con capacidad multimodal sin coste de API.
- Integracion en herramientas de escritorio: al usar llama.cpp como runtime, puede embeberse en aplicaciones de escritorio o CLI que requieran inferencia offline.
- Base para nuevos ajustes finos: al estar disponible en GGUF y derivar de Qwen3.5, sirve como punto de partida para experimentos de destilacion o cuantizacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M de un modelo de 4B ocupa aproximadamente 2,5-3 GB, por lo que requiere del orden de 3-4 GB de memoria para el modelo de lenguaje; el proyector mmproj en BF16 anade una cantidad adicional no especificada.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4090) puede ejecutar la version Q4_K_M; en GPU de datacenter (A100, H100) el modelo es sobredimensionado para su tamano y no aprovecha su capacidad.
- Cabe en GPU consumer: si, en la mayoria de GPU con 6 GB o mas; tambien puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y cualquier frontend compatible con GGUF; el tag `endpoints_compatible` sugiere integracion con servicios de inferencia compatibles con la API de endpoints. No se ha publicado soporte explicito para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Opus-Distil | 4,2B | no disponible | no disponible | GGUF | Vision-language, destilado, comunidad |
| Qwen2.5-VL-3B | ~3B | 32K (segun familia Qwen2.5-VL) | Apache 2.0 (familia Qwen) | safetensors, GGUF | Vision-language oficial de Alibaba |
| Llama 3.2 3B | 3,2B | 128K | Llama Community License | safetensors, GGUF | Solo texto, ampliamente soportado |
| Phi-3.5-vision | ~4,2B | 128K | MIT | safetensors | Vision-language de Microsoft |

La comparativa se ofrece como referencia de categoria; los datos de los modelos alternativos provienen de sus respectivas familias y deben verificarse en sus model cards. No se dispone de datos de rendimiento comparativo para el modelo de esta ficha.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o revisar la model card original antes de usarlo en produccion.
- Idiomas no documentados: se desconoce si el ajuste fino conserva el multilingue de la base Qwen3.5 o si se ha degradado a un subconjunto.
- Riesgo de alucinacion: como cualquier modelo de 4B destilado, puede generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento o matematicas.
- Datos de entrenamiento no publicados: no se puede evaluar la composicion del dataset ni posibles sesgos heredados del modelo profesor.
- Solo disponible en GGUF: no se distribuyen pesos en safetensors para el modelo ajustado, lo que limita el uso con frameworks como vLLM o TGI.
- Contexto desconocido: al no documentarse la longitud de contexto, no se recomienda asumir ventanas largas en produccion.
- Modelo de comunidad: publicado por un usuario individual, sin el respaldo de un laboratorio; la calidad y el mantenimiento no estan garantizados.
- Capacidad multimodal limitada por el proyector mmproj: el rendimiento en vision depende de la calidad del proyector y no se ha documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Opus-Distil
- Unsloth (toolchain de entrenamiento y conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
- Familia Qwen (modelo base): https://huggingface.co/Qwen
