# wdashidsdfd/Spectral-Law-GSchur

## Resumen

Spectral-Law (`G-Schur`) es un repositorio de investigación publicado por el usuario `wdashidsdfd` que implementa un marco de análisis espectral para predecir distorsión por compresión y asignar presupuestos de poda por capa sin entrenamiento. No es un modelo de lenguaje ni una red neuronal entrenada: es un conjunto de algoritmos (predicción de distorsión `G-Schur`, asignación KKT por agua corriente y regularización OAS basada en Marchenko-Pastur) que se aplica sobre modelos PyTorch existentes. El repositorio incluye scripts de evaluación, resultados JSON auditados y dos checkpoints PINN de fluidos como material de demostración.

El paquete se posiciona como una herramienta de diagnóstico "zero-training" y "zero-free-parameter": requiere una única pasada de calibración sin etiquetas (entre 0,02 y 1,66 s) para predecir la pérdida de calidad al comprimir cada capa de un modelo, y para calcular automáticamente cuántos canales conservar en cada capa bajo un presupuesto global de cómputo. Es relevante porque propone una alternativa determinista y barata a los métodos de poda basados en búsqueda o reentrenamiento.

El repositorio pesa 0,0 GB y su licencia es Apache 2.0. No declara idiomas soportados ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (marco algorítmico sobre modelos PyTorch; incluye checkpoints PINN de fluidos como material de demostración) |
| Parametros totales | No disponible (los checkpoints PINN incluidos pesan 8,0 MB y 210 KB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (documentación en chino e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt` para los checkpoints PINN); resultados en JSON |

## Arquitectura y entrenamiento

El componente central es `src/spectral_law_core.py`, que implementa tres procedimientos: (1) predicción de distorsión por compresión mediante complemento de Schur generalizado (`G-Schur`), sin parámetros ajustables; (2) asignación de presupuesto por capa resolviendo un problema KKT de "water-filling" lagrangiano; y (3) diagnóstico de expansión de autovalores Marchenko-Pastur para guiar una regularización de covarianza OAS en el caso de muestras finitas. El motor `src/spectral_oracle.py` expone una API `SpectralOracle` que acepta cualquier `nn.Module` y una función de forward sin etiquetas.

No se trata de un modelo entrenado con un corpus: no hay datos de entrenamiento, RLHF ni DPO. La evaluación se realizó sobre 316 puntos de medición repartidos en 5 dominios y 16 familias de modelos (Transformers, PINN, PDE de fluidos, pose 3D y "laboratorio de activaciones"), según los JSON de `results/`.

## Capacidades

- Predicción de distorsión por compresión `G-Schur` por capa con cero parámetros libres (R² = 0,9743 global; Spearman ρ = 0,9845; MAPE = 17,3 %).
- Predicción por dominio con R² entre 0,903 y 0,979 sin reajuste dentro del dominio.
- Asignación KKT de presupuesto de poda por capa frente a poda uniforme, con reducción de error reportada de entre el 16,6 % y el 76,8 % según el modelo y el presupuesto.
- Regularización OAS guiada por Marchenko-Pastur para `G-Schur` en muestras finitas, con reducción de degradación de 5,3× a 15,4×.
- Diagnóstico plug-and-play sobre modelos PyTorch arbitrarios en menos de 2 segundos.
- Generación de vídeos y figuras 1080p en inglés y chino a partir de los JSON de resultados.
- No incluye generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Poda de modelos de visión en producción: usar `SpectralOracle` sobre un ViT o DINOv3 para obtener, en una sola pasada sin etiquetas, el número óptimo de canales a conservar por capa bajo un presupuesto de cómputo, evitando búsquedas iterativas.
- Compresión de decodificadores de pose 3D: aplicar la predicción `G-Schur` y la asignación KKT a decodificadores como los de GVHMR o SAM 3D Body para reducir parámetros manteniendo el error de reconstrucción dentro de un margen medido (MAPE de 1,8 % en el barrido de SAM 3D Body).
- Diagnóstico rápido de sensibilidad a compresión: ejecutar `spectral_oracle.py --demo` sobre un `nn.Module` propio antes de decidir una estrategia de cuantización o poda, obteniendo curvas de distorsión previstas por capa.
- Selección de presupuesto en pipelines de destilación: usar las curvas KKT para fijar qué capas conservar cuando se necesita reducir el modelo a un 15 %, 25 %, 50 % o 85 % de canales, en lugar de aplicar un ratio uniforme.
- Regularización de estimadores espectrales con pocas muestras: emplear la corrección OAS guiada por Marchenko-Pastur cuando el lote de calibración es pequeño y la matriz de covarianza estimada está mal condicionada.
- Reproducción de resultados de investigación: los scripts `run_r2_g4_pinn_dinov3_vit.py`, `run_r4_g1_vith_vitpose.py` y `run_r3_g1_sam3d_oas_proof.py` permiten regenerar los JSON auditados y verificar las cifras publicadas.
- Generación de material divulgativo: `render_spectral_law_pure_gschur.py` produce vídeos 1080p y portadas a partir de los resultados, útil para presentaciones técnicas.

## Benchmarks y rendimiento

| Tarea | Protocolo | R² | Spearman ρ | Otra metrica |
|---|---|---|---|---|
| Predicción global `G-Schur` | 316 puntos, 16 familias, 0 parámetros libres | 0,9743 | 0,9845 | MAPE = 17,3 % |
| Predicción por dominio (Transformers) | Subconjunto del anterior | 0,9791 | 0,979–0,996 | — |
| Predicción por dominio (PINN) | Subconjunto del anterior | 0,9775 | 0,979–0,996 | — |
| Predicción por dominio (PDE de fluidos) | Subconjunto del anterior | 0,9667 | 0,979–0,996 | — |
| Predicción por dominio (pose 3D) | Subconjunto del anterior | 0,9519 | 0,979–0,996 | — |
| Predicción por dominio (laboratorio de activaciones) | Subconjunto del anterior | 0,9027 | 0,979–0,996 | — |
| SAM 3D Body, decodificador | Barrido `G-Schur`, n = 9 | 0,9991 | 1,0000 | MAPE = 1,8 % |
| KKT vs. poda uniforme (DINOv3 @ 25 %) | Comparativa | — | — | −72,6 % de error (2,14×) |
| KKT vs. poda uniforme (ViTPose-Huge @ 85 % / @ 25 %) | Comparativa | — | — | −76,8 % / −35,6 % (2,22×) |
| KKT vs. poda uniforme (GVHMR 12L @ 85 % / @ 15 %) | Comparativa | — | — | −41,0 % / −16,6 % (3,31×) |
| Regularización MP-OAS | Muestras finitas, decodificador de pose 3D | — | — | Reducción de degradación 5,3×–15,4× |

Los resultados se distribuyen en los JSON de `results/` (`final_master_audit.json`, `r2_g4_pinn_dinov3_vit.json`, `r4_g1_vith_vitpose.json`, `r3_g1_sam3d_oas_proof.json`, `r2_g2_hmr2_sigalign.json`, `r2_g3_fluid_seqobs.json`, `r3_g2_transolver_seqj7.json`, `r2_g6_oracle_bench_3seed.json`).

## Requisitos de hardware

- No es un modelo de inferencia de lenguaje: el consumo de VRAM depende del modelo PyTorch sobre el que se ejecute el diagnóstico.
- El diagnóstico en sí requiere una única pasada de forward sin etiquetas; los tiempos reportados por el autor son de 0,02 a 1,66 s, ejecutables en CPU o GPU.
- Los checkpoints PINN incluidos (8,0 MB y 210 KB) caben en cualquier GPU consumer y en CPU.
- GPU recomendadas: no disponibles en la documentación; el autor menciona mediciones de aceleración CUDA reales en ViTPose-Huge y GVHMR, pero sin especificar hardware.
- Opciones de despliegue: scripts Python con PyTorch, NumPy y SciPy; no hay integración con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles más allá del rango de 0,02–1,66 s por pasada de calibración.

## Comparativa con modelos similares

No disponible. El repositorio no compara con otros marcos de poda o predicción de distorsión (por ejemplo, métodos basados en Hessian o en sensibilidad de gradientes); las únicas comparativas internas son KKT frente a poda uniforme y `G-Schur` frente a variantes con parámetros ajustados que el autor excluye explícitamente.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 "likes"; no hay evidencia externa de uso ni de revisión por pares más allá de la referencia al artículo ASPIRE (sección 4.3.1) que el autor cita.
- Las métricas publicadas (R² = 0,9743, reducciones de error del 16 % al 76 %) proceden del propio autor y no han sido replicadas de forma independiente.
- La documentación está mayoritariamente en chino; el README mezcla chino e inglés y puede dificultar la integración a equipos no familiarizados.
- El alcance está deliberadamente restringido: el autor excluye la predicción de capacidad de edición continua y cualquier variante con parámetros ajustados, por lo que no debe esperarse que el método cubra esos casos.
- La asignación KKT y la predicción `G-Schur` asumen que el modelo objetivo es un `nn.Module` de PyTorch con capas lineales o convolucionales identificables; arquitecturas no estándar (SSM, atención lineal exótica, capas fusionadas) pueden no estar soportadas.
- La regularización OAS solo es relevante en el régimen de muestras finitas; con lotes de calibración grandes el beneficio puede ser marginal.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no hay garantía ni soporte del autor.
- No se han publicado resultados de benchmarks en la información disponible para tareas de lenguaje, visión general o razonamiento; las cifras existentes son específicas de compresión y poda.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wdashidsdfd/Spectral-Law-GSchur
- No se han encontrado otros enlaces (paper, blog, demo externa o repositorio de código) en la información proporcionada.
