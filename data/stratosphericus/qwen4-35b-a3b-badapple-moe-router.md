# stratosphericus/Qwen4-35B-A3B-BadApple-MoE-Router

## Resumen

Qwen4-35B-A3B-BadApple-MoE-Router es un fine-tune artistico y experimental del modelo multimodal Qwen/Qwen4-35B-A3B publicado por el usuario stratosphericus. No es un modelo para uso general: se trata de una demostracion tecnica en la que unicamente se han reentrenado los 40 routers del MoE (las matrices `mlp.gate.weight`, 20,97 millones de parametros, un 0,037% del total de 56,82 mil millones), manteniendo congelado el resto de pesos. El objetivo es que, mediante entradas de tokens de control en chino, los expertos Top-8 que cada capa selecciona durante un forward pass normal dibujen los fotogramas del videoclip *Bad Apple!!* sobre una rejilla de 80 × 124 expertos.

El modelo conserva la arquitectura Qwen4 MoE con capacidad image-text-to-text, pero su comportamiento conversacional queda degradado por diseno: los routers han sido reorientados para iluminar una "lampara" de expertos, no para responder con calidad. El autor advierte explicitamente que la calidad de chat general no se ha evaluado y se espera mucho peor que la del modelo original.

Su relevancia es divulgativa y de investigacion: demuestra que el enrutamiento de un MoE puede manipularse de forma determinista con un coste de entrenamiento minimo (solo el 0,037% de los parametros) y sirve como herramienta didactica para visualizar como funciona el gate de un transformer disperso de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), clase `Qwen4MoeForConditionalGeneration` |
| Parametros totales | 56.823.261.843 (56,82 B) |
| Parametros activos | no disponible (Top-8 expertos por capa segun routers; total de expertos por capa 256) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en 4-bit RTN (grupo 64); resto en BF16. Routers en BF16 |
| Idiomas soportados | no disponible (los tokens de control son caracteres chinos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards `model-000XX-of-00033.safetensors`), mas `router_40layers_bf16.safetensors` (42 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso (MoE) multimodal de Qwen con 40 capas, cada una con 256 expertos y enrutamiento Top-8. En este fine-tune solo se reentrenan los routers capa a capa, de L0 a L39, sobre las entradas reales producidas por las capas ya finalizadas; el resto de pesos permanece congelado. La rejilla de visualizacion asigna los expertos 0-123 a la fila `2L` y los expertos 124-247 a la fila `2L+1`, generando 80 filas × 124 columnas; los expertos 248-255 actuan como ranuras inactivas en una columna lateral.

El entrenamiento usa 14.200 tokens de control (caracteres chinos de uno y dos caracteres), uno por cada par (capa, codigo), donde un codigo es una forma de 8 expertos vecinos (barra 1×8 o bloque 2×4, 355 codigos por capa). Cada fotograma se divide en 40 tiras, se cubre con codigos y los tokens correspondientes forman una secuencia de entrada independiente (4.005.376 tokens en total, sin plantilla de chat ni token BOS). El objetivo es que cada token de control seleccione exactamente sus 8 expertos en su propia capa y solo las ranuras 248-255 en las otras 39 capas. La precision reportada es de 132.250 decisiones discrepantes sobre 160.215.040 (0,08%), visibles como puntos dispersos en el video. La reproducibilidad batched frente a batch-1 fue de 1.114.304 de 1.114.480 conjuntos Top-8 identicos.

## Capacidades

- Generacion de texto y razonamiento: tecnicamente heredadas del modelo base, pero degradadas por el reentrenamiento de routers; no evaluadas.
- Vision / image-text-to-text: el pipeline declarado es image-text-to-text, aunque el fine-tune se centra en el enrutamiento de lenguaje.
- Control determinista de enrutamiento: capacidad central del modelo; permite forzar que un token active un conjunto concreto de 8 expertos en una capa concreta.
- Visualizacion de atencion MoE: genera una rejilla de 80 × 124 celdas iluminadas a partir de la salida Top-8 de los routers.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; los tokens de control son chinos.
- Capacidades especiales: modo "lampara" (Bad Apple) con tokens de control, scripts de reproduccion (`run_lamp.py`, `merge_router.py`, `load_q4.py`).

## Casos de uso

- Demostracion educativa de enrutamiento MoE: usar `run_lamp.py` sobre fotogramas concretos para mostrar en clase o en un articulo como el gate Top-8 selecciona expertos capa a capa.
- Investigacion sobre manipulabilidad de routers: estudiar hasta que punto es posible reorientar el enrutamiento de un MoE de 56 B con solo 20,97 M de parametros entrenados.
- Visualizacion artistica generativa: producir la rejilla de "lamparas" del video *Bad Apple!!* como pieza de arte digital o demo interactiva.
- Benchmark de estabilidad de inferencia: comparar la reproducibilidad batched frente a batch-1 usando los logs de enrutamiento publicados.
- Auditoria de seguridad de modelos abiertos: analizar el riesgo de que un tercero modifique el comportamiento de un modelo grande mediante fine-tune de componentes internos.
- Reproduccion de experimentos: cargar los routers sobre el checkpoint oficial `c93e56b` y validar la salida contra `display.npz`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento reportados son de fidelidad del enrutamiento:

| Metrica | Valor |
|---|---|
| Decisiones token-capa | 160.215.040 (4.005.376 tokens × 40 capas) |
| Decisiones discrepantes del diseno | 132.250 (0,08%) |
| Replay batch-1 vs batched (40 fotogramas) | 1.114.304 / 1.114.480 conjuntos Top-8 identicos |

## Requisitos de hardware

- VRAM estimada: el run publicado usa expertos enrutados en 4-bit RTN (grupo 64) y el resto en BF16, con un perfil de 40/80 GB de GPU segun `load_q4.py`.
- GPU recomendadas: A100 80 GB (configuracion del run publicado); una GPU de 40 GB puede servir con el cargador de bajo consumo.
- GPU de consumo: no cabe en GPUs consumer tipicas (RTX 4090 24 GB) en la configuracion descrita; el modelo completo en BF16 requiere mucho mas que 80 GB.
- Despliegue: transformers 5.26.0 con `Qwen4MoeForConditionalGeneration.from_pretrained`; scripts `run_lamp.py`, `merge_router.py` y `load_q4.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BadApple-MoE-Router | 56,82 B (20,97 M reentrenados) | no disponible | Demo artistica de enrutamiento MoE | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,82 B | no disponible | Modelo multimodal MoE de proposito general | Apache-2.0 | Hugging Face |
| Otros fine-tunes de router MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Calidad de chat degradada por diseno: los routers desplazan texto normal hacia expertos inusuales; el autor no evaluo la calidad conversacional.
- No apto para produccion: es una demo artistica, no un modelo de proposito general.
- Sesgos: no documentados, pero heredados del modelo base y del dataset de tokens chinos de control.
- Riesgo de alucinacion: no evaluado; previsiblemente alto por la reorientacion de routers.
- Limitaciones de idioma: los tokens de control son caracteres chinos; no se declaran idiomas soportados.
- Restricciones de licencia: el codigo y pesos siguen Apache-2.0, pero los fotogramas derivados de *Bad Apple!!* (Alstroemeria Records, PV de あにら) son para uso fan / investigacion no comercial.
- Dependencia de version: requiere transformers 5.26.0 y el commit `c93e56b` del modelo base para reproducir resultados.
- Reproducibilidad: el 0,08% de decisiones discrepantes introduce puntos dispersos en la visualizacion.

## Enlaces

- Hugging Face: https://huggingface.co/stratosphericus/Qwen4-35B-A3B-BadApple-MoE-Router
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Video (Bilibili): https://www.bilibili.com/video/BV1DECpz6EaV/
- Logs de enrutamiento (Kaggle): https://www.kaggle.com/datasets/yaoli202420700/qwen4-moe-router-lamp-logs
- Codigo de entrenamiento y notas (gist): https://gist.github.com/BH3GEI/119a1c403065fafe9a98770ca5cefb02
