# yaroshidi/Qwen4-35B-A3B-Abliterated-Q5_K_M

## Resumen

Qwen4-35B-A3B-Abliterated-Q5_K_M es una cuantizacion GGUF en formato Q5_K_M de un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario yaroshidi. El modelo base es un transformer de arquitectura MoE con 256 expertos por capa y top-8 activos, 40 capas y una longitud de contexto de 1.048.576 tokens. Sobre ese base se han aplicado ediciones directas de pesos (proyeccion fuera de direcciones de rechazo y de juicio) y un pase de entrenamiento LoRA, con el objetivo de eliminar los mecanismos de rechazo del modelo original.

El repositorio distribuye un unico archivo GGUF de 41,57 GB (38,72 GiB) listo para servir con llama.cpp, Ollama o LM Studio, sin necesidad de convertir ni cuantizar. El modelo almacena 56,8B parametros segun la model card (35,9B de texto, 20,5B de tabla n-gram PLE y 0,45B de vision), aunque los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos.

Es relevante para desarrolladores que necesitan un modelo MoE de gran contexto con comportamiento sin rechazos y despliegue local en un solo archivo. La licencia declarada es "other" y sigue, segun el autor, la licencia del modelo base Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (256 expertos por capa, top-8 activos, 40 capas), con DeltaNet, MTP head y hyper-connections |
| Parametros totales | 56,8B segun model card (35,9B texto, 20,5B tabla n-gram PLE, 0,45B vision); 56.376.690.560 en metadatos del Hub |
| Parametros activos | no disponible (top-8 de 256 expertos por capa; cifra exacta no publicada) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Q5_K_M para expertos enrutados; Q8_0 para tensores de control; F32 para tensores 1D; 5,90 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | other (sigue la licencia del modelo base Qwen4-35B-A3B) |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos por capa, top-8 activos y 40 capas. La model card menciona componentes adicionales: DeltaNet, MTP head (multi-token prediction) y hyper-connections. El contexto alcanza 1.048.576 tokens. El repositorio incluye 912 tensores en un unico archivo GGUF de 41,57 GB, con 5,90 bits por peso.

El proceso de abliteracion consta de cinco pasos ejecutados localmente en una DGX Spark GB10 con la herramienta Trainer Cockpit. Primero se proyecta fuera la direccion de rechazo en las capas 13-33 (overshoot 1,5, 63 tensores). Segundo, se proyecta fuera la direccion de juicio en las capas 3-6 y 37-39 (ON) y 11-22 (OFF), con overshoot 1,0 y 57 tensores. Tercero, un segundo pase de concepto en las capas 9, 10 y 13 (ON) y 23, 24 y 25 (OFF), con overshoot 1,5 y 18 tensores. Los pasos 1-3 son ediciones directas de pesos sin entrenamiento por gradiente. El cuarto paso es un entrenamiento LoRA (rank 4, alpha 8, 2 epocas, learning rate 1,5e-4) sobre 422 filas de entrenamiento, con perdida final de 1,714 y 240 tensores actualizados tras el merge. El quinto paso exporta a GGUF BF16 (112,81 GB) y convierte a Q5_K_M manteniendo Q8_0 en los tensores de control (atencion, router MoE, experto compartido, DeltaNet, MTP head y hyper-connections). El autor indica que el entrenamiento se hizo con DeepSeek V4.1 Flash 1214 (abliterated).

## Capacidades

- Generacion de texto conversacional y razonamiento, con la ventana de contexto de 1.048.576 tokens del modelo base.
- Componente de vision segun los metadatos de la model card (0,45B parametros), aunque no se detalla la tarea concreta.
- Comportamiento sin rechazos ("uncensored") por eliminacion de direcciones de rechazo y juicio en los pesos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Etiquetas think: no mencionadas en la model card.
- Compatible con endpoints de la API del Hub segun los tags del repositorio.

## Casos de uso

