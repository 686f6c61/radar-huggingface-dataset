# SLM-Records/ForgeWorks__ForgePlex-M1-6M

## Resumen

ForgePlex-M1-6M es un modelo de lenguaje de tipo Llama de aproximadamente 6,58 millones de parámetros, desarrollado por ForgeWorks (publicado en el Hub bajo la cuenta SLM-Records) y presentado como el primer modelo de la serie ForgePlex-M. Está entrenado sobre 12.500 millones de tokens del corpus FineWeb-Edu con un tokenizador BPE propio de 4.096 entradas, y su arquitectura sigue el esquema estándar de Llama: GQA, RoPE, RMSNorm y SwiGLU.

Su relevancia es fundamentalmente práctica y experimental: sirve como referencia mínima reproducible para estudiar el escalado de modelos de lenguaje, validar pipelines de entrenamiento (en este caso, el framework TrainWork de Axiomic Labs) y probar infraestructura de inferencia con un checkpoint de coste despreciable. Con una ventana de contexto de 512 tokens y capacidades de razonamiento muy limitadas, no está pensado para producción conversacional, sino para investigación, docencia y prototipado rápido.

La licencia Apache 2.0 y la compatibilidad con Transformers sin código remoto facilitan su uso y su integración en experimentos comparativos frente a modelos del mismo orden de magnitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (GQA + RoPE + RMSNorm + SwiGLU) |
| Parametros totales | 6.584.928 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

Detalles adicionales de configuracion: `vocab_size=4096`, `num_hidden_layers=10`, `num_attention_heads=7`, `num_key_value_heads=1`, `hidden_size=224`, `head_dim=32`, `intermediate_size=672`, `max_position_embeddings=512`, `rope_theta=5000.0`, `tie_word_embeddings=true`.

## Arquitectura y entrenamiento

El modelo emplea una disposicion estandar de Llama: 10 capas de 224 dimensiones ocultas, atencion por grupos (GQA) con 7 cabezas de consulta y 1 de clave/valor de 32 dimensiones cada una, normalizacion RMSNorm con epsilon 1e-6, y bloque feed-forward SwiGLU con dimension intermedia 672. No usa sesgos en las proyecciones y ata los pesos de embedding y de salida (weight tying), lo que reduce el recuento de parametros unicos a los 6.584.928 declarados. La codificacion posicional es RoPE con theta igual a 5.000.

El entrenamiento se realizo sobre FineWeb-Edu (dataset de HuggingFaceFW), con un tokenizador BPE propio denominado ForgePlexM1 de 4.000 entradas, y alcanzo el paso de checkpoint 187.800 tras procesar 12.500 millones de tokens. El autor no documenta fases de RLHF, DPO ni ajuste por instrucciones; la model card no describe composicion detallada del dataset, regimen de aprendizaje ni innovaciones tecnicas adicionales (no hay decodificacion especulativa, atencion lineal ni modos de razonamiento).

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de Transformers, con `AutoModelForCausalLM` y `AutoTokenizer` y sin necesidad de `trust_remote_code`.
- Continuacion de prompts cortos (hasta 512 tokens de contexto), con decodificacion voraz recomendada por el propio autor frente a muestreo agresivo.
- Tokenizacion BPE propia de 4.096 entradas, con vocabulario reducido orientado a textos educativos.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- Sin capacidades multimodales (vision, audio) ni modo de pensamiento o etiquetas think.
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Experimentos de escalado y ablaciones de arquitectura: por su tamano (6,58 M) y su ventana de 512 tokens, permite ejecutar decenas de entrenamientos completos en una sola GPU consumer para comparar variantes de RoPE, GQA o SwiGLU con coste minimo.
- Validacion de pipelines de entrenamiento: util para comprobar la correccion de frameworks propios o de terceros (como TrainWork) antes de lanzar runs con modelos de miles de millones de parametros, verificando perdida, checkpointing y tokenizacion.
- Benchmarking de infraestructura de inferencia: carga instantanea y baja huella de memoria permiten medir el rendimiento relativo de vLLM, llama.cpp, Ollama o TGI (latencia por token, throughput en lotes) sin sesgo por el tamano del modelo.
- Docencia de arquitecturas Transformer: el configuracion expuesta (10 capas, 7 cabezas Q, 1 KV, head_dim 32, intermediate 672) sirve como ejemplo didactico de GQA, weight tying y SwiGLU aplicados a un modelo real.
- Generacion de texto exploratoria en ingles: continuaciones de frases cortas y demostraciones de generacion autoregresiva en entornos de prueba, con la advertencia de que la calidad es baja (HellaSwag 27,57 %).
- Pruebas de cuantizacion y compresion: al ser un modelo pequeno, es un banco de pruebas rapido para medir degradacion de perplejidad al convertir pesos a FP16, INT8 o INT4 antes de aplicar esas tecnicas a modelos mayores.
- Investigacion sobre tokenizadores de vocabulario reducido: permite estudiar el efecto de un vocabulario BPE de 4.096 entradas en la longitud efectiva de secuencia y en la calidad de generacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Intelligence Index | 6,87 |
| HellaSwag | 27,57 % |
| ARC easy | 35,02 % |
| ARC challenge | 22,70 % |
| PIQA | 56,26 % |
| ArithMark-3 | 29,60 % |
| Paso de checkpoint | 187.800 |

