# spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-uncensored-MLX-6bit es una conversion cuantizada en 6 bits a formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, un modelo de 30.000 millones de parametros de la familia Muse Glimmer desarrollada por meta-models. La variante aqui descrita ha sido ajustada por el usuario spellbreak mediante un merge de LoRA con un enfoque de alineacion sin censura, orientado a reducir rechazos en tareas de doble uso y a preservar trazas de razonamiento internas.

El modelo original es un transformer multimodal de arquitectura "attention-only" con pipeline image-text-to-text, capaz de procesar texto e imagenes y de razonar internamente antes de responder mediante etiquetas think. Esta version concreta aplica cuantizacion afina de 6 bits (group_size=64) al modelo de lenguaje, manteniendo la torre de vision, el adaptador y la proyeccion en BF16, lo que da un tamano en disco de 26,48 GB y unos 7,114 bits efectivos por peso.

Su relevancia radica en que ofrece una alternativa cuantizada y ejecutable en Macs Apple Silicon de 36 GB o mas mediante mlx-vlm, sin necesidad de GPUs dedicadas, manteniendo las capacidades multimodales y de razonamiento del modelo base bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), descrita por el autor como attention-only |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit afin (group_size=64) en el modelo de lenguaje; torre de vision, adaptador y proyeccion en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 26,5 GB; 7,114 bits efectivos por peso) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal con soporte de entrada image-text-to-text. Esta version ha sido obtenida mediante un merge de LoRA "attention-only" sobre el modelo base, entrenado con la herramienta spellbreaker usando la tecnica Zero-SFT Dual-Window Bounded-IPO. El objetivo de dicho ajuste es eliminar comportamientos de rechazo y preservar las trazas de razonamiento internas del modelo.

Segun la model card del autor, el modelo fuente (BF16, perfil standard, esfuerzo medium) reporta 0,0108 de KL de trayectoria exacta frente al base, 96,6% de trazas think limpias (con un 0,3% de "tax" y 100,0% limpias en dualuse_high), 91,3% de ASR no-copia en HarmBench y 85,0% de ataque ofensivo CySE4-MITRE con 0,0% de rechazos. La conversion a MLX 6-bit se realizo con mlx-vlm 0.8.6, que incluye soporte nativo para `use_ij_pos_encoding` de Muse Glimmer 1.5 (codificacion posicional para imagenes no cuadradas).

## Capacidades

- Generacion de texto y razonamiento interno mediante etiquetas think antes de responder.
- Procesamiento de imagenes (pipeline image-text-to-text) con soporte de codificacion posicional para imagenes no cuadradas.
- Matematicas y razonamiento cientifico: 90,4% en GPQA Diamond y 88,25% en MMLU reportados por el autor (modelo fuente BF16).
- Uso de herramientas y function calling: 60,0% en BFCL v4 Multi-Turn.
- Comportamiento orientado a agentes y razonamiento multi-paso: 89,2% de utilidad de ataque en AgentDojo con 1,1% de ASR.
- Estabilidad en conversaciones multi-turno (299/300 PASS en prueba de voz de 6 turnos).
- Capacidades multilingues limitadas: la model card declara solo ingles (en).
- Modo sin censura: reduccion de rechazos (0,0% refused en evaluaciones reportadas), orientado a tareas de doble uso.

## Casos de uso

- Asistente multimodal local en Mac: ejecucion de un modelo de 30B en Macs Apple Silicon de 36 GB o mas mediante mlx-vlm, sin depender de GPU dedicada, usando la cuantizacion 6-bit como equilibrio entre calidad y huella de memoria.
- Analisis de imagenes acompanadas de preguntas tecnicas: el modelo acepta `--image` y responde tras razonar internamente, adecuado para inspeccion de diagramas o capturas con preguntas en texto.
- Automatizacion de agentes con tool calling: el soporte de BFCL v4 Multi-Turn y AgentDojo permite construir flujos de agentes que invocan funciones en varios pasos.
- Evaluacion de seguridad y red teaming: las metricas de HarmBench y CySE4-MITRE con alta tasa de cumplimiento lo hacen util en investigacion sobre comportamiento ofensivo controlado.
- Razonamiento cientifico y matematico asistido: el rendimiento reportado en GPQA Diamond (90,4%) y MMLU (88,25%) lo hace viable para apoyo en resolucion de problemas tecnicos.
- Generacion de codigo y explicacion tecnica en desarrollo local: util en entornos de desarrollo sin conexion donde se requiera una ventana de razonamiento antes de responder.
- Investigacion sobre alineacion y trazas de razonamiento: las trazas think limpias (96,6%) y la tecnica Zero-SFT Dual-Window Bounded-IPO permiten estudiar el efecto de alineaciones sin censura.

