# Zishan-Shao/somecheckpoints

## Resumen

`Zishan-Shao/somecheckpoints` no es un modelo de lenguaje en sentido estricto, sino un paquete de artefactos experimentales asociado al proyecto TraceKV, una línea de investigación sobre compresión de la caché KV en modelos multimodales de gran tamano. El repositorio contiene calibraciones de baja categoría (low-rank), trazas de evaluación, código fuente parcheado y resultados de benchmarks del modelo Qwen3-VL-32B-Thinking, empaquetados para permitir reproducir y continuar los experimentos en otra máquina.

El autor, Zishan-Shao, publica bajo licencia MIT un conjunto de aproximadamente 6 GB que incluye dos ficheros de calibración de unos 2,95 GB cada uno (`ours.pt` y `palu.pt`), tres conjuntos de trazas de 256 muestras sobre ScienceQA, el árbol de código fuente de TraceKV con lmms-eval modificado, y los resultados ya obtenidos de las evaluaciones rápidas y de la evaluación completa de ScienceQA (2.017 muestras).

Su relevancia es práctica para investigadores que trabajan en eficiencia de inferencia multimodal: permite saltarse la fase costosa de generación de trazas y calibración, y retomar directamente la tabla de evaluación (Table 2) del proyecto original. No debe confundirse con un checkpoint de pesos del modelo base: los pesos de Qwen3-VL-32B-Thinking (unos 66,7 GB) se descargan aparte desde su repositorio oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de artefactos); el modelo evaluado es Qwen3-VL-32B-Thinking (transformer multimodal con modo thinking) |
| Parametros totales | No disponible para el paquete; el modelo base evaluado es de 32B |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete incluye configuraciones de cuantización K/V a 16 bits en los ejemplos, pero no pesos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) para calibraciones, `.tar.gz` para código fuente, JSON para metadatos y manifiestos; no contiene safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo. Su contenido son artefactos de calibración para TraceKV, una técnica de compresión de la caché KV basada en asignación de rango por importancia y cuantización de claves y valores. Las dos calibraciones (`ours.pt` y `palu.pt`) se generaron con 256 muestras de calibración y 64 capas; la variante `ours` usa covarianza de tipo `sensitivity` con puntuaciones de importancia, mientras que `palu` emplea covarianza `basic` con puntuaciones PALU y, en la capa 0, descomposición de Cholesky en FP64 con amortiguamiento original `1e-5` y corrección diagonal adicional nula.

El modelo sobre el que se evalúa es Qwen3-VL-32B-Thinking, un transformer multimodal con capacidad de razonamiento extendido. El paquete incluye trazas densas sobre ScienceQA (tres conjuntos de 256 muestras), el código fuente de TraceKV con lmms-eval modificado (registro de modelos y tareas adaptados), y scripts de restauración y ejecución secuencial. El entorno de referencia es Linux x86_64, Python 3.11, PyTorch 2.6 con CUDA 12.4 y FlashAttention 2.7.4.post1.

## Capacidades

- Restauración automática del entorno experimental: `restore.py` verifica tamanos y SHA-256, descomprime el código fuente y recoloca artefactos, trazas y salidas en las rutas relativas esperadas por el proyecto.
- Verificación de integridad sin crear directorio de trabajo mediante `--verify-only`.
- Reproducción de la Table 2 del proyecto TraceKV con configuraciones de rango bajo y cuantización K/V (por ejemplo, `--rank-ratio 0.5 --rank-allocation importance --k-bits 16 --v-bits 16`).
- Ejecución de evaluaciones con lmms-eval parcheado sobre tareas como `scienceqa_img_reasoning`, con límite de muestras, batch y número de procesos configurables.
- Orquestación de 38 rondas de evaluación completa mediante `run_from_artifacts.sh`, reutilizando la evaluación densa de ScienceQA ya completada y omitiendo generación de trazas, calibración y comprobaciones smoke.
- Reanudación con caché por pregunta: las generaciones ya realizadas se reutilizan en ejecuciones posteriores.
- No incluye inferencia de propósito general, tool calling, agentes ni capacidades conversacionales propias; esas capacidades pertenecen al modelo base Qwen3-VL-32B-Thinking.

## Casos de uso

