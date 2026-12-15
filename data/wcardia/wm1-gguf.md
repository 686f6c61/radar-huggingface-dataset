# wcardia/WM1-GGUF

## Resumen

WM1-GGUF es la exportación en formato GGUF del modelo WM1, un modelo de lenguaje denso de 251 millones de parámetros desarrollado por el autor wcardia y entrenado desde cero en portugués e inglés. El modelo se distribuye bajo licencia Apache-2.0 y está pensado para su uso con llama.cpp y llama-server, incluyendo una plantilla de chat v7.1 embebida que facilita el soporte de tool calling estructurado.

La arquitectura es híbrida: combina 14 capas de atención lineal (DeltaNet) con 4 capas de atención completa, con GQA de 16 cabezas de consulta y 8 de clave-valor, y un vocabulario de 32.768 tokens mediante el tokenizador Leire, optimizado para portugués de Brasil. El entrenamiento se realizó con 17.000 millones de tokens en GPUs de consumo, con una ventana de contexto de entrenamiento de 2.048 tokens.

Su relevancia radica en ser un modelo pequeño (250M) con soporte nativo de tool calling y buen rendimiento en tareas de portugués, lo que lo hace adecuado para entornos con recursos limitados y aplicaciones en lengua portuguesa. No obstante, el propio autor lo marca como experimental y no apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 14 capas de atención lineal (DeltaNet) + 4 capas de atención completa, intervalo 4, GQA 16Q/8KV, embeddings atados |
| Parametros totales | 251.222.848 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens de entrenamiento; hasta 8.192 con YaRN (calidad real ~2k) |
| Tipos de cuantizacion | F16 (referencia sin pérdida, ~504 MB) y Q4_K_M (~162 MB) |
| Idiomas soportados | Inglés y portugués (portugués de Brasil) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

WM1 es un transformer híbrido denso de 251 millones de parámetros. La arquitectura `qwen3_5_text` combina 14 capas de atención lineal basadas en DeltaNet con 4 capas de atención completa, aplicadas cada 4 capas. Utiliza GQA con 16 cabezas de consulta y 8 de clave-valor, embeddings atados y un vocabulario de 32.768 tokens mediante el tokenizador Leire, un BPE optimizado para portugués de Brasil.

El preentrenamiento se realizó desde cero con 17.000 millones de tokens en GPUs de consumo, seguido de ajuste fino de instrucciones para seguir órdenes, mantener conversaciones y emitir llamadas a herramientas en formato estructurado. La exportación GGUF incluye la plantilla de chat v7.1 con roles reservados de Leire y un contrato de herramientas basado en bloques de tool_call, compatible con el autoparser de llama.cpp. Los archivos de herramientas comparten los mismos pesos que las variantes f16 y q4_K_M, cambiando solo la plantilla y los metadatos de herramientas.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y portugués.
- Tool calling y function calling estructurado mediante el contrato de bloques de tool_call y el autoparser de llama.cpp (requiere `--jinja` y llama.cpp ≥ b11886).
- Razonamiento básico y resolución de tareas de conocimiento y gramática en portugués.
- Capacidades multilingües limitadas a inglés y portugués.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking).
- Soporte de agentes y razonamiento multi-paso limitado por el tamaño del modelo y la ventana efectiva de 2k tokens.

## Casos de uso

- Asistentes conversacionales en portugués de Brasil: el modelo puede gestionar diálogos multi-turno con un contexto efectivo de 2.048 tokens, adecuado para consultas breves y tareas de atención al cliente de baja complejidad.
- Integración de tool calling en aplicaciones locales: mediante llama-server con `--jinja`, el modelo puede emitir llamadas a funciones estructuradas en la API compatible con OpenAI, útil para prototipos de agentes en entornos con recursos limitados.
- Generación de texto en dispositivos de bajo consumo: con la cuantización Q4_K_M (~162 MB), puede ejecutarse en GPUs de consumo modestas o incluso en CPU, ideal para demos y pruebas locales.
- Evaluación de técnicas de cuantización: al ofrecer versiones F16 y Q4_K_M del mismo checkpoint, sirve como banco de pruebas para medir el impacto de la cuantización en modelos pequeños.
- Investigación en modelos híbridos de atención lineal: la combinación de DeltaNet y atención completa permite estudiar el comportamiento de arquitecturas híbridas en modelos de 250M.
- Procesamiento de texto en portugués con requisitos de privacidad: al ejecutarse localmente con llama.cpp, permite procesar datos sensibles sin enviarlos a servicios externos, con la advertencia de que no es apto para entornos críticos.
- Educación y experimentación con LLMs: su tamaño reducido y su licencia Apache-2.0 lo hacen adecuado para aprender a desplegar modelos con llama.cpp y experimentar con plantillas de herramientas.

