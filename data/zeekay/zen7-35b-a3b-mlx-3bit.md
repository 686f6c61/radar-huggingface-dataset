# zeekay/zen7-35b-a3b-mlx-3bit

## Resumen

Zen 7 Base 35B-A3B en formato MLX 3-bit es un fork de investigación personal de Zach Kelling (zeekay) del paquete cuantizado para Apple Silicon publicado por Zen LM (`zenlm/zen7-35b-a3b-mlx-3bit`), del que deriva como ajuste fino según los metadatos de Hugging Face. El modelo sigue una arquitectura híbrida MoE con 40 capas, 256 expertos enrutados y 8 activos por token, y está orientado a generación de texto, codificación agéntica y flujos con MCP (Model Context Protocol).

El paquete se distribuye en 5 shards de safetensors (24.487.391.175 bytes) más un fichero de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24.549.787 bytes), sumando 24.511.940.962 bytes en 6 ficheros. La cuantización MLX asigna 3 bits a 586 módulos indexados y 8 bits a 76, todos con grupos de 64. La configuración declara 1.048.576 posiciones de contexto, aunque la propia model card advierte que el límite de posiciones no garantiza calidad de recuperación a esa longitud.

Su relevancia ahora es acotada: es un fork de investigación con 0 descargas y 0 likes, sin informe de benchmarks que acompañe a los pesos, y con certificación de formato emparejado sin verificar. Resulta útil únicamente como referencia para desarrolladores que trabajen con MLX en Apple Silicon y quieran inspeccionar el empaquetado 3-bit de un MoE de ~35B, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid MoE (transformer híbrido con pesos de recurrencia), 40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]` |
| Parametros totales | no disponible (el recuento de parámetros del repo está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | 8 de 256 expertos enrutados por token (el número de parámetros activos no se publica) |
| Longitud de contexto | 1.048.576 posiciones declaradas en configuración |
| Tipos de cuantizacion | MLX 3-bit (586 módulos) y 8-bit (76 módulos), grupos de 64 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards + fichero de pesos de recurrencia; índice con 2.271 nombres de tensor |
| Libreria | mlx |
| Pipeline | text-generation |
| Tamano del repo | 24,5 GB (24.511.940.962 bytes, 6 ficheros) |
| Release de empaquetado | `v20261215-nullspace-v2f-r3` |
| Modelo base | `zenlm/zen7-35b-a3b-mlx-3bit` (relación: finetune) |

## Arquitectura y entrenamiento

La configuración de Zen 7 Hybrid MoE especifica 40 capas, enrutamiento hacia 8 expertos de un total de 256 por token y `ple_layer_ids = [2]`. El paquete incluye además un fichero separado de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`), lo que apunta a un diseño híbrido con mecanismos recurrentes combinados con capas MoE, en la línea de las arquitecturas híbridas attention-recurrence. El índice de tensores mapea 2.271 nombres de tensor a 5 shards.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras etapas de alineamiento. La model card indica explícitamente que el paquete BF16 (`zenlm/zen7-35b-a3b`, release `v20261219-v2g-enso-v2-hardortho-a085`) no está establecido como origen de esta exportación MLX: los registros disponibles no vinculan ambos artefactos. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá del propio esquema de cuantización MLX y la presencia de pesos de recurrencia.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino, con soporte declarado para entornos multilingües.
- Codificación agéntica: las etiquetas del repo incluyen `agentic-coding`, lo que indica que el modelo se empaqueta para tareas de escritura de código orientadas a agentes.
- Integración con MCP (Model Context Protocol) según las etiquetas del repositorio (`mcp`), orientada a flujos de herramientas externas.
- Etiqueta `freehand` en el repo, sin descripción funcional en la model card.
- Los metadatos de pipeline indican soporte de generación de texto conversacional (`conversational`).
- No se documentan capacidades de visión, audio, tool calling explícito, modo de razonamiento extendido ni otros modos especiales en la información disponible.

## Casos de uso

