# slawguy/SocratesLM-31B-SFT-GGUF

## Resumen

SocratesLM-31B-SFT es un ajuste fino del modelo instructivo google/gemma-4-31b-it orientado a la ensenanza socratica en el marco del proyecto KELE. Lo desarrolla Maximilian Khan (@slawguy) en el contexto del curso CSEN 346 (NLP) de la Universidad de Santa Clara, con una contribucion adicional de Ulises Chavarria para una ejecucion de evaluacion sobre hardware AMD. El modelo se presenta como un "profesor socratico" que guia al estudiante mediante preguntas en lugar de dar respuestas directas.

Tecnicamente se trata de un ajuste de la etapa 2 (SFT) mediante LoRA sobre el modelo base de 30.697.345.596 parametros (~30,7 B), posteriormente fusionado y cuantizado a GGUF en formato Q5_K_M para su uso con llama.cpp. El repositorio incluye tanto el modelo fusionado cuantizado como el adaptador LoRA final y los registros de entrenamiento, lo que facilita la reproducibilidad y el analisis del proceso.

Su relevancia es acotada pero concreta: es un ejemplo de especializacion de un modelo grande de proposito general hacia una tarea pedagogica muy definida (dialogo socratico), empaquetado en un formato desplegable en hardware de consumo. No obstante, se trata de un artefacto de investigacion academica, sin benchmarks publicados en la informacion disponible y con escasa traccion en la comunidad (316 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-31b-it; detalles no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (unica publicada); adaptador LoRA en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | GGUF (modelo fusionado), safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31b-it, un transformer decoder-only de aproximadamente 30,7 mil millones de parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) de etapa 2 mediante LoRA, cuyo objetivo es convertir el modelo en el "profesor socratico" del marco KELE (Peng et al., Findings of EMNLP 2025). Tras el entrenamiento, el adaptador se fusiono con los pesos base y el resultado se convirtio a GGUF con llama.cpp en cuantizacion Q5_K_M.

Los datos de entrenamiento proceden de SocratDataset (y su version en ingles SocratDataset-EN), un corpus construido especificamente para el dialogo socratico. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO adicionales. El repositorio incluye los registros de entrenamiento, incluidos los intentos fallidos (OOM, reinicios, problemas de plantilla y rutas), lo que documenta el proceso pero no aporta cifras de rendimiento.

El entrenamiento principal se realizo en una NVIDIA RTX 5090 de 32 GB, y existe una ejecucion relacionada de QLoRA (etapa 2b) llevada a cabo por Ulises Chavarria sobre una AMD Radeon AI PRO R9700 junto a un Mac mini M4. No se documentan innovaciones arquitectonicas propias: el modelo hereda la arquitectura y las capacidades del Gemma-4-31B-it original, limitandose el ajuste a modificar el comportamiento conversacional hacia el estilo socratico.

## Capacidades

- Generacion de texto conversacional orientada a la ensenanza socratica: formula preguntas guia en lugar de respuestas directas.
- Razonamiento multi-turno: mantiene dialogos pedagogicos estructurados segun el marco KELE.
- Herencia de las capacidades del modelo base Gemma-4-31B-it (razonamiento general, codigo, matematicas y posible vision, segun el modelo original; no confirmado en esta ficha).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este ajuste.
- Capacidades multilingues: no disponibles; el entrenamiento se realizo sobre SocratDataset y SocratDataset-EN, lo que sugiere foco en ingles.
- Modo "thinking" o etiquetas think: no documentado.
- Despliegue en llama.cpp gracias al formato GGUF Q5_K_M.

## Casos de uso

