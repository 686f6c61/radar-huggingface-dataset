# netprojects/BitNet-b1.58-2B-4T-MLX-1.75bit

## Resumen

BitNet-b1.58-2B-4T-MLX-1.75bit es un reempaquetado sin pérdida (lossless) del modelo ternario microsoft/bitnet-b1.58-2B-4T (revisión `04c3b9ad`) de Microsoft, publicado por NetProjects para ejecutarse en Apple Silicon mediante la librería mlx-ternary-pack. Mantiene exactamente los pesos ternarios originales (-1, 0, +1 con una escala fp16 por grupo), pero cambia la codificación: donde Microsoft almacena los pesos como códigos de 2 bits (4 por byte), este repositorio guarda 5 pesos por byte, es decir, 1,75 bits por peso incluyendo la escala de grupo.

El resultado es un checkpoint un 6 % más pequeño que el original (1,11 GB frente a 1,18 GB), con las 210 capas empaquetadas reducidas un 12 % y sin recuantizar ningún peso: la comprobación bit a bit frente al original da 0 diferencias. La arquitectura subyacente es la del BitNet b1.58 de Microsoft (transformer con pesos ternarios, 2B de parámetros totales entrenados con 4T tokens), orientado a generación de texto conversacional.

Su relevancia radica en la eficiencia en memoria en equipos Apple: en modo `small` el proceso completo ocupa 2,8 GB de pico y decodifica a 247 tok/s en un MacBook Pro M5 Max, con una alternativa `fast` de 267 tok/s y 2,9 GB. Es un artefacto nicho (151 descargas, 0 likes) y de cuantización para MLX, no un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (BitNet b1.58), código base microsoft/bitnet-b1.58-2B-4T |
| Parametros totales | 2B (metadatos del Hub: 768.378.880 parámetros de pesos indexados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Ternaria nativa: pesos en {-1, 0, +1} x escala fp16 por grupo; empaquetado a 1,75 bits/peso (5 pesos por byte); 210 capas empaquetadas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base microsoft/bitnet-b1.58-2B-4T es un transformer de 2B parámetros de Microsoft entrenado con pesos ternarios desde el inicio (ternary-from-scratch): cada peso empaquetado toma los valores -1, 0 o +1 multiplicados por una escala fp16 compartida por grupo. El entrenamiento original usó 4 billones de tokens (4T) y los detalles completos de composición del dataset, técnicas de alineación (RLHF/DPO) y optimizer no se incluyen en la información disponible de esta ficha.

Este repositorio no reentrena ni recuantiza: es un repack bit a bit de los pesos originales. La única innovación es el esquema de empaquetado de mlx-ternary-pack, que codifica 5 pesos ternarios por byte en lugar de 4 (1,75 bits/peso con la escala fp16) y ofrece tres modos de ejecución sobre los mismos archivos: `small` (pesos empaquetados en memoria, mínimo consumo), `fast` (desempaquetado a 2 bits al cargar con kernels propios) y `stock` (capas 2-bit estándar de MLX). Los modos `small` y `fast` suman en un orden distinto al de las capas 2-bit de MLX, por lo que en respuestas largas pueden elegir la otra palabra cuando dos candidatas están prácticamente empatadas.

## Capacidades

- Generación de texto autoregresiva, pensada para uso conversacional (`pipeline_tag: text-generation`).
- Ejecución nativa en Apple Silicon mediante MLX, con decodificación greedy frente a muestreo (comportamiento estándar de mlx-lm).
- Dos modos de rendimiento (`fast`, `stock`) además del modo de mínima memoria (`small`), seleccionables sin cambiar de checkpoint.
- Servidor compatible con OpenAI expuesto por el CLI (`mlx-ternary-pack server --port 8080`).
- Carga mediante `mlx-lm` estándar con `--trust-remote-code`, ya que el repo incluye el runtime `mlx_ternary_pack_model.py`.
- Verificación de integridad: manifiesto `trit-manifest.json` con SHA-256 por archivo y por tensor.
- Razonamiento, matemáticas, código, tool calling, agentes, visión y audio: no disponible en la información proporcionada para este checkpoint.

## Casos de uso

- Inferencia local en macOS: desplegar un modelo de 2B en un MacBook con Apple Silicon consumiendo 2,8 GB de pico, útil para prototipos y pruebas sin GPU dedicada.
- Asistente conversacional de baja huella de memoria: ejecutar `mlx-ternary-pack chat` en un equipo donde otros modelos de 2B en fp16 exigirían varios GB adicionales.
- Servidor local compatible con OpenAI: levantar `mlx-ternary-pack server --port 8080` para que aplicaciones existentes que llaman a la API de OpenAI apunten a la máquina local.
- Integración en pipelines de `mlx-lm`: cargar el checkpoint con `mlx_lm.generate --trust-remote-code` dentro de scripts propios de MLX sin instalar dependencias adicionales.
- Investigación sobre empaquetado ternario: reproducir y verificar bit a bit el repack con `mlx-ternary-pack verify` y comparar modos `small`/`fast`/`stock` en latencia y memoria.
- Aplicaciones offline con latencia interactiva: con 247-267 tok/s en M5 Max, es adecuado para autocompletado y chat local con respuesta percibida como instantánea.
- Formación y demos: el MIT del modelo permite compartir el artefacto y el runtime en entornos docentes o de benchmarking de kernels ternarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite a las métricas publicadas por Microsoft para el modelo base, que este repack mantiene sin cambios por ser bit a bit idéntico.

Rendimiento de inferencia medido por el autor (MacBook Pro M5 Max, mlx-ternary-pack 0.3.0, MLX 0.33.0, mlx-lm 0.32.2; decodificación greedy de 128 tokens tras un prompt de ~2.000 tokens, mediana de tres ejecuciones):

| Modo | Decodificación (tok/s) | Memoria pico del proceso |
|---|---|---|
| `small` (pesos empaquetados) | 247 | 2,8 GB |
| `fast` (kernels propios 2-bit) | 267 | 2,9 GB |
| `stock` (capas 2-bit de MLX) | 251 | 3,0 GB |

Comprobación de fidelidad declarada: 0 diferencias bit a bit por capa empaquetada y coincidencia en los primeros 32 tokens greedy con el original.

## Requisitos de hardware

- Memoria de proceso: 2,8 GB (modo `small`), 2,9 GB (`fast`) y 3,0 GB (`stock`), medidos en MacBook Pro M5 Max.
- Hardware objetivo: Apple Silicon (macOS) con MLX 0.33.0 y mlx-lm 0.32.2 o superior; no se indican requisitos para GPU NVIDIA.
- Cabe en cualquier Mac con 4-8 GB de RAM unificada de la gama Apple Silicon, dado el pico de 2,8-3,0 GB por proceso; no hay datos verificados para modelos específicos distintos del M5 Max.
- Opciones de despliegue: `mlx-ternary-pack` (CLI `generate`, `chat`, `server` compatible con OpenAI) o `mlx-lm` con `--trust-remote-code`; vLLM, llama.cpp, Ollama y TGI no están soportados por este checkpoint en la información disponible.
- Throughput: 247-267 tok/s en decodificación greedy en M5 Max; latencia de precarga no reportada. El modo `small` lee el prompt en bloques de 512 tokens.
- Almacenamiento: 1,1 GB de repo (1,11 GB en archivos de pesos, frente a 1,18 GB del checkpoint 2-bit de Microsoft).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| netprojects/BitNet-b1.58-2B-4T-MLX-1.75bit | 2B | Ternaria 1,75 bits (repack MLX) | No disponible | 247-267 tok/s, 2,8-3,0 GB (M5 Max) | MIT | Solo MLX / Apple Silicon |
| microsoft/bitnet-b1.58-2B-4T | 2B | Ternaria 2 bits | No disponible | Métricas de calidad de referencia del original; pesos 1,18 GB | MIT | Hugging Face, múltiples runtimes |
| netprojects/BitNet-b1.58-2B-4T-MLX-1.75bit en modo `stock` | 2B | 2 bits MLX estándar | No disponible | 251 tok/s, 3,0 GB | MIT | MLX |
| Otros modelos de 2B no ternarios | 2B | fp16/4-bit | No disponible | No disponible | Variable | Variable |

Nota: no se dispone de datos de benchmarks comparativos entre estos artefactos; la comparación se limita a tamaño de pesos, memoria y throughput reportados por el autor.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a llama.cpp, vLLM, Ollama o GPU NVIDIA.
- Los modos `small` y `fast` reordenan las sumas respecto a las capas 2-bit de MLX, lo que puede cambiar la palabra generada cuando las probabilidades están empatadas, pese a no recuantizar pesos.
- Depende de `--trust-remote-code` si se usa mlx-lm estándar, porque el repositorio incluye código Python ejecutable (`mlx_ternary_pack_model.py`); conviene revisarlo antes de cargarlo en entornos sensibles.
- Repositorio de bajo uso (151 descargas, 0 likes) y creado en diciembre de 2026; el soporte y el mantenimiento dependen de un único autor.
- No se documentan idiomas soportados ni longitud de contexto en la ficha; para planificar producción hay que consultar la model card de Microsoft.
- Riesgo de alucinación y sesgos: propios de un modelo de 2B entrenado con 4T tokens; no se reportan evaluaciones de seguridad ni de sesgo en la información disponible.
- Licencia MIT heredada del modelo base, con los archivos de licencia y avisos originales incluidos en el repositorio; el uso comercial está permitido por la licencia, aunque la calidad del modelo de 2B limita su idoneidad para tareas críticas.
- El servidor expuesto por el CLI es compatible con OpenAI, pero no se documentan límites de concurrencia, autenticación ni hardening para exposición pública.

## Enlaces

- Repositorio del modelo: https://huggingface.co/netprojects/BitNet-b1.58-2B-4T-MLX-1.75bit
- Modelo base: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T
- Repositorio del runtime mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- Informe técnico (DOI, Zenodo): https://doi.org/10.5281/zenodo.25680871
- NetProjects: https://netprojects.com
- Verificación de integridad: `mlx-ternary-pack verify netprojects/BitNet-b1.58-2B-4T-MLX-1.75bit` (sin URL adicional en la información disponible)
