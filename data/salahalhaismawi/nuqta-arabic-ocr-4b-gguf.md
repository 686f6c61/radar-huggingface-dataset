# SalahALHaismawi/Nuqta-Arabic-OCR-4B-GGUF

## Resumen

Nuqta-Arabic-OCR-4B-GGUF es la distribucion en formato GGUF del modelo Nuqta-Arabic-OCR-4B, un modelo vision-lenguaje especializado en reconocimiento optico de caracteres (OCR) de documentos arabes, incluyendo la preservacion fiel de las marcas diacriticas (tashkeel) impresas en el texto original. Lo desarrolla Salah AlHaismawi con la colaboracion de Mohamed Saleh Tulib y Ahmed ElSayed Mohamed Ibrahim, y esta construido sobre la arquitectura Qwen3.5-4B.

El modelo resuelve un problema concreto y poco cubierto: la mayoria de sistemas OCR para arabe omiten o inventan los diacriticos, lo que degrada la fidelidad en textos religiosos, poesia, libros academicos y documentos legales donde el tashkeel es semanticamente relevante. Nuqta esta disenado para copiar unicamente los diacriticos visibles en la imagen y casi nunca anadir otros.

Esta version GGUF esta pensada para ejecucion totalmente offline en ordenadores portatiles y de sobremesa mediante llama.cpp, con un consumo de aproximadamente 6 GB de RAM en cuantizacion de 4 bits. Con 4.541.320.192 parametros totales y licencia Apache 2.0, se posiciona como una alternativa practica para despliegues sin GPU y entornos con requisitos de privacidad estrictos, ya que no requiere conexion a servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-4B (soporte multimodal mtmd en llama.cpp) |
| Parametros totales | 4.541.320.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (recomendado en la model card) |
| Tipos de cuantizacion | Q4_K_M (2.9 GB), Q8_0 (4.8 GB); encoder de vision mmproj-f16 (672 MB) |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje construido sobre Qwen3.5-4B, con un encoder de vision separado que se distribuye como archivo mmproj en precision f16 y que es obligatorio cargar junto con los pesos del modelo. La integracion en llama.cpp se realiza mediante el soporte multimodal mtmd, probado con el commit `5aeac37` (octubre de 2026). El modelo procesa imagenes de pagina completa con un tamano de entrada recomendado de aproximadamente 2.4 megapixeles, que corresponde al tamano de entrenamiento, y utiliza hasta 4096 tokens de imagen por pagina.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El paper asociado (arXiv:2612.03484) se titula "Nuqta OCR: Open Vision-Language Models for Arabic Document OCR with Faithful Diacritics (Tashkeel)" y constituye la referencia tecnica principal. Una innovacion destacable es el ajuste del comportamiento de decodificacion: los archivos GGUF incorporan ajustes de lectura (decodificacion greedy, temperatura 0, sin penalizacion por repeticion, pensamiento desactivado en la plantilla de chat y tamano minimo de imagen de aproximadamente 1 megapixel) que las aplicaciones basadas en llama.cpp aplican automaticamente.

## Capacidades

- Transcripcion de texto arabe desde imagenes de documentos, con preservacion fiel del tashkeel visible.
- Modo de transcripcion sin diacriticos, para casos donde se prefiere texto sin vocalizacion.
- Conversion de documentos a Markdown, incluyendo encabezados, parrafos, listas y tablas en orden de lectura.
- Reconocimiento de lineas impresas, recortes de palabras y paginas completas de libros.
- Procesamiento de poesia arabe con recortes de palabras (evaluado en el conjunto Adab).
- Ejecucion totalmente offline en Mac, Windows y Linux mediante llama.cpp.
- Servicio de API compatible con OpenAI a traves de llama-server, con una imagen y un prompt por peticion.
- Integracion en aplicaciones de chat basadas en llama.cpp (PocketPal, LM Studio, Jan, Ollama) con ajustes de lectura precargados.
- Soporte de etiquetas think en la plantilla, aunque el modelo puede emitir un bloque vacio de pensamiento que conviene descartar.
- Capacidades multilingues: limitadas al arabe segun la model card.

## Casos de uso

- Digitalizacion de bibliotecas y archivos arabes: el modelo transcribe paginas completas de libros con tashkeel a aproximadamente 2.4 MP de entrada, preservando los diacriticos impresos, lo que resulta adecuado para corpus academicos y ediciones criticas.
- Procesamiento de textos religiosos y poesia: la fidelidad en el tashkeel es critica en Coran, hadiz y poesia clasica; el modelo copia solo los diacriticos visibles, evitando alteraciones semanticas.
- Conversion de documentos a Markdown para pipelines de publicacion: con el prompt de Markdown, genera encabezados, listas y tablas en orden de lectura, lo que facilita la ingestion en sistemas de documentacion o bases de conocimiento.
- OCR en entornos con requisitos de privacidad: al ejecutarse totalmente offline con llama.cpp y unos 6 GB de RAM en Q4_K_M, permite procesar documentos sensibles en portatiles sin enviar datos a la nube.
- Aplicaciones moviles de lectura offline: el ecosistema nuqta-ocr incluye apps Android e iPhone que descargan los archivos una vez y leen paginas sin conexion; la variante 0.8B ofrece primeras palabras en unos 2 segundos.
- Digitalizacion de documentos legales y administrativos arabes: la transcripcion exacta con y sin tashkeel permite generar copias editables y buscables de contratos, expedientes y formularios.
- Servicio de OCR por API en infraestructura propia: llama-server expone una API compatible con OpenAI, lo que permite integrar el modelo en flujos existentes con una imagen y un prompt por peticion.
- Analisis de documentos escaneados en lotes pequenos en equipos de sobremesa: con GPU (Metal, CUDA o Vulkan) el rendimiento mejora notablemente respecto a CPU; para alto volumen se recomienda el modelo original con vLLM (aproximadamente 1.8 s por pagina en modo batched).

