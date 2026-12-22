# TRIPqing/Qwen4-8G-Turbo-Win64

## Resumen

Qwen4-8G-Turbo-Win64 es un paquete portable para Windows publicado por el usuario TRIPqing que empaqueta una distribucion cuantizada en GGUF del modelo Qwen4-35B-A3B en su variante Heretic-v3 (Q4_K_Pure), junto con un runtime de Python 3.12 reducido, librerias CUDA 12.8/13 y un servidor local compatible con la API de OpenAI. El modelo base es un transformer de arquitectura MoE (Mixture of Experts) con 56.376.690.560 parametros totales segun los metadatos del Hub, del que solo una fraccion se activa por token (la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales y 3.000 millones activos, aunque el dato exacto de parametros activos no esta confirmado en la informacion proporcionada).

El objetivo declarado del proyecto es ejecutar un modelo de gran tamano con ventana de contexto de 1.048.576 tokens (1M) sobre GPU consumer de 8 GB de VRAM (RTX 40 series, `sm_89`) en equipos Windows con 32 GB de RAM, mediante tecnicas de gestion hibrida de memoria (KV cache cuantizada en `q8_0` respaldada en memoria host, indice QSA en BF16 en VRAM y "espejos" de expertos frios en DDR5). El autor reporta cifras de rendimiento muy altas en su hardware de referencia (RTX 4070 Laptop 8 GB): hasta 186,67 tok/s de generacion y 934 tok/s de prefilling a 270K de contexto.

La relevancia actual del proyecto radica en que combina tres elementos poco habituales: contexto de un millon de tokens, capacidades multimodales con cache visual SHA-256 y una variante "uncensored/heretic" del modelo, todo distribuido como binario portable sin dependencias externas. La licencia declarada es Apache 2.0, y el repo ocupa 36,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts); nomenclatura de la variante: Qwen4-35B-A3B Heretic-v3 Q4_K_Pure |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible de forma explicita; la nomenclatura "A3B" sugiere ~3B activos, dato no confirmado |
| Longitud de contexto | 1.048.576 tokens (1M), con KV cache `q8_0` sin perdida |
| Tipos de cuantizacion | GGUF Q4_K_Pure (pesos principales); KV cache en Q8_0; indice QSA en BF16; snapshots BF16; reordenamiento plano Q8_0 sin perdida (`dense_requant=off`) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria declarada: gguf); el repo incluye tambien safetensors como tag y un archivo `Qwen4-Source-20261222.tar.gz` con codigo fuente |

Otros datos tecnicos relevantes: tamano del repo 36,4 GB; runtime Python 3.12 embebido; CUDA 12.8/13; requiere GPU NVIDIA RTX 40 series (`sm_89`) con >= 8 GB de VRAM y >= 32 GB de RAM del sistema; servidor local OpenAI-compatible en `http://127.0.0.1:8051/v1`.

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE, segun las etiquetas del repositorio (`qwen4`, `moe`) y la nomenclatura "35B-A3B". La informacion proporcionada no detalla el numero de capas, dimensiones de atencion, numero de expertos por capa ni el regimen de enrutamiento; tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La variante "Heretic-v3" y las etiquetas `uncensored` y `heretic` indican que se trata de una version modificada para eliminar o reducir los mecanismos de rechazo del modelo original, pero no se documenta la metodologia exacta de esa modificacion.

