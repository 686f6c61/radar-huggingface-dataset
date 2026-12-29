# trymirai/Muse-Glimmer-1.5-30B-S-vllm

## Resumen

Muse-Glimmer-1.5-30B-S-vllm es una cuantización de tipo S del modelo multimodal Muse-Glimmer-1.5-30B, publicada por trymirai a partir del modelo base meta-models/Muse-Glimmer-1.5-30B. El repositorio incluye los pesos cuantizados desempaquetados a BF16 para poder ejecutarse en vLLM sobre GPU NVIDIA, de modo que el modelo conserva el comportamiento y la memoria de un BF16 estándar, pero genera salidas con la calidad de la cuantización S. El pipeline declarado es image-text-to-text, por lo que el modelo acepta texto e imágenes como entrada y produce texto.

La relevancia de esta ficha es práctica: permite evaluar la pérdida de calidad introducida por la cuantización S antes de desplegarla. El autor reporta una concordancia Top-1 del 93,2 % con respecto al modelo BF16 y una métrica RomaKL de 0,0546 en 20 conversaciones, mientras que el codificador de visión mantiene los pesos BF16 originales. El repositorio ocupa 59,6 GB y, aunque los pesos estén cuantizados, el consumo de memoria en GPU sigue siendo el de un modelo BF16 (56 GiB según el autor).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; se infiere transformador multimodal (image-text-to-text) con codificador de visión BF16 original, aunque no se detalla |
| Parámetros totales | 30B según el nombre del modelo; el recuento de parámetros no está verificado por la plataforma |
| Parámetros activos | No disponible |
| Longitud de contexto | 262 144 tokens (según `--max-model-len` en el comando de servicio del autor) |
| Tipos de cuantización | Cuantización S (Mirai), pesos desempaquetados a BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, con la política de uso original del modelo base |
| Formato de pesos | Safetensors (librería transformers) |

Datos adicionales del repositorio: 59,6 GB de tamaño, 0 descargas, 0 likes, creado el 29 de diciembre de 2026 y actualizado ese mismo día. Etiquetas: `transformers`, `safetensors`, `muse_glimmer`, `image-text-to-text`, `mirai`, `conversational`, `endpoints_compatible`, `region:us`. Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (relación `quantized`).

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Lo que sí se indica es que se trata de un modelo multimodal con entrada de texto e imagen y salida de texto (pipeline `image-text-to-text`), con un codificador de visión que conserva los pesos BF16 originales del modelo base.

El repositorio no es un modelo entrenado desde cero, sino una cuantización. Según el autor, Mirai cuantizó el modelo de lenguaje y ajustó sus escalas y normas, y después desempaquetó los pesos a BF16 para que vLLM pueda ejecutarlos en GPU NVIDIA. Los pesos cargados contienen los valores cuantizados, por lo que las salidas reflejan la calidad de la cuantización S; sin embargo, el uso de memoria y la velocidad son los del modelo BF16. La evaluación reportada por el autor incluye una métrica RomaKL de 0,0546 sobre 20 conversaciones y una concordancia Top-1 del 93,2 % con el BF16. El modelo de lenguaje cuantizado y empaquetado ocupa aproximadamente 8,7 GB, frente a los 59,6 GB de esta descarga desempaquetada.

## Capacidades

- Generación de texto conversacional (la etiqueta `conversational` está presente en el repositorio).
- Procesamiento multimodal de entrada: el pipeline `image-text-to-text` indica que acepta imágenes junto con texto para generar respuestas.
- Razonamiento con parser dedicado: el comando de servicio incluye `--reasoning-parser muse_glimmer`, lo que indica que el modelo puede emitir bloques de razonamiento (etiquetas think) que vLLM parsea de forma específica.
- Tool calling y function calling: el comando incluye `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`, por lo que se puede usar en modo agente con herramientas.
- Ventana de contexto larga: hasta 262 144 tokens según la configuración recomendada por el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla, fotos de productos o documentos escaneados junto a texto y responder en conversaciones multi-turno, gracias a su ventana de contexto de 262 144 tokens.
- Asistentes con acceso a herramientas: con `--enable-auto-tool-choice` y el parser `muse_glimmer`, se puede conectar a APIs como búsqueda web, bases de datos o sistemas de ticketing para resolver tareas en varios pasos.
- Análisis de documentos técnicos con imágenes: extracción de información de planos, diagramas o manuales escaneados combinada con preguntas en lenguaje natural sobre el contenido, aprovechando el codificador de visión BF16 original.
- Razonamiento asistido con trazas explícitas: el parser de razonamiento permite usar el modelo en escenarios donde se necesita auditar o depurar el proceso de razonamiento sin exponer la respuesta final mezclada con las etiquetas think.
- Evaluación de cuantizaciones en producción: el repositorio permite medir la degradación real de la cuantización S en un servicio vLLM antes de adoptar la versión empaquetada de 8,7 GB, comparando las salidas con el BF16 (93,2 % de concordancia Top-1 reportada).
- Generación asistida con contexto documental extenso: con 262 144 tokens se pueden cargar manuales extensos, actas o repositorios de documentación y formular preguntas sobre ellos en una sola llamada.
- Despliegue en plataformas gestionadas compatibles con vLLM: la etiqueta `endpoints_compatible` indica que el modelo puede servirse a través de endpoints compatibles con la API de vLLM, útil para equipos que ya tienen infraestructura de inferencia gestionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de evaluación son los reportados por el autor para la cuantización:

