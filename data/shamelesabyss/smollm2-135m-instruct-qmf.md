# ShamelesAbyss/SmolLM2-135M-Instruct-QMF

## Resumen

SmolLM2-135M-Instruct-QMF es un artefacto de investigación publicado por el usuario ShamelesAbyss bajo el paraguas de "Quantum Morph Laboratory" (Proyecto Genesis Wave II: Divergence). No se trata de un modelo nuevo entrenado desde cero, sino de una representación comprimida y calibrada del modelo base HuggingFaceTB/SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros desarrollado por Hugging Face. La compresión utiliza una técnica propietaria denominada QMF (Quantum Morph Format) con calibración activación-consciente del tipo GPTQ/Hadamard, y se distribuye en un formato nativo (`.qmf`) que no es GGUF ni Safetensors.

El interés de esta publicación es fundamentalmente metodológico: documenta una campaña de compresión extrema (hasta 2,75 bits por parámetro) sobre un modelo pequeño, con métricas de fidelidad numérica, tasas de repetición y fallos catastróficos medidas en un runtime propio. El propio autor advierte explícitamente que estas representaciones son "fixtures de investigación experimental" y que no establecen un asistente de programación fiable ni inteligencia general preservada. El modelo no es cargable directamente por Transformers ni por llama.cpp; requiere el runtime nativo Q-Core distribuido a través de GitHub Releases.

Por tanto, esta ficha debe leerse como la evaluación de un experimento de cuantización, no de un modelo listo para producción. El artefacto publicado (`qmr-300-general.qmf`, 50,4 MB) es una derivación del SmolLM2-135M-Instruct original, cuyo comportamiento en tareas reales degrada de forma severa respecto al control BF16, según los propios datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct), empaquetada en formato nativo QMF con compresión GPTQ/Hadamard activación-consciente |
| Parametros totales | 135 millones (modelo base); el artefacto QMR-300 General ocupa 50.442.044 bytes (~2,9999 bpp) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configuración de runtime documentada en `runtime-config.json`) |
| Tipos de cuantizacion | QMF nativo con tasas de 2,7499 a 3,2849 bpp (variantes QMR-275, QMR-300 e INT3); no compatible con GGUF ni Safetensors estándar |
| Idiomas soportados | no disponible (la model card no declara idiomas; el modelo base SmolLM2 está orientado principalmente al inglés) |
| Licencia | Apache-2.0 para los derivados del modelo fuente; el software QML y los fixtures originales tienen licencia MIT separada |
| Formato de pesos | `.qmf` nativo (no GGUF, no Safetensors); requiere runtime Q-Core |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del SmolLM2-135M-Instruct: un transformer decoder-only de 135 millones de parámetros con atención estándar y ventana de contexto de 2048 tokens. Sobre esta base, el autor aplica una compresión calibrada de tipo GPTQ con transformadas de Hadamard y conciencia de activaciones, sin ningún proceso de entrenamiento ni fine-tuning adicional. La calibración se realizó con conjuntos muy reducidos: 6 documentos y 196 tokens para la variante general, y 4 documentos y 58 tokens para la variante LaTeX, lo que el propio autor señala como un factor que confunde cualquier afirmación de especialización causal.

El empaquetado QMF incluye overhead de contenedor y se distribuye junto con el tokenizador original, `config.json` upstream, un `runtime-config.json` con la sobrescritura de contexto, la plantilla de chat extraída de los metadatos originales y ficheros de procedencia. La reproducción requiere obtener el checkpoint Safetensors original fijado en el commit `12fd25f77366fa6b3b4b768ec3050bf629380bac` y verificar las identidades SHA-256. El runtime nativo documentado es la versión 0.11.0, con commit de origen `0fc2b5c62fb2e6c21fd3622c497bb48e559f0258`, y se advierte que esa versión puede rechazar metadatos inofensivos de SmolLM2, por lo que se recomienda consultar las notas de release antes de eliminar características del modelo.

No hay innovaciones de decodificación especulativa, atención lineal ni arquitecturas híbridas SSM; la única contribución técnica diferencial es el formato de compresión QMF y su runtime asociado.

