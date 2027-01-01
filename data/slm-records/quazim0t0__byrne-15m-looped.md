# SLM-Records/Quazim0t0__Byrne-15M-Looped

## Resumen y especificaciones de Byrne-15M-Looped

Byrne-15M-Looped es un modelo de lenguaje experimental de 15 millones de parámetros activos desarrollado por el usuario Quazim0t0 en colaboración con SLM-Records. Se trata de un transformer decodificador con bucle ("looped transformer") que aplica tres pasadas de las mismas diez capas, logrando una profundidad efectiva de 30 capas. El modelo incorpora arquitectura MoE (Mixture of Experts), atención con MLA y MQA, y un tokenizador byte-level Length-MAX. Está entrenado exclusivamente en inglés sobre datos propios (UltraX), con ajuste supervisado posterior sobre UltraChat y una pasada de DPO.

El autor lo describe explícitamente como una prueba de humo o "toy model" para validar que la pila de entrenamiento funciona antes de escalar a un modelo mayor de 100M. No es un producto ni un modelo pensado para producción. Su relevancia es metodológica: publica un A/B emparejado por parámetros entre versión con bucle y sin bucle, así como benchmarks completos sin recorte, algo infrecuente en modelos de este tamaño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con bucle (looped), 10 capas × loop_count 3 (profundidad efectiva 30), MoE, MLA + MQA |
| Parametros totales | 18,9M |
| Parametros activos | 15,2M |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors sin cuantizar; se menciona formato PyTorch) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (directorio `safetensors/base/` para el modelo base) y checkpoints PyTorch `.pt` |

Otros detalles arquitectónicos: hidden size 384, 8 cabezas de atención con 1 KV (MQA), head dim 64 (RoPE 32 + NoPE 32), FFN MoE con 4 expertos enrutados + 1 compartido, top-2, ancho 160, embeddings atados, vocabulario 16512 mediante tokenizador byte-level Length-MAX.

## Arquitectura y entrenamiento

El modelo pertenece a la familia SpikeWhale v2 y usa un decodificador con bucle: las mismas diez capas se aplican tres veces, lo que da una profundidad efectiva de 30 mientras se mantiene el número de parámetros cercano al de un modelo de 15M. Las tres pasadas comparten pesos y solo añaden 1.152 parámetros extra en forma de embeddings por pasada. La capa de atención combina MQA (1 KV por 8 cabezas) con MLA (Multi-Head Latent Attention), y la FFN es un MoE top-2 con un experto compartido. Sobre esta base se añaden componentes como fractal RoPE (γ=1), Elo, Engram (tabla 1024), refinado HRM ×3 con supervisión profunda, cabeza de abstención, XSA y hyper-connections. No incluye Memory Cache.

El entrenamiento se realizó desde cero sobre el dataset UltraX en dos fases de pretraining (246M tokens en el punto 40k y 419M en el 68,25k). Posteriormente se aplicó SFT sobre UltraChat con 82M tokens empaquetados (10k pasos, batch 8, contexto 1024) y una etapa de DPO. El tokenizador es un byte-level Length-MAX (Dong & Su, arXiv:2511.20849) con vocabulario de 16.512 entradas. El estudio principal compara la versión con bucle frente a una sin bucle emparejada por parámetros: la pérdida de validación es 4,195 frente a 4,231, y la repetición en muestras baja de 0,049 a 0,011, evitando el colapso de repetición ("% % %") observado en el modelo sin bucle.

## Capacidades

- Generación de texto en inglés, con continuación de texto en el modelo base y formato ChatML en los checkpoints SFT/DPO.
- Razonamiento muy limitado y conocimiento factual escaso, propio de un modelo de 15M.
- Sin capacidades de código destacadas (el autor lo califica de "weak code").
- Sin soporte declarado de tool calling o function calling.
- Sin capacidad de agente ni razonamiento multi-paso documentada.
- Soporte exclusivo de inglés.
- Mecanismo de abstención implementado en arquitectura (abstain head) y modo de chat mediante ChatML.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- **Validación de pipelines de entrenamiento**: el modelo sirve como smoke-test para comprobar que un stack de tokenización, bucle, MoE y supervisión funcionalidad antes de gastar un presupuesto de cómputo con un modelo de 100M o mayor. Es su propósito declarado.
- **Investigación de transformers con bucle**: permite experimentar con la relación entre profundidad efectiva y parámetros, y reproducir el A/B entre versión con bucle y sin bucle que documenta `FINDINGS.md`.
- **Evaluación de tokenizadores byte-level**: al integrar el tokenizador Length-MAX con vocabulario de 16.512, sirve para comparar dinámicas de tokenización y perplejidad de bytes con otros tokenizadores en un entorno controlado.
- **Estudio de colapso de repetición**: su arquitectura con bucle reduce la repetición frente al modelo sin bucle; puede usarse para investigar regularización de decodificación y métricas de repetición.
- **Prototipos educativos de despliegue local**: con 15,2M parámetros activos cabe en cualquier GPU moderna o incluso CPU, por lo que resulta útil para enseñar el flujo de safetensors, carga de pesos y decodificación con temperatura y top-k.
- **Pruebas de harnesses y leaderboards**: el repo incluye exportación a safetensors y resultados completos sin recorte, pensados para que mantenedores de leaderboards integren el modelo en sus pipelines de evaluación.

## Benchmarks y rendimiento

Resultados completos (sin recorte) reportados por el autor:

