# Unclouded-Labs/CLIP-ViT-B-32-recovered

## Resumen

CLIP-ViT-B-32-recovered es un paquete de reconstruccion del checkpoint original de OpenAI CLIP ViT-B/32, publicado por Unclouded-Labs. No se trata de un modelo nuevo ni de un fine-tuning: es una reproduccion del checkpoint `ViT-B-32.pt` de OpenAI en un formato de runtime propio ("operand image"), acompanado del vocabulario BPE y del codigo fuente necesario para compilar aplicaciones nativas en CPU y CUDA. El objetivo declarado es ofrecer una via de ejecucion verificable del modelo CLIP original fuera del ecosistema PyTorch.

El artefacto contiene los dos codificadores (imagen y texto) y la puntuacion conjunta del modelo CLIP ViT-B/32, con 151.277.313 posiciones aprendidas o derivadas de aprendizaje retenidas en un binario de 605.156.992 bytes en FP32. La model card es explicitamente cauta: afirma que "el computo es ejecutable" pero que "los roles matematicos y la necesidad de los valores retenidos siguen abiertos", lo que sugiere un trabajo de ingenieria inversa o recuperacion de formato mas que una validacion cientifica completa del modelo.

La relevancia es limitada y muy especifica: resulta de interes para quien necesite ejecutar CLIP ViT-B/32 en entornos sin PyTorch, con dependencias minimas (oneMKL en CPU, CUDA/cuBLAS en GPU) y con verificacion criptografica de integridad. No aporta capacidades nuevas respecto al CLIP original y su adopcion en produccion requeriria evaluar la licencia, que no esta declarada de forma explicita para el conjunto del paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (transformer de vision + transformer de texto, emparejamiento contrastivo) |
| Parametros totales | 151.277.313 posiciones retenidas (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el texto se trunca a 77 tokens en CLIP ViT-B/32 original; no confirmado en este paquete) |
| Tipos de cuantizacion | solo FP32 (el paquete declara FP32 exacto; TF32 fallo el panel de validacion CUDA) |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el paquete; se incluye aviso MIT de OpenAI para checkpoint y datos BPE |
| Formato de pesos | binario propio ("operand image", `coefficients.bin`) + `bpe_simple_vocab_16e6.txt.gz`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es CLIP ViT-B/32 de OpenAI: un Vision Transformer con parches de 32x32 y un transformer de texto, entrenados de forma contrastiva sobre pares imagen-texto para alinear ambos espacios de embedding. El paquete recupera los pesos de ese checkpoint y los reempaqueta en un "operand image" en FP32 con un mapeo exacto, acompanado del vocabulario BPE original (`bpe_simple_vocab_16e6.txt.gz`) y de codigo fuente para construir aplicaciones nativas en CPU y CUDA.

No hay entrenamiento nuevo ni ajuste fino: el modelo base declarado es `openai/clip-vit-base-patch32` con relacion `finetune`, pero la model card describe una reproduccion del checkpoint original, no un reentrenamiento. La innovacion tecnica es de ingenieria de runtime: compilacion nativa con Intel oneMKL (CPU) o CUDA Toolkit y cuBLAS (GPU), verificacion de integridad mediante `sha256sum -c SHA256SUMS`, y validacion numerica contra PyTorch en CPU y CUDA. El panel FP32 en CUDA paso; TF32 fallo el mismo panel, lo que indica que el paquete esta pensado para precision completa y no para aceleracion con tensor cores reducidos. La configuracion de referencia CPU fue un Ryzen 9 5900X con oneMKL 2024.2.0 y la GPU de validacion una RTX 3080 (SM 8.6).

## Capacidades

- Clasificacion zero-shot de imagenes: puntuacion de similitud imagen-texto para asignar etiquetas sin entrenamiento especifico.
- Generacion de embeddings de imagen y de texto, con seis arrays de salida (embeddings y puntuaciones) segun la model card.
- Busqueda y recuperacion imagen-texto mediante similitud en el espacio conjunto.
- Ejecucion nativa en CPU y CUDA sin dependencia de PyTorch en tiempo de inferencia.
- Verificacion criptografica de integridad del artefacto (hashes SHA256).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo de texto: no produce lenguaje, solo embeddings y puntuaciones.
- Capacidades multilingues: no disponibles; CLIP original esta orientado a ingles y este paquete no documenta idiomas.

## Casos de uso

