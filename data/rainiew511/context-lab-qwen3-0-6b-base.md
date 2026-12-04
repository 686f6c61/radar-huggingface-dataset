# rainiew511/context-lab-qwen3-0.6b-base

## Resumen

`rainiew511/context-lab-qwen3-0.6b-base` es una exportación a ONNX del modelo Qwen3-0.6B-Base de Alibaba Qwen, publicada por el desarrollador independiente rainiew511 como artefacto auxiliar de Context Lab, una aplicación web que ejecuta el modelo en el navegador para visualizar cómo el contexto modifica las predicciones y los pesos de atención. No es un modelo entrenado desde cero ni un ajuste fino: los pesos son los originales de Qwen3-0.6B-Base (commit `da87bfb`), únicamente convertidos de bfloat16 a float16 y exportados a formato ONNX.

El interés del artefacto es de interpretabilidad y despliegue en cliente, no de rendimiento bruto. El grafo expone no solo los logits sino también las matrices de atención de las 28 capas (`attn.0` a `attn.27`) y los estados ocultos de cada capa (`hidden.0` a `hidden.28`), lo que permite inspeccionar el flujo interno de información sin instrumentación adicional. El modelo se ejecuta en un único pase hacia delante sin caché KV, con entrada limitada a secuencias de 2 a 1024 tokens.

