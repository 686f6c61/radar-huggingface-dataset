# tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview

## Resumen

Moon-Beam-2-8B-A1B-NPU-Research-Preview es una compilación cuantizada en Q4_0 del modelo Moon-Beam 2 (Research Preview) de tablinum, pensada para descarga en NPU y dispositivos edge. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 7.893.392.800 parámetros totales y aproximadamente 1.000 millones de parámetros activos por token (de ahí la denominación 8B-A1B), derivado del modelo base tablinum/Moon-Beam-2-8B-A1B-Research, que a su vez parte de inclusionAI/Ling-3.0-tiny. La licencia es MIT.

El modelo incorpora un mecanismo de "loop" (Round 2 retrofit) mediante un adaptador LoRA entrenado sobre 14 millones de tokens con 131K de contexto. Los ficheros de esta compilación contienen el tronco del Research Preview con el LoRA de Round 2 fusionado y los routers de banda adaptados, y funcionan como un modelo de paso único (single-pass) en llama.cpp y mlx-lm estándar. El modo de dos pasadas (two-pass loop) requiere el script loopmb.py del repositorio de investigación.

La relevancia actual radica en su orientación a despliegue en NPU y edge con un formato Q4_0 simétrico de 4,48 GB, junto con la promesa de una futura ventana de contexto de 3 millones de tokens en la versión Preview completa. Es un modelo de investigación (Research Preview), no una versión de producción final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con mecanismo de loop retrofit (Round 2) |
| Parámetros totales | 7.893.392.800 |
| Parámetros activos | aproximadamente 1.000 millones (denominación A1B) |
| Longitud de contexto | 131K tokens en el adaptador de entrenamiento; 32.768 recomendado en el quickstart de llama.cpp; 3M anunciados para la Preview completa |
| Tipos de cuantización | Q4_0 simétrico (esta compilación); existen también MLX 4-bit, MLX 8-bit y NVFP4 en la familia |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero Moon-Beam-2-8B-A1B-RP-Q4_0.gguf, 4,48 GB) |

## Arquitectura y entrenamiento

Moon-Beam 2 emplea una arquitectura MoE con aproximadamente 1.000 millones de parámetros activos sobre un total de 7.893 millones, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La innovación principal es el mecanismo de loop: el modelo puede ejecutarse en dos pasadas (two-pass loop) para mejorar el razonamiento, aunque esta compilación concreta funciona en modo single-pass con el tronco del Research Preview y el LoRA de Round 2 fusionado.

El adaptador de Round 2 se entrenó sobre 14 millones de tokens con 131K de contexto. La versión Preview en desarrollo contempla un entrenamiento looped de todos los parámetros (8B) con una ventana de contexto de 3 millones de tokens; la etapa 1 de ese entrenamiento está completa según la model card. El modelo base declarado es inclusionAI/Ling-3.0-tiny, con licencia MIT. No se dispone de información detallada sobre la composición del dataset de preentrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo "thinking" (etiquetas think) activado por defecto.
- Ejecución en modo single-pass en llama.cpp y mlx-lm estándar.
- Ejecución en modo two-pass loop mediante el script loopmb.py del repositorio de investigación.
- Cuantización Q4_0 optimizada para descarga en NPU y edge.
- Soporte de contexto largo (131K en el adaptador; 32.768 recomendado en el quickstart).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Despliegue en NPU y dispositivos edge: el formato Q4_0 de 4,48 GB y la arquitectura MoE con 1B de parámetros activos permiten ejecutar el modelo en hardware de bajo consumo con aceleración NPU, reduciendo el coste energético por token.
- Asistentes conversacionales locales: con 32.768 tokens de contexto recomendado y modo thinking, el modelo puede mantener conversaciones multi-turno en inglés en entornos sin conectividad.
- Prototipado de investigación sobre arquitecturas looped: el repositorio incluye el script loopmb.py para experimentar con el modo two-pass, útil para estudiar el efecto del loop en el razonamiento.
- Evaluación de fidelidad de cuantización: la model card publica métricas KLD y Top-1 frente al modelo de referencia, lo que permite validar la pérdida de calidad en Q4_0 antes de adoptarlo en producción.
- Inferencia en entornos con restricciones de memoria: los 4,48 GB del GGUF Q4_0 caben en GPUs de consumo con 6-8 GB de VRAM y en sistemas embebidos con NPU dedicada.
- Experimentación académica con licencia permisiva: la licencia MIT facilita el uso en investigación y en productos derivados sin restricciones comerciales.
- Pruebas de pipelines de despliegue con llama.cpp: el quickstart con llama-cli permite integrar el modelo en flujos de CI para validar latencia y calidad en hardware objetivo.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización respecto al modelo de referencia, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Métrica | Valor |
|---|---|
| KLD (mix) | 0,0260 |
| Top-1 (mix) | 94,63% |
| KLD (wiki) | 0,0590 |
| Top-1 (wiki) | 88,92% |

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_0: aproximadamente 4,5-5 GB para los pesos, más overhead de contexto (el contexto de 32.768 tokens incrementa el consumo de KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para contextos largos; A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más, en función de la longitud de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), mlx-lm en Apple Silicon, y runtimes NPU compatibles con GGUF Q4_0.
- Latencia y throughput: no disponibles en la información proporcionada. La arquitectura MoE con 1B de parámetros activos sugiere un throughput superior al de un modelo denso de 8B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Moon-Beam-2-8B-A1B-NPU-Research-Preview | 7,89B | ~1B | 131K (32K recomendado) | MIT | GGUF Q4_0 |
| Moon-Beam-8B-A1B (Moon-Beam 1) | ~8B | ~1B | no disponible | MIT | BF16, GGUF, FP8, MLX, NPU |
| inclusionAI/Ling-3.0-tiny (modelo base) | no disponible | no disponible | no disponible | MIT | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una compilación de investigación (Research Preview), no una versión de producción final; el comportamiento puede cambiar en la Preview y en la Release.
- El modo two-pass loop requiere el script loopmb.py; el runtime nativo looped de llama.cpp aún no está disponible en esta compilación.
- No usar decodificación greedy (temperatura 0) ni temperaturas bajas: la model card advierte de bucles de repetición en razonamiento largo. Se recomienda temperatura 1.0, top-p 0.95 y top-k 20.
- Solo soporta inglés; no se documentan capacidades multilingües.
- No se documentan capacidades de tool calling, function calling ni visión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan evaluaciones específicas de sesgo o toxicidad.
- La licencia MIT permite uso comercial, pero al ser un modelo de investigación conviene validar la calidad en el dominio de aplicación antes de desplegarlo.
- La ventana de 3M tokens corresponde a la Preview en entrenamiento, no a esta compilación.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Modelo base (Research Preview): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- GGUF Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- MLX 4-bit mix: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- NVFP4: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- Checkpoint 1 GGUF (stage 1): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Moon-Beam 1 BF16: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Moon-Beam 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Moon-Beam 1 FP8: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8
- Moon-Beam 1 MLX: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Moon-Beam 1 NPU: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU
- Librería Tablinum-3: https://huggingface.co/datasets/tablinum/tablinum-3
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Modelo base inclusionAI/Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
