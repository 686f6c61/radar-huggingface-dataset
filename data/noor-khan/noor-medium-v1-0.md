# Noor-Khan/noor-medium-v1.0

## Resumen

Noor Medium v1.0 es un modelo de lenguaje causal (decoder-only) de aproximadamente 50 millones de parametros entrenado desde cero por Noorullah Zamindar (Noor-Khan) sobre el conjunto de datos TinyStories. Es el quinto modelo del portafolio Noor / ARK AI, tras Noor Nano v1.0 (10,5M), Noor Mini v1.0 (25,2M), Noor Wiki v1.0 (25,2M) y Noor Vision v1.0 (4,8M). Su proposito no es competir con modelos de gran escala, sino servir como pieza didactica y de investigacion sobre el entrenamiento completo de un Transformer pequeno, desde la tokenizacion hasta la exportacion.

La arquitectura es un Transformer clasico con 10 capas, dimension de modelo 512, 8 cabezas de atencion, MLP SwiGLU de 2048, RoPE, pre-LayerNorm y un vocabulario BPE propio de 8192 tokens. El contexto maximo es de 512 tokens. El entrenamiento se realizo en una unica GPU de consumo (RTX 5060 Laptop, 8,55 GB de VRAM) durante 3.967 pasos, con AdamW, schedule coseno y precision bf16.

Su relevancia actual es acotada pero clara: ofrece un punto de referencia reproducible y de bajo coste para estudiar dinamicas de entrenamiento, perdida y perplejidad en modelos diminutos, ademas de generar texto narrativo simple tipo cuento infantil. No esta pensado para uso general, respuestas factuales ni decisiones sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), pre-LayerNorm, RoPE, SwiGLU |
| Parametros totales | 50.353.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only estandar. El tokenizer es un BPE propio entrenado exclusivamente sobre las historias de entrenamiento de TinyStories, con vocabulario de 8192 tokens, frecuencia minima 2, pre-tokenizer de espacios en blanco y tokens especiales [PAD]=0, [UNK]=1, [BOS]=2, [EOS]=3. El embedding de tokens es de 8192 x 512 (4.194.304 parametros) y no hay tabla de posiciones separada: la posicion se inyecta mediante RoPE con base 10000. Cada uno de los 10 bloques contiene atencion causal con 8 cabezas (head_dim 64, proyecciones QKV 512 -> 1536 y salida 512 -> 512) y un MLP SwiGLU 512 -> 2048 -> 512, con conexiones residuales, sumando 4.196.352 parametros por bloque. La cabeza final incluye un LayerNorm (1.024 parametros) y un LM head no atado de 512 -> 8192 (4.194.304 parametros).

El entrenamiento parte de inicializacion aleatoria, sin fine-tuning ni destilacion. Se uso modelado de lenguaje causal con perdida de entropia cruzada sobre bloques empaquetados de 512 tokens y EOS entre historias, AdamW con learning rate 3e-4, schedule coseno, bf16 y una sola epoca sobre 300.000 historias de TinyStories (split 300.000 / 2.000 / 2.000). El proceso duro 3.967 pasos, con reanudacion desde el paso 2000 tras un reinicio del equipo, y un pico de VRAM de 7,417 GB. No se aplico RLHF, DPO ni alineamiento de seguridad.

## Capacidades

- Generacion de texto narrativo simple en ingles, con estilo de cuento infantil.
- Continuacion de prompts cortos del tipo "Once upon a time" con coherencia local limitada.
- Modelado de lenguaje causal basico: siguiente token, perplejidad y perdida medibles.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Multilingue: no; solo ingles.
- No tiene instruction tuning ni alineamiento de seguridad.

## Casos de uso

