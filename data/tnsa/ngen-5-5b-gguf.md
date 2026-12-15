# TNSA/NGen-5-5B-GGUF

## Resumen

NGen-5 5B es un modelo de lenguaje de tipo transformer con backbone en bucle (looped transformer) desarrollado por TNSA (The Neural Systems Alliance). Se distribuye en formato GGUF (F16, Q8_0, Q5_K_M y Q4_K_M) y con soporte para Ollama, lo que facilita su despliegue en entornos locales. La arquitectura, denominada NGen5OW, combina 22 capas fisicas repetidas en dos bucles (44 capas logicas) con Grouped Query Attention (48 cabezas de consulta y 8 de clave/valor, head_dim=128) y una ventana de contexto declarada de 524K tokens.

La innovacion principal es Tri-Flux Attention (TFA), una ruta recurrente lateral de memoria constante O(1) inyectada en las capas [3, 7, 11, 15, 19, 21], que anade unos 453M de parametros. Ademas, el modelo incorpora embeddings residuales dedicados (`model.extra_embed_tokens`, unos 510M de parametros) que se integran en el flujo residual de entrada. El modelo esta orientado a generacion de texto conversacional en ingles e hindi, con licencia Apache 2.0.

El checkpoint GGUF ocupa aproximadamente 14,64 GB y el repositorio completo 32,1 GB. Los metadatos del Hub indican 7.318.809.600 parametros en los pesos completos, aunque la model card describe el modelo como de 4,17B de parametros; esta discrepancia no se aclara en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone en bucle (NGen5OW), 22 capas fisicas x 2 bucles (44 capas logicas), GQA (48Q / 8KV, head_dim=128) y Tri-Flux Attention (TFA) como ruta recurrente lateral |
| Parametros totales | 4,17B segun la model card; 7.318.809.600 segun los metadatos del Hub (discrepancia no aclarada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524K tokens |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (formato GGUF) |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponibles pesos originales para OpenArchX y PyTorch/Transformers) |

## Arquitectura y entrenamiento

NGen5OW es un transformer decoder-only con un backbone en bucle: 22 capas fisicas que se ejecutan dos veces, dando lugar a 44 capas logicas. La atencion usa Grouped Query Attention con 48 cabezas de consulta y 8 de clave/valor, con dimension de cabeza de 128. Sobre esa base se inyecta Tri-Flux Attention (TFA) en las capas 3, 7, 11, 15, 19 y 21: se trata de una ruta recurrente lateral de memoria constante O(1) que anade aproximadamente 453M de parametros y esta pensada para capturar dependencias de largo alcance sin el coste cuadratico de la atencion completa. Ademas, el modelo incorpora embeddings residuales dedicados (`model.extra_embed_tokens`, unos 510M de parametros) que se integran mediante una compuerta en el flujo residual de entrada.

La implementacion esta disponible en OpenArchX (`modeling_ngen5_ow.py`) y en PyTorch (`modeling_ngen5_ow_torch.py`), con integracion en Transformers mediante `trust_remote_code=True`. La model card menciona una fase de "Final" frente a un "Pre-Tune Checkpoint", con mejoras notables en perplejidad (Fable-5.1 Reasoning PPL de 288,462 a 9,268; WikiText-2 PPL de 57,396 a 29,852), lo que sugiere un ajuste posterior al entrenamiento base. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles e hindi.
- Razonamiento multi-paso con modo de pensamiento: los ejemplos de la model card muestran etiquetas think en las respuestas, indicando un modo de razonamiento explicito.
- Generacion de codigo: la model card incluye un ejemplo de funcion Python para encontrar el subcadena palindromica mas larga en O(n^2).
- Contexto largo de hasta 524K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidad de autoidentificacion y respuesta a preguntas sobre su propia arquitectura y procedencia (TNSA).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Soporte de agentes: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 524K tokens, manteniendo el hilo de la conversacion sin perder informacion previa en sesiones extensas.
- Procesamiento de documentos largos: con 524K tokens de contexto, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes tecnicos o expedientes que superen ampliamente el contexto de modelos estandar.
- Generacion de codigo asistida: la model card demuestra capacidad para resolver problemas algoritmicos en Python; puede integrarse en asistentes de programacion o revision de codigo en entornos de desarrollo.
- Razonamiento tecnico con modo de pensamiento: las etiquetas think permiten obtener trazas de razonamiento intermedio, utiles para depuracion de decisiones en tareas de analisis o resolucion de problemas.
- Despliegue local en entornos con recursos limitados: al distribuirse en GGUF (Q4_K_M, Q5_K_M, Q8_0, F16) y con soporte para Ollama, puede ejecutarse en estaciones de trabajo o servidores modestos sin GPU de gran memoria.
- Aplicaciones multilingues ingles-hindi: util para traduccion, atencion al cliente o generacion de contenido en mercados de habla hindi e inglesa.
- Prototipado e investigacion sobre arquitecturas en bucle: la implementacion abierta en OpenArchX y PyTorch permite estudiar el comportamiento de TFA y los embeddings residuales dedicados en tareas de investigacion.

