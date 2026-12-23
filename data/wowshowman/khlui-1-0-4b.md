# wowshowman/Khlui-1.0-4B

## Resumen

Khlui-1.0-4B (ขลุ่ย-1.0-4B) es un modelo multimodal de 4,3B parámetros ajustado para tailandés e inglés, desarrollado por el usuario wowshowman del ecosistema de Hugging Face y construido mediante el método Forged In Tokens (FIT) sobre el modelo base Qwen3.5-4B. Gestiona texto, imágenes y llamadas nativas a herramientas (tool calling), con razonamiento opcional mediante etiquetas think.

El modelo nace para resolver un problema concreto: los modelos multilingües genéricos de nueva generación rinden razonablemente en inglés pero muestran debilidades específicas en tailandés, como la lectura contextual, el reconocimiento de agrupaciones consonánticas iniciales y la fuga de caracteres CJK en respuestas tailandesas. Khlui se ha ajustado con SFT y DPO para corregir estos comportamientos sin sacrificar la base multimodal ni la capacidad de llamadas a herramientas.

Su relevancia actual radica en que ofrece un modelo pequeño (4,3B), con licencia Apache 2.0 y diseños GGUF para Ollama, lo que permite desplegarlo en hardware consumer y en entornos con requisitos de privacidad locales, algo especialmente valorado en aplicaciones tailandesas de atención al cliente, OCR de recibos o asistentes con herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivado de Qwen3.5-4B, con proyector de visión) |
| Parametros totales | 4,3B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,82 GB) y Q8_0 (4,61 GB); BF16 |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Tamano del repositorio | 50,9 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Descargas | 2.671 |
| Libreria | transformers |

## Arquitectura y entrenamiento

Khlui-1.0-4B parte del modelo Qwen3.5-4B, un transformer multimodal que admite entrada de imagen y texto y que se ha ajustado mediante el método Forged In Tokens (FIT). El modelo conserva el proyector de visión del modelo base, distribuido por separado del bloque de pesos principales, y soporta llamadas nativas a funciones. Admite también razonamiento opcional mediante etiquetas think, técnica similar a la de los modelos con "modo pensamiento" de la familia Qwen.

El ajuste combina SFT y DPO. Los datos específicos de entrenamiento (número de tokens, composición del dataset, hiperparámetros) no están detallados en la información disponible. La model card destaca que el ajuste se orientó a mejorar el tailandés en lectura, seguimiento de instrucciones, reconocimiento de clústeres consonánticos iniciales y OCR de recibos, además de reducir la fuga de caracteres CJK en respuestas tailandesas: Khlui alcanza 0 respuestas con fuga frente a 19 del modelo base en el IFEval tailandés.

## Capacidades

- Generación de texto en tailandés e inglés con soporte multilingüe limitado a estos dos idiomas.
- Comprensión de imágenes (image-text-to-text), con rendimiento destacado en OCR de recibos en tailandés (14/16 en la evaluación del autor, frente a 15/16 del modelo base).
- Llamadas a herramientas y funciones nativas (tool calling / function calling), con resultados de 29/32 en la evaluación combinada de tool calling y JSON estricto.
- Razonamiento opcional en modo pensamiento (etiquetas think), herencia del modelo base.
- Matemáticas en inglés (21/24 en el conjunto evaluado por el autor) y aritmética en tailandés (80,2% en GSM8K-TH).
- Seguimiento de instrucciones complejas en tailandés, evaluado con IFEval-TH (73,0% de precisión por prompt y 78,8% por instrucción).
- Razonamiento multi-paso implícito gracias al modelo base Qwen3.5; no se documenta soporte explícito de agentes con planificación.

## Casos de uso

- Atención al cliente en tailandés: el modelo gestiona conversaciones multi-turno en tailandés con la capacidad de invocar herramientas (consulta de pedidos, estado de envíos) mediante el parser nativo de herramientas, y puede desplegarse en local vía Ollama para entornos con privacidad exigente.
- OCR y extracción de datos de recibos: la capacidad multimodal permite procesar imágenes de recibos tailandeses y devolver campos estructurados en JSON, algo directamente evaluado por el autor (14/16).
- Rellenado de formularios y validación de texto tailandés: el buen rendimiento en reconocimiento de clústeres consonánticos iniciales (83,3%) lo hace útil en procesos de limpieza, normalización o detección de errores tipográficos en textos tailandeses.
- Tutoría escolar y preparación de exámenes en tailandés: el rendimiento en ThaiExam (55,97%) lo sitúa como una herramienta razonable para explicar conceptos y responder preguntas de nivel escolar y de admisión universitaria en tailandés.
- Asistentes de mensajería con razonamiento: mediante el modo pensamiento (etiquetas think) y la generación en tailandés sin fugas de CJK, es adecuado para chats que requieren explicaciones razonadas, como ayuda con matemáticas o tareas escolares.
- Integración en pipelines de CI/CD con tool calling: la combinación de tool calling y salida JSON estricta (29/32) permite integrar el modelo como capa de parsing y decisión en agentes internos que consulten APIs.
- Generación de contenido localizado en tailandés: su tamaño permite ejecutarlo en una GPU consumer y generar borradores o respuestas rápidas sin dependencias de la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (verificados: no):

