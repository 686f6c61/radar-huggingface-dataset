# Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) NVIDIA-Nemotron-3.5-Transcribe-30B-A4B, publicado por Xylolabs. El modelo convierte voz en texto en 40 idiomas y combina un codificador de audio con un modelo de lenguaje de 32.913.266.240 parametros de pesos totales, con una configuracion Mixture-of-Experts de aproximadamente 4B parametros activos segun la nomenclatura A4B.

El repositorio incluye tanto el modelo de lenguaje como el codificador de audio en GGUF para su uso con llama.cpp (a partir de la build b12087), con cuantizaciones generadas mediante imatrix y validadas frente al modelo original en BF16. Es relevante ahora porque permite ejecutar un sistema ASR de gran tamano en estaciones de trabajo con 24-48 GB de memoria, manteniendo una tasa de errores de palabra practicamente identica a la del modelo BF16 en las pruebas publicadas.

La ficha cubre la variante GGUF de Xylolabs; el modelo base es propiedad de NVIDIA y esta disponible bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de audio y lenguaje; el repositorio incluye modelo de lenguaje y codificador de audio en GGUF; el nombre A4B indica Mixture-of-Experts con ~4B parametros activos, sin detalle arquitectonico en la model card) |
| Parametros totales | 32.913.266.240 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B, sin confirmacion en la model card) |
| Longitud de contexto | 256K segun la tabla de hardware del repositorio; la ejecucion de ejemplo usa `-c 16384` |
| Tipos de cuantizacion | Q8_0 (35.00 GB), Q4_K_M (25.27 GB), IQ4_NL (19.76 GB); cuantizacion con imatrix |
| Idiomas soportados | 10 declarados en la tarjeta: en, de, fr, es, pt, it, nl, ko, ja, zh; la model card menciona 40 idiomas |
| Licencia | OpenMDW-1.1 (etiquetada como `other` con `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (incluye codificador de audio en GGUF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el entrenamiento del modelo base. Se indica que el modelo convierte voz en texto en 40 idiomas y que el repositorio separa el modelo de lenguaje y el codificador de audio en ficheros GGUF consumibles por llama.cpp. El nombre del modelo apunta a una configuracion Mixture-of-Experts con unos 4B parametros activos sobre 32.9B totales, pero la model card no confirma el numero exacto de expertos, la arquitectura del codificador de audio ni la longitud de contexto nativa.

La parte de cuantizacion si esta documentada: se generan ficheros con imatrix y se validan por divergencia KL y acuerdo top-1 frente al modelo de lenguaje BF16 sobre WikiText-2, texto de chat, coreano y codigo, ademas de errores de palabra sobre 60 clips de FLEURS en ingles, aleman, frances, espanol y portugues con el codificador de audio Q8_0 (BF16: 6,28% de errores de palabra). No se mencionan fases de RLHF, DPO ni datos de preentrenamiento en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto (ASR) en 40 idiomas segun la model card; 10 idiomas listados en la tarjeta (en, de, fr, es, pt, it, nl, ko, ja, zh).
- Entrada multimodal de audio y texto mediante mensajes de chat con `input_audio` en formato WAV codificado en base64.
- Modo conversacional con plantilla de chat y opcion `enable_thinking`; la model card recomienda desactivarlo siempre (`enable_thinking: false`) para transcripcion.
- Funcionamiento como servidor compatible con la API de OpenAI (`/v1/chat/completions`) a traves de llama-server, adecuado para integraciones tipo endpoints.
- Contexto de hasta 256K tokens segun la tabla de hardware del repositorio, lo que permite procesar audios largos en una sola pasada.
- Cuantizaciones de 3 niveles de memoria (24, 32 y 48+ GB) con calidad medida frente a BF16.
- Capacidades de razonamiento o generacion libre derivadas del modelo de lenguaje: la model card advierte que, con el modo think activado, el modelo tiende a desviarse de la peticion.

## Casos de uso

- Transcripcion de reuniones y entrevistas: lanzar llama-server con Q4_K_M y enviar segmentos WAV como mensajes `input_audio`; el modelo devuelve texto en el idioma de entrada y la ventana de 256K permite agrupar varios segmentos en una misma peticion.
- Subtitulado y transcripcion de medios audiovisuales: integracion con un flujo de extraccion de audio (ffmpeg a WAV) y peticiones por lotes a la API local, con cuantizacion IQ4_NL para maquinas de 24 GB.
- Sistemas de dictado y notas de voz: el modo chat con `enable_thinking: false` produce salida directa de transcripcion, adecuado para apps de escritorio con llama.cpp embebido y sin dependencia de la nube.
- Atencion al cliente con llamadas grabadas: transcripcion en lote de grabaciones multilingues (es, en, de, fr, pt, etc.) y posterior analisis con el mismo modelo o con otro LLM en el pipeline, aprovechando el formato compatible con OpenAI.
- Investigacion y evaluacion de ASR: util como referencia para comparar cuantizaciones (Q8_0, Q4_K_M, IQ4_NL) frente al BF16 usando los protocolos de la model card (FLEURS, WikiText-2) y los ficheros CSV de precision por tamano.
- Procesamiento de audio en entornos aislados o sin red: al ser GGUF y ejecutarse en llama.cpp, se puede desplegar en servidores on-premise con GPU de 24-48 GB sin conectividad externa.
- Analisis de contenido en coreano y japones: la model card recomienda Q4_K_M o Q8_0 para estos idiomas porque IQ4_NL introduce mas errores de caracteres.

## Benchmarks y rendimiento

Metricas publicadas por el autor del repositorio GGUF: errores de palabra sobre 60 clips de FLEURS por idioma en en, de, fr, es y pt, y KL divergencia y acuerdo top-1 con el modelo BF16 sobre WikiText-2, chat, coreano y codigo.

| Cuantizacion | Tamano | KL media | Top-1 | Errores de palabra |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 35,00 GB | 0,0169 | 95,55% | 6,31% |
| Xylolabs Q4_K_M | 25,27 GB | 0,0205 | 94,64% | 6,34% |
| Xylolabs IQ4_NL | 19,76 GB | 0,0347 | 92,81% | 6,31% |
| BF16 (referencia) | no disponible | — | — | 6,28% |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada segun la model card (incluyendo KV cache, proyector de audio y 1 GB de buffers):
  - 24 GB: IQ4_NL (19,8 GB), contexto 256K.
  - 32 GB: Q4_K_M (25,3 GB), contexto 256K.
  - 48 GB o mas: Q8_0 (35,0 GB), contexto 256K.
- GPU recomendadas: no disponibles de forma explicita; el modelo cabe en GPU de 24 GB (tipo RTX 4090 o NVIDIA A10), 32 GB y 40-48 GB (tipo A100 40/80 GB, H100). No se indica si cabe en GPU de consumo de 16 GB o menos; con IQ4_NL de 19,8 GB mas KV cache no cabe en 16 GB.
- Opciones de despliegue: llama.cpp (build b12087 o superior) mediante `llama-server`; menciona compatibilidad con endpoints y con SGLang-Omni para el modelo base. Ollama, vLLM y TGI no se citan en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican medidas de tokens por segundo ni de tiempo real de transcripcion.
- Tamano total del repositorio: 80,9 GB, al incluir las tres cuantizaciones; el despliegue solo requiere descargar el fichero elegido y el codificador de audio (que `llama-server -hf` descarga automaticamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Calidad ASR | Disponibilidad |
|---|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF (Xylolabs) | 32,9B totales (A4B) | 256K | 40 (model card) / 10 en tarjeta | OpenMDW-1.1 | 6,28% errores de palabra BF16; 6,31-6,34% cuantizado | Hugging Face, llama.cpp |
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (BF16 original) | 32,9B totales | no disponible | 40 | OpenMDW-1.1 | 6,28% errores de palabra | Hugging Face, SGLang-Omni |
| Otros publicadores de GGUF del mismo modelo | 32,9B totales | no disponible | 40 | OpenMDW-1.1 | "hacen aproximadamente los mismos errores de palabra que BF16" segun la card | Hugging Face (no listados) |
| Modelos ASR ligeros tipo Whisper large | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Faltan datos para una comparacion cuantitativa con alternativas de la misma categoria: los modelos Whisper o modelos ASR en castellano no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- El modo `enable_thinking` debe mantenerse en `false`: con el activado, el modelo base a menudo se desvia de la peticion y Q4_K_M genero una traduccion inventada en las comprobaciones del autor.
- En japones y coreano, IQ4_NL introduce mas errores de caracteres que Q4_K_M o Q8_0.
- La tarjeta lista 10 idiomas, pero la model card declara 40: no hay lista completa de los idiomas adicionales en la informacion disponible.
- Es un modelo de transcripcion; aunque admite generacion de texto libre, no se documentan capacidades generalistas (codigo, matematicas, tool calling) y el autor del fichero GGUF no las evalua.
- Riesgo de alucinacion o desviacion en generacion libre si no se fija temperatura 0 y el modo de pensamiento desactivado, segun muestra el ejemplo de la card.
- Licencia OpenMDW-1.1: la model card no detalla restricciones concretas de uso comercial; hay ficheros LICENSE y THIRD_PARTY_NOTICES.md con codigo de dos proyectos Apache-2.0 heredados del original.
- La calidad cuantizada esta medida sobre un conjunto reducido: 60 clips FLEURS por idioma en cinco idiomas y textos de WikiText-2, chat, coreano y codigo; no hay garantia fuera de esos dominios.
- No hay datos de latencia ni de throughput, por lo que la viabilidad en produccion en tiempo real debe medirse en el hardware objetivo.
- El repo ocupa 80,9 GB; la descarga selectiva del fichero de cuantizacion es necesaria si el espacio en disco es limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Guia del model zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-transcribe-30b-a4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe tecnico de NVIDIA: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf
- Demo: https://huggingface.co/spaces/nvidia/nemotron-transcribe
- Receta de SGLang-Omni: https://sgl-project.github.io/sglang-omni/cookbook/nemotron_transcribe.html
- Dataset Granary-v2: https://huggingface.co/datasets/nvidia/Granary-v2
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
