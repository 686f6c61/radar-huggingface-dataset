# Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF es la distribucion cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) NVIDIA-Nemotron-3.5-Transcribe-30B-A4B de NVIDIA, publicada por Xylolabs. El modelo convierte voz en texto en 40 idiomas y combina un encoder de audio con un modelo de lenguaje de 30B parametros totales y 4B parametros activos (arquitectura MoE segun el sufijo A4B).

La relevancia de esta publicacion es doble: por un lado, pone el modelo original de NVIDIA al alcance de llama.cpp mediante cuantizaciones imatrix (Q8_0, Q4_K_M e IQ4_NL), incluido el encoder de audio en GGUF; por otro, Xylolabs publica un estudio de precision por tamano con divergencia KL y errores de palabra frente a BF16. Segun esos datos, las tres cuantizaciones generan un nivel de errores de palabra esencialmente identico al BF16 (6.31-6.34% frente a 6.28%) en 60 clips de FLEURS en ingles, aleman, frances, espanol y portugues.

El repo (80.9 GB) incluye variantes desde 19.76 GB hasta 35.00 GB para ejecucion local y permite contextos de 256K segun la tabla de hardware del autor. La licencia es OpenMDW-1.1, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo MoE segun el sufijo A4B; encoder de audio + modelo de lenguaje) |
| Parametros totales | 32.913.266.240 (metadatos del Hub) |
| Parametros activos | no disponible (el sufijo A4B sugiere 4B activos; no confirmado en la informacion disponible) |
| Longitud de contexto | 256K segun la tabla de hardware del autor; en el ejemplo de uso se lanza llama-server con `-c 16384` |
| Tipos de cuantizacion | Q8_0 (35.00 GB), Q4_K_M (25.27 GB), IQ4_NL (19.76 GB); imatrix |
| Idiomas soportados | 10 idiomas en la model card: en, de, fr, es, pt, it, nl, ko, ja, zh (el texto del autor menciona 40 idiomas en el modelo original) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (modelo de lenguaje y encoder de audio) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo combina un encoder de audio con un modelo de lenguaje y que la card original de NVIDIA esta bajo el titulo NVIDIA-Nemotron-3.5-Transcribe-30B-A4B. El sufijo A4B indica arquitectura de mezcla de expertos con aproximadamente 4B parametros activos sobre 32.9B totales, aunque la model card consultada no detalla capas, numero de expertos ni mecanismo de atencion. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en los datos proporcionados.

El trabajo de Xylolabs se centra en la cuantizacion: genera pesos GGUF con imatrix para el языковой model y el encoder de audio, y evalua la fidelidad frente al BF16 original en WikiText-2, chat y textos en coreano y codigo, midiendo divergencia KL y acuerdo top-1. Conviene senalar un caveat operativo importante documentado por el autor: la etiqueta think debe mantenerse desactivada (`enable_thinking: false`), porque con el modo pensamiento activo el modelo original se desvia de la peticion y Q4_K_M llego a producir una traduccion inventada.

## Capacidades

- Transcripcion de voz a texto (ASR) mediante un encoder de audio mas modelo de lenguaje.
- Soporte multilingue declarado en la model card para 10 idiomas: ingles, aleman, frances, espanol, portugues, italiano, neerlandes, coreano, japones y chino.
- Entrada de audio a traves de API tipo chat (`input_audio` en base64, formato WAV en el ejemplo).
- Compatible con endpoints (`endpoints_compatible` en los tags) y con llama.cpp mediante llama-server.
- Modo pensamiento (etiquetas think) activable pero expresamente desaconsejado para transcripcion por el autor de la cuantizacion.
- Capacidades adicionales de generacion de texto y conversacion segun los tags (`conversational`), aunque no estan detalladas en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas en multiples idiomas: el modelo cubre 10 idiomas declarados y soporta ventanas de hasta 256K tokens segun la tabla de hardware, lo que permite procesar grabaciones largas sin segmentar manualmente.
- Subtitulado de contenido audiovisual: la ejecucion local con Q4_K_M (25.27 GB) cabe en GPUs de 32 GB y el encoder de audio se descarga automaticamente con llama-server, simplificando el pipeline.
- Atencion al cliente con transcripcion de calidad: el menor error de palabra frente a modelos ASR pequenos (6.34% en Q4_K_M en los clips FLEURS evaluados) lo hace adecuado para transcribir incidencias antes de clasificarlas con otro modelo.
- Investigacion en procesamiento de voz: el estudio de fidelidad por cuantizacion (KL, top-1, errores de palabra) permite evaluar el impacto de la cuantizacion en evaluaciones reproducibles con FLEURS y WikiText-2.
- Procesamiento en servidor con presupuesto limitado: IQ4_NL (19.76 GB) permite despliegue en GPU de 24 GB con contexto de 256K y solo ligeramente peores metricas de KL (0.0347 frente a 0.0169 en Q8_0).
- Sistemas de dictado o notas de voz en escritorio: Q4_K_M e IQ4_NL caben en GPUs de consumo de 24-32 GB y se sirven por HTTP con el endpoint compatible con OpenAI de llama-server.
- Transcripcion de contenido en japones y coreano: el autor recomienda Q4_K_M o Q8_0 para estos idiomas, ya que IQ4_NL produce algo mas de errores de caracter.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad respecto al BF16 (errores de palabra en 60 clips FLEURS por idioma en ingles, aleman, frances, espanol y portugues con encoder de audio Q8_0; KL y acuerdo top-1 frente al modelo de lenguaje BF16 en WikiText-2, chat, coreano y codigo):

