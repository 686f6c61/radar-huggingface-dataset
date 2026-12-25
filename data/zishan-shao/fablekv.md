# Zishan-Shao/FableKV

## Resumen

FableKV es un repositorio de investigacion publicado en Hugging Face por Zishan-Shao que, pese a estar etiquetado como modelo y declarar como base Qwen/Qwen3-8B, no contiene un modelo entrenado nuevo, sino un snapshot reproducible de experimentos de mecanismo sobre la gestion de la KV-cache en agentes. El paquete reune codigo, protocolos fijados, trazas de ejecucion de agentes (SWE y BFCL), lecturas de intervencion por borrado de entradas de cache y scripts de verificacion y restauracion.

El objetivo declarado es estudiar si la evidencia de entidades pasadas deja de ser necesaria para la lectura directa cuando el bloque de razonamiento (etiquetas think) ya ha sido cacheado, y evaluar una tecnica de transferencia de importancia entre checkpoints frente a la linea base AgentKV. El material cubre 801 tareas, 2.488 checkpoints y 5.033 pares emparejados, con resultados positivos solo parciales.

Es relevante ahora porque aporta un protocolo de reproducibilidad poco habitual en articulos sobre KV-cache para agentes: hashes SHA-256, entornos separados para replay (Transformers 5.x) y evaluacion online de BFCL (Transformers 4.x), y trazas archivadas que permiten auditar conclusiones sin volver a ejecutar la busqueda local. El tamano del repositorio es de 3,1 GB; los pesos BF16 del modelo base de 8B (unos 16 GB) se descargan por revision fija y no se alojan en el repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: snapshot de investigacion sobre Qwen/Qwen3-8B (transformer decoder-only, segun el modelo base) |
| Parametros totales | 8B en el modelo base (Qwen3-8B); el repo no incluye pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base se descarga en BF16, unos 16 GB) |
| Idiomas soportados | zh, en |
| Licencia | No disponible |
| Formato de pesos | safetensors (pesos del modelo base, descarga externa por revision fija); artefactos propios en tar.gz y manifiestos SHA-256 |

## Arquitectura y entrenamiento

El repositorio no documenta un entrenamiento propio ni un cambio de arquitectura: se apoya en Qwen/Qwen3-8B como checkpoint sometido a analisis mecanicista. El foco es la KV-cache en flujos de agente: se comparan politicas de retencion y borrado de entradas de cache, se mide la necesidad de "lectura directa" de evidencia de entidades tras cachear el bloque de razonamiento y se analiza la geometria de las representaciones y la transferencia de importancia entre checkpoints.

El material se organiza en experimentos discretos con entornos aislados: `replay` con Transformers 5.x para repeticiones de borrado offline, y `online` con Transformers 4.x para BFCL y la linea base AgentKV original (cuyo hash esta congelado en el repo). Se incluyen datasets de workload adicionales y categorias de trazas: trayectorias SWE originales y ampliadas, tokens preparados, entradas y salidas online de BFCL, y lecturas de intervencion por borrado. El directorio `motivation/overnight_20261225/` contiene un snapshot en curso con experimentos fallidos, incompletos e invalidos marcados como tales.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3-8B, no evaluadas de forma independiente en este repositorio.
- Uso de herramientas y ejecucion de agentes: el material evalua comportamiento de agentes sobre BFCL y trayectorias de tipo SWE.
- Analisis de KV-cache: borrado de entradas, comparacion de politicas de retencion, medicion de necesidad de lectura directa de evidencia.
- Reproducibilidad de experimentos: verificacion por SHA-256, restauracion selectiva por grupos, entornos separados para replay y online.
- Estudio de "thinking mode": el analisis se centra en bloques de razonamiento cacheados (etiquetas think).
- Idiomas: chino e ingles (zh, en).
- Capacidades de vision, audio o tool calling propietario no declaradas: no disponibles.

## Casos de uso

