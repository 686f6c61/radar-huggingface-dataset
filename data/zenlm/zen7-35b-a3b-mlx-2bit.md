# zenlm/zen7-35b-a3b-mlx-2bit

## Resumen
Zen 7 35B-A3B MLX 2-bit Mixed es una cuantización mixta de 2 bits (3,363 bpw, 23,38 GB) del modelo Zen 7 35B-A3B, orientada a Apple Silicon y distribuida por zenlm bajo licencia Apache 2.0. El modelo base es un Mixture-of-Experts de 35.000 millones de parámetros totales y 3.000 millones activos, con 40 capas, 256 expertos enrutados con top-8 más un experto compartido, y una arquitectura híbrida de atención full/linear con Hyper-Connections.

La versión publicada en este repositorio emplea cuantización MLX de 2 bits en los expertos `switch_mlp`, capas densas de alineación L24..39 en 8 bits y atención/shared en 4 bits. Está pensada para ejecución local en hardware Apple con memoria unificada, y se presenta como release oficial de lanzamiento (`v20261215-nullspace-v2f-r3`) con soporte declarado de contexto de hasta 1M tokens, encoder de visión, cabeza de predicción multi-token y pesos de recurrencia de 1 a 9 pasadas.

Su relevancia actual radica en que permite ejecutar un MoE de 35B con solo 3B activos en equipos Apple de gama alta, comprimiendo el peso a unos 23,38 GB, y en que el autor publica benchmarks comparativos frente a una referencia Qwen4-35B-A3B-Unbound en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) híbrida full/linear attention con Hyper-Connections, 40 capas, 256 expertos enrutados top-8 + experto compartido |
| Parametros totales | 35B (según nombre y model card) |
| Parametros activos | 3B (según nombre y model card) |
| Longitud de contexto | 1M tokens (arquitectura declarada) |
| Tipos de cuantizacion | MLX 2-bit mixto: 3,363 bpw, 23,38 GB; expertos `switch_mlp` a 2 bits, capas densas L24..39 a 8 bits, atención/shared a 4 bits |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); el autor menciona también GGUF en tags y card |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Mixture-of-Experts con 40 capas, 256 expertos enrutados con enrutamiento top-8 y un experto compartido. Combina atención completa y atención lineal (híbrida) con Hyper-Connections, e incorpora una tabla PLE n-gram en FP8 en la capa 1, un encoder de visión, una cabeza de predicción multi-token (MTP) y pesos de bucle de recurrencia de 1 a 9 pasadas. La arquitectura declara soporte de hasta 1M tokens de contexto.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí menciona overlays especializados: `Zen7-Coder` y `Zen7-Cyber` incorporan un overlay PLE de 7.098 buckets dispersos de 3-gramas sin colisión procedentes de 863 repositorios OSS de Hanzo/Lux/Zoo, integrado en la capa 1 FP8. También se describe `hanzoai/align` en capas L8..39 con alpha=1.3 para el modelo Cyber, orientado a reducir rechazos falsos en tareas de pentest y CTF autorizadas.

## Capacidades
- Generación de texto conversacional y razonamiento general.
- Codificación agéntica (tag `agentic-coding`) y soporte de MCP (Model Context Protocol).
- Tool calling / function calling, con gates publicados de 9/9 llamadas a herramientas correctas en la combinación zen7/zen7-coder/zen7-cyber.
- Capacidades de visión mediante encoder de visión integrado.
- Razonamiento multi-paso mediante bucles de recurrencia de 1 a 9 pasadas (`passes=1..9`, `reasoning_effort`).
- Capacidades multilingües con foco en inglés y chino.
- Decodificación con predicción multi-token (MTP).
- Modo de pensamiento (etiquetas think) mencionado en la evaluación `Propaganda_Eval` con `thinking=ON`.
- Especializaciones derivadas: `Zen7-Coder` (código) y `Zen7-Cyber` (seguridad ofensiva autorizada).

## Casos de uso
- Asistente de código local en Apple Silicon: el modelo puede ejecutarse en un M4 Max de 128 GB con la variante MLX 4-bit (30,11 t/s de decodificación según la card) y generar código con soporte de tool calling, integrándose en flujos de edición asistida sin depender de la nube.
- Agente de programación multi-paso: los bucles de recurrencia de 1 a 9 pasadas permiten ajustar el esfuerzo de razonamiento (`reasoning_effort`) en tareas de refactorización o depuración complejas, con MCP para conectar herramientas externas.
- Atención al cliente multilingüe (en/zh): el soporte declarado de inglés, chino y multilingüe, junto con la ventana de contexto de hasta 1M tokens, permite mantener conversaciones multi-turno con historial extenso.
- Análisis de documentos largos: la arquitectura de 1M tokens de contexto facilita resumir o extraer información de contratos, informes o bases de código completas en una sola pasada.
- Evaluación de seguridad y pentest autorizado: la variante `Zen7-Cyber` con `hanzoai/align` reporta 0/8 rechazos falsos en tareas autorizadas (reverse shell, SQLi, XSS, Kerberoasting, SSRF, JWT `alg:none`), útil en laboratorios de CTF y auditorías con permiso.
- Procesamiento de imágenes con texto: el encoder de visión integrado permite tareas de descripción de imágenes o extracción de información de capturas y diagramas.
- Despliegue en equipos con memoria unificada limitada: la cuantización mixta de 2 bits (23,38 GB) reduce el peso lo suficiente para cargar el modelo en estaciones Apple de gama alta con memoria unificada de 32 GB o más.

