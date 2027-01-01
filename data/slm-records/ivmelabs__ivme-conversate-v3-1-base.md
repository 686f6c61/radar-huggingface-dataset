# SLM-Records/IvmeLabs__Ivme-Conversate-v3.1-Base

## Resumen

İvme-Conversate-v3.1-Base es un modelo de lenguaje de 24.956.480 parámetros (aproximadamente 25M) desarrollado por IvmeLabs y publicado bajo el perfil SLM-Records en Hugging Face. Se trata de un transformer denso de solo decodificador, con 16 capas, dimensión oculta de 320 y una ventana de contexto de 1024 tokens. No es un modelo conversacional ni ajustado por instrucciones: es una base de autocompletado entrenada mediante preentrenamiento continuado.

El modelo parte de İvme-Conversate-v3-Base. El problema que aborda es que v3 presentaba buena gramática pero escaso conocimiento factual. La solución adoptada en v3.1 no fue un cambio arquitectónico, sino más datos: 31,4B tokens adicionales en algo más de una época, con una mezcla fuertemente educativa y matemática.

Es relevante ahora por su carácter experimental y educativo: el autor lo documenta como exercicio de escalado y currículo de datos en el régimen de 25M parámetros, incorporando mecanismos como Exclusive Self-Attention (XSA), QK-Norm, SwiGLU, RoPE y un tokenizador BPE con dígitos atómicos. La licencia Apache 2.0 permite su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo decodificador, denso (16 capas) |
| Parametros totales | 24.956.480 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible en la informacion (pesos en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension oculta | 320 |
| Dimension FFN | 864 (SwiGLU) |
| Cabezas de atencion | 8, atencion completa (sin GQA), head_dim 40 |
| Variante de atencion | QK-Norm + XSA (Exclusive Self-Attention, arXiv:2603.09078) |
| Codificacion posicional | RoPE (theta = 10.000) |
| Normalizacion | RMSNorm (pre-norm) |
| Embeddings | Compartidos entre entrada y salida |
| Sesgos | Ninguno |
| Vocabulario | 16.000 (BPE propio con digitos atomicos) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo usa una arquitectura transformer densa de solo decodificador, identica en estructura a la de v3. Destaca el uso de XSA (Exclusive Self-Attention), un mecanismo de atencion en el que cada token atiende a sus vecinos en lugar de a si mismo, de modo que el computo se dedica a relaciones entre tokens. QK-Norm estabiliza las matrices de consulta y clave durante entrenamientos prolongados. La FFN es SwiGLU con dimension 864: se rellenó desde 853 para aprovechar mejor las GEMM, sin necesidad de reentrenamiento. Las une ruedas de atención usan 8 cabezas con head_dim 40, un valor poco convencional que reduce la eficiencia en GPU; no hay GQA.

El entrenamiento es de preentrenamiento continuado (continued pretraining) sobre el checkpoint de v3, sin fase de instruccion ni RLHF/DPO documentada. La mezcla contempla 31,4B tokens en poco más de una época, con estos pesos: finemath (finemath-3plus) al 32,5%, smollm-corpus (cosmopedia-v2) al 29,7% y fineweb-edu (score ≥ 3,5) al 14,0%. La model card cita además HuggingFaceFW/finewiki, open-web-math/open-web-math y SimpleStories/SimpleStories entre los datasets declarados, pero no detalla sus porcentajes. El tokenizador BPE con digitos atomicos asigna un token a cada digito, lo que facilita el razonamiento aritmetico aunque el autor advierte que no basta por si solo. El autor declara que una variante "v3.2" sacrificó rendimiento en los benchmarks que le interesaban para mejorar BLiMP y que descartó en favor de v3.1.

## Capacidades

- Generación completando autocompletado de texto: el modelo no tiene entrenamiento de instrucciones y no responde preguntas directamente; funciona si se reformula el texto como una frase a completar (por ejemplo, "The capital of France is").
- Conocimiento factual limitado pero mayor que el de v3: el autor señala que tras el preentrenamiento continuado el modelo se aferra más a sus hechos y entra menos en bucles que v3.
- Razonamiento aritmetico basico: incorpora un tokenizador con dígitos atomicos y datos matematicos, aunque el autor afirma que el modelo no es fuerte en matemáticas.
- Generacion en inglés unicamente.
- No soporta tool calling ni function calling (sin entrenamiento de instrucciones).
- No soporta agentes ni razonamiento multistep complejo; el autor lo descarta para uso real en produccion.
- No dispone de vision, audio, modo pensamiento ni etiquetas think.

## Casos de uso

- Educacion demos de arquitectura: el modelo sirve como caso practico para estudiar XSA, QK-Norm, RoPE y tokenizador con digitos atomicos en un transformer de 25M parámetros.
- Experimentos de preentrenamiento continuado: parte de un checkpoint base con licencia Apache 2.0 y se puede usar como punto de partida para probar mezclas de datos y comparar perplejidad.
- Proyectos de investigación sobre escalado en regimen muy pequeno (sub-30M): referencia para medir cuánto afecta la cantidad y calidad de datos frente a cambios de arquitectura.
- Autocompletado de texto de dominio acotado: tareas de completar fragmentos educativos cortos (1024 tokens de contexto) en patrones de texto similares a los del entrenamiento.
- Evaluacion de benchmarks con lm-eval-harness: el autor publica cifras de ARC, HellaSwag, PIQA, ArithMark-3 y BLiMP, útiles como comparativa reproducible al ejecutar el modelo localmente.
- Base para experimentos de micro-ajuste sobre texto en inglés: al ser una base densa y pequena, permite iterar rápido y con pocos recursos durante pruebas de ajuste.
- Demo desplegada en un portatil o CPU para mostrar inferencia de un modelo funcional en condiciones minimas de hardware.

## Benchmarks y rendimiento

Todos los resultados publicados fueron obtenidos con lm-eval-harness y medidos por el autor en el mismo entorno de entrenamiento de v3 y v3.1.

| Benchmark | v3 | v3.1 | Direccion |
|---|---|---|---|
| ARC-Easy | 39,02 | 40,15 | Sube |
| ARC-Challenge | 24,32 | 25,00 | Sube |
| HellaSwag | 28,90 | 29,52 | Sube |
| PIQA | 57,67 | 59,25 | Sube |
| ArithMark-3 | 35,20 | 37,20 | Sube |
| BLiMP (macro de 67 tareas) | 78,49 | 75,09 | Baja |

| Benchmark | v3 | v3.1 |
|---|---|---|
| Perplejidad WikiText-2 por palabra (↓) | 57,90 | 55,35 |
| Perplejidad WikiText-2 por byte (↓) | 2,1362 | 2,1182 |

El deterioro de BLiMP (3,4 puntos) es real y reconocido por el autor, que indica que una variante v3.2 entrenada para corregirlo bajaba los benchmarks que consideraba prioritarios (cita "II de 11,72") y por eso se publicó v3.1. No hay benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 24,956M parámetros en safetensors (repo de 0,1 GB), el modelo cabe con holgura en cualquier GPU de consumo, y previsiblemente incluso en CPU.
- GPU recomendadas: el propio autor advierte que head_dim 40 reduce la eficiencia en GPU, por lo que el modelo es menos óptimo que otros de su tamano en aceleradores. Toda GPU NVIDIA con al menos 4 GB de VRAM es suficiente en la practica.
- Cabe en GPU de consumo (GTX/RTX), en iGPU y en CPU.
- Opciones de despliegue: transformers como libreria principal (library_name: transformers), con código personalizado (custom_code) que requiere confiar en el código remoto del repo. Soportes como llama.cpp, Ollama, vLLM o TGI no se mencionan en la informacion; hasta no existir conversion a GGUF u otros formatos, no está verificada su compatibilidad.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| İvme-Conversate-v3.1-Base | 24.956.480 | 1024 | safetensors | Apache 2.0 | Base preentrenada, sin instrucciones; cifras arriba son las del autor |
| İvme-Conversate-v3-Base | No disponible (inferior a v3.1) | 1024 | safetensors | No disponible en la informacion | Version anterior; mejor BLiMP, peor perplejidad y benchmarks de conocimiento |
| Otros modelos de ~25M (p. ej., modelos de la familia SmolLM o modelos minimos similares) | No disponible en la informacion vivida no aportada | No disponible | No disponible | No disponible | No hay datos comparativos publicados en la informacion proporcionada |

No se dispone de resultados de benchmarks de terceros comparables en la información所提供的 para equiparar con SmolLM2-135M, TinyStories o Pythia-70M.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor, pero el entrenamiento con fineweb-edu, finemath, cosmopedia y finewiki hereda sesgos de datos web filtrados.
- Riesgo de alucinacion: alto en formato instructivo; el modelo es autocompletado, no un sistema问答, y puede generar continuaciones plausibles pero falsas.
- Limitaciones de contexto: ventana de solo 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Idioma: solo inglés; no hay soporte multilingue.
- Gramática: BLiMP cayó 3,4 puntos respecto a v3 (de 78,49 a 75,09), por lo que la calidad gramatical no es comparable a versiones anteriores.
- Capacidades: sin entrenamiento de instrucciones, sin tool calling, incapaz de tareas multistep complejas en produccion; el propio autor lo desaconseja para uso real.
- Licencia Apache 2.0: permite uso comercial y modificaciones, siempre que se cumpla con sus condiciones de atribucion y notificacion.
- Requisito tecnico: al tener código personalizado (custom_code), transformers exige confiar en código remoto del repositorio; revisar antes de ejecutar en entornos cerrados.
- Uso en produccion: no recomendado por el propio autor; debe tratarse como una pieza educativa o de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/IvmeLabs__Ivme-Conversate-v3.1-Base
- Modelo en Hugging Face (autor original): https://huggingface.co/IvmeLabs/Ivme-Conversate-v3-Base
- Logo de Conversate-v3.1: https://cdn.ereneksi.com/kia91k.apng
- Paper de XSA (Exclusive Self-Attention): arXiv:2603.09078 (referenciado en los tags del modelo)
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset finewiki: https://huggingface.co/datasets/HuggingFaceFW/finewiki
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset open-web-math: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset SimpleStories: https://huggingface.co/datasets/SimpleStories/SimpleStories
