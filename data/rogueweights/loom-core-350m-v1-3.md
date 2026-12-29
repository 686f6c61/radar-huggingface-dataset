# RogueWeights/Loom-Core-350M-v1.3

## Resumen

Loom-Core-350M-v1.3 es un modelo de razonamiento de 338.5 millones de parametros desarrollado por RogueWeights, entrenado desde cero con una arquitectura de transformer en bucle (*looped transformer*) denominada `LoomVResLoopV13Induct`. El modelo combina un preludio de 2 capas, un nucleo en bucle de 4 capas que se repite `k` veces y una salida de 2 capas, lo que da una profundidad efectiva configurable entre 12 y 68 capas con una dimension oculta de 1536 y 32K tokens de vocabulario BPE.

La propuesta tecnica gira en torno a dos ideas: la puerta Householder Block-Orthogonal que preserva el subespacio `V0` y la induccion esferica NoPE con ancho `w=3`, que permiten repetir el nucleo sin deriva rotacional medible (deriva `V0` reportada como `0.00000` en el primer bucle). Ademas incorpora cuatro *cartuchos* de conocimiento intercambiables en caliente y con cero FLOP adicionales (`tensor_math`, `mlx_pytorch`, `exp_design`, `bash_git_sql`), de 14 MB cada uno en FP32, que se pliegan sobre el modelo base sin modificar sus pesos.

