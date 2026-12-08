# OpenMed/LFM2-1.2B-Longevity-ONNX

## Resumen

LFM2-1.2B-Longevity-ONNX es una conversión a formato ONNX del modelo LiquidAI/LFM2-1.2B-Longevity, un ajuste fino del LFM2 de Liquid AI desarrollado junto con Insilico Medicine y orientado a biología del envejecimiento. La conversión la publica OpenMed, un tercero no afiliado a los autores originales, y su objetivo es habilitar la inferencia en dispositivo (Android, escritorio y navegador) mediante ONNX Runtime y Transformers.js.

El modelo conserva los 1,17 mil millones de parámetros del original, pero los pesos se cuantizan a un cuerpo de 4 bits con capas sensibles en 8 bits, lo que reduce el repositorio a 0,9 GB (0,83 GiB de pesos, 6,08 bits por peso medidos sobre los tensores). La arquitectura de origen es un híbrido Liquid con 16 capas, de las cuales 6 son de atención con grouped-query attention y 10 son convoluciones cortas con compuertas.

Su relevancia actual reside en que permite ejecutar un modelo conversacional especializado en biomedicina del envejecimiento sin GPU ni conexión a la nube, con una fidelidad declarada de 85,8 % de coincidencia top-1 y un incremento de perplejidad de solo el 2,2 % respecto al modelo fuente en FP32. La licencia es la LFM Open License v1.0 del modelo original, no una licencia permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 híbrida Liquid: 10 convoluciones cortas con compuertas y 6 capas de atención con grouped-query attention (16 capas en total) |
| Parametros totales | 1,17 mil millones |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 asimétrica (uint4 + zero point empaquetado, bloque 32, escalas fp32); capas sensibles y embeddings en int8 asimétrico bloque 32 |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | ONNX (model_q4.onnx + model_q4.onnx_data), pensado para ONNX Runtime y Transformers.js |

## Arquitectura y entrenamiento

El modelo base es de tipo `lfm2` (`Lfm2ForCausalLM`), un diseño híbrido de Liquid AI que combina convoluciones cortas con compuertas y atención. Concretamente, de las 16 capas, 10 son convolucionales y 6 son de atención con grouped-query attention. El tamaño oculto es 2048 y el vocabulario de 65.536 tokens con embeddings de entrada y salida atados (tied). Esta mezcla busca reducir el coste de atención en secuencias largas manteniendo capacidad expresiva, una línea habitual en la familia LFM2.

Sobre el ajuste fino original (LiquidAI/LFM2-1.2B-Longevity) no se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; la model card de esta conversión no los recoge. La innovación técnica documentada aquí es la propia conversión: exportación con el exportador oficial de Liquid (Liquid4All/onnx-export) a grafo FP32 y cuantización con `MatMulNBitsQuantizer` de onnxruntime 1.30.0, sin datos de calibración (round-to-nearest). Las capas que más degradan a 4 bits se mantienen en 8 bits siguiendo la regla de Q4_K_M de llama.cpp: `down_proj` en el primer y último octavo de capas y en cada tercera capa intermedia, y `v_proj` con la misma regla sobre las capas de atención. La tabla de embeddings y la cabeza de salida comparten una única tabla int8 bloque 32, leída con `GatherBlockQuantized` y `MatMulNBits` respectivamente.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat propia del modelo original.
- Conocimiento especializado en biología del envejecimiento y biomedicina, fruto del ajuste fino Longevity-LLM de Liquid AI e Insilico Medicine.
- Modo de razonamiento controlable mediante la etiqueta `/no_think` en el prompt, según el ejemplo de la model card.
- Inferencia en dispositivo: soporta ejecución en navegador y Node con Transformers.js, y en Android con onnxruntime-android.
- Compatibilidad con el pipeline `text-generation` de Transformers.js con `dtype: "q4"`.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Consultas educativas sobre biomarcadores del envejecimiento: el modelo responde a preguntas como qué marcadores de un hemograma rutinario informan sobre la edad biológica, con la etiqueta `/no_think` para respuestas directas; útil en materiales docentes y de divulgación.
- Aplicaciones Android offline de divulgación biomédica: al pesar 0,9 GB y ejecutarse con onnxruntime-android, puede integrarse en una app que responda dudas sobre envejecimiento sin enviar datos del usuario a un servidor.
- Demos web en navegador con Transformers.js: un cuaderno o página estática puede cargar el modelo con `dtype: "q4"` y ofrecer un chat de biología del envejecimiento sin backend, útil para prototipos y ferias científicas.
- Asistente de revisión de literatura para investigadores: generar resúmenes o reformulaciones de conceptos de biología del envejecimiento en local, con verificación humana posterior, evitando subir manuscritos no publicados a servicios en la nube.
- Filtro y clasificación de textos biomédicos en pipelines de datos: usar el modelo como generador de etiquetas o explicaciones breves sobre fragmentos de artículos, con la ventaja de que el proceso corre en CPU.
- Evaluación comparativa de cuantización: servir como caso de estudio reproducible (KL 0,053, acuerdo top-1 del 85,8 %, perplejidad +2,2 %) para medir el impacto de int4 con capas sensibles en int8 en modelos pequeños.
- Prototipado de asistentes conversacionales de dominio restringido en escritorio: con ONNX Runtime en CPU y macOS ya probado, sirve para validar flujos de chat antes de invertir en infraestructura GPU.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Sí incluye métricas de fidelidad de la cuantización medidas sobre 4.092 tokens de prosa de dominio público (Project Gutenberg), con ONNX Runtime 1.30.0 en CPU:

