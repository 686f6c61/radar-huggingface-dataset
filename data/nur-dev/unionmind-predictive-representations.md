# nur-dev/unionmind-predictive-representations

## Resumen
Unionmind Predictive Representations es un paquete de reproducción de investigación publicado por el autor nur-dev en Hugging Face, no un modelo de lenguaje generativo. Contiene los activos de reproducción del artículo "Predictive Representations for Compact Bayesian Decision Making: Controlled Compression and Compositional Sensor Diagnosis": 132 puntos de control de modelos de sensores (11 métodos, dos presupuestos de etiquetas, tres semillas, dos conjuntos de datos), características procesadas, índices de partición, leyes de probabilidad generadas y código ejecutable.

El problema que aborda es la toma de decisiones bayesiana compacta sobre diagnósticos de sensores, con compresión controlada y generalización composicional. Los puntos de control se distribuyen en pares de ficheros JSON y Safetensors, sin requerir ningún modelo de lenguaje preentrenado ni puntos de control pickle ejecutables. El repositorio ocupa 0,2 GB.

Es relevante para investigadores que quieran reproducir o auditar los resultados del artículo, ya que incluye protocolos fijos, puntuaciones de referencia completas, hashes de integridad y scripts de verificación. No debe confundirse con un modelo de inferencia listo para producción: es material de reproducción científica con licencia mixta (MIT para código, CC BY 4.0 para artefactos de investigación).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelos de sensores bayesianos compactos (no transformer; implementaciones numéricas en `unionmind/`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos en Safetensors, sin cuantización documentada) |
| Idiomas soportados | en (inglés) |
| Licencia | Código MIT; modelos, datos generados y resultados de investigación CC BY 4.0; datos de gas-drift con aviso de solo investigación heredado |
| Formato de pesos | Safetensors emparejados con JSON; sin pickle ejecutable |

## Arquitectura y entrenamiento
El paquete no describe una arquitectura de red neuronal única, sino un conjunto de 132 puntos de control correspondientes a 11 métodos de comparación de sensores, evaluados bajo dos presupuestos de etiquetas, tres semillas y dos conjuntos de datos. Las implementaciones numéricas residen en el paquete `unionmind/` y los puntos de control se almacenan como pares JSON + Safetensors. El entorno registrado es PyTorch 2.6.0 con CUDA 12.4 sobre una NVIDIA H200, y los tiempos de ejecución dependen del hardware.

Los datos de entrenamiento derivan de tres fuentes: características hidráulicas de Helwig, Pignanelli y Schuetze (UCI DOI 10.24432/C5CW21), características de sensores moduladas por temperatura de Burgues (DOI 10.24432/C5S302) y grabaciones de gas-drift de Vergara (DOI 10.24432/C5RP6W), estas últimas no redistribuidas y sujetas a aviso de solo investigación. El paquete incluye protocolos fijos, definiciones de fuentes, fallos de elegibilidad y cómputo medido en `protocols/` y `provenance/`. No se documenta RLHF, DPO ni decodificación especulativa, al no tratarse de un modelo generativo de lenguaje.

## Capacidades
- Clasificación tabular sobre datos de sensores (pipeline declarado: `tabular-classification`).
- Inferencia bayesiana para toma de decisiones compacta.
- Generalización composicional en diagnóstico de sensores.
- Compresión controlada de representaciones predictivas.
- Reproducción completa de 132 puntos de control mediante `reproduce.py --mode check` y `--mode all`.
- Reentrenamiento independiente opcional (`--mode refit`), reconstrucción de fuentes (`rebuild_sources.py`) y comprobaciones de sensibilidad.
- Análisis post-confirmación sobre datos ya abiertos (`results/postconfirmation/`).
- Experimentos de revisión en `revision_r1/` con 318 ajustes de sensores y 27 paquetes de estado en Safetensors + JSON.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento tipo etiquetas think.