## Benchmarks y rendimiento

Resultados de caracter error rate (CER, menor es mejor) comparando bf16 con Q4_K_M GGUF en llama.cpp sobre CPU, con decodificacion greedy y normalizacion KITAB-Bench, primeras 20 imagenes de cada conjunto:

| Conjunto KITAB-Bench | bf16 | Q4_K_M GGUF |
|---|---|---|
| Hindawi (paginas de libro con tashkeel) | 0.026 | 0.022 |
| PATS-OCR (lineas impresas) | 0.011 | 0.014 |
| SynthesizeAR (lineas sinteticas) | 0.034 | 0.034 |
| Adab (recortes de palabras de poesia) | 0.226 | 0.229 |

En los benchmarks completos, el modelo 4B obtiene KITAB-Bench CER 0.106 y Misraj-DocOCR MARS 82.8, primero en ambos segun la model card principal. Las diferencias entre bf16 y Q4_K_M estan dentro del ruido entre paginas.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 6 GB de RAM en cuantizacion Q4_K_M con contexto de 8192 tokens; Q8_0 requiere mas memoria (archivo de 4.8 GB mas encoder de vision de 672 MB).
- GPU recomendadas: no se especifican modelos concretos; la model card indica aceleracion mediante Metal en Apple silicon, CUDA y Vulkan.
- Cabe en GPU de consumo: si, siempre que se disponga de memoria suficiente; el modelo esta disenado para portatiles y equipos de sobremesa.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli, llama-server), aplicaciones de chat basadas en llama.cpp (PocketPal, LM Studio, Jan, Ollama); para alto volumen, el modelo original con vLLM.
- Latencia y throughput: en CPU de portatil (8 hilos, sin GPU), Q4_K_M procesa una pagina de libro de 2.4 MP en aproximadamente 2.5 minutos; con GPU es mucho mas rapido; con vLLM sobre el modelo original, aproximadamente 1.8 s por pagina en modo batched.
- Ajustes criticos de despliegue: `--image-max-tokens 4096`, `-c 8192`, temperatura 0, top-K 1, sin penalizaciones de repeticion, sin system prompt y pensamiento desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nuqta-Arabic-OCR-4B-GGUF | 4.541 M | 8192 | OCR arabe con tashkeel fiel, offline | Apache 2.0 | GGUF en Hugging Face |
| Nuqta-Arabic-OCR-0.8B-GGUF | no disponible | no disponible | OCR arabe para moviles | Apache 2.0 | GGUF en Hugging Face |
| Nuqta-Arabic-OCR-4B (original) | 4.541 M | no disponible | OCR arabe con tashkeel fiel | Apache 2.0 | Safetensors, vLLM |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos de terceros para una comparacion cuantitativa directa; los resultados citados corresponden al propio modelo y a su variante cuantizada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en arabe; no se documentan capacidades en otros idiomas.
- El conjunto Adab (recortes de palabras de poesia) presenta un CER de 0.226-0.229, notablemente superior al resto, lo que indica dificultades con recortes aislados de palabras.
- El modelo puede iniciar su respuesta con un bloque vacio de etiquetas think que debe descartarse.
- Requiere cargar siempre el archivo mmproj del encoder de vision junto con los pesos; sin el, el modelo no procesa imagenes.
- El rendimiento depende criticamente de los ajustes de entrada: tamano de imagen recomendado de aproximadamente 2.4 MP, `--image-max-tokens 4096` y contexto de 8192; ignorarlos degrada la precision.
- Algunas aplicaciones de chat sobrescriben los ajustes de lectura precargados con sus propios valores por defecto, lo que puede producir salidas incorrectas si no se configuran manualmente.
- En CPU sin GPU la latencia es alta (aproximadamente 2.5 minutos por pagina), lo que limita su uso interactivo.
- No se detallan en la informacion disponible sesgos conocidos, tasas de alucinacion ni limitaciones especificas de entrenamiento.
- Licencia Apache 2.0, que permite uso comercial con atribucion; se recomienda revisar los terminos del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B-GGUF
- Modelo base: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- Variante para moviles: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B-GGUF
- Paper: https://arxiv.org/abs/2612.03484
- Sitio web y guias: https://salahalhaismawi.github.io/nuqta-ocr/
- Guia de OCR arabe offline: https://salahalhaismawi.github.io/nuqta-ocr/guides/run-arabic-ocr-offline/
- Repositorio y aplicaciones: https://github.com/SalahAlHaismawi/nuqta-ocr
- Aplicaciones moviles: https://github.com/SalahAlHaismawi/nuqta-ocr/tree/main/apps
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
