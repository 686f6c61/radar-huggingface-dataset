# Studio-Research-M1/Gemma-4-31B-it-QAT-oQ4e-FP16-MLX

## Resumen

Gemma 4 31B QAT oQ4e FP16 MLX es una cuantización de precisión mixta del checkpoint oficial de Google `google/gemma-4-31B-it-qat-q4_0-unquantized`, publicada por el usuario independiente Studio-Research-M1. Se trata de un modelo denso multimodal (texto e imagen) de 31.273.088.876 parámetros, 60 capas y una ventana de contexto de 262.144 tokens, adaptado específicamente para su ejecución sobre GPUs de Apple Silicon (M1 y M2) mediante la librería MLX. El problema que aborda es concreto: los builds MLX habituales de Gemma 4 se almacenan en BF16 y, al convertirlos a FP16 en tiempo de carga, la ruta de visión se rompe porque el pooler visual multiplica por la raíz de 1152 y desborda el rango de FP16.

La propuesta del autor es cuantizar directamente en FP16 desde el checkpoint QAT de Google, manteniendo toda la cadena de visión en FP32, de modo que se obtiene la velocidad nativa de FP16 en el texto sin sacrificar la entrada de imágenes. El resultado ocupa 20,75 GB en disco (frente a unos 27 GB del build 4-bit de mlx-community) y alcanza un pico de memoria de 25,1 GB con un prompt de 8.000 tokens.

