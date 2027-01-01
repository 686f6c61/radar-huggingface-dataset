# orange4664/DPA-4.5-PhysMuon

## Resumen

DPA-4.5-PhysMuon es un potencial interatómico universal (MLIP, *machine-learning interatomic potential*) desarrollado por Yinze Hu, Hongjun Xiang, Xingao Gong y Hongyu Yu (Universidad de Fudán) y publicado en el repositorio de Hugging Face `orange4664/DPA-4.5-PhysMuon`. Se basa en la arquitectura DPA-4.5 de DeepModeling (presets `dpa4.5-pro-v20261111` y `dpa4.5-plus-v20261111`) y se entrena con el optimizador PhysMuon, un método de optimización inspirado en la física propuesto por el mismo grupo en arXiv:2608.22994. El problema que resuelve es la simulación atomística acelerada: sustituye cálculos DFT en dinámica molecular y relajaciones estructurales con predicciones de energía, fuerzas y tensores de estrés.

El repositorio aloja dos checkpoints: `PhysMuon-DPA-4.5-Pro-OAM` (20,15 M de parámetros, preentrenado desde cero sobre OMat24 y afinado sobre MPtrj y sAlex) y `PhysMuon-DPA-4.5-Plus-MPtrj` (12,37 M de parámetros, entrenado desde cero sobre MPtrj). Ambos se distribuyen como checkpoints PyTorch en float32 con media móvil exponencial (EMA) en formato `.pt`, junto con los artefactos de predicción de Matbench Discovery. Es relevante ahora porque publica resultados de Matbench Discovery (F1 uniq. 0,939 en la variante Pro-OAM) generados con los runners oficiales sobre GPU H100 en FP32 estricto, además de documentar un cambio de optimizador HybridMuon→PhysMuon dentro del propio entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DPA-4.5 (potencial interatómico de redes neuronales equivariantes, presets `dpa4.5-pro-v20261111` y `dpa4.5-plus-v20261111` de DeePMD-kit) |
| Parámetros totales | 20,15 M (PhysMuon-DPA-4.5-Pro-OAM) / 12,37 M (PhysMuon-DPA-4.5-Plus-MPtrj) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el tamaño máximo de sistema está acotado por la construcción de vecindad atómica y la memoria GPU, no se especifica en la información disponible) |
| Tipos de cuantización | no disponible; los checkpoints son float32 con EMA |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | CC-BY-4.0 (el código upstream de DeePMD-kit es LGPL-3.0) |
| Formato de pesos | PyTorch `.pt` (checkpoints EMA en float32); exportable a archivo compilado `.pt2` mediante `dp --pt-expt freeze` |

## Arquitectura y entrenamiento

La arquitectura DPA-4.5 se apoya en la familia DPA4, descrita en arXiv:2606.02419, que según el título de la publicación empuja la frontera precisión-coste de los potenciales interatúmicos mediante convolución SO(2) con *EMFA*. Las configuraciones concretas son 6 capas (`dpa4.5-pro-v20261111`) para la variante Pro-OAM y 5 capas (`dpa4.5-plus-v20261111`) para la variante Plus-MPtrj; ambas incorporan repulsión de corto alcance ZBL (*Ziegler-Biersack-Littmark*), lo que evita divergencias de energía a distancias interatómicas muy pequeñas durante la dinámica molecular.

El entrenamiento de `PhysMuon-DPA-4.5-Pro-OAM` consta de dos fases: una etapa 1 desde cero sobre OMat24 de 669.525 pasos en 16 GPU con tasa de aprendizaje coseno de 3e-4 a 1e-6, usando HybridMuon en los primeros 465.000 pasos y cambiando a PhysMuon a partir de ahí; y una etapa 2 de ajuste fino durante 1 época (32.668 pasos en 16 GPU, FP32, decaimiento de peso 0,03, coseno de 4,5e-5 a 1e-6) sobre MPtrj y sAlex, con PhysMuon activado mediante compuerta recíproca y sin *output budgeting* en el paso 1.633; el archivo publicado corresponde a la EMA del paso final. `PhysMuon-DPA-4.5-Plus-MPtrj` se entrena desde cero sobre MPtrj en 16 GPU con un esquema *warmup-stable-decay* de 80 épocas (576.480 pasos, 4e-4 a 1e-6, decaimiento de peso 0,03), pasando de HybridMuon al 31 % del entrenamiento a PhysMuon; el checkpoint publicado es la mejor EMA (paso 521.241), seleccionada por MAE de energía de validación en MPtrj retenido.

