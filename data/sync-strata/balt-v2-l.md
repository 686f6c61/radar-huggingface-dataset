# sync-strata/Balt-v2-L

## Resumen
Balt-v2-L es una repaquetización cuantizada del modelo mixto de expertos NemoChonk-Nano-95B-A7B-Preview de Mistral, publicada por sync-strata bajo el codec FITQ v2.0.0. Con 95.000 millones de parámetros totales y 7.000 millones activos por token, reproduce un transformer MoE orientado a inferencia en una única GPU de consumo.
El pack contiene únicamente los expertos enrutados comprimidos a 3,00 bits por peso (FP32 `s_row`, bloques A8 de 128), lo que reduce el payload a 33,82 GB. No es un GGUF autónomo: requiere el repositorio `sync-strata/Balt-v2-shared` y el runtime Sync-Strata v0.3.0 o posterior, un fork de Strata.
Su relevancia reside en hacer viable un MoE de 95B con 48 GB de RAM recomendados sin recurrir a hardware de centro de datos, aunque con dependencia estricta del ecosistema Sync-Strata y de la licencia Mistral 5 Ecosystem Open-Weight.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de NemoChonk-Nano-95B-A7B-Preview) |
| Parámetros totales | 95B (según identificador del modelo base) |
| Parámetros activos | 7B (según identificador del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FITQ v2.0.0 (3,00 bpw, s_row FP32, bloque A8 de 128); tabla por experto en `experts_k.txt` |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Pack propietario FITQ v2 (`.bin` + metadatos); no compatible con GGUF ni con llama.cpp |

## Arquitectura y entrenamiento
La arquitectura de origen es un transformer de mezcla de expertos con 95B parámetros totales y 7B activos por token durante la inferencia, lo que sitúa el coste computacional por token en el de un modelo denso de ~7B. Balt-v2-L no reentrena el modelo: es una re-cuantización post-entrenamiento de los expertos enrutados mediante FITQ v2.0.0, con rotación Hadamard (metadatos en `hadamard.txt`), escalas por fila en FP32 y bloques de cuantización A8 de 128.
El pack incluye perfiles de uso de expertos (`expert-profile.bin`, `w8pin.txt`, `w8mtp.txt`) empleados por el runtime para prefijar qué expertos se colocan en memoria rápida o se anticipan en el pipeline de inferencia. No constan datos sobre corpus de entrenamiento, número de tokens, composición del dataset ni métricas de alineación (RLHF/DPO) en la información disponible.

## Capacidades
- Generación de texto autoregresiva con enrutamiento disperso a expertos (7B activos).
- Razonamiento y código de forma indirecta, heredados del modelo base; no se documentan evaluaciones.
- Tool calling y function calling: no disponibles explícitamente en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no evaluadas (idiomas no disponibles en la model card).
- Modo de razonamiento (etiquetas think): no documentado.
- Visión, audio u otras modalidades: no disponibles.
- Perfiles de expertos para offload/prefetch en el runtime Sync-Strata.

## Casos de uso
- Inferencia local en GPU de consumo: cargar el pack junto con `Balt-v2-shared` en el runtime Sync-Strata v0.3.0 y ejecutar un MoE de 95B con ~48 GB de RAM y una GPU de 24–48 GB, aprovechando los 7B activos por token.
- Asistente de desarrollo en equipo de trabajo: usar como backend de generación de código y explicaciones en un IDE local, con la ventaja de que solo se activan 7B parámetros por token y se reduce el coste por petición.
- Servicio de chat interno con baja concurrencia: despliegue en una estación con 48 GB de RAM para prototipos o uso individual, evitando alquilar instancias de centro de datos.
- Evaluación de la pila FITQ/Sync-Strata: caso de uso de investigación para medir la pérdida de calidad frente al modelo base en FP16 y comparar el tamaño 33,82 GB frente a alternativas.
- Reproducción de experimentos del ecosistema Mistral 5: probar el comportamiento del MoE 95B-A7B con la licencia Mistral 5 Ecosystem Open-Weight en entornos controlados.
- Prototipado de pipelines agenticos: usar el runtime como back-end para experimentos de tool calling si se añade el adaptador correspondiente (no se documenta soporte nativo).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- RAM recomendada por el autor: 48 GB.
- Tamaño del pack de expertos: 33,82 GB (31,50 GiB); el repo completo ocupa 33,8 GB.
- Dependencia adicional: `sync-strata/Balt-v2-shared` (descargar una vez y reutilizar).
- GPU recomendadas: no disponibles explícitamente; se infiere una única GPU de consumo con al menos ~24–32 GB de VRAM junto a la memoria del sistema.
- Cabe en GPU de consumo: sí, siempre que el runtime Sync-Strata pueda hacer offload de expertos a RAM (48 GB aconsejados).
- Opciones de despliegue: runtime Sync-Strata v0.3.0 o superior (fork de Strata). No compatible con llama.cpp, Ollama, vLLM, TGI ni Strata upstream.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Balt-v2-L (este) | 95B / 7B activos | No disponible | FITQ v2 | Mistral 5 Ecosystem Open-Weight | HF: sync-strata/Balt-v2-L |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B activos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | HF: mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Balt-v2-shared | No disponible | No disponible | FITQ v2 | Mistral 5 Ecosystem Open-Weight | HF: sync-strata/Balt-v2-shared (obligatorio) |

Otros modelos comparables (tamaño 95B MoE, 7B activos) no disponibles en la información.

## Limitaciones y advertencias
- No es un GGUF ni un safetensors estándar: requiere el runtime Sync-Strata v0.3.0+ y el repositorio `Balt-v2-shared`; no funciona en llama.cpp, Ollama, vLLM ni Strata upstream.
- Riesgo de degradación por cuantización a 3,00 bpw: no se han publicado benchmarks frente al modelo FP16.
- Riesgo de alucinación heredado del modelo base; sin datos de evaluación.
- Sesgos conocidos no documentados.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Longitud de contexto no documentada: no se pueden planificar flujos con ventanas largas sin verificación previa.
- Licencia Mistral 5 Ecosystem Open-Weight: revisar `LICENSE-Mistral-5-Ecosystem-Open-Weight.md` antes de uso comercial; la licencia no es permisiva estándar (Apache/MIT).
- Atribución obligatoria: `2026 - Mistral`.
- Repositorio recién creado (0 descargas, 0 likes, fecha 2026-12-29): sin validación comunitaria ni soporte comunitario.

## Enlaces
- Pack en Hugging Face: https://huggingface.co/sync-strata/Balt-v2-L
- Repositorio compartido obligatorio: https://huggingface.co/sync-strata/Balt-v2-shared
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Strata (origen, MIT): https://github.com/Niko1221/Strata
- Licencia: https://huggingface.co/sync-strata/Balt-v2-L/blob/main/LICENSE-Mistral-5-Ecosystem-Open-Weight.md
