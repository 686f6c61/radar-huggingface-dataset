# SZLHOLDINGS/salad-ring-v3

## Resumen

salad-ring-v3 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B, un transformer causal de 1.700 millones de parametros con soporte nativo de modo de razonamiento. El adaptador se distribuye en formato safetensors dentro de subcarpetas (`final/` y `checkpoint-200/`) y esta etiquetado como artefacto historico o reemplazado dentro de la linea de modelos del "estate" de SZL Holdings, con auditoria de fecha 2026-12-21.

Su relevancia practica es limitada: el repositorio registra cero descargas y cero likes, no publica datos de entrenamiento ni resultados de benchmarks, y la propia model card lo describe como un artefacto interno de linaje con verificación de ejecucion en CPU. Aun asi, incluye receta de carga reproducible con `transformers` + `peft` y trazabilidad de procedencia (escaneo de secretos sin hallazgos, recibos de auditoria en SZLHOLDINGS/wave-logs).

El modelo resuelve el caso de uso de adaptar el comportamiento de Qwen3-1.7B mediante pesos adicionales de bajo rango sin reentrenar la base completa, lo que reduce el almacenamiento y permite intercambiar adaptadores sobre la misma copia de los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Qwen3-1.7B) con adaptador PEFT/LoRA |
| Parametros totales | No disponible (adaptador PEFT; el base tiene 1,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, subcarpetas `final/` y `checkpoint-200/`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino un adaptador de parametros eficientes (PEFT) que se monta sobre Qwen/Qwen3-1.7B. La model card indica que los ficheros del adaptador residen en subcarpetas (`final/` y `checkpoint-200/`) y que una carga sobre la raiz del repo falla; es necesario especificar `subfolder` en `PeftModel.from_pretrained`. El repositorio ocupa 1,2 GB, con 153 ficheros y 41 ficheros de pesos segun la auditoria interna del 2026-12-06.

No se publica informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplico RLHF o DPO. Tampoco se detalla la configuracion del adaptador (rango, alpha, modulos objetivo). La verificacion registrada en la model card (recibo del 2026-12-08) consistio en cargar el adaptador y el tokenizador desde el repo y ejecutar una generacion en CPU, que produjo la salida "Operational." con etiquetas think vacias. Existe una incoherencia documental: la seccion de carga anadida el 2026-12-21 muestra un ejemplo con el modelo base "Qwen/Qwen3.5-9B", mientras que la metadata y el quickstart verifican Qwen/Qwen3-1.7B; conviene leer `adapter_config.json` antes de cargar.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen3-1.7B.
- Modo de razonamiento con etiquetas think, presente en la generacion de ejemplo de la model card (aunque la salida registrada las deja vacias).
- Carga mediante `transformers`, `peft` y `AutoTokenizer` con identificacion de subcarpeta.
- Ejecucion verificada en CPU con pesos en bfloat16.
- Soporte de tool calling, agentes, vision, audio o multilingue: no disponible en la informacion proporcionada para este adaptador.

## Casos de uso

- Evaluacion de adaptadores LoRA: cargar el adaptador sobre Qwen3-1.7B con `PeftModel.from_pretrained(..., subfolder="final")` para comparar su comportamiento frente a la base en tareas de generacion de texto.
- Investigacion de linaje y procedencia de artefactos: usar el repositorio como ejemplo auditado (escaneo de secretos, recibos en wave-logs, auditoria de arbol de ficheros) para estudiar trazabilidad de modelos.
- Pruebas de integracion en pipelines de PEFT: validar rutas de carga con subcarpetas (`final/` y `checkpoint-200/`) en entornos de CI que verifican compatibilidad de adaptadores.
- Reproduccion de recibos minimos en CPU: ejecutar el quickstart en maquinas sin GPU para comprobar que la carga y la generacion funcionan con bfloat16.
- Monitorizacion de lineas de modelos internas: emplear las etiquetas `szl-kind:adapter` y `szl-audit:2026-12-21` para catalogar y filtrar artefactos dentro de un registro interno.
- Base para experimentos de ajuste posterior: partir de un adaptador ya entrenado (aunque sea historico) para continuar el ajuste con datos propios en lugar de entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador sobre el base de 1,7 mil millones en bfloat16: aproximadamente 3,5-4 GB para pesos mas overhead de activaciones y KV cache; no hay cifras oficiales para este adaptador.
- GPU recomendadas: cualquier GPU de 8 GB o mas (RTX 3060, RTX 4060, RTX 4090, A100, H100) es suficiente para inferencia del base de 1,7B en bfloat16; el adaptador anade un consumo marginal.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas en bfloat16; en cuantizacion de 4 bits del base cabria en 4-6 GB, aunque no se documentan cuantizaciones para el adaptador.
- Opciones de despliegue: `transformers` + `peft` (verificado en CPU en la model card). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este adaptador.
- Latencia y throughput: no disponible. La unica ejecucion registrada es una generacion en CPU sin metricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-ring-v3 (adaptador sobre Qwen3-1.7B) | Adaptador PEFT sobre base de 1,7B | No disponible | Sin benchmarks publicados; 0 descargas | apache-2.0 | Hugging Face, subcarpetas `final/` y `checkpoint-200/` |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en la informacion proporcionada | Sin datos en la informacion proporcionada | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base alternativo citado en la card) | 9B nominales | No disponible | Sin datos en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |

La comparativa con otros adaptadores LoRA publicos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto marcado explicitamente como "historical/superseded": su linea ha sido reemplazada por una generacion posterior del autor.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia publica de uso ni validacion externa.
- No se documentan datos de entrenamiento, hiperparametros del adaptador ni evaluaciones de calidad; el riesgo de alucinacion del base Qwen3-1.7B no esta cuantificado para este adaptador.
- Incoherencia en la model card: el quickstart verificado usa Qwen/Qwen3-1.7B, pero un ejemplo posterior referencia Qwen/Qwen3.5-9B. Cargar con el base equivocado producira errores o pesos no alineados; comprobar `adapter_config.json`.
- La carga desde la raiz del repositorio falla; es obligatorio indicar `subfolder` (`final` o `checkpoint-200`).
- Idiomas soportados no disponibles; no asumir cobertura multilingue sin evaluar el adaptador sobre el base.
- Licencia apache-2.0 declarada, pero la procedencia es un "estate" interno con gobernanza propia; revisar terminos del modelo base Qwen3-1.7B antes de uso comercial.
- La salida de ejemplo registrada contiene etiquetas think vacias, lo que sugiere que el adaptador puede no ejercitar el modo de razonamiento del base.
- Sin soporte documentado en servidores de inferencia (vLLM, TGI, llama.cpp, Ollama), lo que limita su despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Registro de auditoria citado: SZLHOLDINGS/wave-logs (laps 105 y 108), no disponible como enlace directo en la informacion proporcionada
