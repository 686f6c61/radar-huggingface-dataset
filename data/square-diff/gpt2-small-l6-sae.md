# square-diff/gpt2-small-l6-sae

## Resumen

`square-diff/gpt2-small-l6-sae` no es un modelo de lenguaje generativo, sino un par de autoencoders dispersos (SAE, *sparse autoencoders*) entrenados sobre las activaciones internas de GPT-2 small. En concreto, extraen características interpretables del *residual stream* tras el bloque 6 de los 12 que componen GPT-2 small, en la posición de hook `hidden_states[6]`. El autor reproduce a pequena escala la receta TopK SAE de Gao et al. 2024 (*Scaling and Evaluating Sparse Autoencoders*) y anade una variante Matryoshka basada en Bussmann et al. 2025.

El objetivo es la interpretabilidad mecanicista: descomponer activaciones densas de 768 dimensiones en un diccionario sobredimensionado de 12.288 caracteristicas dispersas (L0 = 32) que resultan monosenanticas y manipulables. El repositorio incluye pesos en safetensors, configuracion, log de entrenamiento y un HTML con contextos activadores de ejemplo. Todo el entrenamiento se realizo en aproximadamente una hora sobre un Apple M1 de 16 GB, lo que lo convierte en una referencia practica para quien quiera experimentar con SAEs sin infraestructura dedicada.

La relevancia actual radica en que el SAE se ha consolidado como herramienta estandar para auditar modelos y para *steering* (control de comportamiento via direcciones latentes). Este repositorio ofrece una implementacion minima, reproducible y con metricas de reconstruccion reportadas, util como linea base frente a SAEs mas grandes y costosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso TopK (encoder ReLU + TopK, decoder lineal con columnas de norma unitaria); variante Matryoshka con grupos anidados |
| Parametros totales | Aproximadamente 18,9 M por SAE (W_enc 768x12288 + W_dec 12288x768 + sesgos), dos SAEs en el repo (flat y Matryoshka) |
| Parametros activos | 32 latentes por token (k=32) |
| Longitud de contexto | No aplica; opera sobre activaciones de GPT-2 en contextos de 128 tokens durante entrenamiento |
| Tipos de cuantizacion | No disponible (pesos en fp32) |
| Idiomas soportados | No disponible (heredado del corpus OpenWebText, predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`topk/sae.safetensors`, `matryoshka/sae.safetensors`) |
| Dimension del modelo base | d_model = 768 (GPT-2 small) |
| Dimension del diccionario | d_sae = 12.288 (factor de expansion 16x) |
| Punto de hook | `hidden_states[6]` (salida de `transformer.h[5]`), posiciones 1 en adelante |
| Grupos Matryoshka | [384, 1152, 2688, 5760, 12288] |
| Tokens de entrenamiento | 20 M (10 M cacheados x 2 epocas) |

## Arquitectura y entrenamiento

Cada SAE sigue el esquema TopK: el encoder normaliza la activacion con buffers de media y escala a nivel de dataset, aplica una transformacion lineal mas sesgo, un ReLU y una seleccion TopK con k=32; el decoder reconstruye con columnas de norma unitaria y desnormaliza para devolver la activacion en el espacio crudo de GPT-2. El sesgo `b_pre` se inicializa en la mediana geometrica y se usa como pre-sesgo compartido entre encoder y decoder (tied init). Para mitigar latentes muertos se emplea la perdida AuxK (k_aux 512, alpha 1/32).

El entrenamiento usa 20 M tokens de OpenWebText en contextos de 128 tokens, Adam con lr 4e-4, batch 4096, fp32 sobre MPS y sin EMA de pesos. La variante Matryoshka anade una perdida que promedia el error de reconstruccion usando solo los primeros 384, 1152, 2688, 5760 y todos los 12.288 latentes, forzando a los latentes tempranos a ser autonomos. Diferencias respecto al paper original: capa 6 en lugar de 8, 128 tokens en lugar de 64, 20 M en lugar de aproximadamente 1e10 tokens, batch 4096 en lugar de 131.072 y normalizacion a nivel de dataset en lugar de por token.

## Capacidades

- Descomposicion de activaciones de GPT-2 small en 12.288 caracteristicas dispersas interpretables.
- Reconstruccion de activaciones con 0,865 de varianza explicada en datos held-out (variante flat).
- Identificacion de caracteristicas monosenanticas: el autor documenta ejemplos como "Seattle/Washington" (feature 4382), "dispositivos moviles" (1905), "suficiencia" (11088), "danar/herir" (2286) y "fin de encabezado de Wikipedia" (7352).
- Steering: sumar la direccion del decoder de una caracteristica al residual de la capa 6 modifica la generacion de GPT-2 (por ejemplo, cambiar "New York City" por "Seattle" con fuerza 0.5).
- Extraccion de caracteristicas a multiples granularidades mediante la variante Matryoshka (prefijos de 384, 1152, 2688, 5760 y 12288 latentes).
- Analisis de latentes muertos y de frecuencia de activacion a partir de `train_log.jsonl`.
- Inspeccion cualitativa mediante `features.html`, con los 20 contextos activadores principales de 300 caracteristicas.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un modulo de analisis, no un modelo de lenguaje.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: cargar el SAE sobre las activaciones de GPT-2 small para estudiar que caracteristicas se activan ante un input concreto, usando el hook `hidden_states[6]` y las posiciones 1 en adelante.
- Auditoria de sesgos y comportamientos: identificar latentes asociados a terminos geograficos, demograficos o topicos y medir su frecuencia de activacion sobre un corpus de prueba.
- Steering controlado en experimentos: inyectar la direccion del decoder de una caracteristica con una fuerza dada para inducir o suprimir un concepto en la generacion de GPT-2, como demuestra el autor con la caracteristica 4382.
- Docencia y formacion: servir como ejemplo minimo y reproducible de TopK SAE (una hora en un M1) para cursos de interpretabilidad o laboratorios de seguridad de IA.
- Linea base para comparativas: emplear las metricas reportadas (varianza explicada 0,865, L0 = 32, 0,016% de latentes muertos) como referencia al evaluar SAEs propios de mayor escala.
- Desarrollo de herramientas de visualizacion: usar `features.html` y `train_log.jsonl` para construir dashboards de exploracion de caracteristicas o para validar implementaciones alternativas del algoritmo.
- Experimentos de Matryoshka SAE: comparar la reconstruccion por prefijos (0,570 en los primeros 384 latentes) frente a la variante flat (sin reconstruccion autonoma) para estudiar el compromiso entre granularidad y fidelidad.