- Reproducir conclusiones de investigacion sobre memoria de agentes: descargar el repo, ejecutar `scripts/verify.py` y `scripts/restore.py --all` y revisar `docs/EVIDENCE_INDEX.md` para auditar cada conclusion contra sus trazas originales.
- Evaluar politicas de compresion de KV-cache: usar las trayectorias SWE y los checkpoints preparados para comparar politicas de retencion y medir el impacto en la calidad de finalizacion.
- Integrar AgentKV o variantes en un agente propio: el repositorio incluye la linea base original y los scripts de evaluacion BFCL, lo que permite replicar el benchmark antes de adoptar cambios.
- Auditar un benchmark de funcionamiento de agentes en pipeline de CI: `scripts/setup_environment.sh online` y `scripts/run_bfcl.py --check` permiten repetir la evaluacion sobre un split smoke sin depender de rutas locales antiguas.
- Estudio de transferencia de importancia entre checkpoints: los scripts de `motivation/importance_transfer/` sirven como plantilla para comparar checkpoints sobre un conjunto fijo de tareas.
- Docencia o revision metodologica: el repo documenta explicitamente resultados negativos, intervalos que contienen cero y experimentos invalidos, utiles como caso practico de reproducibilidad en investigacion con LLM.
- Analisis de datos reales de trazas de agente: `workloads/` contiene estadisticas y trayectorias de workloads adicionales para estudiar patrones de reutilizacion de cache.

## Benchmarks y rendimiento

| Metrica | FableKV (Importance Transfer) | AgentKV original | Notas |
|---|---|---|---|
| Tareas resueltas en 168 preguntas de留出 (split fijo) | 29/168 | 28/168 | La diferencia incluye el cero en el intervalo; no se demuestra mejora estable |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con modelos entrenados. El autor indica que la NLL de lectura offline no equivale a tasa de exito en SWE-bench, y que los experimentos de `motivation/overnight_20261225/` incluyen fallos, pruebas incompletas e invalidas.

## Requisitos de hardware

- Visualizacion de evidencia y reportes: sin GPU, Python 3.11 en Linux, `huggingface_hub` y espacio para 3,1 GB del repo mas los archivos restaurados.
- Inferencia o replay: requiere descargar los pesos BF16 de Qwen3-8B (unos 16 GB) por revision fija.
- VRAM estimada: no disponible en la informacion; para el modelo base de 8B en BF16 se necesita una GPU de al menos 16 GB, aunque no es un dato publicado en el repositorio.
- GPU recomendadas: no disponibles; el repositorio solo indica el flag `--gpu 0` en los scripts de ejecucion.
- Despliegue: scripts propios (`replay`, `online` y `bfcl`), no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Contexto | Licencia | Relevancia |
|---|---|---|---|---|---|
| Qwen/Qwen3-8B | Modelo base | 8B | No disponible | No disponible | Es el checkpoint sobre el que se hacen los experimentos; el repo no contiene pesos propios |
| AgentKV (baseline del repo) | Tecnica de KV-cache para agentes | No aplica | No disponible | Incluye su licencia original en `third_party/archives/` | Linea base con 28/168 frente a 29/168 de Importance Transfer |
| FableKV | Snapshot de investigacion | 8B (base) | No disponible | No disponible | No es una alternativa de inferencia, sino material reproducible del estudio |

No se dispone de datos suficientes para comparar FableKV con modelos de la misma categoria porque no es un modelo entrenado: es evidencia y codigo.

## Limitaciones y advertencias

- No es un modelo listo para produccion: no hay pesos propios, ni model card de rendimiento, ni parametros de generacion declarados.
- Licencia no disponible: revisar los terminos de Qwen/Qwen3-8B y de los componentes de terceros antes de cualquier uso comercial.
- Resultados estadisticamente debiles: 29/168 frente a 28/168 con intervalo que contiene cero; el propio autor advierte que no hay mejora estable demostrada.
- La lectura NLL offline no equivale a tasa de finalizacion de tareas, por lo que las conclusiones no se pueden trasladar sin validacion adicional.
- Experimentos en curso con fallos e invalidaciones marcadas: `motivation/overnight_20261225/` es un snapshot temporal, no una conclusion cerrada.
- Dependencias de doble entorno (Transformers 4.x y 5.x) y requisitos de version de Python: pueden surgir conflictos en entornos compartidos.
- Sesgos del modelo base: no analizados en la documentacion disponible.
- Riesgo de alucinacion: aplicable al modelo base en uso de agente, no cuantificado en este repositorio.
- Idiomas limitados a chino e ingles segun etiquetas.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/Zishan-Shao/FableKV)
- [Modelo base Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- Indice de evidencia: `docs/EVIDENCE_INDEX.md` (dentro del repo)
- Guia de reproduccion: `docs/REPRODUCE.md` (dentro del repo)
- Catalogo de trazas: `docs/TRACE_CATALOG.md` (dentro del repo)
- Fuentes de datos: `docs/DATA_SOURCES.md` (dentro del repo)
- Codigo de terceros con licencias: `third_party/archives/` (BFCL y Qwen-Agent)
- No se encontraron papers, blogs ni demos externos en la informacion disponible.
