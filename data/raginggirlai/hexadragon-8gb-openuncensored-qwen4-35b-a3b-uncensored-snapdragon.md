# RagingGirlAI/HexaDragon-8GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon

## Resumen

HexaDragon-8GB es una version cuantizada del modelo OpenUncensored-Qwen4-35B-A3B-Uncensored, publicada por RagingGirlAI sobre el repositorio OpenUncensored/Qwen4-35B-A3B-Uncensored. Se trata de un modelo de arquitectura MoE de tipo Qwen4 con cuantizacion propietaria en formato .hd16, disenada para ejecutarse en equipos con procesador Qualcomm Snapdragon X y solo 8 GB de memoria, usando CPU y NPU Hexagon de forma conjunta.

El trabajo de RagingGirlAI se limita a la compresion y al motor de inferencia; los pesos originales y el proyector de vision provienen del modelo base. El repositorio incluye el modelo principal en .hd16, una tabla de n-gramas de 11,5 GB que actua como segunda parte del modelo (se mantiene en SSD), un proyector de vision GGUF y un modelo borrador para decodificacion especulativa.

La relevancia actual radica en que propone llevar un modelo MoE de 35B parametros totales a un portatil ARM64 con 8 GB de RAM, con un motor Rust propio (HexaDragon-8GB v1.1) que combina CPU y NPU bajo Linux ARM64. Al ser un modelo abliterated y sin filtros de seguridad, su uso en produccion exige controles propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tags `qwen4_moe`, `moe`), con MTP para decodificacion especulativa |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | No disponible de forma explicita; el sufijo A3B sugiere 3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | hd16 (formato propietario, no GGUF), IQ4_NL (tabla de n-gramas), Q8_0 (proyector de vision), borrador de 1.0 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | .hd16 (principal), GGUF (n-gram table, proyector de vision y draft model) dentro del repo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base OpenUncensored/Qwen4-35B-A3B-Uncensored, un transformer de mezcla de expertos de la familia Qwen4 con atencion dispersa por expertos enrutados. No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en el modelo base; su procedencia indica que es un modelo abliterated (sin rechazo) y no filtrado.

Sobre esa base, RagingGirlAI aplica una receta de cuantizacion generada mediante un proceso de auto-mejora recursiva (RSI, recursive self-improvement) etiquetada como RSI8-52. Segun la model card, la receta se heredo del modelo hermano Qwen4-35B-A3B Chiseled y no se ejecuto RSI independiente, porque tecnicamente ambos derivan del mismo modelo base. Los pesos cuantizados se generaron a partir del original de 8 bits, mientras que la tabla de n-gramas y el proyector de vision se toman directamente del modelo base. Ademas, el repo incluye un modelo borrador de 0,4 GB pensado para decodificacion especulativa dentro del motor HexaDragon.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento multimodal entrada imagen-texto, gracias al proyector de vision mmproj-Qwen4-35B-A3B-Q8_0.gguf (pipeline `image-text-to-text`).
- Arquitectura MoE con parametros activos reducidos, pensada para inferencia en dispositivos de poca memoria.
- Decodificacion especulativa mediante modelo borrador MTP incluido en el repositorio.
- Ejecucion on-device en Snapdragon X bajo Linux ARM64, con uso combinado de CPU y NPU Hexagon.
- Modelo abliterated sin clausulas de rechazo (sin filtros de seguridad).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; solo ingles.

## Casos de uso

