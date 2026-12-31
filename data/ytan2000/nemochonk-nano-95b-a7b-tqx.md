# YTan2000/NemoChonk-Nano-95B-A7B-TQX

## Resumen
NemoChonk-Nano-95B-A7B-TQX es una cuantización del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario YTan2000 el 28 de diciembre de 2026 y actualizada el 29 de diciembre de 2026. Se distribuye en formato GGUF con un esquema de cuantización propio, denominado TQX, diseñado para el runtime tqLLM 3.9.0 o superior y con soporte únicamente para tarjetas gráficas NVIDIA. El modelo original declara 95.192.468.111 parámetros en los metadatos del Hub y una arquitectura MoE, si bien el número de parámetros activos no está disponible en la información proporcionada.

El objetivo de esta ficha es reducir el peso del modelo original (59,0 GiB) a versiones que quepan en configuraciones de consumo: TQX_M ocupa 30,6 GB (28,5 GiB) y cabe en una tarjeta de 24 GB con desbordamiento a RAM del sistema, mientras que TQX_XL ocupa 45,1 GB (42,0 GiB) y se reparte entre dos tarjetas de 24 GB. La propuesta es relevante porque permite ejecutar un MoE de casi 95.000 millones de parámetros en hardware de gama alta para consumidor con velocidades de generación de entorno a 92-145 tokens por segundo.

Limitación importante de disponibilidad: esta cuantización no funciona en macOS ni en llama.cpp, Ollama ni LM Studio, y depende del runtime tqLLM. La licencia declarada es mistral-5-ecosystem-open-weight-license, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según etiquetas del repositorio; detalles internos no disponibles |
| Parámetros totales | 95.192.468.111 (metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantización | TQX: TQX_M a 2,57 bpw y TQX_XL a 3,79 bpw; asignación de bits por experto |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (campo license: other) |
| Formato de pesos | GGUF (librería tqllm) |

## Arquitectura y entrenamiento
El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) con 95.192.468.111 parámetros totales según los metadatos del Hub. No se dispone de información sobre el número de expertos, el número de parámetros activos por token, la disposición de capas ni innovaciones de atención. Tampoco se detalla el proceso de entrenamiento del modelo base: no hay datos sobre volumen de tokens, composición del corpus, uso de RLHF o DPO, ni sobre técnicas como decodificación especulativa nativa o atención lineal.

La aportación técnica de esta ficha es la cuantización TQX, que asigna a cada experto un número de bits distinto en lugar de aplicar un ancho de bits uniforme a toda la red. El autor reporta que TQX_M (2,57 bpw, 28,5 GiB) obtiene una divergencia KL de 0,0803 y un 91,90 % de coincidencia de siguiente token con el modelo original, medida sobre 32 textos reservados y 65.504 tokens. TQX_XL (3,79 bpw, 42,0 GiB) alcanza una KLD de 0,0337 y un 95,71 % de coincidencia en la misma evaluación. Además, existe un archivo de drafting de 1,87 GB (NemoChonk-Nano-95B-A7B-TQ-MXFP4-MTP.gguf) que se carga con la opción `-md` de tqserve para acelerar la generación mediante decodificación especulativa.