- Docencia y aprendizaje: sirve para explicar paso a paso como se entrena un Transformer desde cero, incluyendo tokenizer, embeddings, atencion y exportacion, gracias a que el autor documenta cada componente y el conteo exacto de parametros.
- Investigacion de dinamicas de entrenamiento: permite reproducir curvas de perdida y perplejidad en un modelo diminuto con un coste de computo minimo (un solo GPU de consumo), util para validar pipelines antes de escalar.
- Generacion de cuentos sinteticos para pruebas: puede producir texto narrativo simple para rellenar datasets de prueba o validar sistemas de generacion con contexto de 512 tokens.
- Baseline de comparacion: su perplejidad de validacion (6,12) frente a Noor Mini v1.0 (6,75) lo convierte en referencia para medir mejoras de arquitectura o datos en la misma familia.
- Pruebas de tokenizadores: al incluir un BPE propio de 8192 tokens entrenado solo con el split de entrenamiento, es util para estudiar efectos de vocabulario y fuga de datos en tokenizacion.
- Demostraciones educativas de inferencia: con 50M parametros y pesos safetensors de ~0,2 GB, se puede cargar en portatiles y GPUs de gama baja para talleres o clases practicas.
- Experimentos de alineamiento y seguridad a pequena escala: al no tener RLHF, sirve como punto de partida controlado para estudiar como cambia el comportamiento al aplicar tecnicas de ajuste.

## Benchmarks y rendimiento

Los unicos datos publicados son de perdida y perplejidad; no hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Split | Loss | Perplejidad |
|---|---|---|
| Validacion (eval script sobre latest.pt) | 1,8115 | 6,12 |
| Validacion (final de entrenamiento) | 1,8202 | 6,17 |
| Validacion (eval en paso 3500) | 1,8379 | 6,28 |
| Test | TBD (no disponible) | TBD (no disponible) |

Referencia: la perplejidad aleatoria con vocabulario de 8192 seria 8192. El predecesor Noor Mini v1.0 (25,2M) obtuvo validacion 1,9098 / 6,75 y test 1,8754 / 6,52; Noor Medium lo supera en validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en bf16 ocupa aproximadamente 0,1 GB de pesos (50,35M parametros x 2 bytes), mas overhead de activaciones y contexto; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizo en una RTX 5060 Laptop con 8,55 GB, con pico de 7,417 GB. Para inferencia bastan GTX 1650, RTX 3050, RTX 4090, A100 o H100, aunque las de gama alta estaran infrautilizadas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales e incluso en CPU.
- Opciones de despliegue: al publicarse solo pesos safetensors y codigo de proyecto propio (scripts de inferencia), no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La via indicada por el autor es `python scripts/inference.py` con el checkpoint `latest.pt`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noor Medium v1.0 | 50,35M | 512 | 6,12 | MIT | Hugging Face (safetensors) |
| Noor Mini v1.0 | 25,2M | no disponible | 6,75 | no disponible | Hugging Face |
| Noor Nano v1.0 | 10,5M | no disponible | no disponible | no disponible | Hugging Face |
| Noor Wiki v1.0 | 25,2M | no disponible | no disponible (entrenado en WikiText-2) | no disponible | Hugging Face |

No se dispone de datos de benchmarks estandar ni de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Vocabulario y conocimiento del mundo muy limitados: entrenado solo con cuentos infantiles simples de TinyStories.
- Salida potencialmente repetitiva, incoherente o sin sentido.
- Sin instruction tuning, sin alineamiento de seguridad y sin RLHF; no debe usarse como chatbot general.
- Solo ingles y frases simples; no soporta otros idiomas.
- Contexto maximo de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion alto en cualquier pregunta factual, ya que no fue entrenado para responder hechos.
- La model card advierte que los resultados de evaluacion eran marcadores de posicion hasta completar el entrenamiento; el split de test figura como TBD.
- La licencia del modelo es MIT, pero los datos de TinyStories tienen su propia licencia que debe verificarse antes de un uso comercial.
- No apto para decisiones sensibles ni produccion critica.

## Enlaces

- Hugging Face: https://huggingface.co/Noor-Khan/noor-medium-v1.0
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Documentacion del proyecto (referenciada en la model card): `docs/PROJECT_DOCUMENTATION.md` y `docs/ARCHITECTURE.pdf` dentro del repositorio del autor (no se proporciona URL directa)
- Repositorio de codigo de entrenamiento e inferencia: referenciado como `scripts/train.py` y `scripts/inference.py` (no se proporciona URL directa)