No se han publicado resultados de benchmarks en la informacion disponible para comparar directamente con modelos similares (HumanEval, GSM8K, MMLU no aparecen).

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, alrededor de 27 MB para los pesos (6,58 M de parametros) mas las activaciones de KV cache para un contexto maximo de 512 tokens, que es despreciable (1 cabeza KV, head_dim 32); en FP16 aproximadamente 13 MB. En la practica cabe holgadamente con menos de 100 MB en cualquier acelerador.
- GPU recomendadas: cualquier GPU, incluida una NVIDIA GTX 1650, RTX 3060, RTX 4090, A100 o H100; tambien es viable en CPU sin penalizacion apreciable dado el tamano.
- Cabe en GPU consumer: si, en todas las actuales; tambien en dispositivos con menos de 1 GB de memoria, e incluso en CPU.
- Opciones de despliegue: Transformers nativo (codigo proporcionado en la model card), paces con `device_map="auto"`, y en principio compartible por llama.cpp (formato Llama, aunque el autor no publica GGUF), Ollama, vLLM y TGI; la etiqueta `text-generation-inference` figura en los metadatos.
- Latencia y throughput estimados: no disponibles; por el tamano y la ventana de 512 tokens se esperan latencias por token muy bajas en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento publicado |
|---|---|---|---|---|---|
| ForgePlex-M1-6M | 6,58 M | 512 | Apache 2.0 | en | HellaSwag 27,57 %, PIQA 56,26 % |
| Pythia-14M | ~14 M | 2.048 | Apache 2.0 | en | no disponible en esta ficha |
| GPT-Neo-125M | ~125 M | 2.048 | MIT | en | no disponible en esta ficha |
| TinyStories-8M | ~8 M | 512 | MIT | en | no disponible en esta ficha |

Nota: no se dispone de datos oficiales de benchmark en la informacion proporcionada para los modelos comparables, por lo que la tabla se limita a especificaciones y disponibilidad; la comparacion de rendimiento cuantitativa no esta disponible.

## Limitaciones y advertencias

- Tamano minimo (6,58 M): la calidad de generacion es muy baja y no es apta para aplicaciones conversacionales, extraccion de informacion ni generacion de codigo; el propio autor recomienda decodificacion voraz sobre muestreo agresivo.
- Riesgo elevado de alucinacion y de texto incoherente en secuencias largas; con contexto de 512 tokens no admite documentos extensos.
- Monolingue: solo ingles; no hay evidencia de competencia en castellano u otros idiomas.
- Sesgos: entrenado sobre FineWeb-Edu, hereda los sesgos del corpus y la disponibilidad limitada de dominios ajenos al ambito educativo.
- Sin ajuste por instrucciones (no hay SFT, RLHF ni DPO documentados): no responde a formatos de chat ni a instrucciones estructuradas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y con la difusion de la licencia y avisos; se debe incluir la nota de cambios si se modifica.
- Caveats de produccion: la model card avisa de no pasar `trust_remote_code`; no hay cuantizaciones ni formato GGUF publicados por el autor; y la compatibilidad con herramientas de despliegue (vLLM, llama.cpp) no esta verificada en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no existe un ecosistema de soporte ni comunidad documentada.
- No hay tarjeta de datos sobre composicion exacta (idiomas, filtracion, duplicados) del subconjunto de FineWeb-Edu utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/ForgeWorks__ForgePlex-M1-6M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Axiomic Labs (autores del framework TrainWork): https://huggingface.co/AxiomicLabs
- Paper o blog adicional: no disponible en la informacion incluida en la ficha
