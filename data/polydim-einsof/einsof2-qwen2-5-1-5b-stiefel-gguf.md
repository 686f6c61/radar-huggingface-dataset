# Polydim-Einsof/einsof2-qwen2.5-1.5b-stiefel-gguf

## Resumen

EINSOF-II Qwen2.5-1.5B Stiefel (GGUF) es una version cuantizada en formato GGUF de un ajuste fino del modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario Polydim-Einsof. El ajuste se realizo mediante un adaptador PEFT LoRA de rango 16 en float32 con retraccion sobre la variedad de Stiefel en precision FP64, segun se detalla en la model card. El resultado se distribuye en dos cuantizaciones GGUF (Q4_K_M y Q8_0) orientadas a su uso en nodos de CPU con poca RAM a traves de Ollama.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con aproximadamente 1.500 millones de parametros y una ventana de contexto de 32.768 tokens (dato del modelo base; no se explicita en la model card del derivado). Su relevancia practica radica en que demuestra un flujo de ajuste fino con restricciones geometricas (Stiefel) y su posterior empaquetado GGUF para despliegue en hardware modesto, con tasas de generacion verificadas en torno a 12-16 tok/s en Q4_K_M sobre un Intel i3-8100 con 8 GB de RAM.

El repositorio tiene un tamano de 2,6 GB y una licencia Apache 2.0. No consta informacion sobre el dataset de ajuste, los idiomas soportados ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card del derivado (el modelo base Qwen2.5-1.5B-Instruct declara 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M (0,92 GB, 338 tensores) y Q8_0 (1,53 GB, 338 tensores) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5. Sobre esa base se aplico un adaptador PEFT LoRA de rango 16 en float32, entrenado con retraccion sobre la variedad de Stiefel en doble precision (FP64), segun indica la model card. El autor lo etiqueta como "qlora" y "stiefel-manifold", lo que sugiere un ajuste con cuantizacion de bajo rango y una restriccion ortogonal sobre las matrices del adaptador, aunque no se detalla el procedimiento completo ni el hiperparametros de entrenamiento.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales sobre el ajuste. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. La model card menciona que el adaptador se entreno en un entorno "dual T4", lo que indica el uso de dos GPU NVIDIA T4 durante el ajuste, pero no se aportan mas datos sobre el proceso.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y matematicas de nivel medio, propias de un modelo de 1,5B parametros.
- Generacion de codigo en lenguajes habituales, con calidad limitada por el tamano del modelo.
- Soporte de tool calling y function calling heredado del modelo base (Qwen2.5-Instruct lo soporta; no se verifica en el derivado).
- Capacidad multilingue heredada del modelo base (Qwen2.5 cubre varios idiomas, aunque los idiomas concretos del derivado no estan documentados).
- Modo conversacional multi-turno.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional en CPU: el modelo esta disenado para nodos de CPU con poca RAM. En Q4_K_M ocupa 0,92 GB y genera a 12,86-16,07 tok/s en un Intel i3-8100 con 8 GB, lo que permite desplegar un chatbot local en equipos sin GPU.
- Prototipado rapido con Ollama: al estar empaquetado en GGUF y etiquetado para Ollama, se puede cargar con un comando y usar como backend de pruebas de prompts, agentes simples o evaluaciones de calidad antes de pasar a un modelo mayor.
- Generacion de texto en entornos con restricciones de memoria: en Q8_0 (1,53 GB) mantiene una calidad superior a Q4_K_M a costa de bajar a 9,31-10,15 tok/s, adecuado para tareas por lotes en servidores pequenos.
- Clasificacion y etiquetado de texto: con 1,5B parametros y contexto amplio heredado del base, puede usarse para tareas de extraccion de informacion, resumen o categorizacion en pipelines offline.
- Educacion e investigacion sobre ajuste geometrico: el modelo sirve como ejemplo reproducible de ajuste LoRA con retraccion de Stiefel y su posterior conversion a GGUF, util para estudiar tecnicas de regularizacion ortogonal.
- Asistente de codigo ligero en local: para autocompletado, explicacion de fragmentos o generacion de scripts sencillos en un portatil sin GPU dedicada.
- Demo de inferencia en contenedores: el reducido tamano del repo (2,6 GB) y los pesos GGUF facilitan su inclusion en imagenes Docker para demos o entornos de CI sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento documentada es la velocidad de inferencia en CPU (Intel i3-8100, 8 GB de RAM, via Ollama): 12,86-16,07 tok/s con Q4_K_M y 9,31-10,15 tok/s con Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso verificado, ya que el autor lo ejecuta en CPU. En GPU, Q4_K_M (0,92 GB de pesos) cabria en cualquier GPU con 2 GB o mas de VRAM; Q8_0 (1,53 GB) en GPU con 3 GB o mas, sumando overhead de contexto y runtime.
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es sobrada; el modelo esta pensado para CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos anos, y tambien en CPU sin GPU.
- Opciones de despliegue: Ollama (verificado por el autor), llama.cpp (formato GGUF nativo), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI para esta variante.
- Latencia y throughput estimados: 12,86-16,07 tok/s en Q4_K_M y 9,31-10,15 tok/s en Q8_0 sobre Intel i3-8100 con 8 GB de RAM. No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| EINSOF-II Qwen2.5-1.5B Stiefel (este) | No verificado (base 1,5B) | No disponible (base 32.768) | GGUF Q4_K_M / Q8_0 | Apache 2.0 | Ajuste LoRA con retraccion de Stiefel; orientado a CPU |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | safetensors, GGUF oficial | Apache 2.0 | Modelo base sin ajuste adicional |
| Llama 3.2 1B Instruct | 1,23B | 131.072 | safetensors, GGUF | Llama 3.2 Community License | Alternativa de tamano similar, contexto mayor |
| Gemma 2 2B Instruct | 2,6B | 8.192 | safetensors, GGUF | Gemma Terms of Use | Alternativa cercana en tamano, licencia no Apache |

La comparativa se basa en datos publicos de los modelos alternativos; no hay benchmarks del derivado EINSOF-II que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar de Qwen2.5-1.5B-Instruct, arrastra los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion: propio de un modelo de 1,5B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Limitaciones de contexto o idioma: no se documentan los idiomas soportados ni la longitud de contexto efectiva del derivado; el contexto heredado del base (32.768 tokens) no esta confirmado tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de la licencia del modelo base Qwen2.5, tambien Apache 2.0.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, sin verificacion externa; el recuento de parametros no esta verificado y no debe inferirse del tamano de pesos. No hay benchmarks publicados que respalden la calidad del ajuste frente al modelo base.
- El ajuste con retraccion de Stiefel en FP64 no esta documentado en detalle (dataset, hiperparametros, duracion), lo que dificulta reproducir o auditar el entrenamiento.
- Al ser un derivado experimental de un modelo pequeno, no se recomienda para tareas criticas sin evaluacion previa en el dominio concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-qwen2.5-1.5b-stiefel-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Adaptador referenciado en la model card: Polydim-Einsof/einsof2-qlora-dual-t4-adapter (no se proporciona URL directa en la informacion disponible)