El modelo es relevante ahora porque demuestra una via practica de razonamiento iterativo con halting adaptativo covariante y despliegue nativo en Apple Silicon via MLX, alcanzando 157.1 tok/s con cuantizacion de 4 bits en `k=4`. Su enfoque no es el recuerdo enciclopedico, sino el razonamiento algoritmico multi-salto, la fidelidad de copia en contexto largo y el intercambio de habilidades especificas sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (`LoomVResLoopV13Induct`): 2 capas de preludio + 4 capas de nucleo en bucle × k + 2 capas de salida (12–68 capas efectivas), `d=1536`, 24 cabezas de consulta / 6 KV |
| Parametros totales | 338.5M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (1.35 GB), GeoQ4 de 4 bits con proteccion de salida (491.5 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa una arquitectura de transformer en bucle con un nucleo de 4 capas reutilizado hasta `k=16` iteraciones, lo que permite escalar la profundidad efectiva de 12 a 68 capas sin aumentar el numero de parametros. El vocabulario es un BPE de 32K tokens y la atencion usa 24 cabezas de consulta con 6 cabezas KV. Dos mecanismos sostienen la estabilidad del bucle: una puerta Householder Block-Orthogonal con `n_blocks=2` que preserva el subespacio inicial `V0` (la deriva rotacional en el primer bucle se reporta como `0.00000`), y una induccion esferica NoPE de ancho `w=3` junto con una penalizacion de monotonia de bucle `w_mono=0.05`.

El entrenamiento se compara con la version anterior (v1.2) con un presupuesto de 3.67B tokens en ambos casos. No se detallan en la informacion disponible la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sistema de *cartuchos* permite acoplar modulos especializados (`tensor_math`, `mlx_pytorch`, `exp_design`, `bash_git_sql`) con cero deriva sobre el modelo base, y el halting adaptativo covariante decide dinamicamente cuantas iteraciones del bucle ejecutar.

## Capacidades

- Razonamiento multi-salto: 100% de acierto en cadenas 1, 2 y 3-hop no vistas para `k=3..16`; 53.1% en 4-hop fuera de distribucion con `k=16`.
- Copia de contexto: fidelidad del 100% tanto en copia corta como en copia 3× larga, mantenida hasta `k=16` (68 capas efectivas).
- Trazado de codigo: 60.9% en trazas Python de 4 pasos y 32.8% en variantes OOD de 8 pasos.
- Trazas de permutacion sobre el grupo `S_5` disjunto: 21.9% y 12.5% en los conjuntos P1 y P2.
- Halting adaptativo covariante: el modelo decide el numero de iteraciones del bucle en tiempo de inferencia (113.5 tok/s con halting frente a 157.1 tok/s en `k=4` fijo en Apple Silicon con GeoQ4).
- Cartuchos de conocimiento intercambiables en caliente para matematicas tensoriales, MLX/PyTorch, diseno de experimentos y bash/git/SQL.
- Auditoria estatica con `scry` en CPU puro, sin GPU, incluyendo verificacion de salud de cabezas (0 de 192 cabezas muertas).
- No hay informacion disponible sobre soporte de tool calling, capacidades de agente, modo thinking o capacidades multimodales.

## Casos de uso

- Razonamiento multi-salto sobre grafos o bases de conocimiento: con 100% en cadenas 3-hop y 53.1% en 4-hop OOD, el modelo es adecuado para consultas encadenadas sobre relaciones de entidades donde se necesita seguir varios saltos logicos sin perder trazabilidad.
- Ejecucion y trazado de codigo en pipelines de verificacion: su 60.9% en trazas Python de 4 pasos permite usarlo como modulo de seguimiento simbolico dentro de flujos de validacion donde se ejecutan fragmentos cortos de codigo y se verifica el estado final.
- Verificacion de propiedades algebraicas: la traza sobre permutaciones de `S_5` y los cartuchos de `tensor_math` lo hacen util para comprobar identidades tensoriales o derivaciones de grupos finitos en pipelines de test automatizados.
- Copia fiel de contexto largo: con 100% de fidelidad en copia 3× larga hasta `k=16`, puede usarse para tareas de reescritura exacta, transcripcion de fragmentos o extraccion de texto sin parafraseo donde la precision literal es critica.
- Despliegue local en Apple Silicon: con 157.1 tok/s en GeoQ4 y MLX, encaja en aplicaciones de escritorio o portatiles Mac para asistentes de codigo y razonamiento offline sin dependencia de la nube.
- Generacion asistida de consultas SQL y scripts de shell/git: el cartucho `bash_git_sql` permite acoplarlo como modulo de autocompletado de comandos o de validacion de scripts en entornos de desarrollo locales.
- Auditoria de modelos en CPU: la herramienta `scry` en CPU puro sobre el safetensors permite inspeccionar salud de pesos y violaciones de ortogonalidad en entornos sin GPU, util para CI de modelos.

## Benchmarks y rendimiento

Datos publicados en la model card comparando v1.3 frente a v1.2 con presupuesto de entrenamiento igualado de 3.67B tokens:

| Metrica | v1.2 mejor | v1.3 | Ganancia |
|---|---:|---:|---:|
| Razonamiento 1/2/3-hop no visto | 100/100/100% (`k=4`) | 100/100/100% (`k=3..16`) | Un bucle antes |
| 4-hop / 5-hop / 6-hop OOD zero-shot | 51.6 / 37.5 / ~30% | 53.1 / 42.2 / 35.9% (`k=16`) | +1.5 / +4.7 / ~+5.9 pp |
| Copia corta / 3× larga (`k=2..16`) | 100 / 100% | 100 / 100% | Plano hasta 68 capas |
| Trazas Python 4 pasos / 8 pasos OOD | 53.1 / 29.7% | 60.9 / 32.8% | +7.8 / +3.1 pp |
| Trazas de permutacion `S_5` (P1/P2) | 15.6 / 9.4% | 21.9 / 12.5% | +40% / +33% |
| Deriva rotacional `V0` en bucle 1 | 0.36–0.40 | 0.00000 | Exacta (`u1, du ⊥ v0_hat`) |
| Salud de cabezas (`scry` estatico) | 0 / 192 muertas | 0 / 192 muertas | 31.0× Split-RAM `V0`, regulador 4×4 a 0.97034 |
| Throughput en Apple Silicon (GeoQ4) | no disponible | 157.1 tok/s (`k=4`) | 113.5 tok/s con halting covariante (1.72× más rápido) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros benchmarks estandar de uso general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.35 GB en FP32 y 491.5 MB en GeoQ4 (mas overhead de runtime MLX).
- GPU recomendadas: el runtime de inferencia documentado es MLX sobre Apple Silicon; no se indica compatibilidad con CUDA, A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en chips Apple Silicon con MLX; el registro/auditoria con `scry` corre en CPU puro en cualquier sistema operativo.
- Opciones de despliegue: `rogueweights/loom` (v0.7.0+) para inferencia con MLX; `rogueweights/scry` (v0.6.0+) para auditoria estatica; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 157.1 tok/s en Apple Silicon con GeoQ4 y `k=4`; 113.5 tok/s con halting covariante adaptativo (1.72× más rapido que la configuracion fija).

## Comparativa con modelos similares

No se han publicado en la informacion disponible modelos comparables de la misma categoria (transformers en bucle de ~350M con cartuchos intercambiables). La unica referencia directa es la version anterior del propio modelo:

| Modelo | Parametros | Profundidad efectiva | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Loom-Core-350M-v1.3 | 338.5M | 12–68 capas (`k=2..16`) | Apache-2.0 | HF |
| Loom-Core-350M-v1.2 | no disponible | hasta 68 capas (`k=4` para 3-hop) | no disponible | HF (referencia) |
| Otros modelos similares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escala base de 338.5M: el modelo esta disenado para razonamiento algoritmico, multi-salto y cartuchos intercambiables, no para recuerdo enciclopedico amplio; el conocimiento del mundo sera limitado.
- Rendimiento moderado en cadenas OOD mas alla de 3 saltos: 53.1% en 4-hop, 42.2% en 5-hop y 35.9% en 6-hop, insuficiente para uso autonomo sin verificacion.
- Trazas de permutacion `S_5` y trazas Python de 8 pasos siguen por debajo del 33%; no es fiable en razonamiento simbolico de mas de 4-6 pasos.
- Inferencia en vivo restringida a Apple Silicon con MLX; no hay soporte documentado para CUDA ni para runtimes habituales (vLLM, llama.cpp, Ollama, TGI).
- La longitud de contexto no esta publicada, por lo que no se puede planificar su uso en contextos largos sin validacion previa.
- Los cartuchos tienen 14 MB cada uno y cubren dominios muy especificos; fuera de esos dominios el modelo base no hereda la habilidad.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el fichero `LICENSE` y `NOTICE` del repositorio.
- Riesgo de alucinacion inherente a modelos pequenos; las puntuaciones en tareas OOD confirman que no conviene usar la salida sin validacion.
- Modelo con 0 descargas y 0 likes en el momento de la publicacion: no existe todavia evidencia comunitaria independiente de su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RogueWeights/Loom-Core-350M-v1.3
- Repositorio de runtime: https://github.com/rogueweights/loom
- Repositorio de auditoria: https://github.com/rogueweights/scry
- Sitio del autor: https://rogueweights.com
