# sodan/system-one-extraction-qwen3.5-4b

## Resumen

System One Extraction Qwen3.5-4B es un ajuste fino del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario sodan en Hugging Face. El modelo está orientado a la extracción estructurada de información a partir de documentos: recibe una imagen de documento junto con una instrucción y genera una salida en formato JSON mediante decodificación greedy. La adaptación se ha realizado con LoRA de tipo completion-only sobre los pesos de lenguaje, manteniendo congelados los pesos de visión.

El modelo base, Qwen3.5-4B, aporta una arquitectura transformer multimodal con aproximadamente 4.539 millones de parámetros totales (4.539.265.536 según los pesos en safetensors) y una ventana de contexto que no se detalla en la información disponible. La relevancia de este ajuste radica en su enfoque acotado: extracción de campos desde documentos con salida JSON determinista, un patrón habitual en pipelines de digitalización y automatización documental.

Se trata de un modelo experimental, con cero descargas y cero likes en el momento de la consulta, entrenado únicamente con 24 documentos sintéticos y sin registros de competiciones ni de SOB (según indica el autor). La model card advierte explícitamente de que las respuestas numéricas pueden ser incorrectas y de que el modo de razonamiento (etiquetas think) está desactivado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal capaz de procesar entradas de imagen y texto. Sobre esa base, el autor aplica un ajuste fino con LoRA de tipo completion-only, es decir, la pérdida se calcula únicamente sobre los tokens de la respuesta generada y no sobre el prompt. Los pesos de visión permanecen congelados durante el entrenamiento, de modo que la adaptación afecta solo a la parte de lenguaje del modelo.

El conjunto de entrenamiento es notablemente reducido: 24 documentos sintéticos. El autor indica que no se han utilizado registros de SOB ni de competiciones para el entrenamiento. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La generación se realiza en modo greedy y con las etiquetas think desactivadas por defecto; el autor menciona además la posibilidad de activar aritmética sobre documentos mediante la plantilla de chat.

## Capacidades

- Extracción de información estructurada desde imágenes de documentos, con salida en formato JSON.
- Generación determinista mediante decodificación greedy, adecuada para pipelines que requieren reproducibilidad.
- Procesamiento multimodal de entrada imagen-texto (heredado de Qwen3.5-4B), con pesos de visión congelados.
- Aritmética opcional sobre documentos a través de la plantilla de chat, con la advertencia de que los resultados numéricos pueden ser erróneos.
- Modo de razonamiento (etiquetas think) disponible pero desactivado por defecto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y recibos: el modelo recibe la imagen del documento y devuelve un JSON con campos extraídos, lo que permite integrar la salida directamente en un sistema de contabilidad o ERP sin postprocesado complejo.
- Extracción de datos de formularios escaneados: útil en procesos administrativos donde se necesita convertir formularios en papel a registros estructurados, aprovechando la salida JSON determinista.
- Procesamiento de albaranes y documentos logísticos: extracción de números de pedido, fechas y cantidades para alimentar sistemas de gestión de almacén.
- Automatización de intake documental en seguros: lectura de partes y pólizas para poblar bases de datos de siniestros, con revisión humana posterior dado el riesgo de error numérico.
- Prototipado de pipelines RAG documentales: el modelo puede actuar como extractor previo que normaliza documentos a JSON antes de indexarlos en un sistema de búsqueda.
- Evaluación de técnicas de ajuste con LoRA: dado su carácter experimental y su entrenamiento con solo 24 documentos, sirve como referencia para estudiar el comportamiento de adaptaciones completion-only en tareas de extracción.
- Pruebas de extracción con aritmética documental: para escenarios donde se requiere sumar importes o calcular totales a partir del documento, activando la aritmética vía plantilla de chat y validando los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parámetros, en fp16 se requieren aproximadamente 9 GB solo para los pesos, más overhead de activaciones y del codificador visual; en cuantización de 8 bits rondaría los 4,5-5 GB y en 4 bits unos 2,5-3 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue en fp16 con concurrencia; RTX 4090 (24 GB) para fp16 en una sola GPU; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12-16 GB en fp16 y en tarjetas de 8 GB con cuantización de 4 bits, siempre que se disponga de pesos cuantizados (no publicados en el repositorio).
- Opciones de despliegue: transformers (librería indicada en la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| System One Extraction Qwen3.5-4B | 4.539 M | no disponible | imagen-texto | apache-2.0 | Ajuste LoRA para extracción JSON, 24 documentos sintéticos |
| Qwen/Qwen3.5-4B (base) | ~4.500 M | no disponible | imagen-texto | no disponible | Modelo base sin adaptación a extracción |
| Alternativas de extracción documental de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Entrenado con solo 24 documentos sintéticos: la generalización a documentos reales, con ruidos, sellos o formatos variados, es altamente incierta.
- Las respuestas numéricas pueden ser incorrectas, según advierte el propio autor; no debe usarse sin validación en cálculos financieros o contables.
- El modo de razonamiento (etiquetas think) está desactivado por defecto, lo que limita la calidad en tareas que requieran deducción compleja.
- Los pesos de visión están congelados, por lo que la calidad de lectura de imágenes depende enteramente del modelo base.
- No se especifican sesgos conocidos, idiomas soportados ni comportamiento ante documentos en castellano.
- Licencia apache-2.0: permite uso comercial, pero al derivar de Qwen3.5-4B conviene verificar las condiciones del modelo base.
- Modelo experimental con cero descargas y cero likes: no hay evidencia de uso en producción ni validación externa.
- No se han publicado benchmarks, por lo que no es posible comparar su rendimiento de forma objetiva.
- No se ofrece información sobre cuantizaciones, lo que puede dificultar el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sodan/system-one-extraction-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
