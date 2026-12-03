# OpenML-Research/Open-F1-Atlas-Qwen2.5-VL-3B-LoRA

## Resumen

Open-F1-Atlas-Qwen2.5-VL-3B-LoRA es un ajuste fino mediante LoRA del modelo multimodal Qwen2.5-VL-3B-Instruct, publicado por el grupo OpenML-Research. El modelo base es la variante de 3.000 millones de parametros de Qwen2.5-VL, la familia vision-language de Alibaba Qwen, en su version Instruct y cuantizada en 4 bits por Unsloth. El ajuste se ha realizado con las librerias Unsloth y TRL, segun indica la model card, lo que sugiere un entrenamiento optimizado en memoria.

El sufijo "F1-Atlas" del nombre sugiere una especializacion en contenido relacionado con Formula 1, aunque la model card no documenta el dataset de entrenamiento ni el objetivo concreto del ajuste. El repositorio contiene unicamente los pesos del adaptador LoRA (0,1 GB), no los pesos completos del modelo base.

Se trata de un modelo de investigacion con cero descargas y un unico "like" en el momento de la consulta, por lo que no dispone de validacion externa ni de benchmarks publicados. Su interes radica en ser un ejemplo de adaptacion eficiente de un VLM pequeno (3B) a un dominio concreto mediante LoRA, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL: vision encoder + LLM decoder) |
| Parametros totales | 3.000 millones (modelo base); el adaptador LoRA publicado no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-VL-3B soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | el modelo base referenciado esta en bnb-4bit; el adaptador LoRA se distribuye en safetensors |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un decoder de lenguaje. El adaptador se entreno partiendo de la version cuantizada en 4 bits de Unsloth (bnb-4bit), lo que reduce el consumo de VRAM durante el entrenamiento. La model card indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth y TRL, pero no especifica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

No se documentan innovaciones tecnicas propias del ajuste. Las capacidades multimodales (vision y texto) provienen del modelo base Qwen2.5-VL, no del adaptador. El repositorio solo contiene los pesos del adaptador, por lo que para su uso es necesario cargar el modelo base y aplicar el LoRA.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen2.5-VL-3B-Instruct.
- Comprension de imagenes: el modelo base es un VLM, por lo que el ajuste conserva capacidad de procesar entradas visuales.
- Generacion de codigo y matematicas: capacidades del modelo base, no verificadas tras el ajuste.
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base Qwen2.5-VL lo soporta, pero no se confirma para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card declara unicamente ingles (en).
- Capacidades especiales: no se documentan modos de pensamiento, audio ni otras modalidades adicionales.

## Casos de uso

- Analisis de contenido deportivo (Formula 1): dado el nombre "F1-Atlas", el modelo podria emplearse para extraer informacion de imagenes de carreras, clasificaciones o telemetria visual, aunque no hay documentacion que lo confirme.
- Prototipado de asistentes multimodales: al ser un adaptador ligero sobre un VLM de 3B, es adecuado para experimentar con pipelines de vision-lenguaje en entornos con VRAM limitada.
- Investigacion academica sobre LoRA: sirve como ejemplo reproducible de ajuste eficiente de un VLM pequeno con Unsloth y TRL.
- Clasificacion y descripcion de imagenes en dominios especificos: si el dataset de ajuste esta orientado a un dominio concreto, el adaptador podria mejorar la descripcion de imagenes de ese dominio frente al modelo base.
- Educacion y demos: su tamano reducido permite desplegarlo en GPUs de consumo para demostraciones interactivas.
- Base para nuevos ajustes: el adaptador puede servir como punto de partida para fine-tunings posteriores en dominios relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en 4 bits requiere aproximadamente 2-3 GB de VRAM; en fp16, unos 6-7 GB. El adaptador LoRA anade un consumo minimo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en GPUs con al menos 6-8 GB de VRAM para el modelo base en cuantizacion baja.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), y potencialmente llama.cpp u Ollama si se convierte el modelo base a GGUF; no se documenta soporte nativo de vLLM para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Open-F1-Atlas-Qwen2.5-VL-3B-LoRA | 3B (base) | no disponible | apache-2.0 | Hugging Face (adaptador LoRA) |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | apache-2.0 | Hugging Face |
| LLaVA-1.5-7B | 7B | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador.

## Limitaciones y advertencias

- No hay benchmarks ni evaluacion publicada: el rendimiento real del ajuste es desconocido.
- La model card no documenta el dataset de entrenamiento, por lo que se desconoce el dominio exacto y los posibles sesgos introducidos.
- Riesgo de alucinacion inherente al modelo base, no mitigado de forma documentada.
- Idioma declarado: solo ingles; el rendimiento en castellano no esta garantizado.
- El repositorio contiene solo el adaptador LoRA; es obligatorio cargar el modelo base para su uso.
- Cero descargas y un unico "like": no hay evidencia de uso en produccion ni validacion por la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen2.5-VL antes de un despliegue comercial.
- El modelo base esta cuantizado en 4 bits (bnb-4bit), lo que puede introducir perdida de precision frente a la version fp16.

## Enlaces

- Hugging Face: https://huggingface.co/OpenML-Research/Open-F1-Atlas-Qwen2.5-VL-3B-LoRA
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-VL-3B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
