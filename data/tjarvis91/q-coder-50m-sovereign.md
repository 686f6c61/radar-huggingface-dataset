# tjarvis91/Q-Coder-50M-Sovereign

## Resumen

Q-Coder-50M-Sovereign es un checkpoint de investigación de ~50 millones de parámetros desarrollado por Thomas D. Jarvis (JE Horizon LLC) dentro de la familia de especialistas Qovaryx. Su tarea prevista es la generación de fragmentos cortos de código Python a partir de peticiones en texto, sobre un decodificador propio de 12 capas y anchura 512 con un vocabulario de 32.000 tokens. Está archivado como artefacto exploratorio y no forma parte de ningún instalador publicado.

El modelo se presenta explícitamente como un especialista de tarea estrecha, no como un asistente de programación general. Su única evaluación documentada es un fixture interno de 53 filas con métrica exact match, donde obtiene 53/53 (intervalo de confianza Clopper-Pearson del 95 %: [0,933; 1,000]); el autor advierte de que ese resultado no es extrapolable a entradas arbitrarias ni a esquemas distintos.

Su relevancia actual es metodológica más que práctica: sirve como ejemplo de evaluación con intervalos binomiales correctos en modelos diminutos de código, y como referencia para despliegues de inferencia local de juguete. No es un release estándar de Transformers ni se carga con `AutoModel`, lo que limita su uso directo fuera del ecosistema del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer de solo decodificación (decoder-only) personalizado, clase `FinanceDecoder` / `DecoderConfig`, 12 capas, anchura 512 |
| Parametros totales | ~50M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), `config.json`, `tokenizer.json`, `release.json` |

## Arquitectura y entrenamiento

La arquitectura es un decodificador personalizado de solo decodificación con 12 capas, dimensión de modelo 512 y vocabulario de 32.000 tokens, implementado en el paquete `bleeding_edge.model.decoder` mediante las clases `FinanceDecoder` y `DecoderConfig`. El modelo base es `tjarvis91/qovaryx-50m-scratch-base`, un checkpoint de inicialización aleatoria con el que este release mantiene una relación de ajuste fino (finetune); el autor advierte de que vocabulario y pesos no son intercambiables entre ambos.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se describen innovaciones como decodificación especulativa o atención lineal. El repositorio incluye un `release.json` con metadatos históricos de evaluación, pero no un recetario de entrenamiento reproducible.

## Capacidades

- Generación de fragmentos cortos de código Python a partir de peticiones en lenguaje natural.
- Tarea estrecha y estructurada: el autor la define como generación de snippets pequeños, no como asistencia de programación general.
- Salida en inglés como idioma de entrada y contexto.
- Inferencia local prevista (tag `local-inference`).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio) documentadas.
- Sin modo de razonamiento ni etiquetas think referenciadas.

## Casos de uso

- Evaluación de técnicas de ajuste fino en modelos diminutos: el checkpoint puede usarse como referencia para comparar curvas de pérdida y sobreajuste en dominios estrechos de generación de código.
- Estudio de intervalos de confianza en benchmarks pequeños: el autor usa un fixture de 53 filas con intervalos Clopper-Pearson, lo que lo convierte en material docente para discutir la evaluación estadística en modelos pequeños.
- Prototipado de pipelines de código en entornos con restricciones fuertes de memoria: con ~50M de parámetros, la carga es viable en CPU y GPUs de gama baja, útil para pruebas de concepto de generación local.
- Generación de utilidades de una sola función: escenarios como parsear una cadena, convertir formatos o escribir un bucle corto, donde el snippet es autocontenido y revisable manualmente.
- Experimentación educativa: análisis de cómo un decodificador de 12 capas y 512 de anchura representa sintaxis Python, utile en asignaturas de NLP.
- Reproducción de investigación archivada: permite reproducir el flujo del autor cargando `FinanceDecoder` y el tokenizer del repositorio para validar el fixture interno de 53 filas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Exact match | 53/53 (1,000) | Fixture interno, n = 53 | Intervalo Clopper-Pearson 95 %: [0,933; 1,000] |
| Bootstrap CI | 1,000 | Fixture interno | Degenerado por varianza cero; el autor desaconseja citarlo |

No se han publicado resultados de benchmarks en la información disponible más allá de este fixture interno. El autor recalca que la puntuación no implica generalización a entradas arbitrarias, documentos no familiares ni esquemas distintos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión FP32: aproximadamente 200 MB para los ~50M de parámetros más el estado de activaciones, holgadamente por debajo de 1 GB.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4090, incluso integradas; también funciona en CPU.
- GPU recomendadas: no se especifican en la información; el tamaño no requiere A100 ni H100.
- Opciones de despliegue: el modelo no es un release estándar de Transformers, y el loader histórico importa `bleeding_edge.model.decoder`, paquete no incluido en el repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a modelos comparables de tamaño similar o tarea equivalente.

## Limitaciones y advertencias

- Artefacto archivado: el autor lo declara explícitamente como research checkpoint archivado, no ejecutable dentro de ningún instalador publicado.
- No es un release estándar de Transformers: requiere importar `FinanceDecoder` y `DecoderConfig` desde `bleeding_edge.model.decoder`, un paquete no incluido en el repositorio.
- No hay versión cuantizada ni formato GGUF publicado; no se puede desplegar con las herramientas habituales (llama.cpp, Ollama, vLLM) sin conversión manual.
- Evaluación sobre fixture interno de n = 53: no establece rendimiento en entradas arbitrarias, documentos no familiares o esquemas distintos.
- Riesgo de alucinación: el autor advierte de que el código generado puede ser incorrecto o inseguro y debe revisarse y probarse antes de su uso.
- Sin capacidades de asistente general: no es adecuado como asistente de programación genérico.
- Idiomas: solo inglés; no se documenta soporte multilingüe.
- Licencia Apache-2.0 declarada en los metadatos, pero el autor indica que esa declaración no certifica la procedencia o licencia de cada ejemplo de entrenamiento histórico ni de dependencias downstream.
- El repositorio base `qovaryx-50m-scratch-base` no es intercambiable en vocabulario ni pesos con este release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign
- Revisión archivada `022eef130e1a`: https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign/tree/022eef130e1a6ed2e3efe5ca7ab0c206ebe87a3a
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Colección JE Horizon Research: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Familia de especialistas Q-50M Sovereign: Q-RAG, Q-Triage, Q-DocCite, Q-Invoice, Q-ToolCall, Q-Meeting, Q-FinCite, Q-CmdSafe, Q-SheetExtract
- Web del autor: https://jehorizon.com
- Página de investigación: https://jehorizon.com/research/
- Registro de superficie y autoridad: https://jehorizon.com/status/
- Producto Qovaryx (rebalanceador ETF determinista): https://jehorizon.com/qovaryx/
- Metodología del producto: https://jehorizon.com/qovaryx/methodology/
- Notas de investigación públicas: https://github.com/thron-j/qovaryx-ai-research
- Resúmenes y citas en GitHub: https://github.com/jarvist0254/research
- Información de empresa: https://jehorizon.com/llms.txt
- Aplicación Windows Qovaryx 3.1.22.0 (Microsoft Store): identificador 9PM4GV91FGFC
- Contacto: support@jehorizon.com
