# SZLHOLDINGS/START-HERE

## Resumen
SZLHOLDINGS/START-HERE no es un modelo de inteligencia artificial, sino una página índice y de documentación de la organización SZLHOLDINGS en Hugging Face. La model card funciona como perfil de la organización y responde a la confusión habitual al explorar el espacio de nombres: bajo la organización conviven 400 repositorios, pero no todos son modelos cargables y muchos no contienen pesos.

El sistema de clasificación se basa en etiquetas `szl-kind:*` en el frontmatter de cada card: `full-weights` (pesos completos), `adapter` (pesos adaptadores con `adapter_config.json`), `card-only` (solo documentación, sin pesos), `adapter-config-only` (configuración sin pesos) y `receipts-backup` (copias de custodia de entrenamiento). Esta página lleva la etiqueta `szl-kind:card-only`, lo que confirma que no contiene pesos ni código.

Su relevancia es de tipo operativo y de gobernanza: documenta qué repositorios son realmente desplegables, cómo cargar adaptadores Lora/PEFT cuando los archivos residen en subcarpetas, y qué política de auditoría y evaluación aplica la organización. Los repositorios con más descargas indicados son SZL-Khipu-1.5B-GGUF (15.063), SZL-Khipu-1.5B (1.718), SZL-Khipu-1.5B-abstain (1.666) y SZL-Forge-1.5B-ReceiptAgent (1.359), todos con 1,5B parámetros según el nombre, pero sin ficha técnica disponible en esta información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio card-only, sin pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no aplica (no contiene pesos; el repositorio es documentación) |

## Arquitectura y entrenamiento
No disponible. El repositorio SZLHOLDINGS/START-HERE no contiene pesos, código de inferencia ni información sobre arquitectura de red, dataset de entrenamiento, número de tokens, procesos de RLHF/DPO o innovaciones técnicas. La model card sí describe, a nivel de organización, un marco de auditoría con un linter horario que verifica regresiones en los 400 repositorios (cards que reclaman pesos inexistentes, adaptadores sin bloque de carga, pesos sin fichero de licencia, configuraciones con rutas de máquina única, etc.) y una puerta de evaluación con umbrales bloqueados que genera recibos con el hash del código de puntuación, el hash del dataset y el modelo base de control.

También describe el esquema de carga de adaptadores mediante `peft` y `transformers`, con la indicación de que cada card de adaptador incluye una sección "Load" que especifica la subcarpeta exacta (`final/`, `ckpt/step-N/`, etc.) a pasar a `PeftModel.from_pretrained`. Los repositorios del espacio de kernels (14 en total, como `szl-kernels`, `szl-govsign`, `szl-lambda-gate` o `YARQA-ATTN`) declaran soporte CPU-only y ninguno publica kernel GPU; solo `szl-lambda-gate` contiene una implementación de referencia de 7,7 KB en `reference/szl_lambda_v1.py`.

## Capacidades
Este repositorio no es un modelo y, por tanto, no tiene capacidades de generación, razonamiento, código, visión ni tool calling. La información disponible permite enumerar únicamente capacidades documentales y de gobernanza:

- Clasificación inequívoca de cada repositorio mediantes etiquetas `szl-kind:*`, evitando intentos de carga fallidos de repositorios card-only o adapter-config-only.
- Instrucciones de carga de adaptadores PEFT con base explícita y subcarpeta indicada.
- Publicación de auditorías reproducibles de la organización: `ORG_MODEL_AUDIT_20261221.md`, `audit_final.csv`, `ORG_MANIFEST_20261221.json` y `PRODUCTION_LINT_20261221.md`.
- Descripción de la política de evaluación: slice de desarrollo fijo, umbrales bloqueados y recibos de evidencia (hash de código, hash de dataset y control base) depositados en `SZLHOLDINGS/wave-logs`.
- Estadísticas agregadas del espacio de nombres: 400 repositorios (175 públicos, 225 privados), 149,7 GB totales, 292 con fichero `LICENSE`, 146 adaptadores, 16 de pesos completos, 230 card o recibo, 14 de kernels y 304 nunca descargados.
- Canal de contacto del propietario: stephen@szlholdings.com.