## Capacidades
- Generación de texto conversacional: el repositorio está etiquetado como conversational y pipeline text-generation.
- Modo de razonamiento (thinking): la model card menciona las etiquetas think y las desactiva explícitamente en sus mediciones de velocidad.
- Generación de código y JSON: los benchmarks de velocidad del autor miden generación de explicaciones, relatos y JSON, lo que indica uso previsto en tareas estructuradas.
- Procesamiento de contexto largo: la evaluación de "lectura" usa 16.296 tokens de entrada y el servidor de ejemplo se lanza con contexto de 32.768.
- Servidor compatible con la API de chat de OpenAI en `http://localhost:8080/v1`, lo que facilita la integración con clientes existentes.
- Capacidades de tool calling, function calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso
- Asistencia conversacional con contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para incluir documentación de producto o historial extenso de cliente en una misma ventana.
- Generación de salida estructurada (JSON): los benchmarks del autor incluyen generación de JSON a 92-145 tokens por segundo, por lo que es adecuado para pipelines que extraen campos de texto libre y devuelven objetos JSON validados.
- Servicio local de chat sobre API OpenAI: tqserve expone el endpoint `/v1`, de modo que una aplicación que ya use la API de OpenAI puede apuntar a `http://localhost:8080/v1` sin cambios de cliente.
- Despliegue en una única tarjeta de 24 GB: TQX_M permite ejecutar el modelo en una RTX 3090 con parte de los expertos en RAM del sistema, útil para prototipado y evaluación individual.
- Despliegue en dos tarjetas de 24 GB para mayor rendimiento: TQX_XL se reparte con `--split layer` y alcanza hasta 145 tokens por segundo en generación y 5.819 en lectura de 16.296 tokens, lo que sirve para cargas de trabajo concurrentes moderadas.
- Redacción y resumen de textos largos: la combinación de contexto de 32.768 tokens y velocidades de lectura superiores a 2.000 tokens por segundo reduce el tiempo de preprocesado de documentos extensos.
- Aceleración mediante drafting especulativo: añadir el archivo de drafting con `-md` eleva la generación de TQX_XL a 140-186 tokens por segundo en los casos medidos, útil cuando la latencia percibida es crítica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas de fidelidad de la cuantización frente al modelo original y de velocidad de inferencia:

| Archivo | Tamaño (GiB) | Coincidencia de siguiente token (%) | KLD |
|---|---:|---:|---:|
| TQX_M | 28,50 | 91,90 | 0,0803 |
| GSQ-RCO IQ2_XS | 28,95 | 85,54 | 0,1809 |
| KFC-2.63 | 29,12 | 91,15 | 0,1115 |
| GSQ-RCO IQ3_XXS | 34,47 | 90,29 | 0,0917 |
| TQ_Compact | 35,40 | 88,78 | 0,1336 |
| KFC-3.27 | 36,25 | 93,70 | 0,0657 |
| GSQ-RCO IQ3_S | 37,22 | 91,49 | 0,0750 |
| TQX_XL | 42,00 | 95,71 | 0,0337 |

Medido sobre 32 textos reservados y 65.504 tokens; una KLD menor indica mayor proximidad al original. El autor indica que UD-Q3_K_XL es 4,5 GiB más grande que TQX_XL y más cercano al original.

Velocidad con tqLLM 3.9.0, un usuario y modo thinking desactivado:

| Archivo | Tarjetas | Escritura: explicación / relato / JSON (tok/s) | Lectura de 16.296 tokens (tok/s) |
|---|---|---:|---:|
| TQX_M | una RTX 3090 | 92 / 93 / 92 | 2.083 |
| TQX_XL | dos RTX 3090 | 106 / 105 / 145 | 5.819 |
| TQX_XL con archivo de drafting | dos RTX 3090 | 140 / 118 / 186 | 5.578 |

## Requisitos de hardware
- GPU NVIDIA obligatoria: la model card indica explícitamente que requiere tarjeta gráfica NVIDIA y que no se ejecuta en macOS.
- TQX_M: 30,6 GB (28,5 GiB), pensado para una tarjeta de 24 GB; como el archivo supera la memoria de la tarjeta, tqLLM mantiene parte de los expertos en RAM del sistema.
- TQX_XL: 45,1 GB (42,0 GiB), para dos tarjetas de 24 GB; cabe completamente en las dos GPU con `--split layer`.
- Archivo de drafting opcional: 1,87 GB adicionales (NemoChonk-Nano-95B-A7B-TQ-MXFP4-MTP.gguf) para decodificación especulativa.
- Runtime: tqLLM 3.9.0 o superior, instalado mediante `curl -fsSL https://tqllm.com/install.sh | bash`. No es compatible con llama.cpp, Ollama ni LM Studio.
- GPU recomendadas: el autor aporta mediciones sobre RTX 3090 (24 GB). Otras GPU NVIDIA de 24 GB o superiores no están validadas en la información disponible.
- Latencia y throughput: 92-93 tok/s en generación con TQX_M en una RTX 3090; 105-145 tok/s con TQX_XL en dos RTX 3090; hasta 186 tok/s añadiendo el archivo de drafting.