## Capacidades

- Predicción de energía potencial total de un sistema atómico periódico o no periódico en eV.
- Predicción de fuerzas atómicas en eV/Å y de tensor de estrés en eV/Å³, compatibles con la API `get_stress` de ASE.
- Simulación de dinámica molecular mediante caller `DP` de DeePMD-kit y ASE.
- Relajación estructural y optimización de geometrías (con los drivers de ASE).
- Evaluación de candidatos a nuevos materiales en el pipeline de Matbench Discovery (artefactos de predicción incluidos).
- Integración con DeePMD-kit y exportación a `torch.compile` vía `.pt2`.
- Soporte multiplataforma de inferencia en CPU o GPU CUDA (con requisitos de versión estrictos documentados).
- No soporta tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- **Cribado de materiales para estabilidad termodinámica**: el modelo Pro-OAM alcanza un F1 uniq. de 0,939 en Matbench Discovery, por lo que se puede usar para clasificar estructuras candidatas antes de validar con DFT, reduciendo la cola de cálculos costosos.
- **Dinámica molecular a coste MLIP**: con un potencial de 20,15 M de parámetros y evaluación en GPU, la simulación de sistemas de cientos a miles de átomos permite explorar propiedades a temperatura finita en lugar de solo mínimos de energía.
- **Relajación de geometrías de alta precisión**: entrenado sobre OMat24, MPtrj y sAlex, es útil para optimizar celdas y posiciones atómicas en materiales cristalinos con un error típico significativamente menor que la alternativa Plus-MPtrj (RMSD AUC 0,8335 frente a 0,7766).
- **Predicción de propiedades fonónicas y térmicas**: los artefactos de evaluación cubren PhononDB en ablaciones previas, lo que permite usar las fuerzas predichas para calcular constantes elásticas y espectro vibracional.
- **Reproducción de los resultados de Matbench Discovery**: como el repositorio incluye los artefactos de predicción y los runners oficiales con FP32 estricto, sirve como referencia reproducible para otros grupos.
- **Integración en flujos de trabajo de simulación con ASE**: el cálculo se instala como `calculator` de ASE y puede enchufarse a drivers de optimización, termostatos y análisis de trayectorias ya existentes.
- **Estudio comparativo de optimizadores de entrenamiento**: ambas variantes documentan Transición HybridMuon→PhysMuon a mitad de entrenamiento, útil para researchers investigando el método.

## Benchmarks y rendimiento

Datos publicados en la model card, generados con los *runners* oficiales de Matbench Discovery sobre NVIDIA H100 en FP32 (TF32 y AMP desactivados):

| Modelo | Datos de entrenamiento | Params | F1 (uniq.) ↑ | RMSD AUC ↑ | κ_SRME ↓ | CPS ↑ | CMDS ↑ | CDS ↑ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| PhysMuon-DPA-4.5-Pro-OAM | OMat24, luego MPtrj + sAlex | 20,15 M | 0,939 | 0,8335 | 0,0890 | 0,935050 | 0,768002 | 0,710678 |
| PhysMuon-DPA-4.5-Plus-MPtrj | MPtrj | 12,37 M | 0,874 | 0,7766 | 0,1849 | 0,877680 | 0,779830 | 0,686127 |

