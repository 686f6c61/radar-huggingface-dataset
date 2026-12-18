# SZLHOLDINGS/salad-ring-v3

## Resumen

`salad-ring-v3` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B, orientado a generación de texto en el pipeline `text-generation`. El repositorio contiene únicamente los pesos del adaptador, no el modelo completo, y se distribuye bajo licencia Apache 2.0. El tamaño del repositorio es de 1,2 GB, con 153 ficheros y 41 ficheros de pesos según la auditoría interna del autor.

El propio autor lo etiqueta como un "artefacto histórico/superado" dentro de su línea interna ("estate"), con cero descargas en el momento de la auditoría (2026-12-06) y sin uso público documentado. La model card indica que el adaptador se verificó operativo en CPU mediante un quickstart ejecutado literalmente (recibo 2026-12-08T03:08:42Z), cargando el adaptador desde el subdirectorio `final/` y generando texto. La generación de muestra registrada es trivial ("Operational.").

Por su naturaleza de adaptador LoRA sobre un modelo de 1.700 millones de parámetros, su relevancia práctica es limitada fuera del contexto del "estate" del autor: no hay documentación sobre datos de entrenamiento, idiomas, benchmarks ni casos de uso declarados. Se describe aquí como ficha técnica por completitud, dejando explícito qué datos no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer Qwen3-1.7B |
| Parametros totales | No disponible (adaptador; el modelo base tiene 1,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), subcarpeta `final/` |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT entrenado sobre Qwen/Qwen3-1.7B, un transformer causal de 1.700 millones de parámetros de la familia Qwen3. La model card no documenta el método de ajuste (LoRA, QLoRA u otro), el rango, los módulos objetivo, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovación técnica propia del adaptador.

La única evidencia de entrenamiento y verificación es la auditoría interna del autor (LAP105, 2026-12-06) y la verificación de carga en CPU (lap108, 2026-12-08), que confirman que el adaptador carga y genera texto, pero no aportan información sobre calidad, dominio de especialización ni comportamiento esperado. El autor declara que el artefacto está "superseded" por su línea frontera actual, sin especificar cuál es.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Qwen3-1.7B.
- Carga mediante `peft.PeftModel.from_pretrained` sobre el modelo base en `bfloat16`.
- La model card menciona etiquetas think en la generación de muestra, lo que sugiere que el modelo base emplea modo de razonamiento; no se detalla si el adaptador lo preserva o lo modifica.
- No hay evidencia documentada de soporte de tool calling, function calling, agentes, multi-step reasoning, visión, audio ni capacidades multilingües específicas del adaptador.
- No se documentan capacidades adicionales más allá de la generación de texto básica verificada en el quickstart.

## Casos de uso

- Evaluación de adaptadores PEFT en pipelines internos: el adaptador puede cargarse con `PeftModel.from_pretrained` sobre Qwen3-1.7B para probar flujos de ajuste fino sobre un modelo pequeño, útil como plantilla de integración en entornos de investigación.
- Reproducción de la verificación del autor: el quickstart de la model card permite reproducir la carga y generación en CPU, sirviendo como test de humo de la cadena `transformers` + `peft`.
- Experimentación con modelos de 1,7B en hardware limitado: al ser un adaptador sobre un modelo pequeño, puede ejecutarse en CPU o en GPU consumer para pruebas de concepto de generación de texto.
- Auditoría de procedencia y gobernanza: el repositorio incluye referencias a recibos de auditoría (`SZLHOLDINGS/wave-logs`), lo que lo hace útil como ejemplo de trazabilidad de artefactos en un "estate" interno.
- Base para comparativas de adaptadores: puede emplearse como referencia en estudios sobre el efecto de adaptadores LoRA en modelos Qwen3 pequeños.
- Docencia y formación en PEFT: el ejemplo de carga con subcarpeta `final/` ilustra el uso de adaptadores distribuidos por separado del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen3-1.7B en `bfloat16` requiere aproximadamente 3,4 GB de pesos, más overhead de activaciones y KV cache. El adaptador añade una cantidad marginal de memoria.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, cabe en GPU consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 sin problemas.
- Cabe en GPU consumer: sí, el modelo base de 1,7B en `bfloat16` o cuantizado en 8/4 bits es apto para GPUs consumer de 8 GB o más.
- Opciones de despliegue: `transformers` + `peft` (verificado en CPU por el autor). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, requeriría fusión previa con el modelo base para muchos de esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-ring-v3 (adaptador sobre Qwen3-1.7B) | Adaptador sobre 1,7B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Artefacto interno del autor, sin benchmarks |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B | No disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base del adaptador |
| Adaptadores PEFT genéricos sobre Qwen3-1.7B | Variables | Heredado del base | Según autor | Hugging Face | No hay comparativa directa publicada |

No se dispone de datos de rendimiento del adaptador que permitan una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor marca el artefacto como "historical/superseded", lo que desaconseja su uso en producción frente a la línea actual del propio autor.
- Cero descargas y ausencia de documentación sobre datos de entrenamiento, dominio o calidad: no hay evidencia de utilidad más allá del test de humo en CPU.
- No se documentan sesgos conocidos, pero al heredar el comportamiento del modelo base Qwen3-1.7B, arrastra los sesgos de este.
- Riesgo de alucinación no evaluado; la única generación documentada es trivial ("Operational.").
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe específica del adaptador.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y de documentación de entrenamiento hace arriesgado su despliegue en producción.
- El adaptador requiere cargar el modelo base Qwen3-1.7B por separado; no es un modelo autónomo.
- La model card incluye referencias a auditorías internas del autor que no son verificables externamente.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Índice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio del autor: https://github.com/szl-holdings