## Benchmarks y rendimiento

Resultados medidos en el modelo en formato HF (bfloat16) con LM Evaluation Harness, comparados con LFM2.5-230M y gemma-3-270m-it:

| Metrica | LFM2.5-230M | gemma-3-270m-it | WM1 |
|---|---|---|---|
| Knowledge PT | 49.1 | 52.5 | 63.5 |
| Grammar PT | 61.7 | 75.8 | 86.7 |
| Winograd PT | 50.5 | 54.4 | 53.3 |
| InferBR | 34.1 | 33.3 | 34.1 |
| ASSIN2 | 39.7 | 50.0 | 47.5 |
| MMLU-PT | 33.8 | 25.2 | 24.6 |
| GPQA | 23.7 | 23.2 | 31.3 |
| HellaSwag | 40.9 | 39.3 | 32.5 |
| ARC Easy | 56.1 | 50.8 | 38.8 |
| ARC | 31.8 | 27.0 | 26.3 |
| PIQA | 64.8 | 66.5 | 59.1 |
| ArithMark3 | 67.3 | 38.3 | 37.3 |
| MMLU-EN | 38.7 | 24.9 | 25.0 |
| IFEval (strict) | 65.2 | 25.3 | 10.5 |

WM1 destaca en Knowledge PT (63.5) y Grammar PT (86.7), pero queda por detrás en IFEval strict (10.5), HellaSwag y ARC Easy. Los benchmarks de conocimiento y gramática en portugués se midieron con los datasets públicos Knowledge-PT v1 y Grammar-PT v1 (CC-BY-4.0).

## Requisitos de hardware

- VRAM estimada para inferencia: ~504 MB en F16 y ~162 MB en Q4_K_M, más overhead del runtime.
- GPU recomendadas: cualquier GPU de consumo con al menos 1-2 GB de VRAM; funciona también en CPU.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: llama.cpp y llama-server (recomendado, con `--jinja` para tool calling), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Configuración de referencia: `llama-server -m WM1-q4_K_M.gguf --jinja --host 127.0.0.1 --port 8080 -c 8192 --rope-scaling yarn --rope-scale 4 --yarn-orig-ctx 2048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| WM1 | 251M | 2.048 (hasta 8.192 con YaRN) | Apache-2.0 | Knowledge PT 63.5, Grammar PT 86.7, GPQA 31.3; IFEval 10.5 |
| LFM2.5-230M | 230M | no disponible | no disponible | IFEval 65.2, ArithMark3 67.3, PIQA 64.8 |
| gemma-3-270m-it | 270M | no disponible | no disponible | Grammar PT 75.8, PIQA 66.5, IFEval 25.3 |

WM1 sobresale en tareas de conocimiento y gramática en portugués, pero es claramente inferior en seguimiento de instrucciones estrictas (IFEval) y en tareas de razonamiento aritmético y sentido común en inglés frente a LFM2.5-230M y gemma-3-270m-it.

## Limitaciones y advertencias

- Ventana útil real de 2.048 tokens: aunque se puede configurar `-c 8192` con YaRN, solo se escalan 4 de las 18 capas de atención; las 14 capas DeltaNet no escalan, por lo que la calidad se degrada más allá de 2k.
- Tool calling frágil: el modelo puede alucinar o entrar en bucles al seleccionar herramientas; se recomienda usar `presence-penalty 1.5` y penalizaciones de repetición.
- Riesgo de alucinación: el propio autor advierte que puede generar contenido factualmente incorrecto, engañoso o inapropiado.
- No apto para producción ni para usos críticos (médico, legal, financiero); uso experimental únicamente.
- El tokenizador Leire, optimizado para portugués, afecta a las métricas `acc_norm` en benchmarks en inglés frente a tokenizadores nativos de inglés.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el reutilizador debe respetar las licencias de las fuentes de datos indicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wcardia/WM1-GGUF
- Modelo base WM1: https://huggingface.co/wcardia/WM1
- Informe técnico en portugués: https://wcardia.com.br/2026/12/treinei-um-modelo-de-linguagem-em-portugues-do-zero-conheca-o-wm1-250m/
- Dataset Knowledge-PT v1: https://huggingface.co/datasets/wcardia/knowledge-pt
- Dataset Grammar-PT v1: https://huggingface.co/datasets/wcardia/grammar-pt
