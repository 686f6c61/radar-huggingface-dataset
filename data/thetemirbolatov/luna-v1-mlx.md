# thetemirbolatov/luna-v1-mlx

## Resumen

Luna v1 MLX (4-bit) es una version optimizada para Apple Silicon del modelo Luna v1, desarrollada por Muhammad Temirbulatov bajo el sello MIRAJE X. El repositorio publica unicamente los pesos cuantizados a 4 bits en formato MLX (safetensors), pensados para ejecutarse en chips de la serie M de Apple (M1 a M5) mediante la libreria MLX de Apple. La model card es extremadamente escueta y no aporta informacion sobre el proceso de entrenamiento ni sobre el modelo base original.

El tag `qwen2` en Hugging Face indica que la arquitectura subyacente es Qwen2, y el recuento real de parametros en safetensors es de 7.615.616.512 (aproximadamente 7,6 mil millones), lo que situa al modelo en la categoria de 7B-8B. Los tags `finance` y `russian` sugieren una especializacion en el dominio financiero y en el idioma ruso, aunque no se documenta el alcance real de dicha especializacion.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeno, cuantizado y orientado a inferencia local en hardware Apple, lo que puede interesar a desarrolladores que necesiten un modelo de dominio financiero en ruso ejecutable en un portatil sin GPU dedicada. No obstante, la ausencia de documentacion tecnica, benchmarks y licencia clara obliga a tratar cualquier uso en produccion con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2 (segun tag `qwen2`) |
| Parametros totales | 7.615.616.512 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (unica variante publicada en este repositorio) |
| Idiomas soportados | ruso (segun tag `russian`); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (`mlx`) |

## Arquitectura y entrenamiento

La unica informacion fiable sobre la arquitectura es el tag `qwen2`, que apunta a un transformer decoder-only con las caracteristicas habituales de la familia Qwen2 (atención con RoPE, normalizacion RMSNorm, activacion SwiGLU y sesgo en las proyecciones QKV). El recuento de parametros de 7,6 mil millones es coherente con un modelo de la clase 7B-8B, pero no se especifica si se trata de un fine-tuning del Qwen2 base, de un modelo entrenado desde cero o de una mezcla.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card solo indica que se trata de una "version optimizada" para chips Apple Silicon, lo que en la practica implica pesos convertidos y cuantizados a 4 bits para el runtime MLX, no necesariamente un reentrenamiento. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa.

## Capacidades

- Generacion de texto en ruso, presumiblemente orientada al dominio financiero segun los tags del repositorio.
- Razonamiento y respuesta a preguntas sobre tematica financiera (alcance no documentado).
- Inferencia local en Apple Silicon mediante MLX, con pesos ya cuantizados a 4 bits.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ruso; el resto no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Analisis de documentos financieros en ruso: el modelo puede resumir informes, estados contables o notas de prensa en ruso ejecutandose en un Mac con chip M-series, sin necesidad de GPU dedicada ni de enviar datos a la nube.
- Asistente local de consultas financieras: dado su tamano de 7,6B y su cuantizacion 4-bit, cabe en la memoria unificada de un MacBook, lo que permite desplegar un chatbot de dominio financiero en ruso con privacidad total de los datos.
- Prototipado rapido en entornos Apple: investigadores que trabajen en macOS pueden cargar el modelo con MLX para experimentar con tecnicas de prompting o evaluacion sin infraestructura adicional.
- Extraccion de entidades y clasificacion de texto financiero en ruso: tareas de procesamiento por lotes sobre corpus en ruso donde la latencia no es critica y el coste de infraestructura debe ser minimo.
- Generacion de borradores de informes o resumenes en ruso: util como primer paso en un pipeline editorial humano, siempre con revision posterior dada la falta de benchmarks.
- Educacion y experimentacion: servir de base para comparar el rendimiento de MLX frente a otros runtimes (llama.cpp, Ollama) en el mismo hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con 7,6B de parametros en 4 bits, el peso ronda los 3,8-4,5 GB; sumando overhead de contexto y runtime, se puede estimar un consumo de 5-7 GB de memoria unificada.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para Apple Silicon (M1 a M5) mediante MLX.
- Cabe en GPU consumer: si, en terminos de memoria cabria en GPUs con 8 GB o mas, pero los pesos publicados son MLX y no estan en formato GGUF ni safetensors estandar para CUDA.
- Opciones de despliegue: MLX (libreria nativa), con posible conversion a llama.cpp/Ollama si se generan pesos GGUF, aunque no se ofrece dicha variante en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Luna v1 MLX (4-bit) | 7,6B | no disponible | no disponible | solo pesos MLX 4-bit |
| Qwen2.5-7B-Instruct | 7,6B | 32K (tipico en la familia) | Apache 2.0 (familia Qwen2.5) | safetensors, GGUF, MLX |
| Mistral-7B-Instruct | 7,2B | 32K | Apache 2.0 | safetensors, GGUF, MLX |
| Llama 3.1 8B Instruct | 8,0B | 128K | Llama 3.1 Community License | safetensors, GGUF |

La comparativa es aproximada: los datos de los modelos alternativos corresponden a sus especificaciones publicas habituales, mientras que para Luna v1 no se dispone de contexto, licencia ni benchmarks verificables. La ventaja de Luna v1 seria su especializacion declarada en ruso y finanzas; la desventaja, la falta de documentacion y de variantes de despliegue fuera de MLX.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; en la practica, esto bloquea su adopcion en produccion sin contactar con el autor.
- Sin benchmarks ni evaluacion publicada: no hay evidencia cuantitativa de calidad en ruso, finanzas ni en tareas generales.
- Model card minima: no se documenta el dataset de entrenamiento, el modelo base exacto ni el proceso de cuantizacion, lo que impide auditar sesgos o riesgos.
- Riesgo de alucinacion: al ser un modelo de 7,6B en dominio financiero, es esperable que genere cifras o referencias incorrectas; requiere verificacion humana.
- Restriccion de plataforma: los pesos son MLX 4-bit, por lo que no se pueden cargar directamente en CUDA, vLLM o TGI sin conversion.
- Idiomas: solo se declara ruso; el rendimiento en castellano o ingles no esta documentado.
- Sesgos: no disponibles, pero al no conocer la composicion del dataset no se puede descartar sesgo en temas financieros o geopoliticos.
- Fecha de publicacion futura en los metadatos (2026-12-12): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thetemirbolatov/luna-v1-mlx
- Perfil del autor: https://huggingface.co/thetemirbolatov
- Libreria MLX: https://github.com/ml-explore/mlx
- Documentacion de MLX para modelos: https://github.com/ml-explore/mlx-examples