| Metric (↓/↑) | base | DPO seg1 | azar |
|---|---|---|---|
| WikiText-2 byte_ppl ↓ | 2,943 | 3,014 | — |
| BLiMP acc ↑ | 0,734 | 0,711 | 0,50 |
| arc_easy acc | 0,335 | 0,325 | 0,25 |
| arc_easy acc_norm | 0,328 | 0,326 | 0,25 |
| arc_challenge acc | 0,182 | 0,179 | 0,25 |
| arc_challenge acc_norm | 0,224 | 0,232 | 0,25 |
| hellaswag acc | 0,267 | 0,269 | 0,25 |
| hellaswag acc_norm | 0,272 | 0,271 | 0,25 |
| winogrande acc | 0,509 | 0,512 | 0,50 |
| piqa acc | 0,533 | 0,554 | 0,50 |
| piqa acc_norm | 0,521 | 0,539 | 0,50 |
| openbookqa acc | 0,126 | 0,138 | 0,25 |
| openbookqa acc_norm | 0,248 | 0,262 | 0,25 |
| boolq acc | 0,378 | 0,397 | 0,50 |
| ArithMark-3.0 acc | 0,345 | 0,322 | 0,25 |
| ArithMark-3.0 acc_norm | 0,347 | 0,327 | 0,25 |

Tamaños de muestra: arc_easy 2376, arc_challenge 1172, hellaswag 10042, winogrande 1267, piqa 1838, openbookqa 500, boolq 3270, arithmark 1000, BLiMP 1800.

El checkpoint base obtiene mejores métricas de lenguaje y de ArithMark; el DPO mejora ligeramente PIQA y BoolQ a costa de perplejidad. La mayoría de benchmarks de opción múltiple se sitúan en torno al nivel de azar.

Estudio con bucle frente a sin bucle (paso 40k, 246M tokens):

| Métrica | Con bucle | Sin bucle |
|---|---|---|
| Val loss | 4,195 | 4,231 |
| Repetición en muestras | 0,011 | 0,049 |

El baseline sin bucle mostró un colapso de repetición de 0,92 con el patrón “% % %” que no apareció en la versión con bucle.

Checkpoint de 68k con límite 200: WikiText-2 byte_ppl 2,937, BLiMP 0,728, arc_easy 0,360, hellaswag acc_norm 0,330, piqa 0,515, boolq 0,365, ArithMark-3.0 acc_norm 0,335 (n=200 en opción múltiple).

## Requisitos de hardware

- VRAM estimada: muy baja. Con ~18,9M parámetros, el modelo ocupa del orden de decenas de MB en FP32 y menos aún en FP16/BF16; incluso en CPU se ejecuta con fluidez.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (GTX 1060 o superior, RTX 20/30/40) va sobrada. También funciona en CPU.
- Cabe en cualquier GPU de consumo y en móvil/embebido si se convierte a formato ligero.
- Opciones de despliegue: el repo proporciona código propio de inferencia (`generate.py`, `safetensors/load.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato de pesos es safetensors/PyTorch, por lo que se requeriría conversión previa para motores estándar.
- Latencia y throughput: no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de comparaciones oficiales con modelos de la misma categoría. Como referencia cualitativa:

| Modelo | Parámetros activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Byrne-15M-Looped | 15,2M (18,9M totales) | 1024 | Apache-2.0 | Hugging Face | Propósito experimental / smoke-test |
| Modelos pequeños de referencia (p. ej. GPT-2 small 124M) | 124M | 1024 | MIT | Amplia | Mucho mayor tamaño, benchmarks no comparados aquí |
| Modelos del autor (Byrne-100M-Ultra-MC) | ~100M | No disponible | No disponible | Hugging Face | Escala similar familia; Byrne-15M es su smoke-test |

No se han encontrado resultados oficiales frente a otros modelos; los benchmarks anteriores del modelo son los únicos datos disponibles.

## Limitaciones y advertencias

- **Naturaleza experimental**: el autor lo describe como un "toy / smoke-test", no como un producto; no debe usarse en producción.
- **Conocimiento y razonamiento débiles**: la mayoría de benchmarks de opción múltiple rondan el azar; el conocimiento factual es mínimo.
- **Riesgo de alucinación alto**: con 15M parámetros y 419M tokens de pretraining, la fidelidad fáctica es muy limitada.
- **Contexto corto**: 1024 tokens; no apto para conversaciones o documentos largos.
- **Idioma**: solo inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será escaso.
- **Sin tool calling ni agentes**: no hay soporte documentado para funciones o razonamiento multi-paso.
- **Licencia Apache-2.0**: permite uso comercial y modificación siempre que se respete el aviso de licencia y atribución; aun así, las limitaciones técnicas desaconsejan el uso comercial.
- **Formato de chat**: los checkpoints SFT/DPO esperan ChatML y son "una sonda, no un producto de chat", según el autor.
- **Caveat de reproducibilidad**: el autor indica que el DPO mejora algunas métricas (PIQA, BoolQ) pero empeora la perplejidad; conviene evaluar cada checkpoint según la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Quazim0t0__Byrne-15M-Looped
- Modelo de referencia Byrne-100M-Ultra-MC: https://huggingface.co/Quazim0t0/Byrne-100M-Ultra-MC
- Paper del tokenizador Length-MAX: https://arxiv.org/abs/2511.20849
- Resultados completos de base: benchmarks/Byrne-15M-Looped.json (en el repositorio)
- Resultados completos de DPO: benchmarks/Byrne-15M-DPOseg1.json (en el repositorio)
- Resultados de 68k con límite 200: benchmarks/Byrne-15M-Looped-base68k-cap200.json (en el repositorio)
- Documentación técnica en el repo: `FINDINGS.md`, `BENCHMARKS.md`, `DECODING-DEFAULTS.md`, `PROVENANCE.md`, `byrne_15m.yaml`
- Código de inferencia y verificación: `generate.py`, `verify.py`, `safetensors/load.py`
