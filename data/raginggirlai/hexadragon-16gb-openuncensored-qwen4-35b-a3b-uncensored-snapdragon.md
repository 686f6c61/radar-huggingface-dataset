# RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon

## Resumen
HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon es una cuantizacion GGUF de un modelo Qwen4-35B-A3B en version "abliterated" y sin censura, publicada por RagingGirlAI para ejecutarse en equipos con 16 GB de memoria, con atencion especial a portatiles Snapdragon X (ARM64, Linux). Se deriva de `OpenUncensored/Qwen4-35B-A3B-Uncensored` y se distribuye en dos ficheros GGUF: los pesos principales (IQ2_S, 11,6 GB) y una tabla n-gram que debe permanecer en el SSD (11,5 GB), mas un proyector visual mmproj de 0,6 GB para entrada de imagen y texto.
El modelo base es un Mixture-of-Experts con 35B de parametros totales nominales y A3B (unos 3B activos por token segun la nomenclatura), pero los metadatos del Hub informan de 55.518.065.792 parametros en los pesos completos, probablemente por la inclusion de componentes adicionales (tabla n-gram, proyector visual). La cuantizacion IQ2_S aplicada sobre un MoE permite comprimir hasta un rango de memoria apto para inferencia en CPU/NPU de dispositivos tipo Snapdragon con 16 GB de RAM.
Es relevante porque combina tres elementos poco habituales: un MoE grande en cuantizacion extrema (2 bits aprox.), un pipeline multimodal `image-text-to-text` que funciona en hardware ARM de consumo y una receta de cuantizacion automatizada ("recursive self-improvement") documentada por el autor. El propio autor advierte de que el modelo no tiene salvaguardas y de que no debe usarse en produccion con su motor experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con proyector de vision; base Qwen4 con etiquetado `qwen4_moe` |
| Parametros totales | 35B nominales (nomenclatura Qwen4-35B-A3B); 55.518.065.792 segun metadatos de pesos completos del Hub |
| Parametros activos | ~3B (A3B) segun la nomenclatura del modelo base; no disponible dato exacto del autor |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de lanzamiento con `-c 32768`); contexto maximo nativo del base no disponible |
| Tipos de cuantizacion | IQ2_S (pesos), Q8_0 (proyector visual mmproj), draft model de 2.0 bits (.hd16) |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards: modelo principal + tabla n-gram); mmproj GGUF para vision; `.hd16` para el draft model |
| Pipeline | image-text-to-text (multimodal imagen + texto) |
| Motor recomendado | llama.cpp b13489 o superior; motores propios HexaDragon-16GB (`engine-omarchy-v1`, `engine-omarchy-v2`) |
| Plataformas objetivo | Snapdragon X (16 GB), Linux ARM64 (Omarchy); port a Windows pendiente (`engine-windows` vacio) |
| Tamano total del repo | 24,0 GB |
| Descargas / likes | 1.460 descargas, 1 like (a fecha de los datos) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion GGUF de `OpenUncensored/Qwen4-35B-A3B-Uncensored`, un Mixture-of-Experts de la familia Qwen4 con 35B de parametros totales y un subconjunto activo del orden de 3B por token (nomenclatura A3B). El autor no documenta cambios estructurales respecto al base, solo la cuantizacion a IQ2_S mediante una receta automatizada (RSI, "recursive self-improvement") generada por un agente de IA que construye, mide y refina iterativamente cuantizaciones; la receta concreta aplicada es `RSI16-486`, heredada del modelo hermano `HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon`. El autor indica explicitamente que esta cuantizacion no tiene un proceso de RSI propio, solo la receta heredada, y que las mediciones completas se realizaron sobre el modelo Chiseled.
El empaquetado incluye tres componentes adicionales a los pesos: una tabla n-gram de 11,5 GB (segundo shard GGUF) que se carga por mapeo en SSD con `--lazy-mode on`; un proyector visual `mmproj-Qwen4-35B-A3B-Q8_0.gguf` de 0,6 GB para tareas de imagen y texto; y un draft model de 0,2 GB (`mtp-HexaDragon-Qwen4-35B-A3B-Chiseled-2.0-bits.hd16`) para decodificacion especulativa en el motor propio HexaDragon. No se han publicado detalles en la informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO del base; el modelo ademas se distribuye en variante "abliterated" y "uncensored", lo que implica la retirada de salvaguardas de alineamiento sin que se documente el metodo concreto aplicado.