## Capacidades

- Generación de texto autoregresiva y conversación multi-turno, heredadas del modelo base SmolLM2-135M-Instruct.
- Razonamiento básico y respuesta a instrucciones sencillas, con calidad muy degradada respecto al control BF16 según las métricas del autor.
- Generación de código y matemáticas elementales: en las suites nativas SCRIBE (16 tareas, 63 comprobaciones literales) la variante QMR-300 General obtiene 0/16 tareas completadas, frente a 0/16 del control BF16.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card; el modelo base SmolLM2-Instruct tiene soporte limitado, pero no se documenta aquí.
- Soporte de agentes y razonamiento multi-paso: no acreditado; las suites TITAN y CHIMERA son proxies heurísticos nativos y la variante QMR-300 obtiene 0/12 en ambas.
- Capacidades multilingües: no disponibles; la model card no declara idiomas y el modelo base está centrado en inglés.
- Modo "thinking", visión o audio: no disponible.
- Ejecución con KV cache INT8 y backend GPU híbrido (host + Vulkan) a través del runtime Q-Core.

## Casos de uso

- Investigación sobre compresión extrema de modelos: el artefacto sirve para estudiar la relación entre bits por parámetro (2,75-3,28 bpp) y degradación de fidelidad numérica (ratio de perplejidad nativa de 1,68 a 5,05), comparando variantes generales y especializadas en LaTeX.
- Reproducción de campañas de benchmark nativas: el paquete incluye 15 informes, 80 salidas crudas de SCRIBE y recetas de campaña (`general-campaign.json`, `latex-campaign.json`) que permiten replicar las mediciones en el runtime Q-Core con backend GPU híbrido.
- Validación de pipelines de procedencia y verificación de integridad: los ficheros `SHA256SUMS.txt`, `source-provenance.json` y `recovery-manifest.json` permiten auditar que el artefacto deriva del checkpoint original fijado y que el ejecutable probado coincide con el hash registrado.
- Estudio de fallos catastróficos en cuantización: los informes documentan 34/40 casos con tope alcanzado y 30 bucles en la variante QMR-300 General, útiles para analizar modos de fallo por repetición en modelos pequeños comprimidos.
- Docencia y experimentación con formatos propietarios: sirve para ilustrar las diferencias entre formatos de pesos (QMF frente a GGUF/Safetensors) y el coste de mantener runtimes propios.
- Pruebas de integración del runtime Q-Core: permite validar la carga de artefactos `.qmf`, la configuración de KV cache INT8 y el backend GPU híbrido en entornos Windows 11 con GPU consumer (RTX 4070 Laptop/Vulkan).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (una ejecución por representación, sin afirmación de superioridad estadística; decodificación greedy, KV INT8, contexto 2048, máximo 1024 tokens generados, Windows 11, i9-14900HX, 32 GiB RAM, RTX 4070 Laptop/Vulkan):

| Representacion | Bytes | bpp | TITAN | CHIMERA | SCRIBE | Chequeos literales | Casos con tope | Bucles | Ratio PPL nativa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Control BF16 original | 269.145.551 | 16,0069 | 1/12 | 2/12 | 0/16 | 28/63 | 7/40 | 5 | 1,000000 |
| INT3 General | 55.232.732 | 3,2849 | 0/12 | 0/12 | 1/16 | 35/63 | 33/40 | 30 | 1,682848 |
| QMR-300 General | 50.442.044 | 2,9999 | 0/12 | 0/12 | 0/16 | 39/63 | 34/40 | 30 | 2,278580 |
| QMR-275 General | 46.238.373 | 2,7499 | 0/12 | 0/12 | 0/16 | 42/63 | 32/40 | 27 | 3,584754 |
| QMR-275 LaTeX | 46.238.270 | 2,7499 | 0/12 | 0/12 | 0/16 | 41/63 | 12/40 | 11 | 5,047401 |