## Benchmarks y rendimiento

| Metrica (held-out) | Flat (`topk/`) | Matryoshka (`matryoshka/`) | Paper (aprox.) |
|---|---|---|---|
| Varianza explicada (todos los latentes) | 0,865 | 0,840 | ~0,83 (n=12288, capa 8, convergido) |
| Varianza explicada, primeros 384 latentes | ninguna | 0,570 | no disponible |
| Varianza explicada, primeros 2688 latentes | 0,203 | 0,772 | no disponible |
| Latentes muertos (ventana de 1 M tokens) | 0,016% (2 de 12.288) | 0,024% | ~0,01% |
| L0 | 32 | 32 | 32 |
| CE limpia / con splice / con zero-ablation | 3,456 / 3,576 / 11,858 | no disponible | no disponible |
| Incremento de CE al hacer splice | 0,120 nats (1,4% del aumento por zero-ablation) | 0,154 | ~0,073 (n=131.072) |

Las cifras del paper corresponden a capa 8, contextos de 64 tokens y aproximadamente 500 veces mas tokens; el propio autor califica la comparacion como laxa.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un SAE en fp32 (aproximadamente 75 MB de pesos por SAE); el repo completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB libres; tambien funciona en CPU y en Apple Silicon (MPS), dado que el entrenamiento original se hizo en un M1 de 16 GB.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en portatiles modestos.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo. El codigo de referencia (`sae.py`) esta en el repositorio de GitHub del autor.
- Latencia y throughput: no disponibles de forma oficial; por el tamano (matrices 768x12288) se espera un coste despreciable frente a la propia inferencia de GPT-2 small.
- Requiere tambien ejecutar GPT-2 small para obtener las activaciones de `hidden_states[6]` (aproximadamente 500 MB de pesos en fp32).

## Comparativa con modelos similares

| Modelo | Base | Capa | d_sae | k / L0 | Varianza explicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `square-diff/gpt2-small-l6-sae` (flat) | GPT-2 small | 6 | 12.288 | 32 | 0,865 | MIT | Hugging Face |
| `square-diff/gpt2-small-l6-sae` (Matryoshka) | GPT-2 small | 6 | 12.288 | 32 | 0,840 | MIT | Hugging Face |
| SAE de Gao et al. 2024 (referencia) | GPT-2 small | 8 | 12.288 | 32 | ~0,83 | no disponible | No publicado como checkpoint en la informacion disponible |
| SAE de Bussmann et al. 2025 (Matryoshka, referencia) | GPT-2 small | no disponible | no disponible | no disponible | no disponible | no disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con SAEs publicados de otros autores (por ejemplo, releases de Anthropic, OpenAI o EleutherAI) en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts. Solo transforma activaciones de GPT-2 small en representaciones dispersas.
- Solo valido para GPT-2 small (768 dimensiones) y exclusivamente para la capa 6; no es transferible a otros modelos ni a otras capas sin reentrenamiento.
- Entrenado con solo 20 M tokens frente a aproximadamente 1e10 del paper original, lo que limita la cobertura de caracteristicas y puede dejar conceptos poco representados.
- La comparacion con las metricas del paper es laxa por diferencias en capa, contexto, batch y volumen de datos.
- La absorcion de caracteristicas no se midio; es un fenomeno conocido que puede distorsionar la interpretacion de latentes.
- El corpus es OpenWebText, predominantemente en ingles; el comportamiento sobre otros idiomas no esta caracterizado.
- Los valores de `train_log.jsonl` estan redondeados a 4 cifras significativas al reconstruirse desde el log de consola.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base GPT-2 conserva sus propios terminos, que deben respetarse al redistribuir derivados.
- Riesgo de sobreinterpretacion: una caracteristica puede parecer monosenantica en los ejemplos mostrados y activarse de forma mas heterogenea en otros contextos.
- No apto para produccion como componente de seguridad sin validacion adicional: las direcciones de steering pueden degradar la coherencia de GPT-2 si se aplican con fuerzas altas.

## Enlaces

- Hugging Face: https://huggingface.co/square-diff/gpt2-small-l6-sae
- Repositorio de codigo, tests y write-up: https://github.com/raghavkandpal/gpt2-sae
- Paper TopK SAE (Gao et al. 2024): https://arxiv.org/abs/2406.04093
- Paper Matryoshka SAE (Bussmann et al. 2025): https://arxiv.org/abs/2503.17547
- Modelo base GPT-2 small: https://huggingface.co/openai-community/gpt2
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