## Capacidades
- Generacion de texto en ingles para conversacion multiturno, redaccion y analisis, sobre un MoE de 35B totales.
- Capacidades multimodales de entrada (pipeline `image-text-to-text`): el proyector mmproj de 0,6 GB permite pasar imagenes junto al texto.
- Razonamiento y resolucion de problemas de forma similar al modelo base Qwen4-35B-A3B, sin cuantificar en la informacion disponible cifras de calidad.
- Generacion de codigo y matematica no verificadas con benchmarks propios por el autor en esta publicacion.
- Modo "uncensored/abliterated": respuesta sin rechazo previo ante contenidos sensibles, lo que afecta a la utilidad en dominios creativos o de investigacion y a las salvaguardas de produccion.
- Ejecucion sobre CPU y NPU de Snapdragon X con el motor HexaDragon-16GB (`engine-omarchy-v2` lee los GGUF; `engine-omarchy-v1` usa un formato propio y un build distinto, `RSI16-335` de Chiseled).
- Decodificacion especulativa mediante draft model de 0,2 GB en el motor propio.
- Carga eficiente en memoria: 3,1 GB fijos de RAM medidos en Linux, con el resto del shard principal cargado segun memoria disponible y la tabla n-gram permaneciendo en SSD.
- Llamadas a funciones y soporte para agentes: no documentado en la informacion disponible para esta variante.
- Idiomas distintos del ingles: no documentados (`language: en`).

## Casos de uso
- Asistentes de codigo local en portatiles Snapdragon X: el modelo se instala como backend de un agente de programacion (OpenCode, Claude Code, Codex) via llama-server o el motor HexaDragon, aprovechando el MoE de 35B totales con solo ~3B activos para mantener latencias razonables en CPU/NPU y sin enviar codigo a la nube.
- Analisis multimodal en dispositivo: con el mmproj de 0,6 GB se pueden pasar capturas de pantalla, diagramas o fotos junto a consultas de texto; util en estaciones de trabajo ARM sin GPU dedicada y con requisitos estrictos de privacidad.
- Investigacion sobre cuantizacion extrema de MoE: la receta `RSI16-486` y la tabla n-gram permiten estudiar el impacto de IQ2_S frente a FP16 en modelo grande con MoE y su comportamiento con carga perezosa desde SSD.
- Prototipado creativo sin restricciones: el caracter "uncensored/abliterated" encaja en laboratorios de generacion literaria, periodismo de datos o investigacion sobre sesgos donde los rechazos del modelo estandar bloquean el analisis.
- Inferencia offline en entornos aislados: 16 GB de RAM en Linux ARM64 son suficientes para levantar llama-server con `-c 32768`, util en unidades sin red o con politicas de confidencialidad estrictas.
- Validacion de motores propios (HexaDragon): compare las versiones `engine-omarchy-v1` y `engine-omarchy-v2` en terminos de throughput, uso de NPU y precarga del draft model, como base para portar el motor a Windows.
- Experimentos de decodificacion especulativa: el draft model de 0,2 GB y la receta MTP permiten medir aceleracion en tareas de generacion continua sobre ARM64.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que las mediciones completas se hicieron sobre el modelo hermano `HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon` y que sobre esta variante solo se hicieron comprobaciones breves, pero no se aportan cifras concretas (MMLU, HumanEval, GSM8K u otras). Tampoco se proporcionan datos de tokens por segundo ni latencias.