La relevancia es doble: por un lado demuestra una receta de cuantización (oQ4e, del cuantizador oQ de oMLX 0.8.5) que protege módulos sensibles con 5 y 6 bits, con una media de 4,80 bits por peso; por otro, ofrece cifras medidas de rendimiento en hardware Apple consumer, un terreno donde escasean los datos reproducibles. El modelo hereda la licencia Apache 2.0 del checkpoint base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión), 60 capas |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | oQ4e de precisión mixta: 4 bits con protección de 5 y 6 bits en 111 módulos sensibles; media de 4,80 bits por peso; escalas y sesgos en FP16; tensores de visión en FP32 |
| Idiomas soportados | Inglés y francés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en 5 shards, librería MLX (20,75 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 60 capas con codificador visual integrado, entrenado por Google con quantización consciente (QAT) para que los pesos sobrevivan a una cuantización de 4 bits sin degradación severa. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al checkpoint original de Google y no se reproduce en este repositorio.

La innovación técnica de este build reside en la receta de cuantización. Se aplicó el cuantizador oQ de oMLX 0.8.5 con `oq_level=4`, `enhanced=true`, cuantización afín, tamaño de grupo 64 y `dtype=float16`. La matriz de importancia (410 entradas, `oqe_code_multilingual`) se recopiló mediante un proxy de calibración en 4 bits, ya que el modelo completo en BF16 requiere 58 GB de huella de calibración y no cabe en un presupuesto de 64 GB. Se cuantizaron los pesos con protección adicional en 111 módulos sensibles, se mantuvieron 1.243 tensores (escalas, sesgos y no cuantizados) en FP16 y se conservaron 356 tensores de visión, incluidas las proyecciones, en FP32. Esta separación es la que evita el desbordamiento del pooler visual documentado en las conversiones a FP16 posteriores a la carga.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y francés.
- Comprensión de imágenes y respuesta texto-a-partir-de-imagen (pipeline `image-text-to-text`), con la ruta de visión funcional en FP16 gracias al mantenimiento en FP32.
- Razonamiento y respuesta a instrucciones, al derivar de un checkpoint instruct (`-it`) de Google.
- Capacidad de código y matemáticas heredada del modelo base; la model card no aporta evaluaciones específicas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Contexto largo de hasta 262.144 tokens para documentos extensos o conversaciones prolongadas.

## Casos de uso

- Procesamiento de documentos largos en Mac: con 262.144 tokens de contexto, el modelo puede ingerir informes, contratos o expedientes completos y responder preguntas sobre ellos sin fragmentación, ejecutándose íntegramente en un Mac Studio o MacBook Pro con 64 GB de memoria unificada.
- Análisis de imágenes en local: la ruta de visión en FP32 permite extraer texto de capturas, describir diagramas o interpretar gráficos sin enviar datos a la nube, algo relevante para equipos con requisitos de privacidad.
- Asistente de desarrollo en Apple Silicon: integrado en editores o terminales mediante MLX, ofrece generación y explicación de código con latencia aceptable (unos 14 tok/s en M1 Max) para tareas interactivas de refactorización o revisión.
- Atención al cliente bilingüe inglés-francés: el modelo cubre ambos idiomas declarados y mantiene conversaciones multi-turno con contexto amplio, adecuado para soporte técnico de productos con documentación extensa.
- Prototipado de aplicaciones multimodales: investigadores pueden validar pipelines de imagen y texto en hardware consumer antes de escalar a GPUs de datacenter, usando el mismo checkpoint QAT como referencia.
- Evaluación comparativa de cuantizaciones: sirve como banco de pruebas reproducible para medir el impacto de oQ4e frente a builds BF16 o 4-bit estándar en términos de velocidad, memoria y fidelidad de la visión.
- Despliegue offline en entornos air-gapped: al ejecutarse localmente con MLX y no requerir conectividad, encaja en escenarios de defensa, sanidad o investigación con datos sensibles.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de velocidad y memoria realizadas por el autor en un Apple M1 Max con oMLX, comparando este build con el de mlx-community en 4 bits (BF16):

| Métrica | oQ4e FP16 (este repo) | mlx-community 4-bit (BF16) |
|---|---|---|
| Lectura de prompt (8k tokens) | 91 tok/s | 67 tok/s |
| Generación | 14,0 tok/s | 10,4 tok/s |
| Tamaño en disco | 20,75 GB | ≈ 27 GB |
| Pico de memoria Metal (prompt 8k) | 25,1 GB | 33,2 GB |
| Bits medios por peso | 4,80 | 4 (nominal) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 25,1 GB de pico en Metal con un prompt de 8.000 tokens, medido en M1 Max.
- RAM de Mac recomendada por el autor: 32 GB es demasiado justo (no probado), 48 GB es aceptable (no probado), 64 GB es cómodo.
- GPU recomendadas: Apple M1 Max y, por extensión de la familia M1/M2, chips M1 y M2 con memoria unificada suficiente; el autor indica que M1 y M2 computan FP16 de forma nativa y emulan BF16.
- ¿Cabe en GPU consumer? Sí, en Apple Silicon con 48 GB o más de memoria unificada; no está pensado para GPUs NVIDIA consumer.
- Opciones de despliegue: MLX y oMLX 0.8.5 (el autor advierte de dejar desactivada la opción de activaciones FP16 de oMLX, ya que los pesos ya están en FP16). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 91 tok/s en lectura de prompt de 8k y 14,0 tok/s en generación sobre M1 Max. El autor señala que un modelo MoE 26B-A4B de la misma familia generaría aproximadamente cuatro veces más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B QAT oQ4e FP16 MLX (este) | 31,3B denso | 262.144 | safetensors MLX, 4,80 bits medios | Apache 2.0 | Hugging Face, 0 descargas |
| mlx-community 4-bit de Gemma 4 31B | 31,3B denso | 262.144 (heredado) | MLX 4-bit en BF16 | Apache 2.0 (heredada) | Hugging Face, build comunitario |
| google/gemma-4-31B-it-qat-q4_0-unquantized | 31,3B denso | 262.144 | BF16 sin cuantizar, 58 GB de huella de calibración | Apache 2.0 | Hugging Face, checkpoint oficial |
| Gemma 4 26B-A4B (MoE, citado por el autor) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación se limita a los builds de la misma familia citados en la model card; no se dispone de datos de benchmarks de calidad para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo denso de 31B: la generación es lenta en hardware Apple (≈14 tok/s en M1 Max), lo que limita su uso en aplicaciones de baja latencia.
- Idiomas declarados únicamente inglés y francés; el rendimiento en castellano no está documentado y podría degradarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de las cifras ni de la calidad de la cuantización.
- Las mediciones de memoria y velocidad provienen de un único equipo (M1 Max) y de la herramienta oMLX; no se han replicado en otros chips.
- La matriz de importancia se recopiló con un proxy de calibración en 4 bits, no con el modelo completo en BF16, lo que puede introducir desviaciones en la protección de módulos sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad factual.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del checkpoint base de Google antes de desplegar en producción.
- No se documenta soporte para tool calling, agentes ni modo de razonamiento explícito, por lo que no debe asumirse su disponibilidad.
- El autor advierte de no activar la opción de activaciones FP16 de oMLX al cargar el modelo, ya que los pesos ya están en FP16 y la doble conversión podría alterar el comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Studio-Research-M1/Gemma-4-31B-it-QAT-oQ4e-FP16-MLX
- Colección del autor: https://huggingface.co/collections/Studio-Research-M1/gemma-4-31b-qat-oq-mlx-apple-silicon-6b1745fbc9917c76b752696c
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized/tree/1e4d8beecacb8b7590c1d8bedd7335f687bf311f
- Build de referencia de mlx-community: no disponible en la información proporcionada
- Paper o blog técnico del modelo base: no disponible en la información proporcionada
- Repositorio de oMLX: no disponible en la información proporcionada