| Metrica | Valor |
|---|---|
| Divergencia KL media de distribuciones del siguiente token | 0,053 |
| Acuerdo top-1 del siguiente token | 85,8 % |
| Cambio de perplejidad | +2,2 % |
| Acuerdo top-1 del export FP32 previo a cuantizar | 100 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente; el repositorio ocupa 0,9 GB y los pesos 0,83 GiB, por lo que cabe en memoria unificada o RAM de un dispositivo móvil moderno. En GPU, la huella de pesos ronda 1 GB más cachés de atención y convolución.
- GPU recomendadas: no se documentan; la conversión está pensada para CPU y ejecución en dispositivo. Cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100, H100) podría ejecutarlo, pero no hay datos de rendimiento publicados para ellas.
- Cabe en GPU de consumo: sí, por tamaño (aproximadamente 1 GB de pesos), aunque no se han publicado mediciones.
- Opciones de despliegue: ONNX Runtime 1.30 o superior (con operadores `com.microsoft`: `MatMulNBits`, `GatherBlockQuantized`, `GroupQueryAttention`), `onnxruntime-android` en Android, y Transformers.js 4.3.0 en navegador o Node.
- Latencia y throughput: no disponibles. La model card indica que se probó en CPU (macOS) con onnxruntime 1.30.0 y con Transformers.js 4.3.0, con tokens greedy idénticos, pero no se ha medido todavía en un dispositivo Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenMed/LFM2-1.2B-Longevity-ONNX | 1,17 B | no disponible | ONNX int4/int8 | LFM Open License v1.0 | Conversion para on-device; fidelidad medida frente al fuente |
| LiquidAI/LFM2-1.2B-Longevity | 1,17 B | no disponible | PyTorch (BF16) | LFM Open License v1.0 | Modelo fuente, ajuste Longevity de Liquid AI e Insilico Medicine |
| LiquidAI/LFM2-1.2B (base) | 1,17 B | no disponible | PyTorch, GGUF y otros | LFM Open License v1.0 | Modelo generalista sin el ajuste biomédico |

No se dispone en la informacion proporcionada de datos de benchmarks que permitan comparar el rendimiento en tareas frente a estas alternativas; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- No es un dispositivo médico ni sustituye el consejo, diagnóstico o tratamiento profesional; los autores advierten explícitamente de que las salidas pueden ser erróneas y deben verificarse.
- Uso previsto restringido a investigación y educación sobre biología del envejecimiento.
- Solo inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación inherente a un modelo de 1,2 B en dominio biomédico; la cuantización int4 añade una divergencia adicional (KL 0,053, 14,2 % de desacuerdo top-1).
- La licencia LFM Open License v1.0 no es una licencia de código abierto permisiva estándar; deben revisarse sus condiciones antes de cualquier uso comercial.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas de documentos largos.
- La conversión la realiza un tercero (OpenMed) no afiliado a Liquid AI ni a Insilico Medicine; los grafos ONNX son archivos modificados y no cuentan con el respaldo de los autores originales.
- No se ha medido el rendimiento en dispositivos Android reales, pese a ser uno de los objetivos de la conversión.
- Requiere ONNX Runtime 1.30 o superior por el uso de operadores `com.microsoft`; versiones anteriores no podrán cargar el grafo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenMed/LFM2-1.2B-Longevity-ONNX
- Modelo fuente: https://huggingface.co/LiquidAI/LFM2-1.2B-Longevity
- ONNX: https://onnx.ai
- ONNX Runtime: https://onnxruntime.ai
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Exportador oficial de Liquid: https://huggingface.co/Liquid4All/onnx-export
- Licencia LFM Open License v1.0: archivo LICENSE del repositorio
- Metadatos de la conversión: archivo `openmed_build.json` del repositorio
