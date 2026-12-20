# sqyhhh/Qwen2.5-Coder-14B-Instruct-TSP-Epoch2

## Resumen
Qwen2.5-Coder-14B-Instruct-TSP-Epoch2 es un checkpoint de investigación de ajuste fino completo (full-parameter) del modelo Qwen2.5-Coder-14B-Instruct de Alibaba Qwen, publicado por el usuario sqyhhh en Hugging Face. El entrenamiento aplica una técnica denominada TSP (no detallada en la model card) durante dos épocas sobre 1.405 pares de preferencia, con una tasa de aprendizaje máxima de 1e-6, batch global de 16 y parámetro beta de 0,1, lo que sugiere un ajuste orientado a preferencias (estilo DPO/RLHF) sobre el modelo base.

El modelo conserva la arquitectura Qwen2 de 14.770.033.664 parámetros en precisión BF16 y se distribuye en seis shards de pesos safetensors (29,6 GB en total) junto con el tokenizador original. Es relevante como artefacto reproducible de investigación: la model card documenta el identificador del checkpoint (a6e9374f...), los digests SHA-256 en `snapshot_sha256.json` y la semilla de evaluación (20261004), pero no aporta resultados de benchmarks ni detalles sobre el corpus de preferencias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), según el modelo base |
| Parámetros totales | 14.770.033.664 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-Coder-14B-Instruct soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantización | No disponible (checkpoint publicado en BF16; el modelo base admite cuantizaciones GGUF/AWQ/GPTQ estándar, no verificadas aquí) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, BF16) |

## Arquitectura y entrenamiento
El checkpoint deriva de Qwen/Qwen2.5-Coder-14B-Instruct (revisión aedcc2d42b622764e023cf882b6652e646b95671), un transformer decoder-only denso de la familia Qwen2 especializado en código. El ajuste realizado es de parámetros completos (full-parameter) y se ejecutó durante dos épocas sobre 1.405 pares de preferencia, con learning rate máximo de 1e-6, batch global de 16 y beta de 0,1. Esa configuración (pares de preferencia + beta) es característica de métodos de optimización por preferencias como DPO, aunque la model card no especifica el algoritmo exacto ni la naturaleza de TSP.

No se documenta la composición del dataset de preferencias, el número de tokens de entrenamiento, ni si hubo etapas adicionales de RLHF o SFT. La publicación incluye el tokenizador del modelo base, los seis shards de pesos en BF16 y un archivo `snapshot_sha256.json` con los digests de cada fichero, lo que facilita la verificación de integridad y la reproducibilidad del experimento.

## Capacidades
- Generación de texto y código en el dominio de programación, heredadas del modelo base Qwen2.5-Coder-14B-Instruct.
- Conversación multi-turno (tag `conversational` en el Hub).
- Razonamiento sobre código, depuración y explicación de fragmentos, según las capacidades del modelo base.
- Compatibilidad con `text-generation-inference` y endpoints del Hub (`endpoints_compatible`).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada (el modelo base lo soporta).
- Capacidades de agente y razonamiento multi-paso: no confirmadas en esta ficha.
- Capacidades multilingües: no disponibles (los idiomas del checkpoint no están declarados).
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso
- Evaluación de investigación en alineación por preferencias: el checkpoint permite reproducir el experimento (semilla 20261004, digests SHA-256) y comparar el efecto de dos épocas de ajuste TSP frente al modelo base en tareas de código.
- Asistente de programación en entornos de desarrollo: integrado vía Transformers o TGI, puede emplearse para autocompletar, explicar y refactorizar código, aprovechando la base Qwen2.5-Coder-14B.
- Generación de pruebas unitarias: dado un fragmento de código, el modelo puede proponer casos de test; conviene revisar la salida antes de usarla, como advierte la propia model card.
- Análisis y revisión de código en pipelines internos: uso como componente de un flujo de revisión estática asistida, con validación humana obligatoria.
- Experimentos de ajuste adicional (continual fine-tuning): al ser un checkpoint BF16 completo con tokenizador, sirve como punto de partida para nuevos ciclos de DPO o SFT.
- Docencia y formación en IA: útil como ejemplo reproducible de ajuste por preferencias sobre un modelo de código de 14B, con trazabilidad de pesos y semillas.
- Despliegue en servicios de generación de texto compatibles con TGI: el tag `endpoints_compatible` facilita su exposición como API interna.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación con semilla 20261004, pero no incluye métricas ni tablas de resultados.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 30 GB de pesos (14,77B parámetros × 2 bytes) más overhead de activaciones y KV cache; se recomienda al menos 40-48 GB para contexto largo.
- VRAM en cuantización de 8 bits: en torno a 15-16 GB de pesos; en 4 bits, en torno a 8-9 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para BF16; RTX 4090 (24 GB) solo viable con cuantización de 8 bits o inferior y contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización de 4-8 bits; no en BF16.
- Opciones de despliegue: Transformers (soporte directo con el tokenizador incluido), Text Generation Inference (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama/vLLM tras conversión a GGUF o formatos compatibles (no verificadas en esta ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sqyhhh/Qwen2.5-Coder-14B-Instruct-TSP-Epoch2 | 14,77B | No disponible (base: 128K) | Apache 2.0 | Checkpoint de investigación con ajuste TSP de 2 épocas sobre 1.405 pares de preferencia |
| Qwen/Qwen2.5-Coder-14B-Instruct | 14,77B | 128K (según el modelo base) | Apache 2.0 | Modelo base oficial; referencia directa del checkpoint |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32,5B aprox. | 128K (según el modelo base) | Apache 2.0 | Alternativa de mayor tamaño de la misma familia |
| deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct | 16B (MoE, 2,4B activos) | 128K | Licencia propia de DeepSeek | Alternativa MoE de tamaño comparable en activos |

## Limitaciones y advertencias
- Checkpoint de investigación sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- La técnica TSP y la composición del dataset de preferencias no están documentadas; el riesgo de sobreajuste a 1.405 pares durante dos épocas no puede descartarse.
- Riesgo de alucinación en código: la propia model card recomienda revisar el código generado antes de usarlo.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto carece de garantías de calidad para producción.
- Cero descargas y cero likes en el Hub en el momento de la consulta: sin validación comunitaria.
- El tamaño del repositorio (29,6 GB) y la precisión BF16 exigen hardware de gama alta para inferencia sin cuantizar.

## Enlaces
- Hugging Face: https://huggingface.co/sqyhhh/Qwen2.5-Coder-14B-Instruct-TSP-Epoch2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio Qwen2.5-Coder (GitHub): https://github.com/QwenLM/Qwen2.5-Coder
- Paper técnico de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Paper técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
