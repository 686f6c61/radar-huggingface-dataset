# tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview

## Resumen

Moon-Beam-2-8B-A1B-NPU-Research-Preview es una compilación cuantizada en GGUF Q4_0 del modelo Moon-Beam 2, un transformer de tipo mezcla de expertos (MoE) desarrollado por tablinum. Concretamente, se trata de un build simétrico Q4_0 pensado para descarga en NPU y dispositivos edge, con el mismo diseño que su predecesor Moon-Beam-8B-A1B-NPU. El modelo base es tablinum/Moon-Beam-2-8B-A1B-Research, un retrofit de bucle (loop) de la ronda 2 sobre Moon-Beam 1, entrenado con un adaptador pequeño sobre 14 millones de tokens y una ventana de contexto de 131 000 tokens.

El modelo cuenta con 7 893 392 800 parámetros totales, de los cuales solo una fracción se activa por token gracias a su arquitectura MoE (denominación A1B, es decir, aproximadamente 1 000 millones de parámetros activos). Está diseñado para ejecutarse como un modelo de un solo paso (single-pass) en llama.cpp y mlx-lm estándar, aunque el bucle de dos pasadas requiere el script loopmb.py del repositorio de investigación. Su relevancia actual radica en que ofrece un MoE de 8B con contexto largo en un formato cuantizado de 4,48 GB, apto para hardware de consumo y aceleradores NPU.

La licencia es MIT, heredada del modelo base inclusionAI/Ling-3.0-tiny, lo que facilita su uso comercial. El modelo está etiquetado como Research Preview y solo soporta inglés de forma declarada. Se recomienda temperatura 1.0, top-p 0.95 y top-k 20 con el modo de razonamiento (thinking) activado, evitando la decodificación greedy por bucles de repetición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con retrofit de bucle (loop) de dos pasadas en el modelo base |
| Parametros totales | 7 893 392 800 (aproximadamente 7,9B) |
| Parametros activos | Aproximadamente 1B (denominación A1B) |
| Longitud de contexto | 131 000 tokens en el adaptador de investigación; 32 768 tokens en el ejemplo de quickstart; 3M tokens anunciados para la Preview (en entrenamiento) |
| Tipos de cuantizacion | Q4_0 (este build); el ecosistema incluye GGUF, MLX 4-bit, MLX 8-bit, NVFP4, FP8 y BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con aproximadamente 7,9B parámetros totales y cerca de 1B activos por token. La innovación principal es el bucle (loop) de dos pasadas del modelo base: el trunk se ejecuta dos veces con un adaptador de bucle, lo que permite reutilizar los pesos para un razonamiento más profundo sin aumentar el número de parámetros. Este build concreto es un retrofit de la ronda 2 sobre Moon-Beam 1, entrenado con un adaptador pequeño sobre 14 millones de tokens y una ventana de contexto de 131 000 tokens.

Los routers de banda (band routers) fueron adaptados y el LoRA de la ronda 2 se fusionó en el trunk. En llama.cpp y mlx-lm estándar el modelo funciona como un modelo de un solo paso; el bucle de dos pasadas requiere hoy el script loopmb.py del repositorio de investigación, y se anuncia un runtime nativo con bucle para la Preview. La cuantización Q4_0 es simétrica y está dimensionada para descarga en NPU y edge, con un tamaño de archivo de 4,48 GB. La fidelidad medida del cuantizado es de KLD 0,0260 y Top-1 94,63% en el mix, y KLD 0,0590 y Top-1 88,92% en wiki.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo thinking activado (etiquetas think).
- Arquitectura MoE con aproximadamente 1B parámetros activos, lo que reduce el coste de inferencia por token.
- Contexto largo de 131 000 tokens en el adaptador de investigación, con 3M tokens anunciados para la Preview.
- Ejecución en llama.cpp y mlx-lm estándar como modelo single-pass.
- Ejecución del bucle de dos pasadas mediante el script loopmb.py.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Cuantización Q4_0 optimizada para NPU y dispositivos edge.
- Soporte de decodificación con temperatura 1.0, top-p 0.95 y top-k 20 recomendados.