## Casos de uso
- Reproducción de resultados científicos: ejecutar `reproduce.py --mode check` para verificar los 132 puntos de control contra los hashes de `SHA256SUMS.json` y validar la integridad de los artefactos antes de citar el artículo.
- Auditoría de comparativas de compresión: reejecutar `reproduce.py --mode all` para recalcular la comparación primaria controlada y el resultado de sign-flip a cuatro días, comprobando las métricas de referencia en `results/`.
- Reentrenamiento independiente: usar `--mode refit` para reajustar los modelos de sensores desde cero y contrastar la estabilidad de las conclusiones frente a las semillas originales.
- Reconstrucción de fuentes externas: ejecutar `rebuild_sources.py` y `rebuild_external.py` para descargar los archivos oficiales de UCI, verificar sus digests y reproducir el análisis externo con datos de gas-drift adquiridos por separado.
- Análisis de sensibilidad: lanzar `paper/sensitivity_analysis.py` para evaluar la robustez de los resultados ante variaciones de protocolo y comparar con las fronteras controladas en `results/`.
- Verificación de estados de sensores en revisión: ejecutar `revision_r1/sensor/verify_all.py` para reproducir los 27 paquetes de estado sin reajuste, útil en procesos de revisión por pares.
- Docencia e investigación metodológica: emplear los protocolos fijos y las puntuaciones de referencia como caso de estudio de buenas prácticas de reproducibilidad en aprendizaje automático aplicado a sensores.

## Benchmarks y rendimiento
La model card reporta resultados del artículo, no benchmarks estándar de LLM. Se presentan a continuación los datos numéricos disponibles:

| Comparación | Resultado |
|---|---|
| Ganancia de utilidad de la comparación original de seis controles a 1024 registros | +0,1013 |
| Brecha de la mezcla primaria frente al codificador de valor-acción a 64 registros | 0,00194 |
| Brecha a 256 registros | 0,01935 |
| Brecha a 1024 registros | 0,01397 |
| Brecha a 4096 registros | 0,00086 |
| Criterio de mejora de compresión externa | falla |
| Comparación temporal a cuatro días (un día falla la comprobación de reloj) | p unilateral exacto a nivel de día = 0,0625 |
| Inversión hidráulica con 128 etiquetas | retenida como resultado adverso |
| Fallo de calibración | retenido |
| Ausencia de superioridad de coste completo | retenida |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño de los puntos de control individuales no se detalla, aunque el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: el entorno registrado usa una NVIDIA H200; se requiere una instalación de PyTorch con CUDA (`--device cuda:0`).
- Cabe en GPU de consumo: probablemente sí para la verificación de puntos de control, dado el tamaño reducido del repositorio, aunque no se confirma en la documentación.
- Opciones de despliegue: ejecución mediante los scripts del repositorio (`reproduce.py`, `analyze.py`, `rebuild_sources.py`, `rebuild_external.py`, `rebuild_controlled.py`, `paper/build_figures.py`, `postconfirmation.py`, `revision_r1/sensor/verify_all.py`, `revision_r1/controlled/run.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: dependen del hardware; la reconstrucción de fuentes externas y las reejecuciones controladas completas pueden tardar sustancialmente más que la simple verificación de puntos de control.

## Comparativa con modelos similares
No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (paquetes de reproducción de investigación sobre decisión bayesiana compacta con diagnóstico de sensores).

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de LLM.
- Los artefactos no establecen fiabilidad operativa de diagnóstico de causa raíz, según advierte el propio autor.
- El criterio de mejora de compresión externa falla; la comparación temporal a cuatro días es secundaria porque un día de fuente no supera su comprobación de reloj.
- Se retienen resultados adversos: inversión hidráulica con 128 etiquetas, fallo de calibración y ausencia de superioridad de coste completo.
- El codificador de valor-acción añadido se especificó después de abrir la confirmación original; la comparación es descriptiva, no confirmatoria.
- Los experimentos de `revision_r1/` son análisis adicionales sobre datos ya abiertos, no nueva confirmación.
- Los datos de gas-drift no se redistribuyen y conservan el aviso de solo investigación heredado de la fuente; no deben usarse comercialmente.
- La licencia es mixta: MIT para código y CC BY 4.0 para modelos, datos generados y resultados; es necesario revisar `LICENSE.md` para atribución completa.
- El repositorio está en inglés y no documenta soporte multilingüe.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de LLM, pero los modelos de sensores pueden presentar sesgos derivados de los conjuntos de datos UCI subyacentes.

## Enlaces
- Hugging Face: https://huggingface.co/nur-dev/unionmind-predictive-representations
- Licencia: https://huggingface.co/nur-dev/unionmind-predictive-representations/blob/main/LICENSE.md
- Dataset hidráulico UCI (Helwig, Pignanelli, Schuetze): https://doi.org/10.24432/C5CW21
- Dataset de sensores modulados por temperatura (Burgues): https://doi.org/10.24432/C5S302
- Dataset de gas-drift (Vergara): https://doi.org/10.24432/C5RP6W
