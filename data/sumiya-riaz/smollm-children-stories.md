# sumiya-riaz/smollm-children-stories

## Resumen

SmolLM2-135M Children's Stories es un ajuste fino supervisado (SFT) del modelo HuggingFaceTB/SmolLM2-135M-Instruct, desarrollado por Sumiya Riaz y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en generar cuentos cortos y sencillos para niños pequeños en inglés, a partir de un tema y una longitud indicados por el usuario mediante el formato de prompt `Write a {length} children's story about {theme}.`

El ajuste se realizó sobre un subconjunto aleatorio de 50.000 cuentos del dataset TinyStories (más 1.000 de validación), con un único epoch de entrenamiento completo en una GPU T4 de Google Colab durante aproximadamente 56 minutos. El resultado es un modelo de 134.515.008 parámetros (unos 135M) con contexto de 512 tokens durante el entrenamiento, pensado para demostraciones y proyectos de aprendizaje sobre fine-tuning de modelos pequeños más que para producción.

Su relevancia actual es doble: por un lado, muestra el flujo completo de especialización de un modelo instruct pequeño con TRL `SFTTrainer`; por otro, ejemplifica las limitaciones de los modelos de 135M en tareas de generación creativa controlada, donde la coherencia narrativa y el control fino de atributos siguen siendo frágiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, base SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia en entrenamiento); contexto nativo de SmolLM2: no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantización estándar vía herramientas externas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct, un transformer decoder-only de la familia Llama con 134.515.008 parámetros. El ajuste fue completo (no LoRA ni QLoRA) mediante TRL `SFTTrainer`, con 1 epoch (1.563 pasos), batch size 16 con acumulación de gradiente 2 (efectivo 32), learning rate 5e-5 con schedule coseno y 50 pasos de warmup, longitud máxima de secuencia 512, pesos en fp32 con precisión mixta fp16 y una pérdida media final de entrenamiento de 1,29. El entrenamiento se ejecutó en una GPU T4 de Google Colab en unos 56 minutos.

Los datos proceden de un subconjunto aleatorio de 50.000 cuentos de TinyStories (1.000 para validación). Como el dataset no incluye etiquetas de tema ni de longitud, estas se asignaron automáticamente: el tema mediante coincidencia de palabras clave en el texto y la longitud por recuento de palabras (short < 120 palabras, medium < 220, long en el resto). Esta asignación aproximada introduce ruido en la señal de control, ya que los temas pueden ser incorrectos. No se aplicaron técnicas de RLHF ni DPO; el único proceso de alineación es el SFT sobre el modelo instruct base.

## Capacidades

- Generación de cuentos infantiles cortos en inglés a partir de un tema y una longitud (`short`, `medium`, `long`).
- Estructura narrativa simple con planteamiento, problema y desenlace, a menudo con una moraleja sencilla.
- Frases cortas y vocabulario adaptado a niños pequeños, en el estilo de TinyStories.
- Finalización de historias completa (el ajuste corrige el problema del modelo base de cortar a mitad de frase).
- Soporte de plantilla de chat conversacional (hereda el chat template de SmolLM2-Instruct).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Multilingüismo limitado al inglés.

## Casos de uso

- Generación de cuentos para dormir con revisión adulta: el modelo produce historias breves a partir de un tema como `kindness` o `friendship`, adecuadas como borrador que un adulto revisa antes de leerlas a un niño.
- Prototipado de aplicaciones infantiles: sirve para validar interfaces de generación de cuentos (selector de tema y longitud) sin incurrir en costes de modelos grandes.
- Material educativo para aprendizaje de inglés: sus frases cortas y vocabulario simple lo hacen útil para generar textos de lectura graduada en niveles iniciales.
- Demostración docente de fine-tuning: el modelo y su model card documentan el pipeline completo (dataset, hiperparámetros, hardware) y sirven como ejemplo reproducible en cursos de NLP.
- Generación de variaciones temáticas para talleres creativos: con temperature 0.7 y top_p 0.9 se obtienen distintas versiones de un mismo tema para trabajar la creatividad con niños.
- Filtro de contenido en pipelines de demo: combinado con un filtro léxico basado en reglas (como el de la app de demostración del autor), puede integrarse en un prototipo de generación supervisada.
- Pruebas de infraestructura de inferencia: al ocupar unos 0,5 GB en fp32, es útil para validar despliegues con transformers, TGI o endpoints compatibles en entornos con recursos mínimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutó ningún benchmark formal y que la evaluación se limitó a comparar cualitativamente historias generadas antes y después del fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (tamaño del repo); en fp16 alrededor de 0,27 GB, y en cuantizaciones de 8 o 4 bits por debajo de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer reciente (GTX 1650, RTX 3060, RTX 4090) es suficiente; también funciona en CPU para demos.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos integrados con poca memoria.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo), llama.cpp/Ollama si se convierte a GGUF, y vLLM para servir en lote.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, la generación de 300 tokens debería completarse en pocos segundos en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sumiya-riaz/smollm-children-stories | 134,5M | 512 (entrenamiento) | Cuentos infantiles en inglés | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | no disponible en la información proporcionada | Instrucciones generales | Apache 2.0 | Hugging Face |
| roneneldan/TinyStories (modelos derivados) | ~1M–33M según variante | no disponible | Cuentos infantiles sintéticos | varía según variante | Hugging Face |

El modelo se posiciona como una especialización del SmolLM2-135M-Instruct; frente al base gana coherencia narrativa y estructura en cuentos, pero pierde generalidad y capacidad de seguir instrucciones fuera del dominio. Frente a los modelos TinyStories originales, es más grande y parte de un instruct preentrenado, lo que suele dar mayor fluidez a costa de un mayor tamaño.

## Limitaciones y advertencias

- Modelo de 135M parámetros: puede generar errores de lógica, incoherencias en escenarios y personajes, y tramas repetitivas.
- Solo inglés y estilo limitado a la escritura simple tipo TinyStories.
- El control de tema es aproximado porque las etiquetas se asignaron por palabras clave y a veces son incorrectas.
- Puede producir contenido inapropiado; el filtro léxico de la demo es básico y no sustituye la supervisión adulta.
- No apto para uso no supervisado por parte de niños ni para escritura factual.
- Riesgo de alucinación y de reflejar sesgos presentes en TinyStories.
- El contexto de entrenamiento de 512 tokens limita la longitud máxima de las historias generadas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no garantiza la seguridad del contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumiya-riaz/smollm-children-stories
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Perfil del autor: https://huggingface.co/sumiya-riaz
