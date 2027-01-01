# Xylolabs/Ajax-9B-EXL3-6.0bpw

## Resumen
Ajax-9B-EXL3-6.0bpw es una cuantización en formato EXL3 a 6,0 bits por peso del modelo jажAx-9B, publicada por Xylolabs sobre el espacio de modelos de pewdsiepie/Ajax-9B. Se distribuye mediante la librería exllamav3 y en ficheros safetensors, y está etiquetada como texto-generación y conversacional. El repositorio tiene un tamaño de 9,1 GB y el acceso está restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

El modelo base pertenece a la familia de arquitecturas Qwen (la etiqueta `qwen3_5` aparece en los metadatos). La cuantización EXL3 a 6,0 bpw reduce el espacio de pesos respecto al original manteniendo una precisión típicamente superior a cuantizaciones de 4 bits, lo que permite desplegar un modelo de 9 mil millones de parámetros en GPU de consumo con memoria relativamente holgada.

No se ha publicado información sobre el número de tokens de entrenamiento, idiomas soportados, benchmarks ni detalles de arquitectura más allá de los metadatos de cuantización, por lo que esta ficha se limita a lo acreditable en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, etiqueta `qwen3_5`); no detallada en la ficha |
| Parametros totales | 9B segun el nombre del modelo (recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bits por peso (6.0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria exllamav3) |

## Arquitectura y entrenamiento
El modelo base, pewdsiepie/Ajax-9B, es un transformer de aproximadamente 9 mil millones de parámetros según el nombre del checkpoint, con etiqueta de familia Qwen (`qwen3_5`). Esta publicación no es el modelo original, sino una cuantización EXL3 a 6,0 bpw realizada por Xylolabs para su uso con exllamav3; no se detalla en el repositorio la arquitectura interna (cabezas de atención, capas, dimensiones) ni si el modelo base emplea mezcla de expertos.

No hay información publicada sobre el dataset de entrenamiento, número de tokens, composición de datos, técnicas de alineación (RLHF, DPO, SFT) ni innovaciones técnicas. La cuantización EXL3 aplica cuantización de pesos de 6 bits con calibración, lo que reduce el tamaño del repositorio a 9,1 GB y permite ejecutar el modelo con menos VRAM que el checkpoint original en precisión completa.

## Capacidades
- Generación de texto en modo conversacional, según la etiqueta `pipeline: text-generation` y `conversational`.
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Razonamiento, matemáticas, código, visión y audio: no disponible.
- Soporte de tool calling y function calling: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.
- Integración con agentes y razonamiento multi-paso: no disponible.

## Casos de uso
- Despliegue local en GPU de consumo: al ser una cuantización EXL3 a 6,0 bpw de un modelo de 9B, cabe en tarjetas de 16 GB o 24 GB con margen para contexto, lo que permite prototipar aplicaciones de generación de texto en máquinas de desarrollador.
- Generación de texto conversacional en servidor: con un tamaño de 9,1 GB, puede cargarse en GPUs de centro de datos como A10G, L4 o A100 para inferencia de baja latencia mediante exllamav3.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad respecto al modelo base pewdsiepie/Ajax-9B a 6,0 bpw frente a alternativas de 4 o 8 bits.
- Asistentes internos con restricción de red: el acceso gated y la licencia Apache 2.0 permiten desplegar el modelo en entornos cerrados una vez aceptadas las condiciones de Hugging Face.
- Prototipado de agentes conversacionales: la naturaleza instructiva/conversacional del modelo base lo hace apto para loops simples de diálogo, aunque no hay datos de tool calling ni de razonamiento multi-paso.
- Integración en pipelines con ExLlamaV3: al distribuirse en formato EXL3 y librería exllamav3, encaja en servicios de generación de texto que ya usen ese runtime.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 9,1 GB en disco a 6,0 bpw; con KV cache y overhead de runtime, se recomienda disponer de al menos 12 GB de VRAM para contexto moderado.
- GPU recomendadas (por modelo): RTX 4090 (24 GB), RTX 4080 Super (16 GB), A10G/L4 (24 GB), H100/A100 (80 GB) si se requiere contexto largo o alta concurrencia.
- Compatibilidad con GPU de consumo: sí, previsiblemente en tarjetas de 16 GB o más; en 12 GB solo cabría con contexto muy reducido.
- Opciones de despliegue: exllamav3 (runtime nativo del formato), llama.cpp/Ollama/vLLM/TGI no disponibles para EXL3 salvo conversión previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Xylolabs/Ajax-9B-EXL3-6.0bpw | 9B (nominal) | no disponible | EXL3 6.0 bpw | Apache 2.0 | Gated |
| pewdsiepie/Ajax-9B (modelo base) | 9B (nominal) | no disponible | Original sin cuantizar | no verificada | no disponible |
| Qwen3-8B (referencia de familia) | 8B | no disponible | GGUF/safetensors/AWQ | Apache 2.0 | Público |

No hay datos de benchmarks ni de contexto para comparar el rendimiento, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias
- Acceso restringido: el checkpoint está marcado como gated y requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Recuento de parámetros sin verificar: el tamaño de 9B proviene del nombre del repo, no de verificación independiente.
- Idiomas no declarados: no se puede afirmar cobertura multilingüe ni comportamiento en castellano.
- Riesgo de alucinación: no evaluado; al tratarse de un modelo base conversacional de 9B sin publicar benchmarks, su tasa de alucinación es desconocida.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener condiciones propias no verificadas en el repo de Xylolabs.
- Compatibilidad limitada: EXL3 requiere exllamav3; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversión.
- Fecha y popularidad: repositorio recién creado con 0 descargas y 0 likes, sin validación de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ajax-9B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/pewdsiepie/Ajax-9B
- Librería exllamav3: no disponible (no se incluye enlace en la información)
