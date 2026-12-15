# robbiethompson2018/nd-rl-checkpoints

## Resumen

`robbiethompson2018/nd-rl-checkpoints` es un repositorio de checkpoints experimentales de modelos pequenos de demostracion automatica en deduccion natural, publicados por el usuario `robbiethompson2018` como parte de un flujo de trabajo de "autoresearch" sobre pretraining y aprendizaje por refuerzo (nd-rl). No se trata de un modelo empaquetado para inferencia directa, sino de un archivo de pesos en formato PyTorch (`state_dict`) junto con resumenes de experimentos, datasets y codigo fuente de entrenamiento.

El repositorio ocupa 115,0 GB y contiene multiples ejecuciones (`runs/<run>/`) con checkpoints por etapa: `pretrain.pt` (tras el pretraining), `rl_round_XX.pt` (tras cada ronda de RL) y `final.pt` (tras pretraining y RL con evaluacion final). Tambien incluye datasets en JSONL comprimido con teoremas de deduccion natural verificados con Lean, pensados para experimentos de RL de horizonte largo.

Su relevancia es acotada y de caracter experimental: sirve como material reproducible para investigacion en RL aplicado a demostracion formal, pero no ofrece pesos listos para uso con `transformers`, no declara licencia ni idiomas soportados y no proporciona configuracion de arquitectura embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica; los checkpoints no embeben configuracion completa de arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en punto flotante sin cuantizar documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch `state_dict` (`pretrain.pt`, `rl_round_XX.pt`, `final.pt`); no es un paquete `from_pretrained` de Transformers |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los modelos (tipo de transformer, numero de capas, dimensiones, atencion, etc.). Indica explicitamente que los checkpoints no embeben una configuracion completa de arquitectura y que no se debe asumir que todas las ejecuciones usen la misma. Para reconstruir el modelo hay que emparejar el codigo fuente: la mayoria de directorios de ejecucion incluyen `source/` con `pretrain.py`, `harness.py` y `remote.sh`; en ejecuciones tempranas el directorio `sources/` contiene implementaciones disponibles y hay que emparejar los primeros 12 caracteres hexadecimales del SHA-256 del fichero con `pretrain_sha` del resumen de la ejecucion. `baseline.py` corresponde a las ejecuciones `001_gpu-batching`, `010_replicate-seed1` y `s20_baseline_*`.

