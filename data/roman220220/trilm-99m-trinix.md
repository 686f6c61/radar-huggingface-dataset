# roman220220/trilm-99m-trinix

## Resumen

TriLM 99M for trinix es una conversión del modelo TriLM 99M de Spectra Suite a un formato ternario balanceado (trytes de 9 trits) pensado para ejecutarse en trinix, un sistema operativo tipo Unix para un ordenador ternario balanceado emulado. El autor del repositorio es roman220220 y la conversión se distribuye bajo licencia Apache 2.0, la misma que el modelo base.

El modelo mantiene los pesos ternarios de las capas lineales empaquetados a 27 trits por palabra de máquina, mientras que los embeddings, la capa de salida y las normas se redondean a enteros ternarios pequeños, de modo que toda la inferencia se realiza con aritmética entera. El artefacto publicado es un único fichero de 138.753.298 bytes (44.288.517 trytes) que contiene el modelo TLM1 junto con su tokenizador.

Su relevancia es experimental: no es un modelo utilizable con PyTorch, MLX ni llama.cpp, sino una prueba de concepto de inferencia ternaria balanceada sobre hardware emulado. Con 99 millones de parámetros y sin datos publicados de idiomas ni de benchmarks, su interés es fundamentalmente didáctico y de investigación en cuantización extrema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (TriLM), con pesos ternarios balanceados en capas lineales; detalles de capas y cabezas no disponibles |
| Parametros totales | 99M (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternario balanceado (trits -1, 0, +1); pesos lineales empaquetados a 27 trits por palabra; embeddings, LM head y normas redondeados a enteros ternarios pequeños |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario TLM1 (fichero `trilm99m.tlm.tb`, vista en bytes de trytes); no compatible con safetensors, GGUF ni PyTorch |

## Arquitectura y entrenamiento

El modelo base es TriLM 99M de Spectra Suite, un transformer de 99 millones de parámetros con pesos ternarios balanceados. Esta conversión no reentrena el modelo: repaqueta los pesos ternarios de las capas lineales a 27 trits por palabra de máquina, redondea embeddings, capa de salida y normas a enteros ternarios pequeños, y añade tablas de exponencial y de rotación (rotary) para poder ejecutar la inferencia con aritmética entera exclusivamente.

El fichero `trilm99m.tlm.tb` es la vista en bytes del modelo tal como lo almacena trinix: tres trytes por palabra de 27 trits, con el trit de menor peso primero. Cada tryte (9 trits) se escribe como su punto de código UTF-8, o, para un tryte negativo −v, como la codificación de 4 bytes de U+10000+v. Dentro de trinix, `wget --tbytes` decodifica la descarga de vuelta a trytes. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Inferencia con aritmética entera pura sobre pesos ternarios balanceados.
- Tokenizador incluido en el propio fichero TLM1.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en cuantización ternaria: el modelo sirve para estudiar cómo se comporta un transformer de 99M con pesos exclusivamente ternarios balanceados y aritmética entera, sin dependencias de frameworks de punto flotante.
- Desarrollo y depuración de trinix: permite probar de extremo a extremo el sistema operativo ternario emulado, incluyendo la descarga con `wget --tbytes` y la ejecución del programa TriLM.
- Docencia sobre representación numérica: el formato de trytes (9 trits por tryte, 27 trits por palabra) y la codificación UTF-8 de trytes negativos son un caso práctico para explicar sistemas numéricos no binarios.
- Emulación de hardware ternario: útil para validar emuladores de ordenadores ternarios balanceados con una carga de trabajo real de inferencia.
- Experimentos de compresión extrema: con 138,7 MB para 99M de parámetros, sirve como referencia para comparar el coste de almacenamiento de formatos ternarios frente a cuantizaciones de 4 y 8 bits.
- Pruebas de reproducibilidad: el SHA-256 publicado del fichero permite verificar la integridad de la descarga en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual, ya que el modelo no se ejecuta con PyTorch, MLX ni llama.cpp; el fichero ocupa 138.753.298 bytes (unos 0,3 GB en disco).
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en el emulador ternario de trinix, no en GPU convencionales.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente trinix (programa TriLM con descarga integrada del modelo); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roman220220/trilm-99m-trinix | 99M | No disponible | TLM1 (trytes ternarios) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| SpectraSuite/TriLM_99M_Unpacked | 99M | No disponible | Checkpoint original (no especificado) | Apache 2.0 | Hugging Face |
| Modelos transformer de ~100M en punto flotante (p. ej. GPT-2 small, 124M) | ~100M | 1024 tokens (GPT-2) | safetensors, GGUF | MIT (GPT-2) | Amplia, con soporte en llama.cpp y PyTorch |

La comparativa con modelos de punto flotante de tamaño similar es solo orientativa: este modelo no puede ejecutarse en los mismos runtimes y no hay datos de rendimiento publicados para comparar calidad.

## Limitaciones y advertencias

- El fichero no es utilizable con PyTorch, MLX ni llama.cpp; para esos entornos debe usarse el checkpoint original.
- Los pesos son una versión modificada del modelo base (repaquetado ternario, redondeo de embeddings, LM head y normas, tablas de exp y rotary añadidas), por lo que las salidas difieren ligeramente del original.
- No hay información sobre idiomas soportados, longitud de contexto ni datos de entrenamiento.
- No hay benchmarks publicados; se desconoce la calidad de generación.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de un modelo de 99M con cuantización extrema, la calidad esperable es limitada.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara el repositorio "as is", sin garantía, y no se responsabiliza de los resultados ni de daños derivados del uso.
- El repositorio tiene 0 descargas y 0 likes, sin señales de mantenimiento ni comunidad.
- El modelo está orientado a un sistema operativo emulado; su uso en producción convencional no está soportado.

## Enlaces

- Hugging Face: https://huggingface.co/roman220220/trilm-99m-trinix
- Modelo base: https://huggingface.co/SpectraSuite/TriLM_99M_Unpacked
- Organización Spectra Suite: https://huggingface.co/SpectraSuite