- Tutoria academica automatizada: el modelo puede conducir sesiones de estudio guiadas por preguntas, adecuado porque su SFT lo especializa precisamente en el estilo socratico del marco KELE.
- Asistente de refuerzo en plataformas educativas: integrable como tutor conversacional multi-turno que evalua la comprension del alumno mediante preguntas progresivas.
- Formacion de profesores: uso como simulador de estudiante o de docente para practicar tecnicas de mayeutica y dialogo guiado.
- Investigacion en NLP educativa: reproducible gracias a los logs de entrenamiento, el adaptador LoRA y el dataset SocratDataset, util para comparar variantes de SFT.
- Despliegue local en hardware de consumo: el GGUF Q5_K_M permite ejecucion con llama.cpp en equipos con GPU de gama alta (se entreno en una RTX 5090 de 32 GB), sin depender de servicios en la nube.
- Evaluacion comparativa de tecnicas de ensenanza: el modelo sirve como "profesor" en pipelines de evaluacion como el run `t4-bert-gemma-sft-fewshot10-n681` del dataset MELE-experiments.
- Prototipado de chatbots educativos con requisitos de privacidad: al poder ejecutarse localmente, evita enviar conversaciones de estudiantes a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia una evaluacion cualitativa mediante el run `t4-bert-gemma-sft-fewshot10-n681` del dataset slawguy/MELE-experiments, sin cifras comparativas presentadas en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22,4 GB en total (incluye modelo, adaptador y logs); el GGUF Q5_K_M de un modelo de ~30,7 B requiere del orden de 21-23 GB de VRAM o memoria unificada para cargarse completo.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB, usada en el entrenamiento), A100 40/80 GB, H100, o GPUs con 24 GB o mas para cuantizaciones mas agresivas.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y previsiblemente en RTX 4090 (24 GB) con Q5_K_M ajustado o cuantizaciones menores; en GPUs de 16 GB requeriria cuantizaciones mas bajas no publicadas.
- Opciones de despliegue: llama.cpp (formato nativo del GGUF), y por extension Ollama u otros frontends compatibles con GGUF. No se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SocratesLM-31B-SFT-GGUF | ~30,7 B | no disponible | GGUF Q5_K_M + LoRA | Gemma | Especializado en ensenanza socratica (KELE); sin benchmarks publicados |
| google/gemma-4-31b-it (base) | ~30,7 B | no disponible | safetensors | Gemma | Modelo instructivo general; base de este ajuste, sin especializacion pedagogica |
| ulises-c/SocratesLM-31B-stage2b-QLoRA | ~30,7 B | no disponible | LoRA (QLoRA) | Gemma | Variante relacionada del mismo proyecto, entrenada en AMD R9700 + Mac M4 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en tareas socraticas o generales.
- Proyecto academico con escasa validacion externa: 316 descargas y 0 likes sugieren poca adopcion y revision por la comunidad.
- Riesgo de alucinacion: inherente a los modelos de ~30 B; el estilo socratico puede enmascarar respuestas incorrectas tras preguntas guia.
- Sesgos conocidos: no documentados, pero heredados del modelo base Gemma-4-31B-it y del dataset SocratDataset, de composicion no detallada.
- Limitaciones de idioma: el entrenamiento se realizo sobre SocratDataset y su version en ingles; el soporte multilingue no esta confirmado.
- Restricciones de licencia: sujeto a la licencia Gemma de Google, que impone condiciones de uso comercial y de redistribucion que deben revisarse antes de produccion.
- Contexto maximo no documentado: no se puede garantizar el comportamiento en conversaciones muy largas.
- Formato unico GGUF Q5_K_M: no hay versiones en otros formatos o cuantizaciones en el repositorio, lo que limita el ajuste fino a hardware disponible.
- Idoneidad para produccion no demostrada: es un artefacto de investigacion, sin garantias de robustez, seguridad ni filtrado de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slawguy/SocratesLM-31B-SFT-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Variante QLoRA relacionada: https://huggingface.co/ulises-c/SocratesLM-31B-stage2b-QLoRA
- Dataset de evaluacion: https://huggingface.co/datasets/slawguy/MELE-experiments
- Dataset SocratDataset: https://huggingface.co/datasets/ulises-c/SocratDataset
- Dataset SocratDataset-EN: https://huggingface.co/datasets/ulises-c/SocratDataset-EN
- Codigo del proyecto: https://github.com/ulises-c/csen-346
- Perfil del autor: https://huggingface.co/slawguy
- Perfil del colaborador: https://huggingface.co/ulises-c
