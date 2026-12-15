# reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF

## Resumen

Qwen3.5-2B-CyberSec-GGUF es una exportación en formato GGUF del modelo ajustado Qwen3.5-2B-CyberSec, publicado por el usuario reaperdoesntknow. Se trata de un modelo de 1.942.653.248 parámetros (aproximadamente 2B) derivado de Qwen3.5-2B de Unsloth, especializado en instrucciones de ciberseguridad mediante ajuste fino sobre el dataset Trendyol Cybersecurity Instruction Tuning Dataset. El paquete GGUF está pensado para inferencia local con runtimes compatibles con llama.cpp (llama.cpp, Ollama, entre otros).

La relevancia de esta ficha radica en que ofrece una alternativa ligera y ejecutable en CPU o GPU de consumo para tareas conversacionales de ciberseguridad, con cuantizaciones que van desde BF16 (3,90 GB) hasta Q4_K_M (1,31 GB). No obstante, el autor no publica resultados de benchmarks ni evaluaciones de seguridad, y advierte explícitamente de que el modelo no debe usarse como control de seguridad autoritativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del checkpoint fuente no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo fuente es un ajuste fino de Qwen3.5-2B (registrado como upstream base `unsloth/Qwen3.5-2B`) sobre el dataset Trendyol Cybersecurity Instruction Tuning Dataset. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF, DPO o similares. La configuración del modelo fuente incluye componentes de visión, y el repositorio GGUF incluye un fichero proyector multimodal (`Qwen3.5-2B.BF16-mmproj.gguf`), aunque el autor advierte de que no hay una prueba de humo documentada que confirme el soporte multimodal en este release.

No se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información disponible. El proceso de cuantización se realizó presumiblemente con herramientas estándar de llama.cpp, pero no se especifica la herramienta ni los parámetros exactos.

## Capacidades

- Generación de texto conversacional en el dominio de ciberseguridad.
- Ajuste fino orientado a instrucciones de seguridad (dataset Trendyol Cybersecurity).
- Posible soporte multimodal (visión) por presencia del proyector, pero no verificado ni documentado en este release.
- Compatibilidad con runtimes llama.cpp y Ollama mediante formato GGUF.
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- Capacidades de tool calling, agentes, razonamiento multi-paso o multilingüismo: no disponibles en la documentación.

## Casos de uso

- Evaluación cualitativa local del checkpoint fuente: cargar las distintas cuantizaciones (BF16, Q8_0, Q4_K_M) en llama.cpp u Ollama para comparar la calidad de las respuestas antes de decidir un despliegue.
- Experimentación en CPU o GPU de consumo: ejecutar el modelo en un portátil o estación de trabajo sin GPU dedicada usando Q4_K_M (1,31 GB), adecuado para pruebas de concepto de asistentes de ciberseguridad.
- Generación de explicaciones educativas sobre conceptos de seguridad: el ajuste sobre el dataset Trendyol permite obtener respuestas conversacionales sobre vulnerabilidades, controles y buenas prácticas, siempre con revisión humana.
- Asistencia en análisis de configuraciones y revisión de políticas: usar el modelo como borrador inicial de recomendaciones que luego un analista valida, aprovechando su naturaleza conversacional.
- Comparación de calidad entre cuantizaciones: el repositorio incluye tres niveles (BF16, Q8_0, Q4_K_M), lo que permite medir la degradación de calidad en tareas de seguridad antes de elegir un formato para producción.
- Integración en pipelines de formación o concienciación: generar escenarios y preguntas de ciberseguridad para materiales internos, con revisión posterior por parte de un experto.
- Prototipado de chatbots de soporte en seguridad: desplegar con Ollama (`ollama run hf.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF:Q4_K_M`) para validar flujos conversacionales antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que este release GGUF no incluye informes de benchmark, regresión ni evaluación de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q4_K_M (1,31 GB de pesos), 2,5-3 GB con Q8_0 (2,08 GB) y 4-5 GB con BF16 (3,90 GB), sumando overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes con holgura. En entornos de servidor, A100 o H100 no son necesarias para este tamaño, pero funcionarían.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU con 4 GB o más de VRAM; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja`), Ollama (`ollama run hf.co/...`), y cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio, entre otros).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec-GGUF | ~2B | no disponible | Apache-2.0 | GGUF | Ajuste en ciberseguridad; sin benchmarks publicados |
| Qwen3.5-2B (base, Unsloth) | ~2B | no disponible | no disponible en esta ficha | safetensors/GGUF | Modelo base sin ajuste específico de ciberseguridad |
| Qwen3.5-2B-CyberSec (fuente) | ~2B | no disponible | Apache-2.0 | safetensors | Checkpoint fuente del que deriva este GGUF |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- La cuantización puede alterar la calidad y el comportamiento respecto al checkpoint fuente; no hay informe de regresión que lo cuantifique.
- No se publican benchmarks, evaluaciones de seguridad ni pruebas de regresión en este release.
- Las instrucciones de seguridad generadas pueden ser incorrectas, inseguras o de doble uso; no deben ejecutarse comandos generados sin revisión y aislamiento.
- El modelo no debe usarse como control de seguridad autoritativo ni como tomador de decisiones en producción.
- El soporte multimodal (visión) no está verificado: el proyector está presente, pero no hay prueba de humo documentada; conviene validar proyector, formato de prompt, versión del runtime y ruta de imagen antes de asumir soporte.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe.
- Longitud de contexto no disponible; no se recomienda asumir ventanas largas sin verificación.
- Sesgos conocidos: no disponibles en la documentación; el ajuste sobre un dataset específico puede introducir sesgos propios del mismo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Checkpoint fuente: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Modelo base upstream: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Colección CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