- Reproducción de resultados de investigación: un grupo que quiera verificar la Table 2 de TraceKV puede restaurar el paquete y lanzar las 38 rondas de evaluación sin repetir la fase de calibración, que es la más costosa en GPU.
- Continuación de experimentos tras migración de hardware: el script de restauración recoloca artefactos y salidas en las rutas que espera el código, de modo que el investigador puede retomar el trabajo en un clúster nuevo sin rehacer trazas.
- Auditoría de integridad de artefactos: `--verify-only` permite comprobar que una copia descargada coincide con los SHA-256 publicados antes de invertir horas de GPU en evaluaciones.
- Desarrollo de métodos de compresión de caché KV: las calibraciones `ours.pt` y `palu.pt` sirven como línea base para comparar nuevas estrategias de asignación de rango y cuantización K/V sobre un modelo multimodal de 32B.
- Evaluación comparativa multimodal: el paquete permite lanzar ScienceQA, MathVista y MMMU con lmms-eval parcheado, útil para medir el impacto de la compresión en tareas de razonamiento visual.
- Docencia y formación: un curso de eficiencia en inferencia puede usar el paquete como ejemplo completo de pipeline reproducible, desde la calibración hasta la tabla de resultados.
- Integración en CI de investigación: el manifiesto (`manifest.json`, `SHA256SUMS`, `LATEST.json`) y el fichero `.tracekv_restore.json` permiten automatizar la validación de artefactos en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paquete incluye salidas de evaluación (tres comprobaciones rápidas de 8 muestras y la evaluación completa de ScienceQA con 2.017 muestras), pero la model card no reproduce las cifras numéricas en la información proporcionada.

## Requisitos de hardware

- Espacio en disco: unos 6 GB para el paquete descargado y otros 6 GB adicionales para la descompresión y restauración de artefactos.
- Pesos del modelo base: aproximadamente 66,7 GB para Qwen3-VL-32B-Thinking en BF16, descargados aparte desde `Qwen/Qwen3-VL-32B-Thinking`.
- VRAM: se requiere una GPU con memoria suficiente para alojar el modelo de 32B en BF16 más el estado de inferencia; la model card no especifica una cifra exacta, por lo que se considera no disponible.
- GPU recomendadas: no disponible en la información proporcionada; por el tamano del modelo, se sitúa en el rango de A100/H100 de 80 GB, pero no se confirma.
- Entorno de referencia: Linux x86_64, Python 3.11, PyTorch 2.6, CUDA 12.4, FlashAttention 2.7.4.post1, con driver NVIDIA compatible.
- Opciones de despliegue: el flujo está diseñado para lmms-eval parcheado incluido en el paquete; no se documentan vLLM, llama.cpp, Ollama ni TGI. No se debe sustituir `external/lmms-eval` por la versión upstream.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Tamano | Modelo evaluado | Licencia | Uso |
|---|---|---|---|---|---|
| Zishan-Shao/somecheckpoints (TraceKV) | Paquete de artefactos de compresión KV | ~6 GB | Qwen3-VL-32B-Thinking | MIT | Reproducción de experimentos |
| Qwen/Qwen3-VL-32B-Thinking | Modelo multimodal con thinking | ~66,7 GB | Él mismo | No disponible en la información | Inferencia general |
| lmms-eval (upstream) | Framework de evaluación multimodal | No aplica | Múltiples | No disponible en la información | Evaluación estándar |
| PALU (método de compresión KV) | Técnica de calibración | No aplica | Múltiples | No disponible en la información | Compresión de caché KV |

La comparación directa con otros paquetes de artefactos no está disponible; las alternativas anteriores son los componentes con los que interactúa este repositorio.

## Limitaciones y advertencias

- No es un modelo desplegable: no contiene pesos del modelo base ni una pipeline de inferencia de propósito general; quien lo confunda con un checkpoint no podrá cargarlo como tal.
- Dependencia estricta de versiones: el código ha sido parcheado para un entorno concreto (PyTorch 2.6, CUDA 12.4, FlashAttention 2.7.4.post1); cambiar versiones puede romper el registro de modelos y tareas.
- El paquete incluye cambios no confirmados en el código fuente y no incluye el directorio `.git`, por lo que la trazabilidad de los parches depende de `code/FILES.json` y de los metadatos.
- Los resultados solo cubren el modelo Qwen3-VL-32B-Thinking y las tareas incluidas; no son extrapolables a otros modelos o dominios sin recalibración.
- Riesgo de desalineación con upstream: sobrescribir `external/lmms-eval` con la versión oficial elimina las modificaciones necesarias y puede invalidar los resultados.
- Requiere autenticación en Hugging Face y acceso a red para descargar el modelo base y los datasets en la primera ejecución.
- El script de restauración exige un directorio destino nuevo y no sobrescribe proyectos existentes; la gestión de espacio debe planificarse con antelación.
- No se documentan sesgos, riesgos de alucinación ni restricciones de uso comercial más allá de la licencia MIT del paquete; esos aspectos corresponden al modelo base y a sus propios términos.
- La licencia MIT cubre el paquete de artefactos, pero no concede derechos sobre los pesos de Qwen3-VL-32B-Thinking, que se rigen por su licencia original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zishan-Shao/somecheckpoints
- Repositorio GitHub del proyecto: https://github.com/AK-DREAM/TraceKV
- Modelo base evaluado: https://huggingface.co/Qwen/Qwen3-VL-32B-Thinking
