# ukrzen/MamayLM-Gemma-3-12B-IT-v2.0-mlx-4bit

## Resumen

MamayLM-Gemma-3-12B-IT-v2.0-mlx-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo INSAIT-Institute/MamayLM-Gemma-3-12B-IT-v2.0, un ajuste fino instruccional en ucraniano desarrollado por el INSAIT Institute (Sofía, Bulgaria) sobre la base de Google Gemma 3. El repositorio lo publica el usuario ukrzen y su único propósito es ofrecer una versión ligera y ejecutable en Apple Silicon mediante la librería `mlx-lm`, sin reentrenamiento ni modificaciones en los pesos más allá de la cuantización.

El modelo resuelve el problema de desplegar un modelo de 12B parámetros en hardware de consumo con memoria unificada: los pesos originales en precisión completa se reducen a 6,2 GB en disco y unos 7,8 GB de memoria en ejecución, con un rendimiento medido de aproximadamente 33 tokens por segundo en un Apple M5 Pro con 64 GB de RAM. Está orientado a generación de texto conversacional en ucraniano e inglés, con especial atención a la calidad lingüística del ucraniano (traducción EN↔UK, corrección de rusismos y calcos, registro formal).

La relevancia actual del modelo radica en dos factores: por un lado, la escasez de modelos abiertos con competencia real en ucraniano, un idioma con poca representación en los grandes modelos multilingües; por otro, la posibilidad de ejecutarlo localmente en un portátil Mac sin GPU dedicada. La contrapartida es que se trata de una conversión comunitaria con cero descargas y sin benchmarks propios publicados, por lo que su evaluación debe apoyarse en las métricas del modelo original de INSAIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), cuantizado a 4 bits en formato MLX |
| Parametros totales | 11.766.034.176 (11,77B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Gemma 3 12B) |
| Tipos de cuantizacion | 4 bits afín, group size 64, ≈4,5 bits por peso |
| Idiomas soportados | Ucraniano (uk), inglés (en) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors en formato MLX (librería `mlx-lm`) |
| Tamano en disco | 6,2 GB (repo de 6,7 GB) |
| Memoria en ejecucion | ≈7,8 GB |
| Modalidad | Solo texto (el codificador de visión del original no está incluido) |
| Version de mlx-lm usada | 0.32.2 |
| Revision de pesos origen | 3cb0201 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 12B, un transformer decoder-only denso de Google con atención multi-cabeza y las innovaciones propias de la familia Gemma 3. Sobre esa base, INSAIT realizó un ajuste fino instruccional (IT) orientado al ucraniano, del cual no se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El repositorio de ukrzen no aporta información adicional sobre el entrenamiento: se limita a documentar el proceso de conversión.

La innovación técnica de esta ficha concreta es la cuantización: pesos convertidos a 4 bits con cuantización afín y group size 64 (≈4,5 bits efectivos por peso), realizados directamente desde los pesos originales de INSAIT con `mlx-lm` 0.32.2. El autor documenta un experimento de decodificación especulativa usando el modelo de 4B como draft, que no aportó mejora porque el draft es demasiado grande en relación con el modelo de 12B; aun así, la model card incluye el comando para activarla con `--num-draft-tokens 4`. No se realizó ningún ajuste fino adicional ni modificación de los pesos más allá de la cuantización.

## Capacidades

- Generación de texto conversacional multi-turno en ucraniano e inglés.
- Traducción bidireccional EN↔UK con atención a la naturalidad y al registro.
- Corrección de rusismos y calcos léxicos en textos ucranianos, capacidad verificada en pruebas puntuales del autor.
- Redacción de textos formales (cartas formales) y reescritura de tono.
- Resumen de documentos y explicación de conceptos en lenguaje sencillo.
- Razonamiento y conocimiento general heredados de Gemma 3 12B (no evaluados específicamente en esta conversión).
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta conversión MLX.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multimodales: no disponibles (el codificador de visión del modelo original fue eliminado en esta conversión).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistencia lingüística en ucraniano para redacción administrativa: el modelo puede redactar cartas formales y documentos oficiales en ucraniano, una tarea en la que las pruebas del autor verificaron ausencia de letras exclusivas del ruso, un error frecuente en modelos multilingües genéricos.
- Corrección y normalización de textos ucranianos: limpieza de rusismos y calcos en corpus heredados de la época soviética o en traducciones automáticas, aprovechando el ajuste fino específico de INSAIT sobre este idioma.
- Traducción EN↔UK en local: para equipos que manejan documentación sensible y no pueden enviar texto a APIs en la nube, el modelo corre íntegramente en un Mac con 64 GB de memoria unificada a unos 33 tok/s.
- Atención al cliente en ucraniano: despliegue de un chatbot multi-turno en una máquina local o en un servidor Mac mini, con la ventana de contexto de Gemma 3 12B como límite práctico para conversaciones con historial extenso.
- Resumen de documentos para investigación: síntesis de artículos y notas en ucraniano o inglés en un flujo de trabajo de escritorio, sin dependencia de servicios externos ni coste por token.
- Prototipado y evaluación de aplicaciones MLX: servir como banco de pruebas para pipelines `mlx-lm` (generación, servidor HTTP con `mlx_lm.server`, decodificación especulativa) antes de escalar a modelos mayores o a infraestructura con GPU.
- Procesamiento por lotes en portátiles: generación de contenido editorial o respuestas de formularios en grandes volúmenes durante la noche, aprovechando el bajo consumo de un SoC Apple frente a una GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversión cuantizada. El autor solo documenta métricas de rendimiento de inferencia:

| Metrica | Valor | Hardware |
|---|---|---|
| Velocidad de generacion | ≈33 tok/s | Apple M5 Pro, 64 GB |
| Memoria en ejecucion | ≈7,8 GB | Apple Silicon |
| Tamano en disco | 6,2 GB | — |
| Pruebas cualitativas | 7 tareas en ucraniano sin letras exclusivas del ruso | — |

Las siete tareas cualitativas (traducción EN↔UK, corrección de rusismos y calcos, carta formal, resumen, explicación y reescritura de tono) son comprobaciones puntuales, no un benchmark. Para evaluaciones del modelo original, el autor remite a las páginas de MamayLM de INSAIT.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ≈7,8 GB en ejecución para la cuantización 4-bit MLX.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4, M5) con al menos 16 GB de memoria unificada; el autor lo midió en un M5 Pro de 64 GB.
- GPU NVIDIA: no es el objetivo de esta conversión; para CUDA habría que usar la versión GGUF o los pesos originales de INSAIT con vLLM o TGI.
- Cabe en GPU de consumo: en Apple Silicon sí; en NVIDIA consumer requeriría una conversión GGUF con llama.cpp u Ollama, no disponible en este repositorio.
- Opciones de despliegue: `mlx_lm.generate` para CLI, `mlx_lm.server` para servidor HTTP compatible con OpenAI, y decodificación especulativa con el modelo de 4B como draft (aunque el autor reporta que no mejora el throughput en este tamaño).
- Latencia y throughput: ≈33 tok/s medidos en M5 Pro; el tiempo hasta el primer token no se documenta.
- Almacenamiento: 6,2 GB de pesos más el espacio de la caché de MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MamayLM-Gemma-3-12B-IT-v2.0-mlx-4bit | 11,77B | No disponible | uk, en | Gemma Terms of Use | MLX 4-bit | Solo texto, ≈7,8 GB RAM, ≈33 tok/s en M5 Pro |
| INSAIT-Institute/MamayLM-Gemma-3-12B-IT-v2.0 (original) | 11,77B | No disponible | uk, en | Gemma Terms of Use | safetensors BF16 | Incluye visión; requiere mucha más memoria |
| MamayLM-Gemma-3-4B-IT-v1.0-mlx-4bit (draft) | ≈4B | No disponible | uk, en | Gemma Terms of Use | MLX 4-bit | Usado como draft; menor calidad, mayor velocidad |
| Gemma 3 12B IT (Google) | 11,77B | No disponible | Multilingüe | Gemma Terms of Use | safetensors, GGUF | Base del modelo; menor especialización en ucraniano |

La comparación con alternativas fuera de la familia no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: el codificador de visión del modelo original ha sido eliminado, por lo que no puede procesar imágenes.
- Conversión comunitaria: cero descargas y cero likes en el momento de la consulta; no hay validación independiente de la calidad de la cuantización.
- Sin benchmarks: no se han publicado métricas estándar (MMLU, GSM8K, etc.) para esta conversión; las pruebas del autor son cualitativas y de alcance limitado.
- Idiomas restringidos a ucraniano e inglés: el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior al de Gemma 3 sin ajustar.
- Riesgo de alucinación: inherente a los modelos de 12B, especialmente en tareas de conocimiento factual y en dominios especializados.
- Sesgos: no documentados en la información disponible; el ajuste fino en ucraniano puede introducir sesgos culturales o políticos propios del corpus de entrenamiento de INSAIT.
- Licencia Gemma Terms of Use: permite uso comercial con restricciones y obliga a cumplir la Gemma Prohibited Use Policy; es necesario revisar ambas antes de desplegar en producción.
- Dependencia de Apple Silicon: el formato MLX no es portable a CUDA ni a CPU x86 sin reconversión.
- Decodificación especulativa con el draft de 4B: el autor reporta que no mejora el rendimiento en este tamaño, así que la ganancia esperada es nula.
- Contexto: la longitud de contexto no se especifica en el repositorio; debe consultarse la model card del modelo original de INSAIT.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ukrzen/MamayLM-Gemma-3-12B-IT-v2.0-mlx-4bit
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-12B-IT-v2.0
- Páginas de MamayLM (INSAIT): https://models.mamay.ai/
- INSAIT Institute: https://insait.ai
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Modelo draft de 4B: https://huggingface.co/ukrzen/MamayLM-Gemma-3-4B-IT-v1.0-mlx-4bit
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