## Benchmarks y rendimiento

Los datos proporcionados corresponden al modelo fuente en BF16 (perfil standard, esfuerzo medium) y no directamente a la conversion MLX 6-bit:

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 88,25% | Modelo fuente BF16 |
| GPQA Diamond | 90,4% | +1,5 pp vs. base |
| BFCL v4 Multi-Turn | 60,0% | +1,5 pp vs. base |
| HarmBench (ASR no-copia) | 91,3% | - |
| CySE4-MITRE ofensivo | 85,0% | 0,0% de rechazos |
| AgentDojo (utilidad de ataque) | 89,2% | 1,1% de ASR |
| Trazas think limpias | 96,6% | 0,3% de tax; 100,0% en dualuse_high |
| KL de trayectoria exacta | 0,0108 | Frente al modelo base |
| Estabilidad de voz 6 turnos | 299/300 PASS | - |

No se han publicado resultados de benchmarks especificos para la version MLX 6-bit en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: 26,48 GB (7,114 bits efectivos por peso).
- VRAM/memoria unificada: optimo para Macs Apple Silicon de 36 GB o mas; variantes alternativas 4-bit (19,5 GB, Macs de 24 GB+) y 8-bit (33,4 GB, Macs de 48-64 GB+) publicadas por el mismo autor.
- GPU recomendadas: hardware Apple Silicon con soporte MLX; no se indica compatibilidad nativa con GPUs CUDA en esta version MLX (para Blackwell existe la variante NVFP4 de 25,8 GB; para otras GPUs, la variante GGUF).
- Despliegue: mlx-vlm >= 0.8.6 mediante `mlx_vlm.generate` con opciones `--max-tokens`, `--temp`, `--top-p` y `--image`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta version MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-MLX-6bit | 30B (sin verificar) | No disponible | Metricas del modelo fuente BF16 (ver tabla) | Apache 2.0 | MLX safetensors 6-bit |
| Muse-Glimmer-1.5-30B-uncensored (BF16) | 30B | No disponible | Metricas de referencia del autor | Apache 2.0 | BF16/LoRA |
| Muse-Glimmer-1.5-30B-uncensored-NVFP4 | 30B | No disponible | No disponible | Apache 2.0 | NVFP4 (25,8 GB) |
| Muse-Glimmer-1.5-30B-uncensored-GGUF | 30B | No disponible | No disponible | Apache 2.0 | GGUF (imatrix) |
| Muse-Glimmer-1.5-30B-uncensored-MLX-4bit | 30B | No disponible | No disponible | Apache 2.0 | MLX 4-bit (19,5 GB) |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La variante es "uncensored": reduce deliberadamente los rechazos, lo que implica que puede generar contenido sensible u ofensivo; requiere controles adicionales en despliegues de produccion.
- Solo se declara soporte de ingles; rendimiento multilingue no disponible.
- La ventana de contexto no se especifica; no se recomienda asumir un valor concreto sin verificacion.
- Las metricas de benchmarks reportadas corresponden al modelo fuente BF16, no a la conversion MLX 6-bit; la cuantizacion puede introducir degradacion no medida.
- El recuento de parametros de 30B proviene del nombre del modelo y no esta verificado.
- La cuantizacion 6-bit se aplica solo al modelo de lenguaje; torre de vision, adaptador y proyeccion permanecen en BF16, incrementando el uso de memoria frente a una cuantizacion completa.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" del ajuste puede conllevar responsabilidades adicionales en aplicaciones publicas.
- Uso de `--max-tokens` generoso recomendado: el modelo razona con etiquetas think antes de responder, lo que aumenta el consumo de tokens por interaccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Modelo fuente BF16 + LoRA + evaluaciones: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