- Clasificacion de imagenes en produccion sin PyTorch: el paquete permite compilar un binario nativo que recibe imagen y texto y devuelve puntuaciones, util en entornos donde instalar el stack de PyTorch no es viable.
- Moderacion de contenido visual: etiquetado zero-shot de imagenes frente a un conjunto de categorias definidas en texto, aprovechando el emparejamiento contrastivo del modelo.
- Busqueda semantica de imagenes: indexacion de un catalogo mediante embeddings de imagen y consulta por texto, con la ventaja de ejecutar en CPU con oneMKL si no hay GPU disponible.
- Verificacion de integridad en pipelines regulados: el uso de `SHA256SUMS` y de un runtime compilado permite auditar exactamente que pesos se ejecutan, algo relevante en entornos con requisitos de trazabilidad.
- Prototipado en estaciones de trabajo con GPU consumer: la validacion en RTX 3080 indica que el paquete es viable en hardware de gama alta consumer para lotes pequenos.
- Investigacion en recuperacion de formatos: el artefacto y su manifiesto (`artifacts.json`) sirven como caso de estudio para reproducir checkpoints en formatos alternativos y comparar numericamente contra PyTorch.
- Etiquetado asistido de datasets: generacion de etiquetas preliminares zero-shot sobre grandes lotes de imagenes antes de una revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta validaciones numericas de equivalencia (comparaciones CPU y CUDA contra PyTorch, hashes de endpoints FP32 y un "public CPU smoke receipt"), no metricas de calidad como ImageNet zero-shot, MMLU o similares.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 605.156.992 bytes en FP32 (aproximadamente 0,56 GiB); la inferencia CUDA requiere margen adicional para activaciones y buffers de cuBLAS, no cuantificado en la informacion disponible.
- GPU validadas: RTX 3080 (SM 8.6) segun la model card. Otras GPU no estan documentadas.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU con soporte CUDA y cuBLAS deberia ser suficiente, pero no hay validacion publicada al respecto.
- CPU: configuracion de referencia Ryzen 9 5900X con Intel oneMKL 2024.2.0 secuencial.
- Cabe en GPU consumer: si, segun la validacion en RTX 3080; el peso en FP32 es inferior a 1 GiB.
- Opciones de despliegue: compilacion nativa con `build.py` (CPU con oneMKL, GPU con CUDA Toolkit y cuBLAS) y CLI incluida. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIP-ViT-B-32-recovered (este) | 151.277.313 posiciones retenidas | no disponible | binario propio FP32 + BPE | no disponible (aviso MIT de OpenAI incluido) | Hugging Face, 0 descargas |
| openai/clip-vit-base-patch32 | ~151 M | 77 tokens (original) | PyTorch (.pt) / safetensors en variantes | MIT (material OpenAI) | Hugging Face, ampliamente usado |
| open_clip ViT-B-32 (laion) | ~151 M | 77 tokens | safetensors, GGUF en algunas variantes | MIT / Apache-2.0 segun variante | Hugging Face y GitHub |
| SigLIP base (google) | ~203 M (variante base) | 64 tokens | safetensors | Apache-2.0 | Hugging Face |

La comparativa se limita a la categoria de modelos imagen-texto de ~150-200 M de parametros. El paquete recuperado no ofrece ventajas de calidad frente al CLIP original (es el mismo checkpoint), pero si un runtime nativo y verificacion de integridad. La licencia del paquete no esta declarada, lo que es una desventaja frente a las alternativas con licencia explicita.

## Limitaciones y advertencias

- La model card admite que "los roles matematicos y la necesidad de los valores retenidos siguen abiertos": la validacion es de ejecucion y equivalencia numerica, no una garantia de correccion semantica completa.
- Licencia del paquete no declarada; solo se incluye el aviso MIT de OpenAI para checkpoint y datos BPE. El uso comercial del artefacto requiere aclaracion juridica previa.
- Solo FP32: TF32 fallo el panel de validacion CUDA, por lo que no se puede asumir aceleracion con tensor cores reducidos.
- Sin soporte documentado de cuantizacion (no hay GGUF, INT8 ni FP16), lo que limita el despliegue en hardware con poca memoria.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni respuestas conversacionales.
- Idiomas no documentados; hereda las limitaciones del CLIP original, orientado a ingles.
- Riesgo de sesgos heredados del dataset de entrenamiento original de OpenAI CLIP, no evaluados en este paquete.
- Sin benchmarks de calidad publicados; no se puede comparar su rendimiento zero-shot con alternativas sin medirlo.
- Dependencias nativas especificas (oneMKL 2024.2.0 en CPU, CUDA Toolkit y cuBLAS en GPU) que pueden complicar el despliegue en entornos gestionados.
- Cero descargas y cero likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Unclouded-Labs/CLIP-ViT-B-32-recovered
- Fuente y evidencia registrada: https://github.com/Unclouded-Labs/L-Wave/tree/7bc8230107e6d8f1ce823684ed0b44898ddd0785/evidence/2026-12-04
- OpenAI CLIP (repositorio original): https://github.com/openai/CLIP
- Guia de compilacion y verificacion: `BUILD.md` dentro del repositorio del modelo
- Manifiesto del artefacto: `artifacts.json` dentro del repositorio del modelo
- Recibo de smoke test CPU: `public-cpu-smoke.json` dentro del repositorio del modelo