## Casos de uso
- Selección previa de repositorio antes de descargar: al integrar un modelo SZLHOLDINGS en un pipeline, esta página permite comprobar via la etiqueta `szl-kind:*` si el repositorio es cargable con `transformers`, si requiere `peft` sobre un modelo base concreto o si únicamente contiene documentación.
- Onboarding de equipos en espacios de nombres mixtos: cualquier organización que publique modelos, adaptadores y recibos en el mismo namespace puede adoptar el esquema de etiquetado `szl-kind:*` para reducir errores de carga y descargas innecesarias.
- Automatización de auditoría de artefactos: el linter horario descrito (que comprueba pesos sin licencia, cards que reclaman pesos inexistentes o configuraciones con rutas de máquina) sirve como plantilla para pipelines de cumplimiento de repositorios ML internos.
- Reproducibilidad de evaluación: la política de recibos con hash de código, hash de dataset y modelo base de control permite a un equipo científico reproducir y auditar cada resultado registrado en `SZLHOLDINGS/wave-logs`.
- Documentación de adaptadores PEFT en subcarpetas: la convención de incluir una sección "Load" con el parámetro `subfolder` es directamente aplicable en produccion cuando los checkpoints se guardan en `final/` o `ckpt/step-N/`.
- Referencia de consulta para usuarios finales de los modelos SZL-Khipu y SZL-Forge: la página enlaza los cuatro repositorios que concentran casi todo el tráfico de descargas y aclara cuál es el punto de entrada para cada tipo de artefacto.
- Due diligence sobre licencias y artefactos publicados: los recuentos de licencias, adaptadores, pesos completos y kernels permiten estimar el alcance real del espacio de nombres antes de una integración.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Este repositorio no contiene pesos ni código, por lo que no tiene requisitos de VRAM ni de GPU para su consulta.
- Los repositorios de kernels del mismo espacio de nombres (`szl-kernels`, `szl-govsign`, `szl-lambda-gate`, etc.) declaran soporte CPU-only y ninguno publica kernel GPU, por lo que no requieren hardware acelerador.
- Para los repositorios con pesos (SZL-Khipu-1.5B, SZL-Khipu-1.5B-GGUF, SZL-Khipu-1.5B-abstain, SZL-Forge-1.5B-ReceiptAgent) esta página solo indica su existencia y recuento de descargas; la VRAM estimada no está disponible en la información proporcionada.
- No se documentan opciones de despliegue concretas (vLLM, llama.cpp, Ollama ni TGI) ni latencias o throughput estimados; el único procedimiento técnico descrito es la carga de adaptadores mediante `transformers` y `peft` en `bfloat16` con `device_map="auto"`.
- Los pesos gestionados por el ejemplo de carga de la card usan el modelo base `Qwen/Qwen3.5-9B` como muestra, pero el conjunto de adaptadores reales indica que cada card describe su base de forma literal.

## Comparativa con modelos similares
No procede una comparativa de modelos porque SZLHOLDINGS/START-HERE no es un modelo de lenguaje. Se puede compararlo, en clave de gobernanza de repositorios, con otras páginas índice de organizaciones de Hugging Face, aunque la información disponible no detalla esos casos.

| Aspecto | SZLHOLDINGS/START-HERE | Páginas de organizacion tipicas | Modelo base indicado en el ejemplo |
|---|---|---|---|
| Funcion | Indice y politica de etiquetado del namespace | Presentar auspiciadores | Carga de adaptadores PEFT |
| Pesos | Ninguno (card-only) | Ninguno | Si |
| Licencia | apache-2.0 | no disponible | no disponible |
| Descargas | 0 (tipico de card-only) | no disponible | 15.063 en SZL-Khipu-1.5B-GGUF |

El único comparador interno explícito son los propios repositorios de la organización: 16 con pesos completos, 146 adaptadores, 230 cards o recibos y 14 repositorios de kernels (ninguno ejecutable en GPU).

## Limitaciones y advertencias
- No es un modelo: intentar cargarlo con `AutoModelForCausalLM.from_pretrained` fallará, y la fila `szl-kind:card-only` del frontmatter confirma que no contiene pesos ni código.
- Si una card describe pesos pero la etiqueta dice `card-only`, prevalece la etiqueta; el encabezado de la propia card lo advierte.
- No se publican parámetros, contexto, cambios de arquitectura, cuantizaciones ni idiomas soportados de los modelos reales dentro del namespace.
- Los 14 repositorios de kernels no publican kernel GPU y declaran soporte CPU-only; trece no contienen compilación ni artefacto compilado.
- 304 de los 400 repositorios no han recibido nunca una descarga, lo que indica que el espacio de nombres está mayoritariamente inactivo.
- El proceso de auditoría descrito es interno a la organización; su reproducción externa depende de la disponibilidad pública de los ficheros en `SZLHOLDINGS/wave-logs`.
- Licencia: la página este bajo apache-2.0, pero esa licencia no necesariamente cubre los pesos de los modelos enlazados; debe comprobarse la licencia de cada repositorio.
- No se dispone de información sobre riesgos de alucinación ni sesgos porque se trata de un repositorio documental.

## Enlaces
- Página principal: https://huggingface.co/SZLHOLDINGS/START-HERE
- SZL-Khipu-1.5B-GGUF: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF
- SZL-Khipu-1.5B: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- SZL-Khipu-1.5B-abstain: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain
- SZL-Forge-1.5B-ReceiptAgent: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Repositorios de kernels referenciados: https://huggingface.co/SZLHOLDINGS/szl-kernels, https://huggingface.co/SZLHOLDINGS/szl-govsign, https://huggingface.co/SZLHOLDINGS/szl-lambda-gate, https://huggingface.co/SZLHOLDINGS/szl-governed-norm, https://huggingface.co/SZLHOLDINGS/szl-blocked, https://huggingface.co/SZLHOLDINGS/szl-block-kv, https://huggingface.co/SZLHOLDINGS/szl-invariants, https://huggingface.co/SZLHOLDINGS/szl-formulas, https://huggingface.co/SZLHOLDINGS/szl-maskmod, https://huggingface.co/SZLHOLDINGS/szl-ouroboros, https://huggingface.co/SZLHOLDINGS/szl-provctl, https://huggingface.co/SZLHOLDINGS/szl-receipt-attn, https://huggingface.co/SZLHOLDINGS/YARQA-ATTN, https://huggingface.co/SZLHOLDINGS/governed-inference-meter
- Auditorías y registro: repositorio `SZLHOLDINGS/wave-logs`, rutas `mesh/2026-12-21/org-model-audit/ORG_MODEL_AUDIT_20261221.md`, `audit_final.csv`, `ORG_MANIFEST_20261221.json`, `PRODUCTION_LINT_20261221.md` y `eval/`
- Contacto del propietario: stephen@szlholdings.com
