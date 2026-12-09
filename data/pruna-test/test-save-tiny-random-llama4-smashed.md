# pruna-test/test-save-tiny-random-llama4-smashed

## Resumen

`pruna-test/test-save-tiny-random-llama4-smashed` es un artefacto de prueba publicado por el equipo de Pruna AI bajo el prefijo `pruna-test`. No es un modelo entrenado para uso real: se trata de un checkpoint diminuto de la arquitectura Llama 4 (variante de texto, `llama4_text`) con pesos aleatorios, generado para validar el pipeline de guardado y carga de la librería Pruna. El nombre lo indica explícitamente: "tiny-random" (diminuto y aleatorio) y "smashed" (optimizado con la herramienta de compresión de Pruna).

El modelo cuenta con 6.519.792 parámetros totales según los pesos en safetensors, un tamaño tres órdenes de magnitud inferior al de cualquier Llama 4 real. Su función es servir como fixture de integración: comprobar que el flujo `PrunaModel.from_pretrained` reconstruye correctamente un modelo comprimido y que la configuración de compresión (`smash_config.json`) se serializa y deserializa sin errores.

Es relevante únicamente como referencia técnica para desarrolladores que trabajen con Pruna o que quieran inspeccionar cómo se estructura un checkpoint "smashed" de la familia Llama 4. No debe emplearse para generación de texto, evaluación de capacidades ni despliegue en producción, ya que sus pesos no han sido entrenados y su salida es ruido estadístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 4 (variante de texto, `llama4_text`), transformer decoder-only |
| Parametros totales | 6.519.792 |
| Parametros activos | no disponible (no se confirma que sea MoE en este checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la configuracion de compresion tiene todas las tecnicas a `false`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (carga via `transformers` o `pruna`) |

## Arquitectura y entrenamiento

El checkpoint declara la arquitectura `llama4_text`, es decir, la torre de texto de Llama 4 implementada en la librería `transformers`. Al tratarse de un modelo "tiny-random", sus pesos se inicializan aleatoriamente y no han pasado por ningún proceso de preentrenamiento, ajuste supervisado, RLHF ni DPO. No hay, por tanto, datos de entrenamiento, número de tokens ni composición de dataset que reportar.

La innovación técnica relevante no está en el modelo sino en el envoltorio: la configuración `smash_config.json` documenta el estado de compresión aplicado por Pruna. En este caso, todas las técnicas listadas (AWQ, GPTQ, HQQ, llm_int8, torchao, torch_compile, kvpress, sage_attn, entre otras) aparecen a `false`, con `batch_size: 1`, `device: "cpu"` y `load_fns: ["transformers"]`. Es decir, el artefacto valida el mecanismo de serialización de la configuración más que una compresión efectiva.

## Capacidades

- Generación de texto: nominalmente soportada por la interfaz `transformers` (`text-generation`), pero sin valor funcional al no haber entrenamiento.
- Razonamiento, código, matemáticas, visión: no disponibles en este checkpoint.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial: sirve como fixture de test para el pipeline de guardado/carga de Pruna (`PrunaModel.from_pretrained`).

## Casos de uso

- Pruebas de integración de Pruna: validar que `PrunaModel.from_pretrained("pruna-test/test-save-tiny-random-llama4-smashed")` carga el checkpoint y aplica la configuración de compresión esperada en un entorno de CI.
- Verificación de serialización de `smash_config.json`: comprobar que los flags de compresión se escriben y leen correctamente tras un ciclo de guardado y recarga.
- Test de compatibilidad con `transformers`: ejercitar la ruta de carga estándar de la arquitectura `llama4_text` sin necesidad de descargar un modelo real de gran tamaño.
- Desarrollo de utilidades de inspección de checkpoints: usar los 6,5 M de parámetros como caso mínimo para validar scripts que enumeran tensores y capas.
- Benchmarking de infraestructura de carga: medir latencia de carga y overhead del wrapper de Pruna en un modelo de tamaño despreciable, aislando el coste del framework.
- Educación y documentación: ejemplo reproducible para explicar cómo se estructura un artefacto "smashed" de la familia Llama 4 en tutoriales y documentación interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al ser un modelo con pesos aleatorios, cualquier métrica de calidad (MMLU, HumanEval, GSM8K) carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (6,5 M de parámetros ocupan ~26 MB en fp32, ~13 MB en fp16); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera; el propio `smash_config.json` fija `device: "cpu"`, lo que sugiere que el caso de uso previsto es CPU.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: `transformers` (ruta estándar) y `pruna` (`PrunaModel.from_pretrained`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este checkpoint.
- Latencia y throughput: no disponibles; al ser un modelo de prueba no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No existen alternativas comparables en la misma categoría (checkpoint de test con pesos aleatorios) más allá de otros fixtures de la organización `hf-internal-testing`, para los que no se han proporcionado datos en esta ficha.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no ha sido entrenado; sus salidas son ruido y no deben interpretarse como texto coherente.
- No apto para producción: cualquier uso en generación real, evaluación o despliegue carece de sentido técnico.
- Licencia no disponible: no se puede confirmar el régimen de uso comercial; al ser un artefacto de test, se recomienda tratar la licencia como incierta.
- Idiomas no declarados: no hay información sobre cobertura lingüística.
- Contexto no disponible: no se especifica la longitud máxima de secuencia soportada por este checkpoint.
- Configuración de compresión vacía: pese al sufijo "smashed", todas las técnicas de optimización están desactivadas, por lo que no representa un caso real de modelo comprimido.
- Nombre engañoso: incluye "llama4" pero su tamaño (6,5 M) y naturaleza aleatoria lo alejan por completo del modelo Llama 4 real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pruna-test/test-save-tiny-random-llama4-smashed
- Repositorio de Pruna: https://github.com/PrunaAI/pruna
- Documentación de Pruna: https://docs.pruna.ai/en/stable/
- Modelo base de referencia (tiny-random-llama4): https://huggingface.co/hf-internal-testing/tiny-random-llama4
- Twitter de Pruna AI: https://twitter.com/PrunaAI
- GitHub de Pruna AI: https://github.com/PrunaAI
- LinkedIn de Pruna AI: https://www.linkedin.com/company/93832878/
- Discord de Pruna AI: https://discord.gg/JFQmtFKCjd
- Reddit de Pruna AI: https://www.reddit.com/r/PrunaAI/