## Requisitos de hardware
- Memoria: 3,1 GB de RAM fijos medidos en Linux; el shard principal de 11,6 GB se carga en RAM en la medida en que exista espacio y el resto se lee desde SSD.
- La tabla n-gram (11,5 GB) debe permanecer en SSD, no en RAM; usar `--lazy-mode on`.
- Dispositivo objetivo: portatil Snapdragon X con 16 GB de memoria (ARM64, Linux/Omarchy). Para 32 GB existe la variante `HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon`; para 8 GB, variante separada en la cuenta del autor.
- GPU recomendadas: no aplica en el diseno objetivo (CPU + NPU de Snapdragon); no se documentan requisitos de GPU dedicada ni resultados en A100/H100/RTX 4090.
- Cabe en GPU de consumo: no documentado; el formato GGUF es compatible con llama.cpp y podria ejecutarse en GPU si la memoria de video lo permite, pero el tamano (24 GB de repo) excede tarjetas consumer tipicas de 16-24 GB con contexto largo.
- Despliegue: llama.cpp b13489 o superior (`llama-server`), motores propios HexaDragon-16GB (`engine-omarchy-v2` lee GGUF; `engine-omarchy-v1` usa formato propio con `RSI16-335` de Chiseled), y ToRc (recomendado por el autor como motor "user-friendly", `https://github.com/Rendeverance/ToRc`).
- Windows: `engine-windows` aun vacio; el autor busca colaborador con Rust para portarlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon | 35B MoE (A3B), 55,5B en pesos completos | 32.768 (ejemplo de uso) | Si (mmproj entrada imagen) | Apache 2.0 | Snapdragon X 16 GB, Linux ARM64 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B MoE (A3B) | no disponible | no disponible | Apache 2.0 (heredada) | GPUs estandar (no cuantizado) |
| HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon (hermano) | 35B MoE (A3B) | no disponible | no disponible | Apache 2.0 | Snapdragon X 16 GB |
| HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon | 35B MoE (A3B) | no disponible | no disponible | Apache 2.0 | Snapdragon X 32 GB |

No se han proporcionado en la informacion disponible datos de benchmarks que permitan comparar rendimiento cuantitativo entre estas variantes. Existen versiones equivalentes para 8 GB y 32 GB en la cuenta del autor, pero no se detallan sus metricas.

## Limitaciones y advertencias
- Modelo "abliterated" y "uncensored": sin salvaguardas. El propio autor advierte de que las respuestas pueden ser erroneas, ofensivas o daninas, por lo que no es apto para uso en produccion con usuarios finales sin capas de moderacion.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado solo en ingles, los sesgos anglosajones se amplifican por el desalineamiento.
- Riesgo de alucinacion: elevado por el efecto combinado de cuantizacion a 2 bits (IQ2_S) sobre un MoE y la retirada de alineamiento, con riesgo de degradacion adicional en tareas facticas.
- Cuantizacion muy agresiva: IQ2_S puede deteriorar calidad en razonamiento, codigo y matematica respecto al base en BF16/FP16; no hay mediciones publicadas sobre esta variante.
- Idioma: solo ingles (`language: en`); no hay garantia de calidad en castellano.
- Contexto: el autor usa `-c 32768` en el ejemplo, pero no confirma la longitud nativa maxima del modelo base; con carga perezosa desde SSD, la latencia puede degradarse.
- Opera solo sobre Linux ARM64 en Snapdragon X (Omarchy); el motor para Windows esta vacio y el autor lo desaconseja como "no recomendado para produccion".
- Dependencia del motor: las mediciones de rendimiento se hicieron con el motor propio HexaDragon, no con llama.cpp estandar; integracion en vLLM/TGI/Ollama no documentada.
- Carga desde SSD obligatoria: la tabla n-gram de 11,5 GB debe quedar fuera de RAM; el SSD es un cuello de botella y el repositorio ocupa 24,0 GB en disco.
- Licencia Apache 2.0 con condiciones: el autor indica que las creditos estan en `NOTICE`; verificar cumplimiento en redistribuciones.
- Falta de benchmarks publicados: cualquier decision en produccion debe basarse en evaluacion propia; no se aportan MMLU, HumanEval ni GSM8K.

## Enlaces
- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Organizacion del autor: https://huggingface.co/RagingGirlAI
- Modelo hermano Chiseled: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Variante 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon
- Motor ToRc (recomendado por el autor): https://github.com/Rendeverance/ToRc
- Motor HexaDragon v2 (lee GGUF): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/tree/main/engine-omarchy-v2
- Motor HexaDragon v1 (formato propio): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/tree/main/engine-omarchy-v1
- Motor Windows (vacio): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/tree/main/engine-windows
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/blob/main/LICENSE
- Creditos NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/blob/main/NOTICE
- Web del autor: https://openuncensored.com
- Distribucion Linux Omarchy: https://omarchy.org
- Tabla de discusiones: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/discussions
