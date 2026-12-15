# ShamelesAbyss/SmolLM2-360M-Instruct-QMF

## Resumen

SmolLM2-360M-Instruct-QMF es un paquete de artefactos de investigación publicado por el usuario ShamelesAbyss bajo el proyecto "Quantum Morph Laboratory" (QML). No es un modelo nuevo: es una recuantización experimental del modelo SmolLM2-360M-Instruct de HuggingFaceTB, distribuida en un formato propietario denominado QMF-v1 (no GGUF ni Safetensors) que requiere el runtime nativo Q-Core del proyecto, disponible únicamente a través de las releases de GitHub del autor.

El bundle incluye tres representaciones: una referencia BF16 (723.815.411 bytes, 16,00 bpp), una cuantización INT3 General (147.894.928 bytes, 3,27 bpp) y una variante QMR-300 General (135.682.695 bytes, 3,00 bpp). La compresión se realizó mediante GPTQ con calibración Hadamard sobre 6 documentos originales (196 tokens), sin entrenamiento ni ajuste fino adicional. El propio autor declara explícitamente que se trata de fixtures de investigación y que no establecen un asistente de programación fiable ni inteligencia general preservada.

La relevancia de esta ficha es acotada: sirve como caso de estudio de cuantización extrema (3 bits por parámetro) sobre un modelo pequeño, pero su utilidad práctica en producción es muy limitada debido al formato no estándar, la ausencia de integración con ecosistemas habituales (Transformers, llama.cpp, vLLM) y los pobres resultados reportados en las suites de evaluación nativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360M (modelo base); recuento exacto de parametros almacenados no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (segun runtime-config.json del bundle) |
| Tipos de cuantizacion | BF16 (referencia), INT3 General (3,27 bpp), QMR-300 General (3,00 bpp) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (derivados del modelo fuente); software QML bajo MIT |
| Formato de pesos | QMF-v1 (formato propietario de Quantum Morph Laboratory; no GGUF ni Safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros desarrollado por HuggingFaceTB. Esta publicación no entrena ni ajusta el modelo: aplica compresión GPTQ con calibración Hadamard (activation-aware) sobre 6 documentos originales que suman 196 tokens de calibración. No hay RLHF, DPO ni fine-tuning en esta campaña; la instrucción proviene íntegramente del modelo base.

La innovación técnica del bundle es el formato QMF-v1 y el runtime Q-Core, que ejecuta inferencia en modo híbrido GPU-CPU (gpu-hybrid) con caché KV en INT8. La decodificación usada en las mediciones es greedy, con máximo de 1024 tokens generados y contexto de 2048. El autor advierte que la equivalencia de reconstrucción determinista no está establecida y que la reproducción requiere una build nativa con los "WAVE II admission fixes"; la release original v0.11.0 puede rechazar metadatos legítimos de SmolLM2.

## Capacidades

- Generación de texto y conversación en inglés (heredadas del modelo base SmolLM2-360M-Instruct).
- Razonamiento básico y respuesta a instrucciones simples, limitado por el tamaño de 360M parámetros.
- Capacidad de código y matemáticas muy reducida: en la suite SCRIBE nativa (16 tareas, 63 comprobaciones literales) todas las variantes obtienen 2/16 tareas correctas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; los resultados de las suites TITAN y CHIMERA (4/12 en BF16, 2/12 en INT3, 1/12 en QMR-300) indican un rendimiento muy bajo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible.
- Visión y audio: no soportados.

## Casos de uso

- Investigación sobre cuantización extrema: el bundle permite reproducir experimentos de compresión a 3 bpp con GPTQ+Hadamard sobre un modelo pequeño, comparando la referencia BF16 con las variantes INT3 y QMR-300 mediante las métricas nativas incluidas (PPL, TITAN, CHIMERA, SCRIBE).
- Estudio de formatos propietarios de pesos: sirve para analizar el diseño del contenedor QMF-v1 y su runtime Q-Core frente a estándares abiertos como GGUF o Safetensors.
- Evaluación de degradación por cuantización: los ratios de perplejidad nativa reportados (1,64 para INT3 y 2,34 para QMR-300 respecto a BF16) permiten cuantificar el coste de comprimir a 3 bits por parámetro en un modelo de 360M.
- Docencia y divulgación: como ejemplo concreto de que una compresión agresiva reduce drásticamente la calidad funcional (caída de 4/12 a 1/12 en TITAN y de 44/63 a 36/63 en comprobaciones literales).
- Reproducción de campañas de benchmark: el bundle incluye recetas de campaña, procedencia de calibración, 9 informes y 48 salidas crudas de SCRIBE, útiles para auditar metodologías de evaluación.
- Prototipado interno con el runtime Q-Core: únicamente en entornos controlados donde se acepte la dependencia del software nativo del autor y se asuma que no hay garantía de salida útil.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (una ejecución por representación, decodificación greedy, contexto 2048, máximo 1024 tokens generados, Windows 11, i9-14900HX, 32 GiB RAM, RTX 4070 Laptop con Vulkan, backend gpu-hybrid con caché KV INT8):

| Metrica | BF16 control | INT3 General | QMR-300 General |
|---|---:|---:|---:|
| Bytes totales | 723.815.411 | 147.894.928 | 135.682.695 |
| Bits por parametro (bpp) | 16,003829 | 3,270012 | 2,999995 |
| TITAN (proxy heuristico nativo) | 4/12 | 2/12 | 1/12 |
| CHIMERA (proxy heuristico nativo) | 4/12 | 2/12 | 1/12 |
| SCRIBE (tareas, 16 en total) | 2/16 | 2/16 | 2/16 |
| Comprobaciones literales SCRIBE (63) | 44/63 | 36/63 | 39/63 |
| Casos con limite alcanzado (40) | 2/40 | 14/40 | 17/40 |
| Bucles detectados | 2 | 10 | 15 |
| Ratio de PPL nativa vs BF16 | 1,000000 | 1,643971 | 2,340808 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que TITAN y CHIMERA son proxies heurísticos nativos, que SCRIBE mide comprobaciones literales y no corrección semántica, y que no se reclama superioridad estadística ni de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El bundle ocupa 1,0 GB en el repositorio; las variantes cuantizadas pesan entre 135 y 148 MB, y la referencia BF16 unos 724 MB, por lo que caben holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el autor midió sobre una RTX 4070 Laptop con Vulkan y backend gpu-hybrid. No se reportan pruebas en A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM libre para la variante BF16 y menos para las cuantizadas, siempre que se use el runtime Q-Core.
- Opciones de despliegue: exclusivamente el runtime nativo Quantum Morph Laboratory (Q-Core), distribuido vía GitHub Releases (https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no se reportan cifras concretas de TTFT ni tokens/s en la información proporcionada; el autor remite a los informes individuales incluidos en el bundle.
- Requisito de reproducción: ejecución secuencial con 10 workers y 6 GiB de RAM libre; verificar SHA256SUMS.txt antes de cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| SmolLM2-360M-Instruct (base) | 360M | 2048 | Safetensors | Apache-2.0 | Hugging Face, integrable con Transformers/llama.cpp |
| SmolLM2-360M-Instruct-QMF (este) | 360M | 2048 | QMF-v1 (propietario) | Apache-2.0 (derivados), MIT (software QML) | Solo runtime Q-Core via GitHub Releases |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 | Safetensors, GGUF | Apache-2.0 | Hugging Face, amplio soporte de runtimes |
| Llama-3.2-1B-Instruct | 1.230M | 131.072 | Safetensors, GGUF | Llama 3.2 Community License | Hugging Face, amplio soporte de runtimes |

Frente al modelo base, esta publicación no aporta capacidades nuevas y reduce la portabilidad al cambiar el formato. Frente a alternativas de tamaño similar como Qwen2.5-0.5B-Instruct, el ecosistema de despliegue es incomparablemente más maduro en el caso de Qwen, que además ofrece contexto mucho mayor (32K frente a 2K) y cuantizaciones GGUF estándar.

## Limitaciones y advertencias

- El autor declara explícitamente que estas representaciones son experimentales y que no constituyen un asistente de programación fiable ni preservan inteligencia general de forma demostrada.
- Formato propietario QMF-v1: no es directamente cargable por Transformers, llama.cpp ni ningún runtime estándar; requiere el software Q-Core del autor.
- La release v0.11.0 original del runtime puede rechazar metadatos legítimos de SmolLM2; es necesario aplicar los "WAVE II admission fixes" para reproducir las mediciones.
- La equivalencia de reconstrucción determinista no está establecida por la publicación.
- Riesgo elevado de bucles y de alcanzar el límite de generación: 10 bucles y 14/40 casos limitados en INT3, y 15 bucles y 17/40 en QMR-300, frente a 2 y 2/40 en BF16.
- Degradación severa de calidad: el ratio de perplejidad nativa sube a 1,64 (INT3) y 2,34 (QMR-300); las comprobaciones literales de SCRIBE caen de 44/63 a 36/63 y 39/63.
- Calibración extremadamente pequeña (6 documentos, 196 tokens), lo que limita la representatividad de la cuantización.
- Idiomas soportados no declarados en la información disponible; el modelo base es principalmente inglés.
- Licencia: los derivados del modelo fuente quedan bajo Apache-2.0, pero el software QML y los fixtures originales están bajo MIT; es necesario conservar los sidecars de licencia y atribución del upstream.
- Repositorio con 91 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no es posible comparar objetivamente con el modelo base en tareas convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/SmolLM2-360M-Instruct-QMF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Revision del modelo base usada: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct/tree/a10cc1512eabd3dde888204e902eca88bddb4951
- Releases del runtime Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases
- Repositorio Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
