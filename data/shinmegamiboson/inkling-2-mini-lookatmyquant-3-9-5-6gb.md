# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9-5.6GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-3.9-5.6GB es una cuantización extrema del modelo base thinkingmachines/Inkling-2-Mini, un transformer de mezcla de expertos (MoE) orientado a generación de texto y razonamiento. La desarrolla el usuario shinmegamiboson mediante su herramienta propia LookAtMyQuant (v4), que aplica optimización con restricción de tasa (RCO) sobre una librería compartida de 24 capas con 48 visitas, calibrada con prosa en inglés, código, 13 idiomas y trazas de razonamiento generadas on-policy.

La particularidad de esta build es su estrategia de "flash split": el checkpoint se divide en una parte residente en RAM (3,878 GB, con 583 expertos "calientes" a alta precisión, todas las capas densas de atención y spine, routers duales y una caché KV de 16K tokens) y una parte en disco (9,374 GB totales, con 2.489 expertos "fríos" en int8 mapeados en memoria y una caché LRU de 256 MB). El objetivo es ejecutar un MoE de forma viable en Apple Silicon, incluyendo iOS, con un presupuesto de memoria muy ajustado.

Es relevante porque demuestra una técnica de cuantización y particionado que permite servir modelos MoE grandes en dispositivos con RAM limitada, sacrificando calidad de forma medible (KL de 0,0348 nats en inglés general frente al profesor BF16) a cambio de un footprint de disco de 9,374 GB y un consumo residente por debajo de 3,88 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente de tres pasadas (capas 6-17) y routers conmutados por modo |
| Parametros totales | No disponible (el modelo base no declara el recuento; el checkpoint BF16 del profesor ocupa 18,89 GB) |
| Parametros activos | No disponible (la build empaqueta 583 expertos calientes de un total de 3.072) |
| Longitud de contexto | 16K tokens (caché KV reservada de 780 MB) |
| Tipos de cuantizacion | RCO v4 con NVFP4 nativo en buckets de expertos sensibles; embeddings int8 mapeados en memoria; expertos fríos en int8 |
| Idiomas soportados | Inglés y multilingüe (calibración sobre 13 idiomas) |
| Licencia | No disponible |
| Formato de pesos | Formato propio de la librería trellis / lookatmyquant (split.json con partición caliente/fría); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con un bucle recurrente: las capas 6 a 17 se visitan tres veces, acumulando curvatura de Hessiana a través de las tres pasadas en lugar de aproximarla solo desde la primera. La cuantización LookAtMyQuant v4 compila el modelo desde una única librería candidata compartida de 24 capas y 48 visitas, calibrada sobre secuencias verificadas contra fugas de datos (leak-checked) de prosa inglesa, código, 13 idiomas y trazas de razonamiento on-policy.

La innovación principal es la asignación conjunta de anchos de bit mediante Rate-Constrained Optimization multi-visita, que distribuye el presupuesto entre embeddings, proyecciones de atención, cabeza de salida y buckets de expertos bajo un límite exacto de bytes de texto. En los niveles de 8,9, 11,2 y 12,8 GB, el paso directo de NVFP4 sobre los buckets de expertos más sensibles supera a builds v5 previas en un 21-24 % de divergencia KL en 13 idiomas, eliminando además un adaptador de steering de 121,8 MB. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de pensamiento (etiquetas think) y dos routers conmutados por esfuerzo: `effort = 0` y alto esfuerzo.
- Resolución de problemas matemáticos y algebraicos (la model card incluye un ejemplo de sistema de ecuaciones lineales).
- Generación de código, presente en la calibración del cuantizador.
- Capacidades multilingües limitadas a los 13 idiomas usados en calibración; el resto queda fuera de garantía.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Ejecución en Apple Silicon (macOS e iOS) mediante la librería lookatmyquant y el runtime trellis, con streaming de expertos desde disco.

## Casos de uso

- Inferencia local en iPhone o iPad: el split mantiene 3,878 GB residentes y transmite los 2.489 expertos fríos desde flash, lo que permite ejecutar un MoE conversacional en dispositivos con RAM unificada limitada.
- Asistente de razonamiento offline en macOS: con 16K de contexto y modo de pensamiento de alto esfuerzo, sirve para resolver problemas matemáticos y de lógica sin conexión.
- Prototipado de aplicaciones Swift: la integración con trellis y el pipeline de lookatmyquant permiten embeber el modelo en apps nativas de Apple sin backend.
- Evaluación de técnicas de cuantización: los valores KL publicados (0,0348 nats en inglés general, 0,0497 en 13 idiomas, 0,0296 en pensamiento retenido) sirven como referencia para comparar métodos de compresión MoE.
- Sustitución de un modelo denso pequeño en entornos con poca VRAM: el reparto caliente/frío reduce el requisito de memoria frente al checkpoint BF16 de 18,89 GB.
- Generación de código asistida en estación de trabajo Apple Silicon: la calibración incluye código, aunque la calidad en esta build de 8,9 GB es inferior a la de los niveles de 11,2 y 12,8 GB.
- Docencia e investigación sobre particionado de modelos: el archivo split.json documenta con precisión el presupuesto de RAM y disco, útil para estudiar compromisos memoria-calidad.