- Asistencia de codigo en portatiles Snapdragon X con 8 GB de RAM: el motor HexaDragon-8GB v1.1 permite ejecutar un MoE de 35B con solo ~8 GB de memoria, suficiente para un asistente local vinculado a un agente tipo OpenCode o Claude Code sin conexion.
- Procesamiento de imagenes con notas de texto en el dispositivo: el proyector de vision Q8_0 (0,6 GB) permite analizar capturas, diagramas o fotos a nivel local sin enviar datos a la nube.
- Desarrollo de prototipos y experimentacion con cuantizacion extrema: la receta RSI8-52 y la tabla de n-gramas en SSD ofrecen un caso de estudio reproducible de compresion de MoE para ingenieros que investigan despliegue en el borde.
- Generacion de texto sin restricciones de contenido en entornos de investigacion internos: al ser un modelo abliterated, sirve para estudiar el comportamiento de modelos sin guardarrailes bajo aislamiento de red.
- Inferencia off-line en entornos industriales ARM64: equipos con Snapdragon X, Linux ARM64 y sin GPU discreta pueden ejecutar generacion de texto e imagen-texto localmente.
- Integracion en pipelines de agentes autonomos con decodificacion especulativa: el modelo borrador MTP acelera la generacion y encaja en flujos con multiples turnos donde la latencia por token importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que las mediciones completas se realizaron sobre el modelo hermano Qwen4-35B-A3B Chiseled, pero no se aportan cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: optimizado para 8 GB de memoria en equipos Snapdragon X; dispone de versiones de 16 GB y 32 GB en el perfil del autor.
- GPU objetivo: no es una GPU discreta; requiere CPU ARM64 + NPU Hexagon de Qualcomm Snapdragon X.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; el formato .hd16 no lo lee llama.cpp y el motor HexaDragon solo esta compilado para Linux ARM64 Snapdragon X.
- Almacenamiento: 26,1 GB en total del repo; la tabla de n-gramas (11,5 GB) debe permanecer en SSD y no en RAM, y solo ~10 % de los expertos enrutados se carga simultaneamente en memoria.
- Despliegue: motor HexaDragon-8GB v1.1 incluido en `engine-omarchy-v1` del repo (Rust, con fuente), ejecutado bajo Omarchy/Linux. Se recomienda como alternativa el motor ToRc (https://github.com/Rendeverance/ToRc). No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| HexaDragon-8GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon | 20,48 mM (metadatos); nombre indica 35B-A3B | No disponible | .hd16 + GGUF auxiliares | Apache 2.0 | Solo Snapdragon X Linux ARM64 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B totales / 3B activos por nombre | No disponible | Original del autor | No disponible en la informacion | Requiere mucha mas memoria |
| HexaDragon-16GB / HexaDragon-32GB (mismo autor) | Mismo modelo base | No disponible | .hd16 | Apache 2.0 | Variantes para 16 GB y 32 GB |
| HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon | Mismo modelo base | No disponible | .hd16 | Apache 2.0 | Version con RSI propio y mediciones completas |

## Limitaciones y advertencias

- Modelo abliterated y sin filtros de seguridad: puede producir respuestas incorrectas, ofensivas o daninas; no apto para uso con usuarios finales sin moderacion adicional.
- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- El formato .hd16 es propietario y no es compatible con llama.cpp, Ollama, vLLM, TGI ni con GPU NVIDIA o AMD; requiere el motor HexaDragon o el motor ToRc.
- El motor incluido solo esta compilado y probado bajo Linux ARM64 en Snapdragon X; la model card pide explicitamente ayuda para portarlo a Windows.
- La tabla de n-gramas (11,5 GB) debe permanecer en SSD y, si no se mantiene unida al modelo, el rendimiento puede degradarse o el modelo puede no cargar correctamente.
- Solo ~10 % de los expertos enrutados reside en RAM a la vez, lo que puede añadir latencia dependiente del subsistema de almacenamiento.
- La cuantizacion extrema (hd16, ~1 bit en el borrador) implica perdida de calidad frente al modelo base; no se publican mediciones de fidelidad en esta ficha.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.
- Uso comercial permitido por la licencia Apache 2.0, con obligaciones de atribucion que figuran en el fichero NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Web del autor del modelo base: https://openuncensored.com
- Variante con RSI y mediciones completas: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Version para 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon
- Repositorio del motor ToRc: https://github.com/Rendeverance/ToRc
- Distribucion Linux recomendada: https://omarchy.org
- Licencia Apache 2.0 en el repo: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/blob/main/LICENSE
- Fichero NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/blob/main/NOTICE