## Comparativa con modelos similares

| Modelo / archivo | Tamaño (GiB) | Contexto | Fidelidad al original | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (original) | 59,0 | No disponible | Referencia | mistral-5-ecosystem-open-weight-license | Hugging Face |
| TQX_M (este modelo) | 28,50 | 32.768 | 91,90 % coincidencia, KLD 0,0803 | mistral-5-ecosystem-open-weight-license | Hugging Face, solo tqLLM |
| TQX_XL (este modelo) | 42,00 | 32.768 | 95,71 % coincidencia, KLD 0,0337 | mistral-5-ecosystem-open-weight-license | Hugging Face, solo tqLLM |
| GSQ-RCO IQ3_S | 37,22 | No disponible | 91,49 % coincidencia, KLD 0,0750 | No disponible | No disponible en la información |
| KFC-3.27 | 36,25 | No disponible | 93,70 % coincidencia, KLD 0,0657 | No disponible | No disponible en la información |
| UD-Q3_K_XL | 46,5 (4,5 GiB más que TQX_XL) | No disponible | Más cercano que TQX_XL según el autor | No disponible | No disponible en la información |

La comparación se limita a versiones cuantizadas del mismo modelo base, porque no hay datos sobre alternativas de otros desarrolladores con arquitectura y tamaño comparables.

## Limitaciones y advertencias
- Es un modelo comprimido: el propio autor advierte de que las respuestas pueden diferir del original. TQX_M pierde aproximadamente un 8 % de coincidencia de siguiente token frente al modelo sin cuantizar.
- Dependencia estricta de runtime: solo funciona con tqLLM 3.9.0 o superior sobre GPU NVIDIA; no es compatible con macOS, llama.cpp, Ollama ni LM Studio, lo que condiciona cualquier despliegue.
- TQX_M excede la VRAM de una tarjeta de 24 GB y recurre a RAM del sistema, con el impacto de latencia que ello implica.
- Sesgos conocidos: no disponibles; se heredan del modelo base.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe.
- Longitud de contexto: los 32.768 tokens proceden de los comandos de ejemplo; no se documenta el máximo del modelo base ni el comportamiento más allá de ese valor.
- Licencia: mistral-5-ecosystem-open-weight-license con campo `license: other`. Las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el archivo LICENSE.md del repositorio.
- La ficha no incluye evaluación de calidad en tareas de razonamiento, código o matemáticas, por lo que no conviene asumir capacidades concretas sin validación propia.
- Verificación de integridad: los checksums SHA-256 de los archivos publicados son `2740bf7100d05b2b3bb9929c1fc735e847bb77a5f49d5c163b6f9fb0a71f9a79` (TQX_M) y `dd3ead88fac82ae50769c893f79b6d92adddc305367132eed34a4151412bd99e` (TQX_XL).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/YTan2000/NemoChonk-Nano-95B-A7B-TQX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión TQ con el archivo de drafting: https://huggingface.co/YTan2000/NemoChonk-Nano-95B-A7B-TQ
- Runtime tqLLM: https://tqllm.com
- Script de instalación: https://tqllm.com/install.sh
- Licencia: LICENSE.md en el repositorio de Hugging Face (https://huggingface.co/YTan2000/NemoChonk-Nano-95B-A7B-TQX/blob/main/LICENSE.md)