No se han publicado resultados adicionales (como MMLU, HumanEval o GSM8K) porque el modelo no es lingüístico; las métricas anteriores son las únicas disponibles.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. Con 12,37–20,15 M de parámetros en float32, el peso ocupa aproximadamente 49–81 MB, pero el consumo real dominante son el grafo de vecindad (`vesin`) y el batching de sistemas atómicos.
- **GPU recomendadas**: H100 (utilizadas para estos benchmarks); no se han publicado estimaciones para A100, L40S u otras.
- **Compatibilidad con GPU consumer**: no disponible en la model card; con 20 M de parámetros y operaciones CUDA estándar parece razonable en placas RTX consumer modernas, pero no hay dato publicado.
- **Despliegue**: DeePMD-kit con backend PyTorch (`DP_VARIANT=cuda`, `DP_ENABLE_PYTORCH=1`, `DP_ENABLE_TENSORFLOW=0`, `DP_ENABLE_PADDLE=0`), Python 3.14 y CUDA 13.2, `torch==2.13.0+cu132`, `e3nn==0.6.0`, `vesin[torch]>=0.6`, `vesin-torch>=0.6`, ASE 3.23+ (implícito en el snippet, no confirmado) y un SHA de commit concreto de `deepmd-kit`. No aparece soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica).
- **Latencia y throughput**: no disponible; la prueba de referencia se ejecutó en H100 pero no se reportan tiempos por paso.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento (Matbench Discovery) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| DPA-4.5-PhysMuon Pro-OAM | 20,15 M | no disponible | F1 uniq. 0,939 · RMSD AUC 0,8335 · κ_SRME 0,0890 | CC-BY-4.0 | Hugging Face `orange4664/DPA-4.5-PhysMuon` |
| DPA-4.5-PhysMuon Plus-MPtrj | 12,37 M | no disponible | F1 uniq. 0,874 · RMSD AUC 0,7766 · κ_SRME 0,1849 | CC-BY-4.0 | Hugging Face `orange4664/DPA-4.5-PhysMuon` |
| DPA-4.0.1-Pro-MPtrj-Physmuon | no disponible | no disponible | no disponible | no disponible | Hugging Face `orange4664/DPA-4.0.1-Pro-MPtrj-Physmuon` |
| Otros MLIP comparables (MACE, SevenNet, CHGNet, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

La única comparación disponible es entre las dos variantes del propio repositorio y la referencia al modelo DPA-4.0.1 previo; no hay datos de modelos de terceros en la ficha.

## Limitaciones y advertencias

- **Sesgo de dominio**: los datos de entrenamiento (OMat24, MPtrj, sAlex) están orientados a materiales inorgánicos cristalinos; el comportamiento en sistemas moleculares, amorfos, líquidos complejos o superficies con adsorbatos orgánicos no está caracterizado en la información disponible.
- **Fidelidad numérica en inferencia**: la model card exige desactivar TF32 y AMP (`NVIDIA_TF32_OVERRIDE=0`, `DP_TF32_INFER=0`, `DP_AMP_INFER=0` y configuración `fp32_precision = "ieee"` en torch). Omitir esto puede alterar significativamente las métricas, por lo que cualquier despliegue en producción debe fijar estas variables.
- **Restricciones de versión**: el flujo requiere Python 3.14, `torch==2.13.0+cu132`, CUDA 13.2, `e3nn==0.6.0`, `vesin>=0.6` y un commit concreto de `deepmd-kit`. Esto impone un coste no trivial de gestión de entornos y puede bloquear despliegues en sistemas con versiones de CUDA más antiguas.
- **Exportación por arquitectura**: el archivo `.pt2` debe generarse una vez por arquitectura GPU, por lo que no es portable sin recompilar.
- **Riesgo de alucinación numérica**: como cualquier MLIP, puede predecir energías y fuerzas no físicas fuera de la distribución de entrenamiento (configuraciones muy comprimidas, especies no vistas); se mitiga parcialmente con la repulsión ZBL de corto alcance, pero no desaparece.
- **Ausencia de parámetros de alcance**: no se documenta el radio de corte ni la longitud máxima de sistema soportada, lo que dificulta dimensionar aplicaciones a gran escala.
- **Licencias**: el modelo se publica bajo CC-BY-4.0 (atribución obligatoria, incluye uso comercial), pero el código `deepmd-kit` es LGPL-3.0, una obligación a considerar si se distribuye software enlazado.
- **Autoría y mantenimiento**: el repositorio lo mantiene un autor individual (`orange4664`) con fecha de creación 2026-12-29, y no se menciona soporte ni versionado posterior; el riesgo de falta de mantenimiento es real.
- **Uso responsable**: las aplicaciones de cribado de materiales son experimentales; los candidatos prometedores deben validarse con DFT antes de cualquier decisión experimental.

## Enlaces

- Hugging Face: https://huggingface.co/orange4664/DPA-4.5-PhysMuon
- Modelo previo DPA-4.0.1: https://huggingface.co/orange4664/DPA-4.0.1-Pro-MPtrj-Physmuon
- Paper DPA4: https://arxiv.org/abs/2606.02419
- Paper PhysMuon: https://arxiv.org/abs/2608.22994
- Repositorio DeePMD-kit: https://github.com/deepmodeling/deepmd-kit
- Repositorio PhysMuon: https://github.com/Hyyu-Lab/PhysMuon
- Matbench Discovery: https://github.com/janosh/matbench-discovery
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode
- Licencia LGPL-3.0 de DeePMD-kit: https://github.com/deepmodeling/deepmd-kit/blob/master/LICENSE
