# qikp/silia-v2-hf

## Resumen

Silia v2 es un modelo de lenguaje de escala experimental, con tan solo 524.672 parametros, desarrollado originalmente por Srijan Srivastava y portado a Hugging Face por el usuario qikp. Su interes no es la capacidad de generacion —a esta escala es practicamente nula— sino la arquitectura: fusiona la atencion y la capa feed-forward en una sola unidad denominada Hydra Latent Attention, combinando atencion causal clasica con Attention Free Transformer (AFT) en cabezas alternas.

El modelo se presenta como un port bit-exacto del checkpoint original: los pesos, el tokenizer y el forward pass coinciden exactamente con la implementacion de referencia. Esto lo convierte en una pieza util para investigacion de arquitecturas, validacion de implementaciones y experimentacion docente, no para produccion.

La relevancia actual es metodologica: demuestra como integrar arquitecturas hibridas no estandar en el ecosistema transformers mediante `trust_remote_code` y `auto_map`, y sirve como banco de pruebas para tecnicas de atencion lineal y recurrente con decodificacion O(1) por paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Hydra Latent Attention (XLA + AFT) |
| Parametros totales | 524.672 (lm_head atado a wte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp32; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (31 tensores, fp32) |

## Arquitectura y entrenamiento

Silia elimina la pre-layer-norm y usa un unico residual por bloque. Cada bloque proyecta la entrada a `2 * d_ff`, aplica una SwiGLU (`u * silu(v)`) y vuelve a proyectar a `n_embd`. Las proyecciones `a1` y `a2` dividen sus cabezas en dos mitades con roles opuestos: las cabezas pares implementan XLA (atencion causal ordinaria sobre cache KV, con RoPE half-split estilo NeoX aplicado solo a Q y K, y proyeccion de salida estilo GLA); las cabezas impares implementan AFT de Apple (arXiv:2105.14103), con recurrencia `y_t = (Σ_{i≤t} exp(k_i) v_i) / (Σ_{i≤t} exp(k_i) + 1e-6)` y puerta `sigmoid(q)`. La parte AFT es una suma acumulada pura, lo que da decodificacion O(1) por paso; ambas mitades se cachean mediante una capa de cache hibrida que guarda estado KV completo y dos estados recurrentes.

El modelo tiene 3 bloques, `n_embd` y `head_dim` de 64, 2 cabezas (1 XLA + 1 AFT), `d_ff` de 256 y vocabulario de 512 tokens. El tokenizer es WordPiece con pre-tokenizador de patron GPT-4, pero la codificacion no usa tabla de merges: aplica maximal munch (coincidencia mas larga de izquierda a derecha), lo que produce secuencias de tokens distintas a las de un BPE ordenado por rango. `<|actor|>` (id 511) es el BOS y sumidero de contexto; `<|end-text|>` (id 510) es el EOS. El dataset citado en los metadatos es `codelion/fineweb-edu-100M`; no se documentan numero de tokens de entrenamiento, composicion detallada ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto a nivel de token, con coherencia muy limitada por el tamano del modelo.
- Razonamiento y matematicas: no viables a esta escala.
- Generacion de codigo: no soportada de forma fiable.
- Tool calling y function calling: no soportados.
- Agentes y razonamiento multi-paso: no soportados.
- Multilingue: solo ingles; el vocabulario de 512 tokens limita severamente cualquier otro idioma.
- Capacidades especiales: decodificacion O(1) por paso en la mitad AFT, cache hibrida, port bit-exacto verificado frente a la implementacion de referencia.

## Casos de uso

- Investigacion de arquitecturas hibridas: permite estudiar en un modelo diminuto como conviven atencion causal y AFT en el mismo bloque, con logits verificados bit a bit contra la referencia.
- Validacion de ports a transformers: sirve como caso de prueba para flujos de `trust_remote_code` y `auto_map` con clases personalizadas.
- Docencia sobre atencion lineal y recurrente: el modelo cabe en cualquier equipo y permite trazar el estado recurrente paso a paso.
- Pruebas de tokenizers no BPE: util para comparar maximal munch frente a BPE en tareas de segmentacion.
- Benchmarking de kernels SDPA frente a eager: el autor documenta diferencias de ~2,7e-4 en fp32 atribuibles al kernel, lo que lo hace util para estudiar ruido numerico.
- Test de integracion en pipelines de generacion: valida el manejo de BOS/EOS, `pad_token_id` y configuraciones de muestreo en entornos CI.
- Reproducibilidad de checkpoints: al ser un port sin reentrenamiento, sirve para verificar que una infraestructura carga y ejecuta pesos de terceros de forma fiel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las metricas del checkpoint original (HellaSwag, PIQA, LAMBADA) en la model card de `Srijan-Srivastava/Silia-v2`, pero no las reproduce ni las vuelve a medir, y no se incluyen sus valores en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en fp32 (524.672 parametros x 4 bytes); cabe en CPU sin dificultad.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Funciona en CPU, iGPU y GPUs consumer de cualquier generacion.
- Cabe en consumer GPU: si, en todas, incluidas GTX 1050, RTX 3050 o superiores; tambien en Raspberry Pi.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la arquitectura personalizada y el tokenizer no BPE probablemente requieran trabajo adicional para esos runtimes.
- Latencia y throughput: no disponibles de forma medida; por el tamano, la generacion es practicamente instantanea en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silia v2 (este) | 524.672 | 1024 | Hibrida XLA + AFT | MIT | Hugging Face, transformers |
| Srijan-Srivastava/Silia-v2 | 524.672 | 1024 | Hibrida XLA + AFT | MIT | Hugging Face, implementacion de referencia |
| Modelos tipo nanoGPT (p. ej. shakespeare-char) | ~0,1-10 M | 256-1024 | Transformer decoder clasico | variable (MIT en muchos) | Hugging Face, repos docentes |
| TinyLlama 1.1B | 1.100 M | 2048 | Transformer decoder con RoPE y SwiGLU | Apache 2.0 | Hugging Face, amplio ecosistema |

La comparacion con TinyLlama es solo orientativa de categoria (modelos pequenos de investigacion); la diferencia de escala es de tres ordenes de magnitud y no son intercambiables en tareas reales.

## Limitaciones y advertencias

- Capacidad de lenguaje practicamente nula: 524.672 parametros y vocabulario de 512 tokens no permiten generar texto util mas alla de fragmentos.
- Riesgo de alucinacion total: cualquier salida coherente es accidental; no debe usarse para responder preguntas ni tomar decisiones.
- Solo ingles y con cobertura lexica minima; el vocabulario de 512 piezas no cubre morfologia ni vocabulario general.
- Contexto limitado a 1024 tokens, insuficiente para documentos o conversaciones largas.
- El tokenizer no es BPE: herramientas y supuestos estandar sobre segmentacion pueden fallar; ademas, `<|actor|>` se antepone automaticamente, y anadirlo manualmente duplica el sumidero de contexto.
- `generation_config.json` activa muestreo por defecto (`do_sample: true`, temperatura 0,8, top_k 50); para reproducibilidad hay que forzar decodificacion greedy.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar `modular_siliav2.py` antes de usarlo en entornos sensibles.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para produccion por sus limitaciones tecnicas, no por la licencia.
- No hay `requirements.txt` ni cuantizaciones publicadas; el repo es autocontenido pero depende de la version de transformers compatible con las clases personalizadas.

## Enlaces

- Hugging Face: https://huggingface.co/qikp/silia-v2-hf
- Modelo base: https://huggingface.co/Srijan-Srivastava/Silia-v2
- Repositorio upstream: https://github.com/SrijanSriv211/Silia
- Paper original: https://github.com/SrijanSriv211/Silia/blob/cd8bfe748bb1cac562644736b56b55cee2b6cf5f/Silia%3A%20Tiny%20Scale%20Is%20All%20I%20Can%20Spare%20To%20Play%20With%20Transformer.pdf
- Attention Free Transformer (arXiv:2105.14103): https://arxiv.org/abs/2105.14103
- Dataset citado: https://huggingface.co/datasets/codelion/fineweb-edu-100M
