# Xylolabs/Qwen3.5-9B-Base-EXL3-5.0bpw

## Resumen

Xylolabs/Qwen3.5-9B-Base-EXL3-5.0bpw es una cuantizacion EXL3 (ExLlamaV3) de 5.0 bits por peso del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs. El checkpoint esta pensado para ejecutarse con la libreria exllamav3 (por ejemplo, mediante TabbyAPI) sobre GPUs NVIDIA, y ocupa 7,83 GB en disco frente a los ~15-18 GB que requeriria el modelo en BF16.

La relevancia de esta publicacion radica en el compromiso medido entre compresion y fidelidad: el autor reporta una divergencia KL media de 0,0040 y una tasa de acuerdo top-1 del 96,99 % respecto a BF16 sobre 160 ventanas (80 de WikiText-2, 40 de chat y 40 held-out), lo que permite desplegar un modelo de ~9.000 millones de parametros en tarjetas consumer de 12-16 GB con una degradacion acotada.

Se trata de un artefacto derivado, no de un modelo entrenado de cero: hereda la arquitectura, el contexto y las capacidades del modelo base de Qwen, y anade una capa especifica de cuantizacion mixta (5,0 bpw general, 6 bpw en las capas de vision elegibles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base Qwen/Qwen3.5-9B-Base); pesos cuantizados en formato EXL3 (ExLlamaV3) |
| Parametros totales | 3.912.945.024 segun los metadatos del Hub; el nombre del modelo indica ~9B (dato no aclarado por el autor) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5,0 bits por peso (6 bpw en las capas de vision elegibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion postentrenamiento de Qwen/Qwen3.5-9B-Base (revision `68c46c4b34`), por lo que la arquitectura de red corresponde integramente al modelo base: un transformer denso de la familia Qwen3.5. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base incorpora fases de RLHF o DPO; todos esos datos deben consultarse en la model card del modelo original.

La innovacion tecnica de este artefacto reside en la cuantizacion EXL3: pesos de 5,0 bits por termino medio con un reparto no uniforme que asigna 6 bpw a las capas de vision que el autor considera elegibles, preservando mejor las componentes multimodales. La evaluacion se realizo con ExLlamaV3 1.7.5 sobre NVIDIA H200 frente al modelo en BF16, reportando divergencia KL media de 0,004031752 y acuerdo top-1 medio del 96,9914 % (WikiText-2 KL 0,003056709; chat KL 0,004450658; held-out KL 0,004587890).

## Capacidades

- Generacion de texto autoregresiva en tareas de chat y completado, heredadas del modelo base.
- Razonamiento y generacion de codigo, en la medida en que las soporte la version 3.5 Base de Qwen (no se detalla en la informacion disponible).
- Capa multimodal de vision: el autor menciona explicitamente "capas de vision" cuantizadas a 6 bpw, por lo que el modelo conserva capacidad de procesamiento de imagen del modelo base.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no lista idiomas.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estacion de trabajo: cargar el checkpoint en TabbyAPI con un solo comando (`./start.sh --model-name ...`) y exponer una API compatible con OpenAI para desarrollo de prototipos sin salida a la nube.
- Asistente conversacional de codigo en equipo pequeno: el formato EXL3 de 5 bpw cabe en GPU de 12-16 GB, lo que permite servir un modelo de ~9B con calidad cercana a BF16 (96,99 % de acuerdo top-1) en un servidor modesto.
- Procesamiento de documentos con vision: las capas de vision preservadas a 6 bpw permiten extraer texto e interpretar capturas o PDF escaneados en pipelines internos.
- Evaluacion y comparativa de cuantizaciones: el paquete incluye BENCHMARKS.md y accuracy-by-size.csv, util para investigadores que comparan puntos de operacion alternativos en la curva KL-tamano.
- Generacion de texto de baja latencia en produccion interna: la reduccion a 7,83 GB frente a BF16 diminuye el ancho de banda de memoria necesario por token y mejora el throughput en GPUs con memoria limitada.
- Base para fine-tuning o adapter: al ser Apache-2.0 y estar soportado por exllamav3, puede usarse como punto de partida en flujos internos de adaptacion con LoRA, siempre que la herramienta soporte EXL3 como base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas especificas de fidelidad de la cuantizacion frente a BF16, ejecutadas con ExLlamaV3 1.7.5 en NVIDIA H200 sobre 160 ventanas:

| Metrica | Valor (Xylolabs EXL3 5.0 bpw) |
|---|---|
| Tamano del archivo | 7,826144 GB (`model.safetensors`) |
| WikiText-2 KL | 0,003056709 |
| Chat KL | 0,004450658 |
| Held-out KL | 0,004587890 |
| KL media | 0,004031752 |
| Acuerdo top-1 medio | 96,9914 % |

No se ofrece comparativa con otras cuantizaciones en la informacion proporcionada, aunque el autor referencia un CSV de accuracy por tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8 GB para los pesos a 5,0 bpw; sumando KV cache y overhead de runtime, entre 9 y 12 GB en funcion de la longitud de contexto y del codigo de cuantizacion.
- GPU recomendadas: NVIDIA H200 y H100 son el entorno validado por el autor; adecuadas tambien A100 40/80 GB y L40S para produccion.
- GPUs consumer: cabe en RTX 4090 (24 GB) con holgura, y en RTX 4080/4070 Ti Super (16 GB) con margen. En 12 GB (RTX 3060 12 GB, RTX 4070) es probable pero requiere reducir el contexto.
- Opciones de despliegue: TabbyAPI (soporte oficial citado en la model card) y cualquier backend con soporte de exllamav3; llama.cpp/Ollama no soportan EXL3 y requeririan una conversion a GGUF. TGI no soporta EXL3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-EXL3-5.0bpw | ~9B (3,91B en metadatos) | no disponible | EXL3 safetensors (5,0 bpw) | Apache-2.0 | KL media 0,0040; 96,99 % top-1 vs BF16; 7,83 GB |
| Qwen/Qwen3.5-9B-Base (BF16) | ~9B | no disponible | safetensors BF16 | Apache-2.0 | Modelo de referencia; ~2x el tamano de pesos |
| Otras cuantizaciones del mismo base (GGUF, AWQ/GPTQ) | ~9B | no disponible | GGUF / safetensors | Apache-2.0 | No se han publicado datos en la informacion disponible |

## Limitaciones y advertencias

- Sesgos: no disponibles; heredados del modelo base y no se documentan en esta ficha.
- Riesgo de alucinacion: no se ha evaluado de forma especifica; la cuantizacion a 5 bpw introduce un error adicional medido (KL media 0,0040) que puede acentuarse en tareas sensibles a precision.
- Exclusivo para exllamav3: los pesos no son cargables directamente en transformers, vLLM o llama.cpp, por lo que condicionan la infraestructura de despliegue.
- Discrepancia en el numero de parametros: el Hub reporta 3.912.945.024 parametros mientras que el nombre del modelo indica 9B; conviene verificar antes de planificar capacidades de memoria.
- Idiomas y contexto: no documentados; no debe asumirse un soporte multilingue ni una ventana concreta sin consultar la model card del modelo base.
- Hardware exotico: no hay soporte en GPU AMD o Apple Silicon citado por el autor.
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor remite a LICENSE y NOTICE para condiciones exactas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base (revision 68c46c4b3498877f3ef123c856ecfde50c39f404)
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark details (en el repo del modelo): BENCHMARKS.md
- CSV de accuracy por tamano: accuracy-by-size.csv