## Benchmarks y rendimiento

| Benchmark | Pre-Tune Checkpoint | NGen-5 5B (Final) | Delta |
|---|---|---|---|
| ARC-Challenge (50Q Acc %) | 42,0 | 42,0 | +0,00 |
| Fable-5.1 Reasoning PPL (held-out, menor es mejor) | 288,462 | 9,268 | -279,19 |
| WikiText-2 PPL (menor es mejor) | 57,396 | 29,852 | -27,54 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de ARC-Challenge corresponden a una evaluacion de 50 preguntas, lo que limita la significacion estadistica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,64 GB para el checkpoint GGUF en F16; alrededor de 8-9 GB en Q5_K_M y 5-6 GB en Q4_K_M (estimaciones basadas en el tamano del checkpoint y el numero de parametros).
- GPU recomendadas: A100, H100 o L40S para inferencia a gran escala y contexto completo de 524K tokens; RTX 4090 (24 GB) puede ejecutar las cuantizaciones Q8_0 y Q5_K_M con comodidad.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y Q5_K_M (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); para F16 se recomienda al menos 16 GB (RTX 4080, RTX 4090).
- Opciones de despliegue: Ollama (soporte explicito en la model card), llama.cpp (formato GGUF), Transformers con `trust_remote_code=True`, y OpenArchX. Compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NGen-5 5B | 4,17B (model card) / 7,32B (metadatos Hub) | 524K | Apache 2.0 | GGUF, PyTorch, OpenArchX | Transformer en bucle con TFA; ingles e hindi |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community License | GGUF, safetensors | Modelo denso estandar, ampliamente soportado |
| Qwen2.5 3B | 3,1B | 32K (128K en variantes) | Apache 2.0 | GGUF, safetensors | Buen rendimiento multilingue y en codigo |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms of Use | GGUF, safetensors | Modelo denso de Google, contexto corto |

La comparativa se basa en datos publicos de los modelos alternativos; no se dispone de evaluaciones directas entre NGen-5 5B y estos modelos en la informacion proporcionada. La principal diferencia de NGen-5 5B es su contexto de 524K tokens y su arquitectura en bucle con TFA, frente a los transformers densos convencionales.

## Limitaciones y advertencias

- Discrepancia en el numero de parametros: la model card indica 4,17B y los metadatos del Hub 7.318.809.600; conviene verificar el tamano real antes de planificar recursos.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente en ingles e hindi, puede presentar sesgos culturales y linguisticos propios de esos datos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido plausible pero incorrecto; la model card no documenta tasas de alucinacion.
- Limitaciones de idioma: solo se declaran ingles e hindi; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el uso de `trust_remote_code=True` implica ejecutar codigo del autor, lo que requiere revision de seguridad en produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria. Los benchmarks publicados son escasos (solo ARC-Challenge con 50 preguntas y perplejidades), insuficientes para garantizar calidad en tareas complejas. El repositorio ocupa 32,1 GB, lo que puede dificultar su descarga y almacenamiento.
- El contexto de 524K tokens es una declaracion del autor; no se han publicado evaluaciones independientes de calidad en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/TNSA/NGen-5-5B-GGUF
- Repositorio GGUF: https://huggingface.co/TNSA/NGen-5-5B-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/TNSA/NGen-5-5B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
