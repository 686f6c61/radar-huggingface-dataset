# ryankim17920/mechanistic-sps-extra

## Resumen

`ryankim17920/mechanistic-sps-extra` es un repositorio de artefactos de investigacion (checkpoints intermedios y "ladders" de embeddings) asociado al paper *Which State Should Prediction Read? A Mechanistic Analysis of State-Prediction Separation* (arXiv:2611.36917). No es un modelo listo para uso en produccion, sino el material auxiliar que alimenta dos analisis concretos del estudio: la trayectoria de conflicto de gradientes entre el flujo de estado y el flujo de prediccion durante el entrenamiento, y la divergencia entre las tablas de embeddings de estado y de prediccion.

Los modelos subyacentes son transformers de arquitectura "two-tower" (dos torres) de 12+12 capas en el caso `tiedattn` (solo atencion compartida) y de 6+6 capas secuenciales en el caso `seq6`, entrenados sobre FineWeb-Edu en ingles hasta 20.000 millones de tokens. El repositorio aporta checkpoints intermedios en 8 puntos de la trayectoria (de 1 a 16B tokens) y tablas de embeddings de 21 checkpoints para dos semillas.

Su relevancia es puramente metodologica: permite reproducir los analisis de interpretabilidad mecanistica del paper sin reentrenar los modelos. Los checkpoints finales de cada modelo reportado viven en el repositorio principal `ryankim17920/mechanistic-sps`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer two-tower (state-prediction separation); variantes 12+12 con atencion compartida y 6+6 secuencial |
| Parametros totales | no disponible (tamano de checkpoint ~1.09 GB en `tiedattn` y ~0.52 GB en `afsps`, pesos en fp32/bf16 no especificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos sin cuantizar en formato `.pt`) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `.pt` (dict de checkpoint de entrenamiento sin estado del optimizador: `model`, `model_args`, `config`, `iter_num`); `emb_ladder.pt` con tablas S/P/H |

## Arquitectura y entrenamiento

Los modelos pertenecen a la familia "state-prediction separation" (SPS): separan el flujo que mantiene el estado de la secuencia del flujo que genera la prediccion, con tablas de embeddings distintas para estado (S) y prediccion (P) mas una cabeza LM (H). Las variantes presentes en este repo son `s_two_tower_w0_equal_tiedattn_20b` (dos torres de 12 capas con atencion compartida), `s_two_tower_afsps_20b` (AF-SPS antes del split fiel, no es un brazo del paper) y `s_two_tower_seq6_20b` / `s_two_tower_seq6_20b_seed2` (6+6 capas secuenciales, dos semillas).

El entrenamiento se realizo sobre `HuggingFaceFW/fineweb-edu` tokenizado, hasta 20.000 millones de tokens, con un punto de ramificacion pre-decay en 18B tokens. Los checkpoints distribuidos corresponden a 1, 2, 3, 4, 6, 8, 12 y 16B tokens (mas el final de 20B en el caso `afsps`). No se especifica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento; el objetivo del entrenamiento es language modeling puro con fines de interpretabilidad mecanistica. La innovacion tecnica destacable es la propia separacion estado-prediccion y su analisis: conflicto de gradientes entre ambos flujos a lo largo del entrenamiento y divergencia de las tablas de embeddings S y P.

## Capacidades

- Generacion de texto en ingles como language model autoregresivo (capacidad secundaria; el proposito del repo es la investigacion).
- Reproduccion de analisis de interpretabilidad mecanistica: trayectoria de gradientes (`a17_trajectory.py`) y divergencia de embeddings (`a21_emb_divergence.py`).
- Inspeccion de tablas de embeddings de estado (S), prediccion (P) y cabeza LM (H) en 21 checkpoints por semilla.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: checkpoints intermedios para estudiar dinamica de entrenamiento; no hay modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de resultados del paper: cargar los checkpoints intermedios con `a17_trajectory.py partB --arm tiedattn` o `--arm afsps` para recalcular el conflicto de gradientes estado-prediccion en cada punto de la trayectoria.
- Analisis de divergencia de embeddings: usar `emb_ladder.pt` de las dos semillas `seq6` con `a21_emb_divergence.py` para medir si la tabla de prediccion P diverge de la tabla de estado S a lo largo de 21 checkpoints.
- Estudio de dinamica de entrenamiento: comparar curvas de perdida y metricas entre 1B y 16B tokens usando `ledger.jsonl` del repositorio de codigo y los checkpoints aqui publicados.
- Auditoria de reproducibilidad: verificar integridad de artefactos mediante los sha256 y tamanos listados en cada `config.json` de run.
- Investigacion academica en interpretabilidad mecanistica: base para experimentos propios sobre separacion estado-prediccion, reutilizando los checkpoints como punto de partida o control.
- Validacion de controles pre-registrados: el paper incluye controles de profundidad, entrada y pre-registrados que se apoyan en estas tablas y checkpoints.
- Docencia y formacion: ilustrar como se manifiesta el conflicto de gradientes entre flujos en un transformer two-tower con datos reales de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no reporta MMLU, HumanEval, GSM8K ni metricas de tarea; su contenido son checkpoints y tablas de embeddings para analisis mecanistico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; los checkpoints `tiedattn` ocupan ~1.09 GB en disco y los `afsps` ~0.52 GB, por lo que la carga en memoria es del orden de 1-2 GB segun precision y overhead.
- `emb_ladder.pt` ocupa 9.74 GB por semilla, lo que requiere al menos ~10-12 GB de RAM/VRAM para cargarlo completo.
- GPU recomendadas: no especificadas; cualquier GPU consumer con >=4 GB de VRAM deberia poder cargar los checkpoints individuales, y >=12 GB para las ladders de embeddings.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 o superiores para checkpoints individuales; para `emb_ladder.pt` se recomienda >=12 GB (RTX 3060 12GB, RTX 4070, etc.).
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI documentado; el uso previsto es via PyTorch y el codigo del repositorio `github.com/RyanKim17920/mechanistic-sps`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (repositorios de checkpoints intermedios para analisis de separacion estado-prediccion). Como referencia interna del propio proyecto, los checkpoints finales estan en `ryankim17920/mechanistic-sps`, pero no son una alternativa externa.

## Limitaciones y advertencias

- No es un modelo para produccion: son checkpoints de investigacion sin pipeline, sin cuantizacion y sin garantias de calidad de generacion.
- Solo ingles; no hay soporte multilingue.
- No se documenta longitud de contexto ni datos de alineamiento (RLHF/DPO), por lo que el comportamiento conversacional no esta caracterizado.
- Riesgo de alucinacion no evaluado; no hay benchmarks de tarea.
- Los checkpoints `.pt` requieren el codigo del repositorio para interpretarse correctamente; las rutas en `config` usan `${DATA_ROOT}` y `provenance` omite host y job id.
- La licencia MIT permite uso comercial, pero el valor practico del artefacto es de investigacion, no de despliegue.
- El run `s_two_tower_afsps_20b` no es un brazo del paper (AF-SPS antes del split fiel); no debe usarse como resultado publicado.
- Los datos de entrenamiento (FineWeb-Edu) pueden introducir sesgos propios del corpus web en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/ryankim17920/mechanistic-sps-extra
- Repositorio principal (checkpoints finales): https://huggingface.co/ryankim17920/mechanistic-sps
- Paper: https://arxiv.org/abs/2611.36917
- Codigo: https://github.com/RyanKim17920/mechanistic-sps
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