| Cuantizacion | Tamano | KL media | Top-1 | Errores de palabra |
|---|---:|---:|---:|---:|
| BF16 (referencia) | no disponible | — | — | 6.28% |
| Xylolabs Q8_0 | 35.00 GB | 0.0169 | 95.55% | 6.31% |
| Xylolabs Q4_K_M | 25.27 GB | 0.0205 | 94.64% | 6.34% |
| Xylolabs IQ4_NL | 19.76 GB | 0.0347 | 92.81% | 6.31% |

El autor indica que las tres cuantizaciones cometen aproximadamente los mismos errores de palabra que BF16 en esos clips. No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB para IQ4_NL (19.8 GB de archivo); 32 GB para Q4_K_M (25.3 GB); 48 GB o mas para Q8_0 (35.0 GB), segun la tabla del autor, que incluye KV cache, proyector de imagen y 1 GB de buffers.
- GPU recomendadas: no se especifican modelos concretos; las cifras de memoria implican GPUs de 24 GB (por ejemplo RTX 4090), 32 GB (por ejemplo A100 de 40 GB segun disponibilidad) y 48 GB o superiores.
- Cabe en GPU de consumo: si, IQ4_NL en 24 GB y Q4_K_M en 32 GB.
- Opciones de despliegue: llama.cpp b12087 o posterior mediante `llama-server -hf Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF:Q4_K_M -c 16384`; tambien se enlaza SGLang-Omni como opcion de servicio para el modelo original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos ASR comparables (por ejemplo Whisper u otros de la misma categoria) con parametros, contexto o resultados medibles. El autor menciona otros publicadores de cuantizaciones GGUF del mismo modelo base, con el mismo nivel de errores de palabra que las suyas segun su analisis, pero sin identificarlos ni dar cifras concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF | 32.9B (4B activos segun sufijo) | 256K | 6.31-6.34% errores de palabra (FLEURS, 5 idiomas) | OpenMDW-1.1 | GGUF en Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modo pensamiento debe desactivarse en transcripcion: el autor documenta que con la etiqueta think activada el modelo original se desvia de la peticion y que Q4_K_M produjo una traduccion inventada.
- IQ4_NL degrada ligeramente japones y coreano (mas errores de caracter); para estos idiomas se recomienda Q4_K_M o Q8_0.
- La model card declara 10 idiomas mientras el texto descriptivo menciona 40 idiomas en el modelo original: hay que verificar cobertura por idioma antes de produccion.
- Riesgo de alucinacion en modo pensamiento y en tareas fuera de transcripcion; los tags incluyen generacion conversacional, pero no hay evaluacion publicada de esa capacidad.
- La licencia OpenMDW-1.1 es distinta de las licencias de software habituales; debe revisarse el archivo LICENSE y THIRD_PARTY_NOTICES.md (incluye codigo de dos proyectos Apache-2.0) antes de uso comercial.
- No se han publicado benchmarks estandar (MMLU, HumanEval, WER sobre conjuntos amplios) en la informacion disponible.
- Las cifras de precision del autor provienen de 60 clips por idioma y de pruebas de KL sobre textos limitados, por lo que son indicativas y no equivalentes a una evaluacion de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-transcribe-30b-a4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe tecnico: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf
- Demo: https://huggingface.co/spaces/nvidia/nemotron-transcribe
- SGLang-Omni (receta de servicio): https://sgl-project.github.io/sglang-omni/cookbook/nemotron_transcribe.html
- Dataset Granary-v2: https://huggingface.co/datasets/nvidia/Granary-v2
- NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
- Pagina de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark y fidelidad por cuantizacion (referenciado en la card): BENCHMARKS.md y accuracy-by-size.csv en el repositorio
