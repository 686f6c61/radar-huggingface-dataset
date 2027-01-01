# SLM-Records/GODELEV__Rose-1.5-Pro

## Resumen

Rose-1.5-Pro es un modelo de lenguaje compacto desarrollado por GODELEV (Mr Munk) sobre la arquitectura propietaria Rose X1.5. Con 148.826.240 parametros totales y 30 capas, se posiciona como un modelo de tipo small language model orientado a generacion de texto en ingles, entrenado con aproximadamente 70.000 millones de tokens.

La arquitectura incorpora innovaciones tecnicas como Grouped Query Attention (10 cabezas de atencion y 5 cabezas clave-valor), normalizacion QK, activacion SiLU, normalizacion RMSNorm, SwiGLU, RoPE, XSA y refresh gates en las capas 10 y 20. Su ventana de contexto es de 2.048 tokens, una decision deliberada de eficiencia en entrenamiento.

Es relevante ahora porque explora el escalado de la arquitectura Rose X1.5 con una representacion oculta mas ancha (640), logrando un Intelligence Index de 28.27 y resultados competitivos en razonamiento de sentido comun y conocimiento cientifico, con licencia Apache 2.0 que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rose X1.5 (transformer decoder-only con GQA, QK-norm, RoPE, SwiGLU, XSA y refresh gates) |
| Parametros totales | 148.826.240 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de la arquitectura:

| Propiedad | Valor |
|---|---|
| Capas | 30 |
| Tamano oculto (hidden size) | 640 |
| Cabezas de atencion | 10 |
| Cabezas clave-valor | 5 |
| Dimension de cabeza | 64 |
| Tamano intermedio | 1.536 |
| Tamano de vocabulario | 32.770 |
| Tokens de entrenamiento | ~70.000 millones |
| Activacion | SiLU |
| Normalizacion | RMSNorm |
| Normalizacion QK | Habilitada |
| XSA | Habilitada |
| Refresh gates | Capas 10 y 20 |

## Arquitectura y entrenamiento

Rose-1.5-Pro es un transformer decoder-only que sigue la arquitectura Rose X1.5. Emplea Grouped Query Attention con 10 cabezas de atencion y 5 cabezas clave-valor, reduciendo el coste de memoria KV respecto a atencion multi-cabeza completa. Incorpora normalizacion QK para estabilizar el entrenamiento, activacion SiLU con SwiGLU en las capas feed-forward, RMSNorm como normalizacion de capa y RoPE para codificacion posicional. Ademas integra XSA habilitada y refresh gates en las capas 10 y 20, mecanismos propietarios de la familia Rose X1.5. La dimension oculta es de 640 y la intermedia de 1.536.

