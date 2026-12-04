# Supernovallc/Supernova-Atom-Developer

## Resumen

Supernova-Atom-Developer, tambien conocido como ATOM (Autonomous Trained Optimized Machine), es un modelo de lenguaje base de tipo decoder-only desarrollado por Supernova AI and Software Foundations. Se trata de un modelo experimental de 8,9 millones de parametros entrenado especificamente para modelar patrones de lenguajes de programacion y predecir el siguiente token en secuencias de codigo. Su reducido tamano lo situa en la categoria de modelos compactos de investigacion, no en la de asistentes de codigo listos para produccion.

El modelo emplea una arquitectura transformer decoder-only convencional con 6 capas, dimension oculta de 256, 8 cabezas de atencion y una ventana de contexto maxima de 512 tokens. Incorpora innovaciones propias de arquitecturas modernas como RoPE para codificacion posicional, RMSNorm, SwiGLU en la red feed-forward y embeddings de entrada/salida compartidos. El tokenizador es Byte-Level BPE con un vocabulario de 16.000 tokens.

Su relevancia es fundamentalmente academica y exploratoria: sirve para estudiar el comportamiento de modelos muy pequenos en tareas de modelado de codigo multilingue (13 lenguajes, incluyendo Rust, TypeScript, Python, SQL y Cypher). No ha recibido ajuste por instrucciones (SFT), por lo que no es un asistente conversacional ni sigue ordenes en lenguaje natural. Es un modelo base pensado para investigacion sobre next-token prediction en codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal |
| Parametros totales | 8.916.224 (8,916 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en FP16/PyTorch) |
| Idiomas soportados | no disponible (entrenado en codigo de 13 lenguajes de programacion; sin datos de lenguajes naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best_model.pt`) |
| Dimension oculta | 256 |
| Capas transformer | 6 |
| Cabezas de atencion | 8 (dimension por cabeza: 32) |
| Dimension intermedia | 704 |
| Vocabulario | 16.000 tokens (Byte-Level BPE) |
| Codificacion posicional | RoPE (Rotary Position Embeddings) |
| Normalizacion | RMSNorm |
| Feed-forward | SwiGLU |
| Embeddings | Entrada/salida compartidos (tied) |

## Arquitectura y entrenamiento

ATOM es un transformer decoder-only causal de 6 capas con atencion multi-cabeza causal, RMSNorm, SwiGLU y RoPE, siguiendo el diseno de los transformers modernos de tipo LLaMA pero a una escala muy reducida (8,9 M de parametros, dimension oculta 256, dimension intermedia 704). Los embeddings de entrada y salida estan compartidos, lo que reduce el recuento de parametros. El tokenizador es Byte-Level BPE con 16.000 tokens y tokens especiales definidos (PAD=0, UNK=1, BOS=2, EOS=3); se realizaron pruebas de decodificacion round-trip para preservar saltos de linea e indentacion del codigo.

El entrenamiento se realizo sobre codigo extraido del dataset `nampdn-ai/tiny-codes` (1.632.309 filas originales, de las que se extrajeron 1.183.440 muestras de bloques de codigo del campo `response`). El conjunto final quedo en 1.159.771 muestras de entrenamiento y 23.669 de validacion (split 98/2, semilla 42), con 314.399.436 tokens de entrenamiento y 6.404.566 de validacion. La configuracion de preentrenamiento fue: 19.000 pasos, batch efectivo 32 (microbatch 8, acumulacion de gradiente 4), longitud de secuencia 512, AdamW con weight decay 0,1, learning rate inicial 3e-4 con minimo 3e-5, 500 pasos de warmup, precision mixta FP16 y una unica NVIDIA T4. En total se procesaron 311.296.000 tokens. No se menciona RLHF, DPO ni SFT; es exclusivamente un modelo base preentrenado.

## Capacidades

- Generacion de texto autoregresivo orientado a codigo (next-token prediction sobre secuencias de codigo).
- Modelado de patrones sintacticos en 13 lenguajes: Rust, TypeScript, Python, JavaScript, Julia, Bash, C#, Ruby, Java, Go, C++, SQL y Cypher.
- Produccion de estructuras reconocibles: funciones, declaraciones, clausulas SQL, comentarios y patrones de codigo.
- Capacidad limitada de continuacion de codigo a partir de un prefijo (code completion experimental).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No sigue instrucciones en lenguaje natural de forma fiable (modelo base sin SFT).
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues de lenguaje natural: no disponibles.

## Casos de uso

- Investigacion sobre modelos de lenguaje compactos: util como banco de pruebas de bajo coste para estudiar dinamicas de entrenamiento (curvas de perdida, perplejidad) en transformers decoder-only de menos de 10 M de parametros.
- Estudio de next-token prediction sobre codigo: permite analizar como un modelo pequeno aprende distribuciones de tokens en distintos lenguajes de programacion y comparar entre categorias.
- Experimentos educativos sobre arquitecturas transformer: su configuracion (RoPE, RMSNorm, SwiGLU, embeddings tied) lo hace adecuado para demostraciones didacticas de como se construye y entrena un LLM desde cero.
- Analisis de representaciones multilingues de codigo: sirve para investigar si un modelo de 8,9 M de parametros es capaz de separar o mezclar patrones sintacticos entre lenguajes (el propio autor documenta mezcla de sintaxis entre lenguajes).
- Generacion de continuaciones de codigo para evaluacion cualitativa: util para estudiar fallos tipicos (repeticiones, logica inconsistente, SQL invalido) en modelos pequenos antes de escalar.
- Base para experimentos de fine-tuning: al ser un modelo base con licencia Apache 2.0 y pesos PyTorch, puede servir como punto de partida para investigar SFT o adaptaciones en dominios de codigo concretos.
- Prototipado de pipelines de extraccion y tokenizacion de codigo: el propio proceso de preprocesado (extraccion de bloques de codigo, tokenizador BPE con preservacion de indentacion) es reutilizable en otros proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion reportada es de validacion y generacion preliminar:

| Metrica | Resultado |
|---|---|
| Ventanas de validacion | 1.000 |
| Tokens evaluados | 512.000 |
| Mejor validation loss en entrenamiento | 1,5633 |
| Validation loss en evaluacion | 1,5691 |
| Perplejidad de evaluacion | 4,8023 |

Las observaciones de generacion inicial indican que el modelo produce estructuras de codigo reconocibles pero con fallos frecuentes: continuaciones irrelevantes respecto al prefijo, mezcla de sintaxis entre lenguajes, sentencias o variables duplicadas, operaciones incorrectas y SQL con joins invalidos o aliases duplicados. El autor indica explicitamente que no son benchmarks por lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (8,9 M de parametros, ~18 MB de pesos) mas overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio entrenamiento se realizo en una NVIDIA T4. Funciona en RTX 3060, RTX 4090, A100, H100, etc.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: al publicarse como pesos PyTorch (`best_model.pt`) con `modeling_atom.py` y `config.json`, el despliegue se realiza cargando el modelo con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados para este modelo. A continuacion se comparan caracteristicas estructurales con alternativas de escala similar o proposito analogo, usando unicamente datos conocidos:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Supernova-Atom-Developer | 8,9 M | 512 | Apache 2.0 | Codigo multilingue, base |
| Modelos tipo TinyStories / nanoGPT | ~1-15 M | variable | variable | Investigacion educativa, texto |
| CodeGen-small | 350 M | 2.048 | Apache 2.0 | Generacion de codigo |
| StarCoder2-3B | 3.000 M | 16.384 | BigCode OpenRAIL-M | Codigo multilingue |

ATOM es entre uno y tres ordenes de magnitud menor que los asistentes de codigo habituales, por lo que no es directamente comparable en calidad de generacion. Su interes es de investigacion a muy pequena escala.

## Limitaciones y advertencias

- Modelo base sin SFT: no sigue instrucciones en lenguaje natural ni funciona como asistente conversacional.
- La sintaxis reconocible no garantiza logica correcta; el codigo generado puede contener errores de sintaxis y no ser ejecutable.
- El SQL generado puede fallar al ejecutarse (joins invalidos, aliases duplicados, sentencias incompletas).
- Puede mezclar patrones de distintos lenguajes de programacion en una misma continuacion.
- Puede producir continuaciones irrelevantes, repetitivas o con sentencias y variables duplicadas.
- Contexto muy limitado (512 tokens), insuficiente para ficheros de codigo reales de tamano medio.
- No hay informacion sobre sesgos, composicion demografica del dataset ni evaluaciones de seguridad; el dataset de origen (`tiny-codes`) puede contener codigo de calidad variable.
- Riesgo de alucinacion alto en terminos de codigo plausible pero incorrecto.
- No debe usarse en produccion sin revision y pruebas humanas; el propio autor lo desaconseja explicitamente.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo no es apto para tareas de produccion por sus limitaciones tecnicas.
- Idiomas naturales soportados: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernovallc/Supernova-Atom-Developer
- Dataset de entrenamiento: https://huggingface.co/datasets/nampdn-ai/tiny-codes
