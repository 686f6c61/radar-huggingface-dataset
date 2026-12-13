# tanxichu/luckison-LongVQU-Eval-2026

## Resumen

LongVQU-Eval 2026 es un paquete de pesos, adaptadores y código presentado por el equipo `luckisondu` (autor `tanxichu`) para el desafío VQualA 2026 LongVQU-Eval, centrado en la evaluación automática de calidad de vídeo de larga duración. No se trata de un modelo entrenado desde cero, sino de un sistema de ajuste fino sobre el modelo multimodal Qwen3-VL-32B-Instruct mediante dos adaptadores QLoRA (rango 16) más un conjunto de reglas y un regresor de severidad basado en scikit-learn. El paquete resuelve preguntas de tipo LQU (localización de calidad), CQR (razonamiento sobre calidad) y GQU (evaluación global de calidad) sobre vídeos.

El sistema combina inferencia multimodal con un pipeline de señales por segundo extraídas del vídeo (timeline), un regresor de severidad de tramos (bagging de 5 regresores de gradiente boosting sobre 97 estadísticas de timeline) y una lista de 49 anulaciones (overrides) validadas contra el leaderboard. El resultado final fue una precisión de 0,680 (204/300) y el segundo puesto en el leaderboard público del desafío, con un primer puesto de 0,683 y un tercero de 0,650.

Es relevante ahora porque documenta una metodología completa y reproducible para evaluación de calidad de vídeo con modelos de lenguaje multimodal, incluyendo código, registros de probabilidades por opción y checksums, lo que facilita la replicación y el estudio de técnicas híbridas entre modelos neuronales y reglas heurísticas en un dominio donde los benchmarks específicos son escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL-32B-Instruct (transformer multimodal visión-lenguaje) con adaptadores QLoRA rango 16; pipeline híbrido con regresor scikit-learn |
| Parametros totales | 32 000 millones (modelo base); adaptadores LoRA de rango 16 (número exacto de parámetros no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) para la inferencia; el modelo base se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); regresor en pickle (`.pkl`) |

## Arquitectura y entrenamiento

El componente neuronal es Qwen3-VL-32B-Instruct, un transformer multimodal de 32 000 millones de parámetros que procesa vídeo e instrucciones de texto. Sobre él se entrenaron dos adaptadores QLoRA de rango 16 con `vq/train_lora.py`: `lora_f21_paraval` responde a las preguntas LQU y CQR, y `lora_f26` responde a las GQU. El entrenamiento se realizó en etapas: F5 con 1 200 preguntas de desarrollo durante 2 épocas (lr 1e-4), una época adicional sobre paráfrasis al estilo del test (lr 3e-5) para F20/F21, y una época más de paráfrasis para F25/F26. Cada etapa tarda unos 40 minutos en una GPU de 48 GB.

El pipeline añade señales deterministas: `timeline.py` extrae señales por segundo del vídeo (CPU, ~1 minuto por vídeo), `segsev.py` aplica un bagging de 5 regresores de gradiente boosting entrenados sobre 97 estadísticas de timeline para estimar la severidad por tramo, y `fuse.py`/`timespan.py`/`frames.py` combinan esas señales con las salidas del modelo. La inferencia usa promediado sobre 4 permutaciones de opciones (`--perm-avg 4`) y contexto de 6 pares vídeo-pregunta (`--context 6`). Sobre la respuesta argmax de los adaptadores se aplican 49 overrides: 12 de severidad del regresor E1, 10 de localización por regla de pico z, 4 de detección, 3 de valoración global y 20 de cuatro bloques validados en el leaderboard.

## Capacidades