## Benchmarks y rendimiento
La model card publica resultados sobre una suite de paridad Qwen4 de 1.214 preguntas (MMLU 500 + ARC-Challenge 300 + GSM8K 250 + HumanEval 164), con `temp=0.0` y thinking OFF:

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4-Unbound BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit, near-BF16) | 82,2% (411) | 94,7% (284) | 96,4% (241) | 91,5% (150) | 89,5% (1.086) | +4,7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0% (395) | 94,3% (283) | 94,8% (237) | 90,9% (149) | 87,6% (1.064) | +2,8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% (389) | 95,3% (286) | 95,2% (238) | 90,2% (148) | 87,4% (1.061) | +2,6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE OSS) | 77,0% (385) | 94,0% (282) | 94,4% (236) | 89,6% (147) | 86,5% (1.050) | +1,7 pts |
| Qwen4-35B-A3B-Unbound (BF16 referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% (1.030) | baseline |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP referencia) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% (1.015) | -1,2 pts |

Nota: estos resultados corresponden a variantes de 8 bits y 4 bits; la model card no publica una fila específica para la cuantización MLX 2-bit de este repositorio. Los datos de rendimiento de servicio (t/s) publicados corresponden a NVFP4, Q4_K_M y MLX 4-bit, no a esta cuantización de 2 bits.

## Requisitos de hardware
- VRAM/memoria estimada: el peso de la cuantización mixta de 2 bits ocupa 23,38 GB según la card; el repositorio ocupa 48,4 GB en disco. Se requiere memoria unificada o VRAM suficiente para cargar los pesos más el KV cache.
- GPU o equipos recomendados: Apple Silicon con memoria unificada (la card cita un Apple M4 Max de 128 GB con la variante MLX 4-bit a 30,11 t/s de decodificación y 152,80 t/s de prefill); el formato MLX está orientado a Metal.
- Cabe en GPU de consumo: no hay datos publicados para esta cuantización de 2 bits en GPU de consumo; el formato MLX está pensado para Apple Silicon.
- Opciones de despliegue: librería MLX (formato nativo de este repositorio); el autor menciona también GGUF en los tags y soporte en vLLM y `hanzoai/engine` para otras variantes (NVFP4, Q4_K_M), no para esta cuantización MLX 2-bit.
- Latencia y throughput: no se han publicado cifras específicas para la variante MLX 2-bit; las cifras de la card corresponden a otras cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-35B-A3B MLX 2-bit (este repo) | 35B totales / 3B activos | 1M | Apache 2.0 | Sin datos específicos para 2-bit; variantes 8-bit y 4-bit con 89,5% y 87,4% en suite de 1.214 | Hugging Face (zenlm) |
| Zen7-35B-A3B MLX 4-bit | 35B / 3B | 1M | Apache 2.0 | 87,4% en suite de 1.214 | Hugging Face (zenlm) |
| Zen7-35B-A3B MLX 8-bit | 35B / 3B | 1M | Apache 2.0 | 89,5% en suite de 1.214 | Hugging Face (zenlm) |
| Qwen4-35B-A3B-Unbound BF16 | 35B / 3B | no disponible | no disponible | 84,8% en suite de 1.214 | referencia del autor |

## Limitaciones y advertencias
- La cuantización de 2 bits en los expertos puede degradar la calidad respecto a las variantes de 4 y 8 bits; la card no publica benchmarks propios para esta variante.
- Los benchmarks publicados por el autor comparan contra una referencia Qwen4-35B-A3B-Unbound y no han sido verificados de forma independiente.
- Riesgo de alucinación no cuantificado en la información disponible.
- El soporte de idiomas declarado se centra en inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero las variantes especializadas (`Zen7-Coder`, `Zen7-Cyber`) y el uso de `hanzoai/align` deben revisarse por separado.
- La variante `Zen7-Cyber` está orientada a tareas de seguridad ofensiva autorizadas; su uso fuera de entornos con permiso explícito puede tener implicaciones legales.
- El repositorio ocupa 48,4 GB, muy por encima de los 23,38 GB del peso cuantizado, por lo que conviene planificar el almacenamiento.
- El formato MLX limita el despliegue a entornos Apple; para otros backends habría que usar otras variantes (GGUF, NVFP4) no incluidas en este repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Página del modelo en Hanzo: https://hanzo.ai/zen7
- Organización en Hugging Face: https://huggingface.co/zenlm
