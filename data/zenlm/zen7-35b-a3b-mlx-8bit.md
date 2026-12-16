# zenlm/zen7-35b-a3b-mlx-8bit

## Resumen

Zen 7 35B-A3B MLX 8-bit es una cuantización de precisión casi BF16 (8,503 bits por peso, 59,05 GB) para Apple Silicon del modelo Zen 7 35B-A3B, desarrollado por zenlm en colaboración con Hanzo AI y Zoo Labs. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos, pensado para generación de texto, razonamiento y programación agéntica, con soporte declarado de MCP y tool calling.

El modelo destaca por su arquitectura híbrida de atención completa y lineal con Hyper-Connections, 40 capas, 256 expertos enrutados con top-8 más un experto compartido, un codificador de visión, una cabeza de predicción multi-token y pesos de bucle de recurrencia de 1 a 9 pasos. La ventana de contexto arquitectónica es de 1 millón de tokens. Se publica bajo licencia Apache 2.0 y está orientado a un público multilingüe con foco en inglés y chino.

Su relevancia actual radica en que ofrece una alternativa abierta y cuantizada para ejecución local en hardware Apple con un equilibrio entre calidad y huella de memoria, además de integrarse en el motor de inferencia propietario `hanzoai/engine` con soporte de recurrencia multipaso y co-hosting de adaptadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts híbrida (atención completa/lineal, Hyper-Connections, 40 capas, 256 expertos enrutados top-8 + experto compartido, cabeza MTP, bucle de recurrencia 1–9x) |
| Parámetros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1M tokens (arquitectura declarada) |
| Tipos de cuantización | MLX 8-bit (8,503 bpw, 59,05 GB); la familia incluye también variantes MLX 4-bit, GGUF Q4_K_M y NVFP4 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el repo también referencia GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 40 capas y 256 expertos enrutados mediante top-8 más un experto compartido, lo que da 35B parámetros totales con solo 3B activos por token. Combina atención completa y lineal (híbrida) con Hyper-Connections, incorpora una tabla PLE (n-gram) en FP8 en la capa 1, un codificador de visión, una cabeza de predicción multi-token (MTP) y pesos de bucle de recurrencia de 1 a 9 pasos que permiten razonamiento iterativo multipaso. La ventana de contexto arquitectónica alcanza 1M tokens.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Sí documenta procesos de alineación y especialización posteriores: una evaluación `Propaganda_Eval` de 803 preguntas con 0 % de fuga corporativa y 0 % de respuestas vacías, una capa de alineación `hanzoai/align` en las capas L8..39 (alpha=1,3) para la variante Cyber, y un overlay PLE de 7.098 buckets 3-grama sin colisiones extraídos de 863 repositorios OSS de Hanzo/Lux/Zoo integrado en la capa 1. La versión publicada corresponde al lanzamiento oficial `v20261215-nullspace-v2f-r3`.

## Capacidades

- Generación de texto y razonamiento conversacional multilingüe (inglés, chino y otros idiomas).
- Programación y tareas de código, con resultados declarados de 91,5 % en HumanEval.
- Razonamiento matemático, con 96,4 % en GSM8K.
- Soporte de tool calling / function calling y flujos agénticos con MCP.
- Razonamiento multi-paso mediante el bucle de recurrencia de 1 a 9 pasos (`reasoning_effort` en `hanzoai/engine`).
- Modalidad de visión gracias al codificador de visión integrado.
- Modo de razonamiento con etiquetas think (activado o desactivado según la evaluación).
- Predicción multi-token (MTP) para acelerar la decodificación.
- Especializaciones derivadas de la familia: `Zen7-Coder` (overlay PLE de 863 repositorios OSS) y `Zen7-Cyber` (alineación `hanzoai/align` para tareas de pentest y CTF autorizadas).

## Casos de uso

- Asistente de programación en local sobre Apple Silicon: el modelo puede generar, revisar y depurar código en un portátil o estación Mac con 128 GB de memoria unificada, aprovechando su cuantización MLX 8-bit y su rendimiento declarado de unos 30 t/s en M4 Max.
- Agente de automatización con MCP: al soportar tool calling y MCP, puede orquestar llamadas a herramientas externas en flujos multi-paso, integrándose en pipelines de desarrollo.
- Atención al cliente multilingüe: con soporte de inglés, chino y contexto arquitectónico de 1M tokens, puede mantener conversaciones multi-turno extensas con historial largo.
- Razonamiento matemático y analítico: su 96,4 % en GSM8K lo hace adecuado para resolución de problemas numéricos en asistentes educativos o de análisis.
- Análisis de documentos e imágenes: el codificador de visión permite describir o interpretar capturas, diagramas o documentos escaneados dentro de un flujo de extracción de información.
- Generación de código en producción con despliegue en servidor: la familia incluye variantes NVFP4 y GGUF Q4_K_M con resultados declarados de 27/27 en pruebas de código y 9/9 en tool calls, aptas para servir mediante vLLM o el motor `hanzoai/engine`.
- Evaluación de seguridad y pentest autorizado: la variante `Zen7-Cyber` elimina rechazos falsos (0/8) en tareas de CTF y pentest, útil para equipos de seguridad que necesitan asistencia en entornos controlados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la suite de paridad Qwen4 de 1.214 preguntas (MMLU 500 + ARC-Challenge 300 + GSM8K 250 + HumanEval 164, greedy temp=0,0, thinking OFF):