| Benchmark | Khlui-1.0-4B | Qwen3.5-4B (base) | Typhoon 2.5 Qwen3 4B | Pathumma 3.0 8B Think | OpenThaiGPT 1.5 7B | OpenThai Chinda v1.0 4B |
|---|---:|---:|---:|---:|---:|---:|
| Belebele Thai (718) | 84,54% | 79,11% | 80,08% | 78,27% | 76,74% | 71,03% |
| ThaiExam (452) | 55,97% | 55,09% | 52,65% | 53,54% | 51,55% | 40,49% |
| Thai IFEval Prompt | 73,0% | 73,0% | 68,8% | 43,3% | 54,9% | 42,8% |
| Thai IFEval Instrucción | 78,8% | 78,8% | 72,9% | 51,0% | 62,7% | 50,7% |
| Fugas CJK en IFEval ↓ | 0 | 19 | 0 | 0 | 3 | 3 |
| Clústeres Thai (FIT, 24) | 83,3% | 50,0% | 45,8% | 54,2% | 58,3% | 0,0% |
| GSM8K-TH (subconj. 96) | 80,2% | 79,2% | 88,5% | 76,0% | 72,9% | 45,8% |
| Tool calling (24) | 22/24 | 22/24 | 23/24 | 23/24 | 22/24 | 22/24 |
| JSON estricto (8) | 7/8 | 7/8 | 7/8 | 0/8 | 8/8 | 7/8 |
| Combinado tool+JSON (32) | 29/32 | 29/32 | 30/32 | 23/32 | 30/32 | 29/32 |

Otras métricas del autor: OCR de recibos tailandeses 14/16 (base 15/16), matemáticas en inglés 21/24 (base 20/24), chrF++ inglés→tailandés 44,17 (base 49,22) y tailandés→inglés 63,31 (base 62,25). En chat tailandés con comparación por pares, Khlui obtuvo 4 victorias, 5 derrotas y 3 empates frente al modelo base.

## Requisitos de hardware

- VRAM estimada: alrededor de 8-9 GB en BF16 para pesos; aproximadamente 2,8 GB en Q4_K_M y 4,6 GB en Q8_0 para GGUF.
- GPU recomendadas: RTX 3060 12 GB / RTX 4070 o superiores para cuantizaciones GGUF; A100 o H100 para inferencia en BF16 con mayor batch y throughput.
- Consumer GPU: sí, cabe cómodamente en cualquier GPU con 8 GB o más usando las cuantizaciones GGUF Q4_K_M (2,82 GB) y Q8_0 (4,61 GB).
- Opciones de despliegue: Ollama (build Q4_K_M y Q8_0 publicadas en el repositorio), transformers (BF16), llama.cpp por compatibilidad GGUF y vLLM (no documentado oficialmente, pero el formato safetensors y la arquitectura compatible con transformers lo permiten).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: la model card distribuye el proyector de visión de forma separada; para inferencia multimodal hay que cargarlo aparte del bloque de pesos principal.

## Comparativa con modelos similares

| Modelo | Params | Belebele Thai | ThaiExam | Clústeres Thai (FIT) | Tool calling | Visión | Licencia |
|---|---:|---:|---:|---:|---:|---|---|
| Khlui-1.0-4B | 4,3B | 84,54% | 55,97% | 83,3% | 29/32 combinado | Sí | Apache 2.0 |
| Qwen3.5-4B (base) | 4,3B | 79,11% | 55,09% | 50,0% | 29/32 combinado | Sí | Apache 2.0 |
| Typhoon 2.5 Qwen3 4B | 4B | 80,08% | 52,65% | 45,8% | 30/32 combinado | No | Apache 2.0 |
| Pathumma 3.0 8B Think | 8B | 78,27% | 53,54% | 54,2% | 23/32 combinado | No | Apache 2.0 |
| OpenThaiGPT 1.5 7B | 7B | 76,74% | 51,55% | 58,3% | 30/32 combinado | No | Apache 2.0 |

Khlui es el único de la comparativa (junto con su base Qwen3.5-4B) que combina visión y tool calling con tamaño de 4,3B. Su ventaja principal frente a Typhoon 2.5 y a los modelos tailandeses de mayor tamaño es el rendimiento en clústeres consonánticos y lectura contextual; su desventaja principal es la aritmética tailandesa (80,2% frente al 88,5% de Typhoon 2.5 4B). Los datos de licencias de los comparadores no están detallados en la información disponible más allá de que se cita su nombre de licencia estándar Apache 2.0; conviene verificarla en cada caso.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como modelo ajustado a partir de Qwen3.5-4B, hereda los sesgos del corpus base.
- Riesgo de alucinación: no hay evaluaciones de alucinación en la información disponible; el tamaño de 4,3B y el ajuste específico en tailandés no eliminan este riesgo, especialmente en contextos especializados.
- Limitaciones de idioma: el modelo solo declara soporte para tailandés e inglés; no hay garantías de rendimiento en otros idiomas, y el autor documenta que se han corregido fugas de caracteres CJK pero no se han evaluado otros alfabetos.
- Longitud de contexto: no disponible en la información proporcionada; no asumir la ventana del modelo base sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-4B por si aplicasen condiciones adicionales.
- Caveats para producción: el proyector de visión está distribuido como recurso separado; la model card no detalla el proceso de fusión ni la versión exacta del código de transformers requerida. La inferencia multimodal en GGUF/Ollama requiere la configuración local documentada por el autor.
- Datos de benchmarks: todos los resultados son declarados por el autor y no han sido verificados de forma independiente; las comparaciones con modelos de terceros pueden no ser homogéneas en metodología de evaluación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wowshowman/Khlui-1.0-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset ThaiExam: https://huggingface.co/datasets/typhoon-ai/thai_exam
- Dataset IFEval-TH: https://huggingface.co/datasets/typhoon-ai/ifeval-th
- Dataset GSM8K-Thai: https://huggingface.co/datasets/VISAI-AI/gsm8k-thai
- Ejecución en Ollama: `ollama run hf.co/wowshowman/Khlui-1.0-4B:Q4_K_M`
- Paper o blog adicionales: no disponibles en la información proporcionada.
