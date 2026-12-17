# Xylolabs/Qwen3.8-27B-GGUF

## Resumen

Xylolabs/Qwen3.8-27B-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base tiene 27.320.697.856 parametros (27,3 mil millones) y es multimodal de tipo image-text-to-text, con soporte para entrada de imagen mediante un proyector de vision separado (mmproj). La ficha se centra en la version cuantizada, que abarca desde Q2_K (9,9 GB) hasta Q8_0 (29,0 GB).

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 27B con capacidades de razonamiento y vision en hardware de consumo, algo impracticable con los pesos BF16 originales. El autor proporciona curvas de calidad (KL divergence y top-1 agreement frente a BF16) para cada cuantizacion, lo que facilita la eleccion del compromiso tamano/calidad en produccion. El repositorio ocupa 169,7 GB e incluye archivos de proyeccion de vision e imatrix de calibracion.

El modelo esta orientado a conversacion y generacion de texto con soporte multimodal, con licencia Apache 2.0 y soporte declarado de ingles y coreano. No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de lo indicado en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 128K segun la tabla de hardware del autor (32K en 24-32 GB, 128K en 48 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, Q2_K |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars imatrix; proyector de vision mmproj en F16 (0,928 GB) y Q8_0 (0,629 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.8-27B (tipo de transformer, atencion, datos de entrenamiento, numero de tokens o si hubo RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: Xylolabs convirtio los pesos del modelo base a GGUF y genero cuantizaciones de 2 a 8 bits, incluyendo variantes con calibracion imatrix (archivos `.imatrix` de 13,64 MB para Q2_K, IQ3_S, Q3_K_M y Q4_K_M). El modelo soporta un modo de razonamiento (thinking) que puede desactivarse mediante `--chat-template-kwargs '{"enable_thinking":false}'` para respuestas directas.

La cuantizacion se evalua frente a los pesos BF16 de referencia mediante KL divergence y top-1 agreement en tres conjuntos: WikiText-2, chat y held-out. El autor advierte que seis archivos tienen solapamiento entre el texto de calibracion y el texto de prueba de chat (aproximadamente un 1% de ventanas de 48 caracteres), por lo que su KL de chat es artificialmente baja y deben compararse en WikiText-2 y held-out.

## Capacidades

- Generacion de texto conversacional y razonamiento (modo thinking activable o desactivable).
- Entrada de imagen (image-text-to-text) mediante proyector de vision `mmproj` en formato F16 o Q8_0.
- Soporte multilingue limitado a ingles y coreano.
- Integracion con llama.cpp (`llama-cli`, `llama-server`) con plantilla de chat Jinja (`--jinja`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con Q4_K_M (16,6 GB) y 32K de contexto cabe en una GPU de 24 GB, permitiendo un chatbot privado sin dependencia de la nube.
- Analisis de imagenes en local: usando el proyector `mmproj-Qwen3.8-27B-F16.gguf` junto al modelo de lenguaje, se pueden procesar capturas, diagramas o documentos escaneados en un flujo llama-server.
- Despliegue en servidor con contexto largo: con Q8_0 (29,0 GB) y 48 GB de VRAM se alcanza 128K de contexto, adecuado para resumir documentos extensos o mantener conversaciones de muchas sesiones.
- Inferencia en CPU o Metal: al ser GGUF, el modelo puede ejecutarse sin GPU en portatiles o Mac con Apple Silicon, util para prototipado y pruebas offline.
- Evaluacion de calidad de cuantizacion: los datos de KL y top-1 por archivo permiten a un equipo elegir la cuantizacion que mejor equilibra precision y memoria para su caso concreto.
- Generacion de codigo asistida en entornos sin acceso a internet: el modelo puede integrarse en editores locales mediante llama.cpp, aunque no se documenta soporte especifico de tool calling.
- Soporte bilingue ingles-coreano: util para aplicaciones que necesiten atender usuarios en coreano con un modelo local, dado que el modelo declara ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,000867 | 98,672% | 0,002304 | 99,059% | 0,001067 | 98,794% |
| Q6_K | 24,168 GB | 0,001277 | 98,446% | 0,002421 | 98,431% | 0,002040 | 98,431% |
| Q5_K_M | 19,869 GB | 0,003144 | 97,559% | 0,006818 | 97,569% | 0,006067 | 97,255% |
| Q4_K_M | 16,564 GB | 0,007451 | 96,123% | 0,014151 (solapamiento) | 96,510% | 0,018714 | 95,804% |
| Q4_K_S | 15,342 GB | 0,011513 | 95,225% | 0,017392 (solapamiento) | 95,912% | 0,027577 | 94,667% |
| IQ4_XS-imat | 15,309 GB | 0,017617 | 94,157% | 0,032862 | 94,598% | 0,032699 | 93,775% |
| Q3_K_M | 13,142 GB | 0,024496 | 93,088% | 0,035113 (solapamiento) | 94,569% | 0,061258 | 92,108% |
| IQ3_M | 12,595 GB | 0,027598 | 92,863% | 0,039330 (solapamiento) | 94,078% | 0,066934 | 91,686% |
| IQ3_S | 12,041 GB | 0,034623 | 92,000% | 0,049603 (solapamiento) | 93,931% | 0,080145 | 90,618% |
| Q2_K | 9,949 GB | 0,083321 | 87,824% | 0,106677 (solapamiento) | 89,608% | 0,182746 | 85,578% |

Nota: los archivos marcados con solapamiento en la tabla original (Q4_K_M, Q4_K_S, Q3_K_M, IQ3_M, IQ3_S y Q2_K) tienen texto de calibracion que comparte frases con el texto de prueba de chat; su KL de chat no es fiable y deben compararse en WikiText-2 y held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9,9 GB (Q2_K) y 29,0 GB (Q8_0) solo para los pesos; el proyector de vision anade 0,629 GB (Q8_0) o 0,928 GB (F16).
- Tabla de memoria recomendada por el autor: 24 GB con Q4_K_M (16,6 GB) y 32K de contexto; 32 GB con Q6_K (24,2 GB) y 32K; 48 GB con Q8_0 (29,0 GB) y 128K.
- GPU recomendadas: no se especifican modelos concretos, pero por capacidad de memoria encajan A100 40/80 GB, H100, RTX 4090 (24 GB, con Q4_K_M), A6000 (48 GB, con Q8_0).
- Cabe en GPU de consumo: si, en RTX 4090 o similar de 24 GB usando Q4_K_M o inferiores con contexto de 32K.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) en CUDA, Metal o CPU; requiere commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen/Qwen3.8-27B ni de modelos comparables en la informacion proporcionada, por lo que no es posible realizar una comparativa de rendimiento fiable. A nivel de formato, esta publicacion compite con otras cuantizaciones GGUF del mismo modelo base, y la ventaja diferencial es la documentacion detallada de calidad por cuantizacion (KL y top-1) y la disponibilidad de sidecars imatrix.

| Aspecto | Xylolabs/Qwen3.8-27B-GGUF | Otras cuantizaciones GGUF de Qwen3.8-27B | Modelos de ~27B similares |
|---|---|---|---|
| Parametros | 27,3B | 27,3B | no disponible |
| Contexto | hasta 128K (segun memoria) | no disponible | no disponible |
| Calidad documentada | Tabla KL y top-1 por cuantizacion | no disponible | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (heredada del base) | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como todo modelo de lenguaje, existe riesgo, y las cuantizaciones bajas (Q2_K, IQ3_S) degradan la fidelidad frente a BF16 (top-1 de 87,8% y 92,0% en WikiText-2 respectivamente).
- Limitaciones de idioma: solo se declaran ingles y coreano; no hay soporte declarado de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.8-27B, ya que esta ficha se basa en la licencia declarada por el cuantizador.
- Caveat de cuantizacion: seis archivos tienen solapamiento entre calibracion y prueba de chat, por lo que sus metricas de chat KL no son fiables.
- Requiere una version concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no cargar correctamente el modelo o el proyector de vision.
- El modo thinking esta activado por defecto; para respuestas directas hay que desactivarlo explicitamente, lo que afecta a latencia y consumo de tokens.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/blob/main/LICENSE