La innovacion tecnica destacable no esta tanto en el modelo como en el stack de inferencia que lo acompana, documentado en el repositorio y en el proyecto GitHub `appergb/Qwen4-8G-Turbo`. Entre las tecnicas descritas figuran: prefilling por bloques con residencia de hasta 10 "packs" en VRAM (`STRATA_POLY_READ_MIB=512`, bloques de ~16K tokens) para eliminar idas y vueltas PCIe durante el prefilling; escritura de residuos GR por paquete con latencia controlada; KV cache `q8_0` de 10,29 GiB respaldada en memoria host con 11,00 GiB de espacio escribible en GPU; indice QSA en BF16 residente en VRAM; espejos de expertos frios en DDR5 (`STRATA_POLY_MIRROR_PIN_GIB`) para mantener los expertos no activos en memoria sin penalizacion de velocidad; y un cache visual con dos niveles (L1/L2 SHA-256) servido por un proceso `strata-vision.exe` persistente. El proyecto incluye un parche nativo (`native/qwen4-sm89.patch`) que debe recompilarse para obtener las optimizaciones de motor mas recientes.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con soporte multi-turno.
- Razonamiento y resolucion de tareas complejas de contexto largo: el autor reporta 100% de recuperacion en pruebas de "aguja en un pajar" a 198K tokens.
- Capacidades multimodales nativas: procesamiento de imagenes con cache SHA-256 en dos niveles, reutilizacion de imagenes en conversaciones (3 imagenes reenviadas con TTFT de 196 ms, 405x mas rapido) y downsampling adaptativo de imagenes historicas cuando se supera el presupuesto de 8.388.608 pixeles.
- Soporte de hasta 5 imagenes en resolucion 1080p simultaneas con respuesta HTTP 200 estable.
- Servidor local compatible con la API de OpenAI (`/v1`), lo que permite integrarlo con clientes existentes (Codex, Claude Code, etc., segun la documentacion del proyecto).
- Modo "uncensored": el modelo ha sido modificado para reducir rechazos, lo que amplia el rango de respuestas generadas.
- Soporte de contexto extremo: 1.048.576 tokens con KV cache `q8_0` sin perdida.
- Capacidad de agentes multi-paso: el autor menciona pruebas de aceptacion con "4 路 Agent" (4 agentes en paralelo) en el documento `UPDATE_AGENT.md`.
- No se documenta soporte explicito de tool calling o function calling en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto y KV cache `q8_0` sin perdida, el modelo puede procesar libros completos, expedientes legales o repositorios de codigo enteros en una sola pasada, manteniendo recuperacion del 100% segun las pruebas del autor a 198K tokens.
- Asistente local de codigo en estacion de trabajo Windows: el servidor OpenAI-compatible permite conectarlo a clientes como Codex o Claude Code; con 8 GB de VRAM y 32 GB de RAM se obtiene un asistente de programacion offline sin depender de la nube.
- Atencion al cliente multilingue (chino/ingles): conversaciones multi-turno con contexto largo permiten mantener el historial completo de la interaccion sin truncar, y el modo uncensored reduce rechazos en consultas sensibles.
- Procesamiento de imagenes en flujo conversacional: el cache visual L1/L2 con `strata-vision.exe` persistente hace viable reenviar imagenes en conversaciones largas (hasta 5 imagenes 1080p) con latencias de reenvio de ~392 ms, adecuado para asistencia visual iterativa.
- Analisis de imagenes medicas o tecnicas en entornos aislados: al ejecutarse completamente offline con runtime embebido, puede desplegarse en equipos sin conexion a Internet donde no se permite enviar datos a servicios externos.
- Investigacion sobre modelos sin censura: la variante Heretic-v3 permite estudiar el comportamiento de modelos con mecanismos de rechazo reducidos, util para investigacion en seguridad y alineamiento.
- Despliegue en red local (LAN): la documentacion menciona configuracion para LAN, lo que permite servir el modelo a varios equipos de una oficina desde una unica estacion con RTX 40 y 32 GB de RAM.
- Procesamiento batch de documentos con contexto muy largo: el prefilling de 934 tok/s a 270K tokens permite indexar y resumir grandes volumenes documentales en lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente metricas de rendimiento del stack de inferencia en su hardware de referencia (RTX 4070 Laptop 8 GB, 32 GB RAM):

| Metrica | Valor reportado | Condiciones |
|---|---|---|
| Generacion (pico) | 186,67 tok/s | RTX 4070 Laptop 8 GB |
| Generacion (cold start, contexto corto) | 119-134 tok/s | Primera ejecucion |
| TTFT en caliente | 76,0 ms | Contexto corto |
| Prefilling a 270K | 934 tok/s | Contexto largo |
| Recuperacion needle a 198K | 100% | Prueba de aguja en pajar |
| Reenvio de 3 imagenes (cache) | 196 ms TTFT | 405x mas rapido que sin cache |
| Reenvio de 5 imagenes 1080p | 392 ms | Downsampling adaptativo |
| KV cache q8_0 a 1M | 10,29 GiB | Respaldo en host, 11,00 GiB disponibles |