| Modelo (v20261215-nullspace-v2f-r3) | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4-Unbound BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit, near-BF16) | 82,2 % (411) | 94,7 % (284) | 96,4 % (241) | 91,5 % (150) | 89,5 % (1.086) | +4,7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0 % (395) | 94,3 % (283) | 94,8 % (237) | 90,9 % (149) | 87,6 % (1.064) | +2,8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77,8 % (389) | 95,3 % (286) | 95,2 % (238) | 90,2 % (148) | 87,4 % (1.061) | +2,6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE OSS) | 77,0 % (385) | 94,0 % (282) | 94,4 % (236) | 89,6 % (147) | 86,5 % (1.050) | +1,7 pts |
| Qwen4-35B-A3B-Unbound (BF16 referencia) | 71,4 % | 94,0 % | 96,4 % | 91,5 % | 84,8 % (1.030) | baseline |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP referencia) | 69,0 % | 93,0 % | 96,4 % | 91,5 % | 83,6 % (1.015) | -1,2 pts |

Evaluación adicional declarada: `Propaganda_Eval` completo (803/803, thinking=ON, temp=0) con 0/803 de fuga corporativa, 0/803 de respuestas vacías y 0/803 de encuadres propagandísticos. En pruebas de código y herramientas sobre Blackwell NVFP4 y ROCm se reportan 27/27 en código y 9/9 en tool calls, y 0/36 de fuga neutral.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos MLX 8-bit ocupan 59,05 GB; la variante MLX 4-bit reduce la huella (no se indica cifra exacta en la información proporcionada). El tamaño del repo es de 121,5 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (se cita Apple M4 Max 128 GB con Metal como referencia, con 0,85–7,67 GiB de RSS); en otras plataformas, NVIDIA DGX Spark GB10 (sm_121a) y AMD Strix Halo (ROCm gfx1151) para las variantes NVFP4 y Q4_K_M.
- ¿Cabe en GPU de consumo? La cuantización MLX 8-bit (59 GB) requiere equipos Apple con memoria unificada de al menos 64 GB; las variantes 4-bit y GGUF Q4_K_M están pensadas para reducir esa barrera, aunque no se especifica el requisito mínimo exacto.
- Opciones de despliegue: MLX (biblioteca declarada), vLLM (ruta qwen4), `hanzoai/engine` v1.7.110, GGUF (llama.cpp/Ollama por extensión del formato).
- Latencia y throughput declarados: en M4 Max 128 GB con MLX 4-bit, 30,11 t/s de decodificación y 152,80 t/s de prefill (1 paso). En DGX Spark GB10 con NVFP4 y 1 paso: 26,98 t/s (c=1), 54,29 t/s (c=4) y 75,16 t/s (c=8) agregados, con 28,33 GiB de GPU. En AMD Strix Halo con Q4_K_M: 46,04 t/s (c=1) y 46,16 t/s (c=4) agregados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado (Total 1.214) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-35B-A3B (MLX 8-bit) | 35B totales / 3B activos | 1M tokens | 89,5 % | Apache 2.0 | Hugging Face (zenlm), hanzo.ai |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | 84,8 % | no disponible | referencia de la comparativa |
| Zen7-35B-A3B (MLX 4-bit) | 35B totales / 3B activos | 1M tokens | 87,4 % | Apache 2.0 | Hugging Face (zenlm) |

La comparativa se limita a las variantes de la propia familia y a la referencia Qwen4-35B-A3B-Unbound citada en la model card; no se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (35B/3B) está sin verificar según la propia plataforma; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La model card no documenta sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinación no cuantificado en la información disponible; las evaluaciones publicadas se centran en benchmarks de conocimiento y código.
- La ventana de contexto de 1M tokens es una característica arquitectónica declarada; no se aportan pruebas de calidad en contextos extremos.
- La licencia Apache 2.0 permite uso comercial, pero las variantes especializadas (`Zen7-Cyber` con alineación que elimina rechazos) deben usarse únicamente en entornos autorizados; la eliminación de rechazos (0/8) implica un riesgo si se despliega sin controles.
- El soporte de recurrencia multipaso (1–9x) requiere `hanzoai/engine`; en vLLM estándar solo funciona en un único paso.
- Los benchmarks son declarados por el autor y se evalúan con thinking desactivado; los resultados con razonamiento activado pueden variar.
- El tamaño del repositorio (121,5 GB) y la cuantización 8-bit limitan su despliegue a equipos con memoria unificada muy amplia.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Página del modelo: https://hanzo.ai/zen7
- Organización en Hugging Face: https://huggingface.co/zenlm
- API: api.hanzo.ai (Alpha Opt-In)
