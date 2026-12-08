# RumiFold/rumifold-rl

## Resumen

RumiFold-RL es un conjunto de pesos entrenados mediante aprendizaje por refuerzo que actúan como "writers" (escritores) sobre el modelo congelado RumiFold, un sistema de predicción de estructura de proteinas. El modelo no predice la estructura directamente: recibe las características de una proteina (generadas por ESM-C 6B) y emite un programa Python corto y ejecutable que, al correrlo, produce la traza C-alpha de la proteina. Lo desarrolla el usuario RumiFold y se distribuye bajo licencia Apache 2.0.

Tecnicamente, cada checkpoint contiene unos 388 millones de parametros entrenables: un adaptador LoRA de rango 128 montado sobre Qwen3-8B, junto con un "reader" indexado por residuo. Los pesos se apoyan en la carpeta congelada `rumifold-95k` del repositorio RumiFold_Models y requieren caracteristicas de ESM-C 6B como entrada. El repositorio incluye dos writers: G3B coarse-to-fine, que alcanza un TM-score de 0,755 en FoldBench monomero (L ≤ 600), y v12, con 0,496.

El modelo es relevante por su enfoque poco habitual: en lugar de una salida estructurada directa, genera codigo ejecutable que reconstruye la geometria de la proteina, lo que permite inspeccionar, reparar y depurar la prediccion. Esta pensado para investigadores en biologia computacional y plegamiento de proteinas que quieran experimentar con prediccion basada en generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre Qwen3-8B + reader indexado por residuo |
| Parametros totales | ~388M entrenables (adaptador LoRA + reader); modelo base Qwen3-8B congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch pickle (`torch.load(..., weights_only=False)`) con claves `reader`, `state_source`, `adapt_mode`, `state_dict` |

## Arquitectura y entrenamiento

El sistema combina tres piezas: un extractor de caracteristicas congelado (ESM-C 6B), un modelo de lenguaje base congelado (Qwen3-8B) sobre el que se entrena un adaptador LoRA de rango 128, y un reader indexado por residuo que consume las caracteristicas. El entrenamiento se realiza mediante aprendizaje por refuerzo, segun indican los tags y el pipeline declarado (`reinforcement-learning`). El objetivo del entrenamiento es que el writer emita programas Python ejecutables que reproduzcan la traza C-alpha de la proteina.

Hay dos variantes de writer: G3B coarse-to-fine, que aplica una estrategia de refinamiento progresivo y alcanza 0,755 de TM-score en FoldBench monomero (0,795 con reparacion de footer para secuencias de longitud inferior a 625), y v12, un writer basado en motivos y angulos con retroalimentacion de ejecucion que obtiene 0,496. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el algoritmo de RL empleado.

## Capacidades

- Generacion de codigo ejecutable: produce programas Python cortos que, al ejecutarse, emiten la traza C-alpha de una proteina.
- Prediccion de estructura de proteinas a partir de caracteristicas ESM-C 6B.
- Refinamiento coarse-to-fine en la variante G3B, con reparacion de footer opcional.
- Retroalimentacion de ejecucion en la variante v12 para corregir programas generados.
- Uso de un reader indexado por residuo para alinear la salida con la secuencia de entrada.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prediccion de estructura de proteinas monomericas: ejecutar `predict.py` con las caracteristicas ESM-C y la secuencia para obtener un PDB con la traza C-alpha, usando el writer G3B con `--repair` para maximizar el TM-score.
- Investigacion en plegamiento: comparar las estrategias coarse-to-fine (G3B) y basada en motivos y angulos (v12) sobre el mismo conjunto de proteinas para estudiar el efecto del esquema de generacion.
- Reproducibilidad y auditoria: al ser la salida un programa Python, es posible inspeccionar y depurar el codigo generado para entender por que una prediccion diverge de la estructura de referencia.
- Generacion de estructuras candidatas para docking: usar las trazas C-alpha como punto de partida en pipelines de acoplamiento molecular o cribado virtual.
- Docencia y experimentacion: servir de base para practicas sobre RL aplicado a dominios cientificos y sobre generacion de codigo ejecutable como interfaz de modelos.
- Integracion en pipelines de biologia estructural: automatizar la prediccion por lotes de proteinas de hasta 600 residuos y alimentar bases de datos internas con estructuras candidatas.

## Benchmarks y rendimiento

| Writer | FoldBench monomero TM (L ≤ 600) | Notas |
|---|---|---|
| G3B coarse-to-fine | 0,755 | 0,795 con reparacion de footer, L < 625 |
| v12 (motivos/angulos + feedback de ejecucion) | 0,496 | sin reparacion documentada |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el sistema requiere cargar Qwen3-8B (base congelado) ademas de los ~388M parametros del writer y las caracteristicas de ESM-C 6B, lo que implica un consumo considerable.
- GPU recomendadas: no disponibles en la model card; por el tamano del modelo base, se necesitarian GPU de clase profesional (A100, H100) o GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) segun cuantizacion.
- Cabe en GPU de consumo: no confirmado; depende de la cuantizacion de Qwen3-8B y del modelo ESM-C 6B.
- Opciones de despliegue: el repositorio proporciona `scripts/predict.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RumiFold-RL (G3B) | ~388M entrenables + Qwen3-8B base | no disponible | RL + generacion de codigo sobre RumiFold congelado | Apache 2.0 | Hugging Face |
| AlphaFold 2 | no disponible | no disponible | Prediccion directa de estructura | no disponible | Codigo abierto con restricciones |
| ESMFold | no disponible | no disponible | Prediccion directa con ESM | no disponible | Hugging Face |
| Boltz-1 | no disponible | no disponible | Prediccion directa de estructura y complejos | no disponible | Codigo abierto |

No se dispone de datos comparativos de rendimiento homogeneos en la informacion proporcionada; la comparativa se limita a enfoque y licencia.

## Limitaciones y advertencias

- Dependencia de ESM-C 6B: sin las caracteristicas de entrada no es posible ejecutar el modelo.
- Requiere la carpeta congelada `rumifold-95k` del repositorio RumiFold_Models, lo que anade una dependencia externa.
- Los checkpoints son pickles de PyTorch cargados con `weights_only=False`, lo que implica riesgos de seguridad al cargar pesos de origen no verificado.
- El rendimiento cae notablemente en la variante v12 (0,496 de TM-score) frente a G3B (0,755).
- La evaluacion se limita a FoldBench monomero con L ≤ 600; el comportamiento en proteinas mas largas o complejos no esta documentado.
- No se documentan sesgos, tasas de alucinacion ni limitaciones idiomaticas (el modelo no es de proposito general).
- Uso comercial permitido por Apache 2.0, pero sujeto a las licencias del modelo base Qwen3-8B y de ESM-C 6B, que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/RumiFold/rumifold-rl
- Repositorio de modelos base: https://huggingface.co/RumiFold/RumiFold_Models
- Codigo, uso y scripts de benchmark: GitHub `kevinlu4588/rumifold-rl`
- Modelo base del adaptador: https://huggingface.co/Qwen/Qwen3-8B
