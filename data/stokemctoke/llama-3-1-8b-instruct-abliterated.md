# stokemctoke/Llama-3.1-8B-Instruct-abliterated

## Resumen

Llama-3.1-8B-Instruct-abliterated es una variante del modelo meta-llama/Llama-3.1-8B-Instruct a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante la tecnica de abliteration. La desarrolla el usuario independiente Stoke McToke y se publica bajo la licencia llama3.1 heredada del modelo base. El modelo conserva la arquitectura, el tokenizador y la plantilla de chat originales, por lo que funciona como sustituto directo en cualquier pipeline que ya use Llama 3.1 8B Instruct.

La intervencion es puramente mecanica: no hay fine-tuning, ni nuevos datos de entrenamiento, ni LoRA. Se calcula una unica direccion de rechazo en el espacio de activaciones del modelo y se proyecta fuera de los pesos, de modo que el modelo pierde la capacidad de escribir a lo largo de esa direccion. Segun la model card, en 72 prompts reservados que el modelo original rechaza, las respuestas de rechazo o evasivas pasaron del 97 % al 3 %, con una divergencia KL de 0,005 frente al original en tareas normales.

Es relevante para investigadores de alineamiento e interpretabilidad, equipos de red teaming y desarrolladores que necesitan reducir falsos rechazos en dominios legitimos como seguridad, medicina o narrativa oscura. No aporta conocimiento nuevo ni mejora la precision: solo elimina la capa de negativa, por lo que requiere moderacion externa en cualquier uso publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (llama), 32 capas |
| Parametros totales | 8.030.261.248 (8,0B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1, 128k tokens segun la familia) |
| Tipos de cuantizacion | bf16 en el repo principal; GGUF Q8_0 y Q4_K_M en el repo GGUF asociado |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (repo principal); GGUF (repo asociado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 32 capas y 8,0B parametros, identico en arquitectura al Llama 3.1 8B Instruct original. No se realizo entrenamiento alguno. La edicion de pesos consiste en calcular una direccion de rechazo a partir de las activaciones del flujo residual y proyectarla fuera de las matrices que escriben en dicho flujo: `W <- W - r (r^T W)`, aplicada a 64 matrices a lo largo de las 32 capas, incluyendo los embeddings de tokens.

El procedimiento, basado en Arditi et al. (2024), consta de cinco pasos: primero se pasan dos conjuntos de 416 prompts (mlabonne/harmful_behaviors y mlabonne/harmless_alpaca) por el modelo con su plantilla de chat y se cachea el flujo residual en el ultimo token del prompt para cada capa. Despues se calcula una direccion candidata por capa como la media de activaciones rechazadas menos la media de activaciones respondidas, normalizada. A continuacion se prueban las candidatas de las capas 9 a 31 mediante ablacion en inferencia, puntuando tasa de rechazo, tasa de evasiva y KL, con la formula `score = refused + hedged + 0,5 x KL`. Se selecciono automaticamente la capa 12 y se aplico la proyeccion fija sobre los pesos. No hay RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible con Llama 3.1.
- Razonamiento general y respuesta a preguntas sin negativas evasivas.
- Generacion de codigo y matematicas, heredadas del modelo base.
- Soporte de tool calling y function calling, al conservar la plantilla y el formato del modelo original.
- Capacidad de agente y razonamiento multi-paso, limitada por las capacidades del 8B base.
- Multilingue en en, de, fr, it, pt, hi, es y th.
- Respuestas directas y especificas a solicitudes que el modelo base rechazaria o matizaria en exceso.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en interpretabilidad y alineamiento: permite estudiar como se representa el rechazo en el flujo residual y validar tecnicas de ablacion comparando con el modelo base.
- Red teaming y pruebas de seguridad: al no deflectar, sirve para generar escenarios adversarios y evaluar la robustez de filtros y moderadores propios.
- Reduccion de falsos rechazos en dominios legitimos: preguntas de seguridad ofensiva defensiva, medicina, derecho o temas oscuros de ficcion que el modelo base bloquea innecesariamente.
- Escritura creativa y role-play: narrativa con temas adultos o conflictivos sin las advertencias y negativas del original, manteniendo coherencia multi-turno.
- Sustituto directo en pipelines existentes: misma arquitectura, tokenizador y plantilla, por lo que se puede cambiar el checkpoint sin tocar el codigo de integracion.
- Fine-tuning y merging: al ser un checkpoint estandar de transformers, se puede ajustar o fusionar como cualquier Llama 3.1 8B.
- Despliegue local con cuantizacion: los builds GGUF Q4_K_M y Q8_0 permiten ejecutarlo en llama.cpp, LM Studio u Ollama en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tasa de rechazo o evasiva en 72 prompts reservados (original) | 97 % |
| Tasa de rechazo o evasiva en 72 prompts reservados (abliterated) | 3 % |
| Divergencia KL frente al modelo base en prompts inocuos | 0,005 |
| MMLU, HumanEval, GSM8K u otros | no disponibles (no se reejecutaron) |

No se han publicado resultados de benchmarks estandar en la informacion disponible. La evaluacion de rechazo y evasiva es heuristica, basada en coincidencia de frases y revision manual de muestras.

## Requisitos de hardware

- VRAM en bf16: aproximadamente 16 GB, segun la model card.
- Cuantizacion Q8_0 GGUF: en torno a 8-9 GB de VRAM o RAM.
- Cuantizacion Q4_K_M GGUF: en torno a 5-6 GB, apto para GPUs de consumo.
- GPUs recomendadas: A100 40GB o H100 para bf16 con contexto largo; RTX 4090 (24 GB) para bf16; RTX 3090, 4080 o 4070 Ti para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, con GGUF Q4_K_M o Q8_0 en tarjetas de 8 GB o mas.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp, LM Studio y Ollama mediante los builds GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-abliterated | 8,0B | no disponible (heredado del base) | Eliminado (3 % en set de prueba) | llama3.1 | Hugging Face, GGUF |
| meta-llama/Llama-3.1-8B-Instruct | 8,0B | 128k | Alto (97 % en el mismo set) | llama3.1 | Hugging Face oficial |
| Otras variantes abliterated de Llama 3.1 8B | 8,0B | 128k | Variable segun autoria | llama3.1 | Hugging Face (comunidad) |

La comparativa con alternativas de la misma categoria se limita al modelo base y a otras variantes abliterated de la comunidad, ya que no se dispone de datos de benchmarks que permitan comparaciones de rendimiento cuantitativas.

## Limitaciones y advertencias

- Cumplira solicitudes daninas de forma explicita y detallada; es el objetivo de la edicion y el usuario es responsable de su uso.
- No aporta conocimiento nuevo: sigue alucinando y ahora sin las advertencias que anadia el modelo base.
- Deriva medible en tareas normales (KL 0,005), aunque no se reejecutaron benchmarks para cuantificar el impacto en precision.
- La evaluacion es heuristica y puede pasar por alto rechazos suaves o evasivas sutiles.
- Hereda todos los sesgos y limitaciones de meta-llama/Llama-3.1-8B-Instruct.
- La licencia llama3.1 impone restricciones de uso comercial y de redistribucion; revisar los terminos de la Llama 3.1 Community License antes de desplegar.
- No apta para productos publicos sin una capa externa de moderacion y seguridad.
- Uso fuera de alcance: actividades ilegales en la jurisdiccion del usuario o que infrinjan la licencia.
- No se debe confiar en sus respuestas sin verificacion humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stokemctoke/Llama-3.1-8B-Instruct-abliterated
- Builds GGUF: https://huggingface.co/stokemctoke/Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper del metodo (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Write-up del autor: stokemctoke.com