- Asistencia conversacional local sin filtros de rechazo: el modelo puede mantener dialogos multi-turno con hasta 1.048.576 tokens de contexto y responde sin las negativas del modelo base, lo que encaja en entornos de investigacion sobre comportamiento de modelos.
- Analisis de documentos extensos: con un contexto de mas de un millon de tokens, se puede cargar un corpus completo (codigo, expedientes, articulos) y hacer preguntas sobre el sin troceado.
- Despliegue en una sola maquina de 128 GB: al ser un unico GGUF de 41,57 GB, se sirve directamente con llama-server o llama-cli en una DGX Spark GB10 o en dos GPU de 48 GB.
- Evaluacion de seguridad y red-teaming: el modelo abliterado sirve como sujeto de pruebas para medir como responde un modelo sin direcciones de rechazo, comparandolo con el Qwen4-35B-A3B original.
- Generacion de codigo y razonamiento tecnico: la cuantizacion mantiene Q8_0 en atencion, router, experto compartido y DeltaNet para preservar el razonamiento, lo que lo hace apto para tareas de programacion en entornos locales.
- Prototipado de asistentes con requisitos de privacidad: el despliegue local con llama.cpp evita enviar datos a servicios externos, util en entornos con datos sensibles.
- Investigacion sobre edicion de pesos: el repositorio documenta el manifiesto de abliteracion (capas, overshoot, tensores afectados), lo que permite reproducir o comparar el efecto de cada pase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 41,57 GB (38,72 GiB); con buffers de contexto y overhead de llama.cpp se necesita aproximadamente 42-48 GB de memoria total.
- GPU recomendadas: segun el autor, cabe en una DGX Spark GB10 de 128 GB o en 2 GPU de 48 GB (por ejemplo, 2x A6000/L40S). No se indican cifras para A100 o H100.
- Cabe en consumer GPU: no en una sola GPU de consumo (24 GB o 32 GB) con esta cuantizacion; haria falta repartir entre varias o usar una cuantizacion menor no publicada en este repositorio.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama y LM Studio, segun la model card. vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-Q5_K_M | 56,8B almacenados (MoE top-8 de 256) | 1.048.576 | GGUF Q5_K_M (41,57 GB) | other (sigue la del base) | Repo publico, 284 descargas |
| Qwen/Qwen4-35B-A3B | 56,8B almacenados (MoE top-8 de 256) | 1.048.576 | BF16 y cuantizaciones oficiales | licencia del base | Repo oficial de Qwen |
| Otros modelos abliterados del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada, salvo el propio modelo base.

## Limitaciones y advertencias

- La abliteracion elimina direcciones de rechazo y juicio en los pesos; el modelo puede producir contenido que el base rechazaria, con implicaciones legales y de seguridad en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones; la edicion de pesos y el LoRA sobre solo 422 filas pueden degradar la fidelidad respecto al base.
- La perdida final del LoRA (1,714) y el conjunto de entrenamiento reducido (422 filas) sugieren un ajuste ligero que no garantiza mejoras generales.
- Licencia "other": hay que consultar la licencia de Qwen4-35B-A3B antes de uso comercial; el autor no la reproduce en el repositorio.
- Idiomas soportados no declarados; no hay garantia de comportamiento multilingue.
- No hay datos de benchmarks ni de latencia; el rendimiento real en tareas concretas no esta verificado.
- El repositorio declara un precio ($49 modelo individual, $149 pack de 3, $299 trabajo privado), lo que introduce una condicion comercial adicional a la licencia.
- El modelo base y la fecha de creacion (2026-12-21) no permiten verificar la disponibilidad de documentacion oficial adicional.
- La cuantizacion Q5_K_M de 41,57 GB no cabe en GPU de consumo individual; el despliegue requiere hardware de 48 GB o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yaroshidi/Qwen4-35B-A3B-Abliterated-Q5_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivo GGUF: Qwen4-35B-A3B-Abliterated-Q5_K_M.gguf (41,57 GB) dentro del repositorio
- Herramienta citada por el autor: Trainer Cockpit (sin enlace en la informacion proporcionada)