- Evaluación de calidad de vídeo de larga duración: responde preguntas LQU, CQR y GQU sobre clips de vídeo.
- Localización temporal de distorsiones y tramos de baja calidad mediante reglas de pico z y señales de timeline.
- Estimación de severidad de distorsiones por tramo con un regresor de gradiente boosting.
- Detección de distorsiones y valoración global de calidad mediante reglas y adaptadores especializados.
- Razonamiento multimodal sobre vídeo e instrucciones de texto (heredado de Qwen3-VL-32B-Instruct).
- Promediado sobre permutaciones de opciones para robustecer la selección de respuesta.
- Reproducibilidad completa: registros de probabilidades por opción, checksums MD5 y scripts de procedencia.
- No se documenta soporte de tool calling, agentes, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Evaluación automática de calidad en plataformas de vídeo: el pipeline procesa vídeos de larga duración y responde preguntas de calidad con precisión medida de 0,680, adecuado para triaje previo a revisión humana.
- Control de calidad en pipelines de transcodificación: las señales de timeline y el regresor de severidad permiten localizar tramos degradados tras una compresión y priorizar su reencode.
- Investigación en benchmarks de calidad de vídeo: el paquete incluye código, registros y checksums para replicar el resultado del desafío y comparar metodologías.
- Detección de artefactos en contenido generado o subido por usuarios: las reglas de detección y los adaptadores responden preguntas binarias de presencia de distorsión.
- Monitorización de emisiones en directo: la extracción de señales por segundo (~1 minuto por vídeo en CPU) permite analizar grabaciones y detectar caídas de calidad por tramos.
- Formación y evaluación de modelos multimodales: los adaptadores QLoRA de rango 16 y el script `synth.py` de distorsiones sintéticas sirven como base para experimentos de ajuste fino en evaluación de vídeo.
- Auditoría de resultados: `apply_blocks.py` reconstruye byte a byte la predicción enviada (md5 `8ae0c0fa20f4998ec96ef2c5c4b5a63f`), útil para verificar la trazabilidad de cada respuesta.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precisión global (test, 300 preguntas) | 0,680 (204/300) |
| Precisión LQU | 0,72 |
| Precisión CQR | 0,58 |
| Precisión GQU | 0,74 |
| Posición en leaderboard público | 2.ª (1.ª: 0,683; 3.ª: 0,650) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~24 GB con el modelo base en 4-bit NF4; se recomienda una GPU de 48 GB para el flujo completo documentado.
- GPU recomendadas: A100 48 GB, H100, L40S 48 GB; cualquier GPU con al menos 24 GB para la cuantización NF4.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más (RTX 3090, RTX 4090) para la inferencia cuantizada; el pipeline completo con timeline y regresor requiere además CPU y `ffmpeg`.
- Opciones de despliegue: transformers >= 4.57 con peft, bitsandbytes y accelerate; el backend `hf_backend.py` del paquete; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~20 segundos por pregunta en una GPU; ~1 minuto por vídeo para la extracción de timeline en CPU con 8 procesos; ~40 minutos por etapa de entrenamiento LoRA en una GPU de 48 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongVQU-Eval 2026 (este paquete) | 32 000 M (base) + LoRA r16 + regresor | no disponible | Evaluación de calidad de vídeo híbrida (VLM + reglas) | Apache-2.0 | Pesos y código en Hugging Face |
| Qwen3-VL-32B-Instruct | 32 000 M | no disponible | VLM generalista multimodal | Apache-2.0 | Hugging Face |
| Alternativas específicas de VQA de vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El paquete no es un modelo autónomo: requiere descargar Qwen3-VL-32B-Instruct por separado y ejecutar el pipeline completo de código para reproducir resultados.
- La precisión depende de 49 overrides y reglas heurísticas validadas contra el leaderboard; su generalización a otros dominios de vídeo o distribuciones distintas no está demostrada.
- El rendimiento en CQR (0,58) es notablemente inferior al de LQU (0,72) y GQU (0,74), lo que indica debilidad en preguntas de razonamiento sobre calidad.
- Reejecutar la inferencia en otra GPU puede cambiar algunas respuestas argmax; la reproducibilidad byte a byte solo está garantizada con los registros archivados.
- Los vídeos y preguntas del benchmark pertenecen a los organizadores y no se incluyen; su uso está sujeto a las condiciones de LongVQUBench / VQualA.
- No se documentan idiomas soportados ni sesgos conocidos; al heredar Qwen3-VL-32B-Instruct, pueden persistir los sesgos del modelo base.
- Riesgo de alucinación inherente al modelo multimodal en preguntas abiertas, mitigado parcialmente por el formato de opción múltiple y el promediado de permutaciones.
- La licencia Apache-2.0 cubre código y adaptadores, pero no los datos del benchmark ni posibles derechos sobre los vídeos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tanxichu/luckison-LongVQU-Eval-2026
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Informe de metodología: `report/LongVQU_report.pdf` (incluido en el repositorio)
- Contacto del autor: luckisondu@gmail.com
- Desafío VQualA 2026 LongVQU-Eval: no disponible (no se proporciona URL en la información)
