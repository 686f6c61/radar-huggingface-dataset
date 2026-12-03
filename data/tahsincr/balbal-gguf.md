# TahsinCr/balbal-gguf

## Resumen

Balbal GGUF es una distribución de pesos en formato GGUF de los modelos de reconocimiento automático del habla (ASR) Balbal v2 y Balbal v2-manas, desarrollados originalmente por erayyapagci y empaquetados por TahsinCr para el runtime de voz AssistVoxFlow. Se trata de modelos Conformer-CTC con un módulo Refiner, especializados en transcripción de voz en turco e inglés, y convertidos a GGUF para su uso en entornos C99/C++/Python/Node.js sin dependencia de frameworks de deep learning pesados.

El repositorio ofrece dos variantes con perfiles muy distintos: `balbal-v2-manas` (d_model=512, 18 capas Conformer, 8 cabezas PKM), orientado a máxima precisión en turco, y `balbal-v2` (d_model=176, 16 capas Conformer, 4 cabezas PKM), pensado para dispositivos de borde con poca RAM/VRAM. Cada variante se distribuye en tres precisiones (f32, f16, q8_0), con tamaños que van desde 83 MiB hasta 1,2 GiB.

La relevancia actual radica en su naturaleza ultraligera y su empaquetado GGUF verificado con sumas SHA-256, lo que facilita el despliegue de ASR turco-inglés en CPU, dispositivos de borde y entornos sin GPU. El modelo base suma 45.649.832 parámetros según los safetensors publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer-CTC + Refiner (con cabezas PKM) |
| Parámetros totales | 45.649.832 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f32, f16, q8_0 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | other (ver términos upstream) |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

Los modelos Balbal v2 y v2-manas emplean una arquitectura Conformer (convolución + self-attention) con cabecera CTC y un módulo Refiner posterior. La variante `manas` escala a d_model=512 con 18 capas Conformer y 8 cabezas PKM (Product Key Memory), mientras que la variante ligera usa d_model=176, 16 capas y 4 cabezas PKM. La inclusión de PKM añade capacidad de memoria sin disparar el coste computacional, algo relevante para un modelo de solo 45,6 M de parámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO. La model card indica que los pesos GGUF se obtuvieron mediante `convert-balbal-to-gguf.py` a partir de los repositorios upstream `erayyapagci/balbal-v2` y `erayyapagci/balbal-v2-manas`, y que los términos de licencia originales deben consultarse en dichos repositorios.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco e inglés.
- Transcripción con normalización inversa de texto (ITN) opcional vía `BalbalOptions(itn=True)`.
- Salida en texto plano y en JSON (CLI con `--json`).
- Integración nativa con el runtime AssistVoxFlow en Python, Node.js y CLI.
- Ejecución sobre Vulkan y CPU (tags `vulkan`, `ggml`).
- Modelo multilingüe limitado a los pares tr/en.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones en turco: la variante `balbal-v2-manas` en q8_0 (323 MiB) ofrece la máxima precisión del repositorio con un coste de memoria contenido, adecuada para procesar audio de reuniones en servidores sin GPU dedicada.
- Subtitulado de vídeo en inglés: la variante ligera `balbal-v2` en q8_0 (83 MiB) permite generar subtítulos en tiempo casi real en CPU, integrándose en pipelines de postproducción.
- Asistentes de voz embebidos: el tamaño reducido (83–174 MiB) hace viable desplegar ASR en dispositivos de borde con poca RAM, usando el runtime AssistVoxFlow en C99/C++.
- Dictado por voz en aplicaciones de escritorio: la API de Python y Node.js permite añadir dictado tr/en a editores o herramientas de productividad con una dependencia mínima.
- Transcripción por lotes en servidores sin GPU: al no requerir CUDA, el modelo puede ejecutarse en contenedores estándar sobre CPU, con q8_0 como equilibrio velocidad/calidad.
- Preprocesado de voz para pipelines de NLP: la salida JSON y la ITN facilitan alimentar sistemas posteriores (búsqueda, resumen, análisis) con texto normalizado en turco o inglés.
- Verificación de integridad en producción: las sumas SHA-256 publicadas permiten validar los pesos en despliegues automatizados antes de cargarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1,5 GiB en el peor caso (`balbal-v2-manas` f32, 1196,4 MiB); `q8_0` de manas requiere ~323 MiB; la variante ligera cabe en menos de 200 MiB en cualquier precisión.
- GPU recomendadas: cualquier GPU con soporte Vulkan; no se requiere A100/H100 ni RTX 4090 para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con Vulkan; también funciona en CPU.
- Opciones de despliegue: runtime AssistVoxFlow (Python, Node.js, CLI) sobre GGUF/ggml; no se documenta soporte para vLLM, TGI ni llama.cpp (es un modelo ASR, no un LLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Tamaño típico |
|---|---|---|---|---|---|
| Balbal v2-manas (este repo) | 45,6 M (total) | tr, en | GGUF | other | 323 MiB (q8_0) |
| Balbal v2 (este repo) | 45,6 M (total) | tr, en | GGUF | other | 83 MiB (q8_0) |
| Whisper small | ~244 M | multilingüe | safetensors/GGUF | MIT (upstream OpenAI) | ~500 MiB (q8) |
| Whisper tiny | ~39 M | multilingüe | safetensors/GGUF | MIT | ~75 MiB (q8) |

No se dispone de datos de benchmarks que permitan comparar rendimiento ASR entre Balbal y alternativas como Whisper; la comparativa anterior se limita a parámetros, tamaño y licencia.

## Limitaciones y advertencias

- Solo cubre turco e inglés; no es un modelo multilingüe general pese a la etiqueta `multilingual`.
- No se han publicado métricas de WER/CER, por lo que la calidad real frente a alternativas no puede verificarse con datos del repositorio.
- Licencia `other`: es imprescindible revisar los términos de los repositorios upstream (`erayyapagci/balbal-v2` y `erayyapagci/balbal-v2-manas`) antes de uso comercial.
- Riesgo de alucinación y errores de transcripción inherente a los modelos CTC, especialmente en audio ruidoso o con acentos no representados en el entrenamiento.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento.
- El modelo está empaquetado para AssistVoxFlow; su uso fuera de ese runtime requiere implementar el cargador GGUF correspondiente.
- Longitud de contexto y ventana de audio máxima no disponibles.
- El repositorio tiene muy pocas interacciones (1 like) y fue creado recientemente, lo que limita la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/TahsinCr/balbal-gguf
- Runtime AssistVoxFlow: https://github.com/TahsinCr/assistvoxflow
- Script de conversión: https://github.com/TahsinCr/assistvoxflow/blob/main/tools/models/convert-balbal-to-gguf.py
- Modelo upstream balbal-v2: https://huggingface.co/erayyapagci/balbal-v2
- Modelo upstream balbal-v2-manas: https://huggingface.co/erayyapagci/balbal-v2-manas