| Métrica | Valor |
|---|---|
| RomaKL, 20 conversaciones | 0,0546 |
| Concordancia Top-1 con BF16 | 93,2 % |
| Tamaño del modelo de lenguaje empaquetado | ~8,7 GB |
| Tamaño de esta descarga desempaquetada | 59,6 GB |

No hay comparativas publicadas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 56 GiB de memoria de GPU para los pesos, más espacio adicional para la caché KV (según el autor). El consumo es el de un modelo BF16, no el de la cuantización empaquetada de 8,7 GB.
- GPU recomendadas: el autor ha probado con una NVIDIA B200 en modo solo texto (vLLM 0.34.0 y transformers 5.22.2). No se indican otras GPU validadas.
- ¿Cabe en GPU de consumo? No con la configuración probada: 56 GiB de pesos superan la VRAM de tarjetas como la RTX 4090 (24 GB) o la RTX 5090 (32 GB). Podría requerir configuraciones multi-GPU de consumo, aunque no hay datos publicados al respecto.
- Opciones de despliegue: vLLM (probado por el autor). Ollama, llama.cpp y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. La model card no reporta mediciones de rendimiento.

Comando de servicio recomendado por el autor:

```sh
vllm serve trymirai/Muse-Glimmer-1.5-30B-S-vllm \
  --max-model-len 262144 \
  --reasoning-parser muse_glimmer \
  --enable-auto-tool-choice \
  --tool-call-parser muse_glimmer
```

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trymirai/Muse-Glimmer-1.5-30B-S-vllm | 30B (nombre); recuento no verificado | 262 144 tokens | RomaKL 0,0546; 93,2 % Top-1 vs BF16 | Apache 2.0 | Hugging Face, vLLM |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (nombre) | No disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directamente documentada es con el modelo base BF16, del que esta publicación es una cuantización. No se han encontrado otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización S introduce una pérdida de calidad frente al BF16: la concordancia Top-1 reportada es del 93,2 %, lo que implica que aproximadamente un 6,8 % de las predicciones Top-1 difieren del modelo original. Para tareas sensibles conviene validar las salidas antes de producción.
- El consumo de memoria no se reduce frente al BF16 por estar desempaquetado: se necesitan 56 GiB de VRAM solo para los pesos, lo que limita su uso a GPU de centro de datos o configuraciones multi-GPU.
- La model card del autor no detalla la arquitectura interna, los idiomas soportados, el número exacto de parámetros ni los datos de entrenamiento, por lo que esos aspectos no se pueden verificar en este momento.
- El modelo solo se ha testeado en modo texto sobre una NVIDIA B200; el comportamiento multimodal (imagen-texto) no ha sido validado por el autor en esta configuración según la información disponible.
- La licencia Apache 2.0 se acompaña de la política de uso original del modelo base, recogida en `USAGE_POLICY.md`; hay que revisarla antes de un uso comercial.
- Riesgo de alucinación: no hay datos publicados que lo cuantifiquen; como con cualquier modelo de lenguaje multimodal, conviene aplicar filtros o verificación externa en aplicaciones de cara al usuario.
- El recuento de parámetros no está verificado por la plataforma: el nombre indica 30B, pero no se debe inferir el tamaño real de los pesos ni los requisitos de VRAM a partir de esa cifra.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-S-vllm
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia original del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Repositorio de vLLM: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Demo o playground: no disponible en la información proporcionada