## Benchmarks y rendimiento

Los datos publicados son divergencias KL frente al profesor BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la información disponible.

| Build | Tamano texto (GB) | Bits por parametro | KL ingles general (nats) | KL 13 idiomas (nats) | KL plantillas 6 clases (nats) | KL pensamiento retenido (nats) |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 original | 18,89 | 5,80 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| LookAtMyQuant 12,8 GB | 12,739 | 3,91 | 0,0106 | 0,0159 | 0,0597 | 0,0101 |
| LookAtMyQuant 11,2 GB | 11,159 | 3,42 | 0,0166 | 0,0243 | 0,0741 | 0,0151 |
| Esta build (8,9 GB) | 8,849 | 2,72 | 0,0348 | 0,0497 | 0,0930 | 0,0296 |
| LookAtMyQuant 5,4 GB | 5,378 | 1,65 | 0,1169 | 0,1657 | 0,1591 | 0,1107 |
| LookAtMyQuant 4,7 GB | 4,716 | 1,45 | 0,1735 | 0,2518 | 0,1987 | 0,1506 |
| LookAtMyQuant 3,9 GB | 3,846 | 1,18 | 0,2590 | 0,3935 | 0,2467 | 0,2469 |

## Requisitos de hardware

- RAM residente: 3,878 GB (límite de 3,880 GB), incluyendo 1,782 GB de expertos calientes, 256 MB de caché LRU y 780 MB de caché KV para 16K tokens.
- Disco: 9,374 GB totales (límite de 9,500 GB), con 6,135 GB de expertos fríos y 0,23 GB de memoria flash de la capa 18.
- Plataforma: Apple Silicon exclusivamente (macOS e iOS); requiere lookatmyquant >= 0,8.0 y el runtime trellis.
- GPU recomendadas: no aplica; no hay soporte documentado para CUDA, A100, H100 ni RTX 4090.
- Cabe en hardware de consumo Apple: sí, en dispositivos con al menos 4 GB de RAM unificada disponible para el proceso, aunque el rendimiento depende de la velocidad del almacenamiento flash.
- Opciones de despliegue: `lamq generate` desde la CLI de lookatmyquant; vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato.
- Latencia y throughput: no disponibles; el streaming de expertos desde disco introduce dependencia del almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente al profesor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (8,9 GB) | No disponible (MoE, 583 expertos calientes) | 16K | KL 0,0348 nats (inglés) | No disponible | Hugging Face, runtime propio |
| LookAtMyQuant 11,2 GB | No disponible | 16K | KL 0,0166 nats | No disponible | Hugging Face |
| LookAtMyQuant 12,8 GB | No disponible | 16K | KL 0,0106 nats | No disponible | Hugging Face |
| LookAtMyQuant 5,4 GB | No disponible | 16K | KL 0,1169 nats | No disponible | Hugging Face |
| Profesor BF16 (Inkling-2-Mini) | No disponible | No disponible | Referencia (0,0000) | No disponible | Hugging Face |

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; no se puede confirmar el uso comercial.
- La calidad se degrada de forma medible: 0,0348 nats de KL en inglés y 0,0497 en 13 idiomas, frente a 0,0106 y 0,0159 en la build de 12,8 GB. La pérdida es mayor en plantillas estructuradas (0,0930 nats).
- La cuantización a 2,72 bits por parámetro puede provocar alucinaciones y errores en tareas de precisión; no se han publicado evaluaciones de tareas reales.
- Dependencia exclusiva de Apple Silicon y de la librería lookatmyquant >= 0,8.0; no hay compatibilidad con ecosistemas CUDA ni con formatos estándar como GGUF o safetensors.
- El streaming de expertos desde disco condiciona la latencia y el consumo energético; el rendimiento en iOS puede variar según el almacenamiento del dispositivo.
- Cobertura multilingüe limitada a los 13 idiomas de calibración; el resto de idiomas no está garantizado.
- El modelo base no documenta sesgos conocidos en la información disponible; conviene auditar las salidas antes de usarlo en producción.
- Repositorio de 18,6 GB con 18.426 descargas y 38 likes; el mantenimiento depende de un único autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9-5.6GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Build de 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Repositorio de lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio de lookatmyquant: https://lookatmyquant.com