Estas cifras proceden de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM: minimo 8 GB (el paquete esta disenado para 8 GB de VRAM con KV cache respaldada en host). El modelo en Q4_K_Pure ocupa aproximadamente 20-25 GB en disco/memoria, pero la arquitectura MoE y la gestion hibrida permiten ejecutarlo con 8 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 40 series (`sm_89`) obligatoriamente, por el parche nativo `qwen4-sm89.patch` y las librerias CUDA 12.8/13 embebidas. El autor probo con RTX 4070 Laptop 8 GB; GPUs de gama superior (RTX 4080, 4090) deberian funcionar con mas margen de VRAM. No se menciona soporte para A100, H100 ni GPUs AMD.
- Memoria del sistema: >= 32 GB de RAM obligatoria para contexto largo (los expertos frios se almacenan en DDR5 y el KV cache en memoria host).
- Pagefile: en Windows con 32 GB de RAM se recomienda configurar un archivo de paginacion de >= 32 GB (inicial) y 48 GB (maximo) en un NVMe libre para evitar errores HTTP 503 en contextos de 150K-200K.
- Cabe en GPU consumer: si, especificamente en RTX 40 series con >= 8 GB de VRAM.
- Opciones de despliegue: el paquete incluye un servidor propio (`Qwen4.cmd start`) compatible con la API de OpenAI en el puerto 8051. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI; el motor es un binario nativo propio con parche `qwen4-sm89.patch` que requiere recompilacion para actualizaciones de rendimiento.
- Latencia y throughput: ver tabla de benchmarks (186,67 tok/s pico, 76 ms TTFT en caliente, 934 tok/s de prefilling a 270K).

## Comparativa con modelos similares

No se dispone de datos de benchmarks publicados para este modelo, por lo que la comparativa se limita a caracteristicas estructurales. Los modelos comparables serian otros MoE de tamano similar con licencia permisiva y soporte de contexto largo:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-8G-Turbo-Win64 (Heretic-v3 Q4_K_Pure) | 56,38B totales (MoE, ~3B activos segun nomenclatura) | 1.048.576 | Apache 2.0 | Paquete portable Windows; pesos GGUF en Hugging Face |
| Qwen4-35B-A3B (base, sin modificacion Heretic) | ~35B totales (MoE) | No disponible en esta ficha | Apache 2.0 (segun el paquete) | Pesos originales en Hugging Face |
| Otros MoE de ~30-60B con contexto largo | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar rendimiento (benchmarks) con alternativas concretas. La comparativa con modelos como Mixtral, DeepSeek o Qwen3-MoE no puede realizarse con datos de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al tratarse de una variante "uncensored/heretic" es previsible una reduccion de los filtros de seguridad, con mayor riesgo de generar contenido inapropiado, sesgado o danino.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier LLM, existe riesgo de fabricacion de hechos, especialmente en contextos largos donde la recuperacion depende de la atencion.
- Limitaciones de idioma: solo se declaran chino e ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion "uncensored" y la redistribucion del binario con runtime embebido pueden tener implicaciones legales que el usuario debe evaluar; la licencia del modelo base Qwen4 no se detalla de forma independiente en la informacion proporcionada.
- Dependencia de hardware: requiere obligatoriamente GPU NVIDIA RTX 40 series (`sm_89`) y >= 32 GB de RAM; no funciona en GPUs AMD, Intel ni en equipos con menos memoria sin degradacion severa.
- Fragilidad del stack: las optimizaciones de rendimiento dependen de un parche nativo (`qwen4-sm89.patch`) que debe recompilarse; actualizar solo los scripts Python no aporta las mejoras de motor.
- Configuracion de Windows: sin un pagefile de >= 32 GB, los contextos de 150K-200K pueden fallar con HTTP 503.
- Contexto de 1M: aunque el autor reporta 100% de recuperacion a 198K, no hay datos independientes sobre la degradacion de calidad a 1M completo.
- Repositorio con pocos likes (1) y fecha de creacion reciente (2026-12-17): se trata de un proyecto de un autor individual, sin el respaldo de una organizacion establecida, lo que aumenta el riesgo de mantenimiento y de verificacion independiente.
- El paquete incluye un ejecutable nativo y un runtime Python embebido: los usuarios deben confiar en el binario distribuido, sin auditoria independiente documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TRIPqing/Qwen4-8G-Turbo-Win64
- Codigo fuente y parches en GitHub: https://github.com/appergb/Qwen4-8G-Turbo
- Release v1.1.1-turbo en GitHub: https://github.com/appergb/Qwen4-8G-Turbo/releases/tag/v1.1.1-turbo
- Espejo en hf-mirror: https://hf-mirror.com/TRIPqing/Qwen4-8G-Turbo-Win64
- Script de instalacion (espejo): https://hf-mirror.com/TRIPqing/Qwen4-8G-Turbo-Win64/resolve/main/Install-From-HuggingFace.ps1
- Archivo de actualizacion: `Qwen4-Update-20261217-Win64.zip` (28,9 MB, en el repo de Hugging Face)
- Guia de despliegue y configuracion: `docs/Qwen4-35B-A3B-Heretic-v3-Q4_K_Pure-部署与配置指南.md` (en el repo)
- Guia de actualizacion: `UPDATE_AGENT.md` (en el repo y en GitHub)
