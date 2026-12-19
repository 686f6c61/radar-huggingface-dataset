# ukisai/Swift-Qwen4-35B-A3B-FP8

## Resumen

Swift Qwen4-35B-A3B-FP8 es la version cuantizada en FP8 nativo del modelo Swift Qwen4-35B-A3B, un derivado de Qwen4-35B-A3B desarrollado por UkisAI. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales de entrada (image-text-to-text), orientado a razonamiento eficiente y uso agéntico, especialmente en tareas de terminal y programacion.

El modelo destaca por reducir el numero de tokens de razonamiento respecto al modelo base (54,2 % menos en mediana y 48,2 % menos en media en Terminal-Bench 2.1) manteniendo o mejorando el rendimiento en benchmarks de codigo, matematicas, seguimiento de instrucciones y tareas agénticas. La version FP8 conserva los pesos de expertos MoE en bloques 128x128 bit-identicos al formato nativo de Qwen4 y los pesos de atencion en BF16 exacto, sin deriva por recuantizacion.

El repositorio ocupa 60,2 GB y declara 56.823.261.843 parametros totales en los metadatos del Hub, lo que resulta llamativo frente a la denominacion "35B-A3B" del nombre del modelo; esta discrepancia no se explica en la informacion disponible. La licencia es Apache 2.0, aunque el acceso al repositorio esta restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (hybrid-attention MoE), tipo transformer |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun la denominacion A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo (bloques 128x128 en expertos MoE enrutados); pesos de atencion en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, una arquitectura MoE con atencion hibrida. Sobre esa base, UkisAI aplica un post-entrenamiento orientado a reducir el razonamiento patologico (overthinking): identifica tokens de alta entropia asociados a sobrepensamiento y los penaliza sin recompensar directamente la longitud corta de razonamiento. Segun la model card, combina destilacion on-policy contextual (arXiv:2608.07935) con "adaptive entropy-sparing" (arXiv:2611.11901) para razonamiento eficiente.

Ademas, introduce destilacion on-policy desacoplada por modulos, adaptada a la arquitectura MoE de atencion hibrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y ganancias en matematicas y codigo, mientras que las capas de atencion se anclan con la KL del modelo base para preservar la precision agéntica de largo horizonte. La version FP8 se construye directamente sobre Qwen/Qwen4-35B-A3B-FP8, con pesos de expertos en FP8 por bloques de 128x128 y cabeza MTP (multi-token prediction) limpia. No se dispone de datos sobre numero de tokens de entrenamiento ni composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), con reduccion de tokens de razonamiento frente al base.
- Generacion y resolucion de codigo, con mejoras declaradas de +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1.
- Matematicas (mejora declarada de +1,3 pp en AIME 2026).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Uso agéntico y tareas de terminal (mejora declarada de ~+7,0 pp en Terminal-Bench 2.1).
- Seguimiento de instrucciones y razonamiento multi-paso.
- Soporte de tool calling / function calling: no se detalla explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo esta optimizado para tareas agénticas de terminal (Terminal-Bench 2.1) y reduce el gasto de tokens de razonamiento, lo que abarata ejecuciones largas de agentes que iteran sobre comandos y corrigen errores.
- Asistentes de programacion en IDE y CI/CD: con mejoras declaradas en LiveCodeBench y DeepSWE, es adecuado para generacion de parches, revision de codigo y resolucion de issues en pipelines automatizados.
- Resolucion de problemas matematicos: el modo de razonamiento eficiente permite obtener respuestas en menos tokens, util en entornos con limite de presupuesto de inferencia.
- Analisis de imagenes con texto (VQA, extraccion de informacion de capturas o diagramas): el pipeline image-text-to-text permite entrada de imagen junto con instrucciones textuales.
- Despliegue en produccion con requisitos de latencia: el formato FP8 nativo reduce el peso en memoria frente a BF16 y mantiene los pesos de atencion en BF16 exacto, lo que facilita servir el modelo en GPUs con soporte FP8.
- Evaluacion comparativa de eficiencia de razonamiento: util como modelo de referencia para estudiar tecnicas de reduccion de tokens de pensamiento en arquitecturas MoE.

## Benchmarks y rendimiento

La model card declara resultados comparando Swift Qwen4-35B-A3B (BF16) con el base Qwen4-35B-A3B, con protocolos de evaluacion compartidos y media de cinco semillas (0-4) en tareas de un turno. Los datos concretos disponibles son las mejoras declaradas:

| Benchmark | Mejora declarada (Swift vs base) |
|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |
| Tokens de pensamiento (Terminal-Bench 2.1) | -54,2 % mediana, -48,2 % media |

No se han publicado en la informacion disponible las puntuaciones absolutas por modelo ni resultados de benchmarks para la variante FP8 especifica; la model card indica que la tabla principal reporta resultados en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 60,2 GB, por lo que se requiere al menos ~60-65 GB de VRAM para cargar los pesos completos en FP8 sin cuantizacion adicional.
- GPU recomendadas: H100 (80 GB), A100 (80 GB) o GPUs con soporte nativo FP8 y >=64 GB. En GPUs consumer de 24 GB no cabe el modelo completo en FP8; seria necesario recurrir a las variantes GGUF o GSQ-RCO GGUF del modelo base.
- Opciones de despliegue: la libreria declarada es transformers; existen variantes GGUF y GSQ-RCO GGUF del modelo base en el Hub de UkisAI, compatibles con llama.cpp/Ollama. No se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B-FP8 | 35B-A3B (56,8B segun metadatos Hub) | no disponible | Mejoras declaradas sobre Qwen4-35B-A3B en Terminal-Bench 2.1, LiveCodeBench, AIME 2026 y DeepSWE v1.1 | Apache 2.0 | Gated en Hugging Face |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Referencia base de la comparativa anterior | no disponible | Hugging Face (Qwen) |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B | no disponible | Base FP8 sobre la que se construye este modelo | no disponible | Hugging Face (Qwen) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de otras familias (por ejemplo, alternativas MoE de tamano similar de otros proveedores).

## Limitaciones y advertencias

- Repositorio con acceso restringido (gated): es necesario solicitar acceso en Hugging Face antes de descargar los pesos.
- Discrepancia entre el nombre del modelo (35B-A3B) y los parametros totales declarados en los metadatos del Hub (56,8B); conviene verificar el tamano real antes de planificar el despliegue.
- La evaluacion publicada corresponde a BF16; no hay datos de rendimiento especificos para la variante FP8.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje; no hay evaluaciones de factualidad publicadas.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se garantiza un rendimiento multilingue concreto.
- La reduccion de tokens de razonamiento puede afectar a tareas que requieran cadenas de pensamiento muy largas; la model card no documenta analisis de degradacion en ese regimen.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y las condiciones del modelo base de Qwen deben verificarse antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-FP8
- Modelo base BF16: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Qwen4 FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Paper destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-FP8/blob/main/LICENSE