El entrenamiento combina pretraining y rondas de RL. El fork externo de entrenamiento es `dan-pandori/nd-takehome`, fijado por `FORK_COMMIT` en cada `source/remote.sh`: `ab629c7d2cdf3dc50d471e302d14643ba0782749` para ejecuciones anteriores a 098 y `51604b3feaa5e66821d1faba22238fe6d96d46d0` (con tokenizer y recompensa de Lean 4) desde 098 en adelante. Los datasets incluyen teoremas de deduccion natural de hasta 10 atomos con 3-10 premisas, certificados como necesitados de al menos 20 lineas de cuerpo, teoremas con longitudes minimas exactas 2-19, y pruebas de 35-80 lineas con cota inferior de firma; todas las pruebas fueron verificadas con Lean. No se documentan numero de tokens de entrenamiento, composicion completa del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de demostraciones de deduccion natural en logica proposicional de pequena escala (hasta 10 atomos, 3-10 premisas segun los datasets).
- Resolucion de teoremas con pruebas certificadas por Lean, orientadas a longitudes de cuerpo de 20 o mas lineas.
- Entrenamiento con aprendizaje por refuerzo sobre objetivos de demostracion de horizonte largo (`long-rl-20261014`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el RL apunta a cadenas de prueba largas, pero no se documenta un modo agente.
- Capacidades multilingues: no disponibles; el unico idioma implicado es el lenguaje formal de Lean.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en RL para demostracion formal: usar los checkpoints `rl_round_XX.pt` y `final.pt` para reproducir curvas de aprendizaje por ronda de RL y comparar estrategias de recompensa, dado que cada `summary.json` registra estado, hashes de fuente, presupuestos y resultados de evaluacion.
- Estudio de pretraining frente a RL: comparar `pretrain.pt` con `final.pt` dentro de una misma ejecucion para aislar la contribucion del RL sobre el pretraining en tareas de deduccion natural.
- Reproduccion de experimentos con semillas multiples: a partir de la ejecucion 012 cada semilla es un directorio `runs/<experiment>_s<seed>` y `runs/<experiment>` contiene el resumen agregado multi-semilla, lo que permite analisis de varianza entre semillas.
- Desarrollo de pipelines de verificacion con Lean: los datasets `long-proofs-20261013` y `long-rl-20261014` (con `pretrain.jsonl.gz`, `rl`, `dev` y `holdout`) sirven para entrenar y evaluar modelos de prueba con verificacion formal, incluyendo premisas distractor.
- Benchmarking interno de harness: usar los `summary.json` para comparar ejecuciones bajo el mismo hash de harness y presupuesto; la model card advierte que puntuaciones con distinto hash de harness o presupuesto no son directamente comparables.
- Base para modelos pequenos de razonamiento simbolico: los pesos pueden servir como inicializacion para experimentos de deduccion natural en dominios acotados, siempre que se reconstruya la arquitectura desde `source/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la metrica de autoresearch se calcula sobre teoremas de desarrollo y no constituye un benchmark final de held-out, y que las puntuaciones entre distintos hashes de harness o presupuestos no deben tratarse como directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano de los modelos no se documenta y el repositorio completo ocupa 115,0 GB, pero ese total incluye multiples ejecuciones, etapas y datasets, no un unico modelo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se provisiona servicio de inferencia ni GPU alojada; la carga se hace con `torch.load(..., map_location='cpu', weights_only=True)` y hay que construir la arquitectura correspondiente y cargar `checkpoint['state']`, usando `checkpoint['tok_mode']` para el modo de tokenizer. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (demostracion formal con RL en deduccion natural) ni datos de rendimiento que permitan una comparacion.

## Limitaciones y advertencias

- Los checkpoints son `state_dict` crudos de PyTorch, no paquetes `from_pretrained` de Transformers; requieren reconstruir la arquitectura manualmente desde el codigo fuente.
- No contienen estado de optimizador ni de RNG, por lo que no permiten reanudar el entrenamiento de forma exacta.
- No embeben configuracion completa de arquitectura y no se debe asumir que todas las ejecuciones compartan la misma.
- Licencia no disponible: no hay autorizacion explicita para uso comercial ni para redistribucion; debe tratarse como material experimental sin licencia declarada.
- Idiomas no disponibles: el modelo esta orientado a lenguaje formal de Lean, no a texto natural multilingue.
- La metrica de autoresearch usa teoremas de desarrollo y no es un benchmark final de held-out.
- Las puntuaciones entre distintos hashes de harness o presupuestos no son directamente comparables.
- Ejecuciones tempranas pueden tener solo `final.pt` o ningun peso; `previous_attempts/` contiene un intento archivado y cancelado cuyo rerun es el puntuado.
- Riesgo de alucinacion en pruebas: no hay datos publicados sobre tasas de error; las pruebas de los datasets estan verificadas con Lean, pero no se documenta la fiabilidad de las generaciones del modelo.
- Sesgos conocidos: no disponible.
- El repositorio no ofrece servicio de inferencia ni GPU alojada.

## Enlaces

- Hugging Face: https://huggingface.co/robbiethompson2018/nd-rl-checkpoints
- Fork de entrenamiento externo: `dan-pandori/nd-takehome` (commits `ab629c7d2cdf3dc50d471e302d14643ba0782749` y `51604b3feaa5e66821d1faba22238fe6d96d46d0`)
- Documentacion de datasets en el repositorio nd-rl: `docs/DATASETS.md` (no se proporciona URL)
- Codigo de construccion de datasets: `code/experiments/current/<name>/` en el repositorio nd-rl (no se proporciona URL)