- Evaluación de cuantización MoE en Apple Silicon: cargar el paquete MLX 3-bit en un Mac con Apple Silicon para medir cómo degrada la calidad y el consumo de memoria frente a la versión BF16 del mismo modelo base.
- Pruebas de pipelines MLX en local: usar el modelo como banco de pruebas para flujos de `mlx-lm` con un MoE de 40 capas y enrutamiento 8/256 antes de comprometer recursos a un modelo más grande.
- Experimentación con codificación agéntica en local: aprovechar la etiqueta `agentic-coding` para validar integraciones básicas de asistencia a código en un entorno sin GPU dedicada.
- Prototipado de clientes MCP: emplear el modelo como backend de pruebas para herramientas que hablen Model Context Protocol, verificando que las etiquetas del paquete son coherentes con el comportamiento real.
- Verificación de integridad de artefactos en cadena de suministro: el repo incluye `SHA256SUMS` y un manifiesto de empaquetado (`zen7_mlx_manifest.json`), útiles como caso práctico de descarga reproducible con `--revision` y comprobación de digests.
- Estudio de arquitecturas híbridas recurrence + MoE: inspeccionar los pesos de recurrencia separados y la indexación de 2.271 tensores para entender el empaquetado de una arquitectura híbrida en MLX.
- Referencia para investigación de cuantización mixta: analizar la asignación de 3 bits a 586 módulos y 8 bits a 76 con grupos de 64, como ejemplo de política de cuantización selectiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica literalmente que no acompaña a los pesos ningún informe de benchmarks.

## Requisitos de hardware

- El repo pesa 24,5 GB en disco (6 ficheros), sin contar espacio adicional de caché; el espacio en RAM/VRAM dependerá del tiempo de ejecución MLX y de la carga de shards, no del recuento de parámetros (no verificado).
- Requiere Apple Silicon: la librería es `mlx`, por lo que el despliegue está pensado para Macs con chip Apple (M-series), con memoria unificada. Para 24,5 GB de pesos en 3-bit/8-bit mixto, un Mac con 32 GB de memoria unificada es el mínimo razonable para inferencia; 64 GB o más deja margen para contexto largo.
- No es un paquete utilizable directamente en GPUs NVIDIA/AMD con vLLM, TGI o llama.cpp, al no estar en formato GGUF ni en safetensors estándar de PyTorch con configs de atención compatibles: está exportado para MLX.
- Opciones de despliegue: MLX y `mlx-lm` en Apple Silicon. Para Ollama, llama.cpp, vLLM o TGI no hay formato publicado en este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato / librería | Notas |
|---|---|---|---|---|---|
| zeekay/zen7-35b-a3b-mlx-3bit (este) | Hybrid MoE 40 capas, 8/256 expertos | 1.048.576 posiciones declaradas | Apache-2.0 | MLX safetensors, 3-bit/8-bit | Fork de investigación, sin benchmarks |
| zenlm/zen7-35b-a3b-mlx-3bit | Hybrid MoE 40 capas, 8/256 expertos | 1.048.576 (según config) | Apache-2.0 | MLX safetensors | Origen canónico del paquete 3-bit; release `v20261215-nullspace-v2f-r3` |
| zenlm/zen7-35b-a3b | Hybrid MoE 40 capas, 8/256 expertos | no disponible | Apache-2.0 | BF16 | Release `v20261219-v2g-enso-v2-hardortho-a085`; relación con este export no establecida |

No se dispone de datos de parámetros totales ni de rendimiento que permitan comparar contra alternativas de otros fabricantes (Llama, Qwen, Mixtral, etc.) en esta información.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado; no hay benchmarks ni informe de evaluación que permita estimarlo.
- Contexto: la configuración declara 1.048.576 posiciones, pero la model card advierte explícitamente que el límite de posiciones no garantiza calidad de recuperación a esa longitud.
- Idiomas: solo en, zh y etiqueta "multilingual" genérica; no hay evidencia de rendimiento en español.
- Licencia Apache-2.0: permite uso comercial, pero debe revisarse el fichero `NOTICE` de atribuciones del repo original de Zen LM antes de redistribuir.
- Licencia y créditos: los apuntes apuntan a Zen LM, Hanzo AI, Inc. (San Francisco), Zoo Labs Foundation; la model card nombra a Antje Worring (CEO) y Zach Kelling (founding CTO).
- Trazabilidad de la cuantización: los registros disponibles no establecen que este MLX 3-bit provenga de la revisión BF16 publicada; conviene fijar la revisión de descarga con `--revision`.
- Integridad: la model card indica que "paired-format certification remains unverified"; verificar los digests con `SHA256SUMS` tras la descarga.
- Producción: 0 descargas y 0 likes, sin benchmarks, fork personal; no recomendado como dependencia de producción sin evaluación propia.
- El recuento de parámetros del repositorio está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen7-35b-a3b-mlx-3bit
- Modelo base canónico: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Paquete BF16 de referencia: https://huggingface.co/zenlm/zen7-35b-a3b
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/NOTICE
- Sumas de verificación: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/SHA256SUMS
- Organización Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Autor del fork: https://zeekay.io · https://blog.zeekay.io