La relevancia actual reside en dos frentes: por un lado, demuestra una ruta viable para servir modelos transformer pequeños en WebGPU mediante ONNX Runtime Web; por otro, ofrece a investigadores y docentes un instrumento listo para observar atención y representaciones internas en el navegador. La licencia Apache 2.0 heredada del modelo base facilita su reutilización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a ONNX con atención eager |
| Parámetros totales | 0,6 mil millones (modelo base Qwen3-0.6B-Base; no se detalla el desglose exacto) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens en esta exportación (entrada T de 2 a 1024); el contexto nativo de Qwen3-0.6B-Base no se especifica en la información disponible |
| Tipos de cuantización | Pesos almacenados en float16; todos los cálculos en float32; no se documentan otras cuantizaciones (INT8, INT4, GGUF) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3, sin listado explícito) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 1.192.490.800 bytes); tokenizador en `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B-Base, un transformer decoder-only de 0,6 mil millones de parámetros con 28 capas y 16 cabezas de atención (deducido de las formas `attn.0` a `attn.27` con dimensión `[1, 16, T, T]`). Esta exportación no introduce cambios en los pesos ni en el entrenamiento: el autor indica explícitamente que "nothing was retrained". Los pesos originales en bfloat16 se convierten a float16 para reducir el tamaño del archivo a la mitad y, dentro del grafo ONNX, cada peso pasa por un `Cast` a float32 antes de operar, de modo que todos los cálculos se ejecutan en float32.

La decisión de forzar float32 en cómputo responde a una medición concreta: con aritmética float16, ONNX Runtime Web 1.31.1 sobre WebGPU en un Apple M5 Pro (2 de diciembre) producía probabilidades de siguiente token con desviaciones de hasta 0,045 respecto a PyTorch float32. La exportación usa atención eager (no fusionada) precisamente para poder devolver los pesos de atención de cada capa y los estados ocultos. El modelo se generó con `tools/export.py` y se validó con `tools/check.py` usando PyTorch 2.15.0, transformers 5.24.1 y ONNX Runtime 1.32.0. No hay datos sobre composición del dataset de entrenamiento, número de tokens, RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto autorregresiva: produce logits de siguiente token sobre secuencias de 2 a 1024 tokens en un único pase sin caché.
- Razonamiento y conocimiento general: heredados de Qwen3-0.6B-Base, sin evaluación específica publicada en esta ficha.
- Interpretabilidad de atención: expone las matrices de atención de las 28 capas con forma `[1, 16, T, T]`, aptas para visualización y análisis.
- Inspección de representaciones internas: devuelve los estados ocultos de la capa de embeddings y de cada una de las 28 capas (`hidden.0` a `hidden.28`).
- Ejecución en navegador: compatible con ONNX Runtime Web sobre WebGPU y WebAssembly.
- Tool calling / function calling: no documentado en esta exportación.
- Soporte de agentes y razonamiento multi-paso: no documentado; la ausencia de caché KV limita el uso conversacional.
- Capacidades multilingües: no disponibles de forma explícita; dependen del modelo base.
- Capacidades especiales: no se documentan modo thinking, visión ni audio en esta exportación.

## Casos de uso

- Visualización educativa de atención: Context Lab carga el modelo en el navegador y muestra cómo cada capa pondera los tokens del contexto; las matrices `attn.0`–`attn.27` se renderizan directamente sin instrumentación adicional.
- Investigación en interpretabilidad: los estados ocultos `hidden.0`–`hidden.28` permiten estudiar la evolución de representaciones capa a capa y entrenar sondas lineales sobre activaciones sin necesidad de infraestructura GPU.
- Demostraciones docentes de mecanismos transformer: al ejecutarse íntegramente en el cliente, un aula puede abrir la aplicación y observar en tiempo real cómo cambia la predicción al modificar el prompt, sin depender de servidores ni cuentas.
- Prototipado de aplicaciones web sin backend: el archivo ONNX de 1,19 GB puede servirse estáticamente y ejecutarse con ONNX Runtime Web, útil para validar ideas de producto antes de invertir en infraestructura de inferencia.
- Auditoría de sesgos y comportamiento: al exponer atención y estados ocultos, facilita el análisis de qué tokens influyen en predicciones sensibles en un modelo pequeño y controlable.
- Verificación de exportaciones ONNX: sirve como referencia reproducible (con `check.json` y script de validación) para equipos que necesiten comparar sus propias exportaciones contra PyTorch float32 con tolerancias documentadas (1,3e-5 en atención, 9,2e-6 en probabilidades).
- Enseñanza de cuantización y precisión numérica: el contraste documentado entre float16 y float32 en WebGPU (hasta 0,045 de desviación) es un caso práctico para explicar el impacto de la precisión en la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad numérica frente a PyTorch float32:

| Métrica | Valor |
|---|---|
| Diferencia máxima en pesos de atención (ONNX Runtime CPU, 64 y 256 tokens aleatorios, 16 prompts) | 1,3e-5 |
| Diferencia máxima en probabilidad de siguiente token (mismas condiciones) | 9,2e-6 |
| Coincidencia del top-10 de siguientes tokens | 18 de 18 entradas |
| Desviación con float16 en WebGPU (ONNX Runtime Web 1.31.1, Apple M5 Pro) | hasta 0,045 en probabilidad de siguiente token |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX ocupa 1,19 GB en float16; al ejecutarse en float32 internamente, la memoria de trabajo efectiva es mayor. En WebAssembly se necesita configurar el límite por encima de 4 GiB de memoria, según advierte el autor.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecución en navegador; en servidor, GPU con soporte de ONNX Runtime (por ejemplo, A100, H100, RTX 4090) aunque el modelo es sobredimensionado para ellas en términos de capacidad.
- GPU de consumo: cabe en GPUs de consumo modernas por tamaño de pesos; el autor valida en un Apple M5 Pro. No se especifican requisitos mínimos de VRAM para WebGPU.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WebAssembly) es el destino principal; ONNX Runtime nativo en servidor también es viable. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato ONNX y la ausencia de caché KV.
- Latencia y throughput: no disponibles. La ausencia de caché KV implica recalcular toda la secuencia en cada paso, lo que limita el uso a análisis de pases únicos y no a generación interactiva larga.
- Configuración obligatoria en ONNX Runtime Web: establecer `optimization.disable_specified_optimizers` a `ConstantFolding;FuseFp16InitializerToFp32NodeTransformer`; de lo contrario, los optimizadores sustituyen los casts por copias float32 de los pesos y se superan los 4 GiB de memoria WebAssembly.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| rainiew511/context-lab-qwen3-0.6b-base | 0,6 B | 1024 tokens (exportación) | ONNX | Apache 2.0 | Interpretabilidad en navegador, atención y estados ocultos expuestos |
| Qwen/Qwen3-0.6B-Base | 0,6 B | no disponible en la información | safetensors (original) | Apache 2.0 | Modelo base de propósito general |
| Exportaciones ONNX genéricas de transformers pequeños | variable | variable | ONNX | según original | Despliegue en producción, normalmente sin exponer atención |

La comparación con alternativas de la misma categoría (exportaciones ONNX de modelos pequeños) no está disponible en la información proporcionada. La diferencia principal frente al modelo base es la exposición de tensores internos y la orientación a ejecución en cliente, no una mejora de capacidades.

## Limitaciones y advertencias

- No es un modelo afinado: las capacidades de generación son exactamente las de Qwen3-0.6B-Base, un modelo de 0,6 B con conocimiento y razonamiento limitados en comparación con modelos mayores.
- Sin caché KV: cada paso recalcula la secuencia completa, por lo que no es adecuado para generación interactiva multi-turno ni para agentes.
- Límite de contexto de 1024 tokens en esta exportación, inferior al contexto nativo del modelo base.
- Precisión numérica: aunque los cálculos son float32, los pesos se almacenan en float16, lo que introduce una pérdida de precisión respecto al original bfloat16; el autor solo documenta la desviación frente a PyTorch float32, no frente al modelo original.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones específicas.
- Sesgos: no documentados; se heredan del corpus de entrenamiento de Qwen3, no disponible en esta información.
- Idiomas: no se especifica la cobertura lingüística de esta exportación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6-Base, ya que esta exportación las hereda.
- Configuración frágil en WebGPU: requiere desactivar optimizadores específicos de ONNX Runtime Web; sin ello, la carga falla por límite de memoria.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuado.
- El tokenizador se incluye sin cambios, pero no se documenta el preprocesado esperado (chat template, tokens especiales) para tareas de generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rainiew511/context-lab-qwen3-0.6b-base
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio Context Lab: https://github.com/rainiew511/context-lab
- Script de exportación: https://github.com/rainiew511/context-lab/blob/f04018c/tools/export.py
- Script de verificación: https://github.com/rainiew511/context-lab/blob/f04018c/tools/check.py