El entrenamiento se realizo sobre aproximadamente 70.000 millones de tokens. Los datasets declarados en la model card son AxiomicLabs/Arithmark-3.0, AxiomicLabs/NPset-2-Python-Edu, HuggingFaceTB/cosmopedia, HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0 y BananaMind/BananaMind-Base-Bench-1.1. La ventana de contexto de 2.048 tokens se eligio por diseno para priorizar un entrenamiento mas rapido y eficiente, segun indica el autor. No se especifica si hubo fases de RLHF, DPO u otro ajuste por preferencias, ni datos de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline text-generation).
- Razonamiento de sentido comun (HellaSwag 43,92%).
- Conocimiento cientifico y respuesta a preguntas de ciencia (ARC-Easy 58,29%, ARC-Challenge 30,72%, ARC combinado 44,50%).
- Tareas aritmeticas y de numeros estructurados (ArithMark-3 40,00%, ArithMark-2 34,52%).
- Comprension fisica e intuicion cotidiana (PIQA 69,48%).
- Modelo monoidioma: solo ingles.
- Soporte de tool calling / function calling: no disponible (no declarado en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de pensamiento (thinking mode): no disponible.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Prototipado y experimentacion de arquitecturas SLM: investigadores pueden usar Rose-1.5-Pro como base para estudiar el efecto de QK-norm, XSA y refresh gates en modelos de ~150M de parametros, comparando frente a configuraciones anteriores de la serie Rose.
- Clasificacion y etiquetado de texto corto en ingles: con 2.048 tokens de contexto y un modelo de 0,6 GB, es adecuado para tareas de clasificacion de documentos breves, resumenes de una sola pasada o extraccion de entidades en flujos por lotes.
- Generacion de texto en entornos con recursos muy limitados: su tamano reducido permite despliegue en CPU o GPU de gama baja para prototipos de chatbots simples, plantillas de texto o autocompletado en ingles.
- Evaluacion comparativa de SLM: su Intelligence Index de 28.27 y sus resultados por benchmark sirven como referencia reproducible para validar pipelines de evaluacion (HellaSwag, ARC, PIQA, ArithMark).
- Fine-tuning ligero academico: con licencia Apache 2.0 y pesos en safetensors, es viable hacer fine-tuning completo o LoRA en una sola GPU consumer para tareas especificas en ingles, como resumen de articulos educativos (fineweb-edu) o generacion de contenido didactico.
- Educacion e investigacion sobre aritmetica: los resultados en ArithMark-2 y ArithMark-3 lo hacen util como caso de estudio de como los modelos pequenos manejan tareas numericas estructuradas.
- Integracion en pipelines de CI/CD para pruebas de regresion de modelos: por su tamano y coste de inferencia bajo, puede desplegarse en entornos de integracion continua para verificar cambios de codigo en prompts o evaluaciones.

## Benchmarks y rendimiento

| Benchmark | Puntuacion |
|---|---:|
| HellaSwag | 43,92% |
| ARC-Easy | 58,29% |
| ARC-Challenge | 30,72% |
| ARC combinado | 44,50% |
| PIQA | 69,48% |
| ArithMark-3 | 40,00% |
| ArithMark-2 | 34,52% |
| Intelligence Index | 28,27 |

No se han publicado resultados comparativos frente a modelos similares en la informacion disponible. El autor indica que el Intelligence Index agrega resultados seleccionados de benchmarks en una puntuacion normalizada y es util para comparar modelos evaluados con la misma metodologia, aunque no representa todos los aspectos de la capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~0,3 GB para pesos (148,8M parametros x 2 bytes) mas overhead de contexto y memoria KV; en la practica, menos de 1 GB en total.
- VRAM estimada en cuantizacion 4 bits: inferior a 0,2 GB para pesos; memoria total tipicamente por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan con holgura. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en sistemas integrados.
- Opciones de despliegue: requiere codigo personalizado (custom_code) para la arquitectura Rose X1.5; compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible. El despliegue estandar via transformers con confianza remota (`trust_remote_code=True`) es probable pero no se declara explicitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables evaluados con la misma metodologia ni de datos de parametros, contexto y rendimiento de alternativas directas. La comparativa con modelos como GPT-2 (124M), Pythia-160M o SmolLM-135M requeriria datos que no constan en la ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rose-1.5-Pro | 148,8M | 2.048 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse en corpus web (fineweb-edu, dclm, cosmopedia) es previsible la presencia de sesgos propios de dichos datos.
- Riesgo de alucinacion: como modelo de ~150M de parametros, la fiabilidad factual es limitada; los benchmarks muestran un rendimiento moderado (Intelligence Index 28,27) que sugiere usar el modelo con verificacion humana.
- Limitaciones de contexto: la ventana de 2.048 tokens es deliberada por eficiencia de entrenamiento y puede no ser adecuada para tareas que requieran entradas largas.
- Limitaciones de idioma: entrenado y evaluado solo en ingles; no hay soporte declarado para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de mantener avisos de licencia y patentes; no se declaran restricciones adicionales.
- Caveats para produccion: al emplear `custom_code` y `trust_remote_code`, es necesario auditar el codigo remoto antes de cargar el modelo en entornos de produccion; el ecosistema de despliegue (vLLM, llama.cpp, Ollama) no esta verificado; el modelo es de reciente publicacion (creado el 2026-12-31) y no tiene descargas ni likes, por lo que la validacion comunitaria es minima.
- Las puntuaciones de benchmark miden tareas especificas y dependen de datasets, prompts, procedimientos de puntuacion e implementacion; no deben tratarse como una medida completa de inteligencia general.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/GODELEV__Rose-1.5-Pro
- Datasets referenciados:
  - https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
  - https://huggingface.co/datasets/AxiomicLabs/NPset-2-Python-Edu
  - https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
  - https://huggingface.co/datasets/BananaMind/BananaMind-Base-Bench-1.1
- Paper, blog o repositorio adicional: no disponibles en la informacion proporcionada.