## Casos de uso

- Asistentes conversacionales en edge: el modelo cabe en 4,48 GB en Q4_0 y puede ejecutarse en NPU o dispositivos de consumo, lo que permite asistentes locales sin conexión con contexto de 32 768 tokens.
- Razonamiento de cadena larga: el modo thinking con bucle de dos pasadas permite tareas de razonamiento multi-paso, como resolución de problemas matemáticos o análisis de documentos extensos.
- Procesamiento de documentos largos: la ventana de 131 000 tokens del adaptador permite resumir o extraer información de contratos, informes o artículos extensos en una sola pasada.
- Prototipado de investigación en MoE: al ser un Research Preview con licencia MIT, sirve para experimentar con arquitecturas MoE y bucles de dos pasadas en entornos académicos.
- Despliegue en hardware NPU: el build Q4_0 está dimensionado para descarga en NPU, lo que facilita la integración en dispositivos con aceleradores dedicados.
- Evaluación de cuantización: los datos de fidelidad (KLD y Top-1) permiten comparar el impacto de Q4_0 frente a otras cuantizaciones del mismo modelo en pipelines de evaluación.
- Generación de texto en inglés para herramientas internas: con licencia MIT y formato GGUF, se puede integrar en aplicaciones de escritorio o servidores ligeros mediante llama.cpp.

## Benchmarks y rendimiento

La model card incluye datos de fidelidad de la cuantización, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación los datos de fidelidad medidos:

| Metrica | Valor |
|---|---|
| KLD (mix) | 0,0260 |
| Top-1 (mix) | 94,63% |
| KLD (wiki) | 0,0590 |
| Top-1 (wiki) | 88,92% |

La model card referencia resultados de razonamiento de la ronda 2 para ARC-C, MMLU y GSM8K en la página del modelo base, pero no se incluyen los valores numéricos en la información disponible. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_0 ocupa 4,48 GB, por lo que se requieren al menos unos 5-6 GB de memoria para el modelo más overhead de contexto.
- GPU recomendadas: no disponible de forma explícita; el build está orientado a NPU y edge, y también puede ejecutarse en GPU de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4090) en Q4_0.
- Opciones de despliegue: llama.cpp (llama-cli), mlx-lm, y el script loopmb.py para el bucle de dos pasadas; se anuncia un runtime nativo con bucle para la Preview.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Moon-Beam-2-8B-A1B-NPU-Research-Preview | 7,9B | ~1B | 131K (adaptador); 32K en quickstart | MIT | GGUF Q4_0 |
| Moon-Beam-8B-A1B (versión 1) | ~8B | ~1B | no disponible | MIT | BF16, GGUF, FP8, MLX |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | MIT | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés de forma declarada; no se garantiza un rendimiento adecuado en otros idiomas.
- Es un Research Preview: el adaptador de bucle se entrenó con solo 14 millones de tokens, lo que puede limitar la calidad frente a la versión Preview completa.
- El bucle de dos pasadas no funciona en llama.cpp estándar; requiere el script loopmb.py hasta que se publique el runtime nativo.
- No se debe usar decodificación greedy (temperatura 0) ni temperaturas bajas, ya que provocan bucles de repetición en razonamiento largo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de sesgo.
- La ventana de contexto de 3M tokens corresponde a la Preview en entrenamiento, no a este build.
- Aunque la licencia es MIT, se debe verificar el cumplimiento de la licencia del modelo base inclusionAI/Ling-3.0-tiny para uso comercial.
- El repositorio tiene 0 likes y 2145 descargas, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Modelo base de investigación: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- GGUF del release: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- GGUF de investigación: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- MLX 4-bit: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- NVFP4: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- Checkpoint 1 GGUF (stage 1): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Moon-Beam 1 BF16: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Moon-Beam 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Moon-Beam 1 FP8: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8
- Moon-Beam 1 MLX: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Moon-Beam 1 NPU: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU
- Librería Tablinum-3: https://huggingface.co/datasets/tablinum/tablinum-3
- Runner terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Modelo base Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