El autor advierte que TITAN y CHIMERA son proxies heurísticos nativos, que SCRIBE mide comprobaciones literales (no corrección semántica, matemática o ejecutable) y que la perplejidad y la fidelidad numérica compuesta no equivalen a inteligencia retenida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto publicado ocupa 50,4 MB, por lo que la residencia en GPU es mínima; el autor documenta ejecución híbrida con trabajo en host y KV cache INT8.
- GPU recomendadas: la campaña se ejecutó en una RTX 4070 Laptop con backend Vulkan; cualquier GPU consumer con soporte Vulkan debería ser suficiente. Para reproducción de campañas completas se recomienda reservar 6 GiB de RAM libre y ejecutar con diez workers secuencialmente.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos unos pocos cientos de MB de VRAM para los pesos, más el espacio del KV cache INT8 para 2048 tokens.
- Opciones de despliegue: exclusivamente el runtime nativo Q-Core (versión 0.11.0 o superior con las correcciones de admisión de Wave II), distribuido vía GitHub Releases. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma agregada; el autor indica que los informes individuales contienen TTFT, tasas de decodificación y extremo a extremo, pero no se publican cifras resumidas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| SmolLM2-135M-Instruct-QMF (QMR-300 General) | 135 M | 2048 | `.qmf` nativo | Apache-2.0 (derivados) / MIT (software) | Hugging Face + GitHub Releases |
| HuggingFaceTB/SmolLM2-135M-Instruct (original) | 135 M | 2048 | Safetensors | Apache-2.0 | Hugging Face, Transformers, llama.cpp |
| SmolLM2-360M-Instruct | 360 M | 2048 | Safetensors, GGUF | Apache-2.0 | Hugging Face, amplio ecosistema |
| Qwen2.5-0.5B-Instruct | 500 M | 32.768 | Safetensors, GGUF | Apache-2.0 | Hugging Face, amplio ecosistema |

La comparación relevante es frente al propio modelo base: el QMF reduce el tamaño de 269 MB a 50 MB (factor ~5,3) a costa de degradar el ratio de perplejidad nativa a 2,28 y multiplicar los bucles de generación (de 5 a 30) y los casos con tope alcanzado (de 7/40 a 34/40). Frente a alternativas del mismo tamaño en formatos estándar, el QMF pierde interoperabilidad y calidad sin una ventaja clara de despliegue, dado que el modelo base de 135 M ya cabe holgadamente en cualquier GPU consumer.

## Limitaciones y advertencias

- El autor declara explícitamente que estas representaciones son "fixtures de investigación experimental" y que no establecen un asistente de programación fiable ni inteligencia general preservada.
- Degradación severa de calidad: 0/16 tareas SCRIBE, 0/12 en TITAN y CHIMERA, 34/40 casos con tope alcanzado y 30 bucles en la variante QMR-300 General.
- Riesgo elevado de repetición y de generación truncada; los informes crudos exponen fallos catastróficos nativos que el autor pide no ocultar.
- La calibración con solo 196 tokens (general) y 58 tokens (LaTeX) confunde cualquier afirmación de especialización; el propio autor lo advierte.
- La perplejidad y la fidelidad numérica no son medidas de inteligencia retenida.
- Formato no estándar: no cargable por Transformers, llama.cpp, vLLM, Ollama ni TGI; requiere runtime Q-Core y verificación de SHA-256 antes de cargar.
- La versión 0.11.0 del runtime puede rechazar metadatos inofensivos de SmolLM2; se debe consultar las notas de release en lugar de eliminar características del modelo en silencio.
- No se ha establecido equivalencia de reconstrucción determinista del build nativo.
- Idiomas soportados no declarados; el modelo base está orientado al inglés.
- Sesgos conocidos: no documentados específicamente en la model card; hereda los del modelo base SmolLM2, no evaluados aquí.
- Uso comercial: la licencia Apache-2.0 cubre los derivados del modelo fuente, pero el software QML y los fixtures originales tienen licencia MIT separada; verificar ambos antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/SmolLM2-135M-Instruct-QMF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Revisión fijada del modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f77366fa6b3b4b768ec3050bf629380bac
- Repositorio del runtime Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Releases del runtime (distribución nativa): https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases
