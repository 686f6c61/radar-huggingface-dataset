# okyanus-11/CobbleLM

## Resumen

CobbleLM es un ajuste fino experimental de tipo LoRA sobre Qwen3.5-4B, desarrollado y publicado por Okyanus-11. Se distribuye únicamente como seis cuantizaciones GGUF pensadas para inferencia local con Ollama o llama.cpp, e incluye una identidad de asistente conversacional ("CobbleLM") que se aplica mediante un mensaje de sistema en tiempo de ejecución, no en los pesos.

El proyecto es deliberadamente modesto: el ajuste inicial se realizó con 29 ejemplos, 8 pasos de optimización y 5.308.416 parámetros entrenables, en CPU. No es un modelo de base entrenado desde cero, sino una demostración reproducible de flujo de trabajo (fine-tuning, cuantización y empaquetado GGUF) que hereda las capacidades del checkpoint base Qwen3.5-4B.

Su relevancia es logística más que de rendimiento: ofrece un punto de partida ligero, fácil de descargar, inspeccionar y modificar, con tamaños de archivo entre 1,97 GB y 4,48 GB según la cuantización, apto para equipos de consumo y para experimentar con despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: Qwen3.5-4B) |
| Parametros totales | No disponible de forma verificada; el recuento de parametros no esta verificado y no debe inferirse del tamano del repo |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (carpeta `gguf`); el tag de safetensors aparece en los metadatos del repo |
| Parametros entrenables (LoRA) | 5.308.416 |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

CobbleLM es un ajuste fino supervisado con LoRA (supervised fine-tuning) sobre Qwen3.5-4B. El experimento inicial empleó 29 ejemplos de entrenamiento y 8 pasos de optimizador, con 5.308.416 parámetros entrenables, ejecutados en CPU. El autor no publica detalles sobre la arquitectura del modelo base (tipo de transformer, número de capas, mecanismos de atención) ni sobre la composición del dataset de ajuste.

No se menciona el uso de RLHF, DPO u otras técnicas de alineación posteriores al ajuste supervisado. Las seis cuantizaciones GGUF son versiones del mismo checkpoint fusionado: son alternativas de almacenamiento y precisión, no seis modelos entrenados por separado. La identidad "CobbleLM" y la procedencia del proyecto se aportan mediante un mensaje de sistema en Ollama, no mediante pesos aprendidos.

## Capacidades

- Generación de texto conversacional en inglés (el material disponible está redactado en inglés; no se especifican idiomas soportados).
- Soporte de modo de razonamiento visible heredado de la familia Qwen, que puede desactivarse en Ollama con `/set nothink` o ejecutando con `--think=false`.
- Compatibilidad con Ollama mediante importación directa desde Hugging Face (`hf.co/okyanus-11/CobbleLM:<cuantizacion>`) y con runtimes compatibles con GGUF como llama.cpp.
- Creación de perfiles locales de Ollama mediante `Modelfile` para aplicar la identidad del proyecto.
- Capacidades de tool calling, agentes, visión, audio o matemáticas: no disponibles en la información proporcionada.

## Casos de uso

- Experimentación local con modelos conversacionales: ejecutar `ollama run hf.co/okyanus-11/CobbleLM:Q4_K_M` para probar diálogos en un portátil o estación de trabajo sin GPU dedicada de gama alta.
- Evaluación de cuantizaciones: comparar Q2_K, Q4_K_M y Q8_0 en la misma máquina para medir el impacto de la precisión en la calidad de respuesta y en el uso de memoria.
- Aprendizaje de flujos de fine-tuning: el proyecto documenta un ajuste LoRA de 8 pasos sobre 29 ejemplos, útil como plantilla didáctica reproducible para entender el ciclo completo hasta el GGUF.
- Pruebas de identidad y prompting de sistema: validar cómo un `Modelfile` con `SYSTEM` guía la identidad del asistente sin modificar los pesos.
- Prototipado de asistentes conversacionales internos: usar el modelo como banco de pruebas para prompts y cadenas de conversación antes de migrar a un checkpoint mayor.
- Integración en pipelines CI de pruebas de inferencia: comprobar que un GGUF concreto carga y responde de forma estable en un entorno determinado antes de desplegarlo.
- Despliegue en entornos con recursos limitados: la variante Q2_K (1,97 GB) permite ejecutar el modelo en equipos con poca memoria, a costa de precisión numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo no ha sido evaluado de forma exhaustiva.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; como referencia orientativa de almacenamiento, los archivos GGUF ocupan 1,97 GB (Q2_K), 2,30 GB (Q3_K_M), 2,74 GB (Q4_K_M), 3,09 GB (Q5_K_M), 3,46 GB (Q6_K) y 4,48 GB (Q8_0). La memoria en ejecución suele superar el tamaño del archivo por el contexto y los búferes de inferencia.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento original se realizó en CPU.
- GPU de consumo: el tamaño de los archivos (por debajo de 5 GB en todas las cuantizaciones) sugiere que cabe en GPU de consumo con memoria suficiente, aunque no se publican requisitos oficiales.
- Opciones de despliegue: Ollama (soporte explícito con importación directa desde Hugging Face) y runtimes compatibles con GGUF como llama.cpp. No se mencionan vLLM, TGI ni otros backends.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CobbleLM | No verificado (base Qwen3.5-4B); LoRA de 5.308.416 parametros entrenables | No disponible | Sin benchmarks publicados | No disponible | GGUF en Hugging Face y Ollama |
| Qwen/Qwen3.5-4B | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | Hugging Face |
| No disponible | - | - | - | - | - |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un experimento temprano con un ajuste fino muy pequeño: 29 ejemplos y 8 pasos de optimización.
- No ha sido evaluado con benchmarks exhaustivos.
- Puede producir respuestas incorrectas, repetitivas o excesivamente extensas.
- La cuantización no corrige deficiencias del checkpoint base.
- La identidad "CobbleLM" procede de un mensaje de sistema en tiempo de ejecución; no está aprendida en los pesos y el modelo puede cometer errores de identidad.
- No debe usarse como fuente autoritativa para decisiones de alto impacto.
- No se especifican sesgos conocidos ni cobertura idiomática; el material del autor está en inglés.
- Licencia no disponible: no es posible confirmar las condiciones de uso comercial a partir de la información proporcionada.
- El recuento de parámetros del repo no está verificado y no debe usarse para estimar pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/okyanus-11/CobbleLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código: https://github.com/okyanus-11/CobbleLM
- Perfil del autor: https://github.com/okyanus-11
- Ollama: https://ollama.com/
