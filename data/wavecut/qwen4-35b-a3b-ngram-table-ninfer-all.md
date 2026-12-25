# WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all

## Resumen

Qwen4-35B-A3B-ngram-table-NInfer.all es un artefacto auxiliar publicado por el usuario WaveCut dentro del ecosistema NInfer (rama NInfer-all). No es un modelo de lenguaje en si mismo, sino la tabla n-gram de los embeddings por capa (PLE, *per-layer embedding*) del modelo Qwen4-35B-A3B, empaquetada en formato GGUF y distribuida en tres variantes de precision: BF16 (38,15 GiB), Q8_0 (20,27 GiB) e IQ4_NL (10,73 GiB). Cualquier conversion NInfer de Qwen4-35B-A3B que se publique sin su tabla debe leer las filas desde uno de estos ficheros.

El artefacto esta pensado unicamente para NInfer-all, el fork de NInfer mantenido por iamwavecut; la version upstream de NInfer no lo soporta. El motor lee 16 filas por token directamente del fichero en disco (modo `disk`, por defecto) o puede cargar la tabla completa en RAM si se dispone de 38,15 GiB libres. Esta orientado a despliegues de Qwen4-35B-A3B cuantizados (QUASAR, GSQ-RCO, NVFP4, Q8_0, etc.) gestionados por WaveCut, ya que los autores de los modelos GSQ-RCO cuantizaron contra la tabla BF16 y advierten de que las tablas de menor precision pueden degradar la salida.

La licencia es Apache 2.0, el repositorio ocupa 74,2 GB en total y el modelo base cuantizado del que derivan los pesos es ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, con relacion `quantized`. A fecha de actualizacion acumula 248.995 descargas y 8 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla n-gram de embeddings por capa (PLE) de Qwen4-35B-A3B, formato GGUF para NInfer v3 |
| Parametros totales | No disponible (el modelo base es Qwen4-35B-A3B; el fichero no contiene pesos del LLM) |
| Parametros activos | No disponible (modelo base MoE: 35B totales, 3B activos segun la nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (38,15 GiB), Q8_0 (20,27 GiB), IQ4_NL (10,73 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefactos NInfer v3) |
| Tamano del repositorio | 74,2 GB |
| Libreria | ninfer (NInfer-all) |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF, ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino los datos de soporte de la arquitectura Qwen4-35B-A3B: la tabla n-gram de sus embeddings por capa (PLE). La tabla se suministra en tres formatos de fila (BF16, Q8_0 e IQ4_NL), que el motor NInfer lee a razon de 16 filas por token en tiempo de inferencia. La version BF16 conserva las filas originales bit a bit; Q8_0 e IQ4_NL son compresiones que solo se recomiendan cuando el espacio en disco es insuficiente.

No hay datos de entrenamiento propios: los valores de la tabla provienen del modelo base Qwen4-35B-A3B. Los autores de los modelos GSQ-RCO cuantizaron sus pesos contra la tabla BF16 y advierten en su discusion de Hugging Face que Q8_0 puede degradar la calidad de la salida y que no recomiendan tablas de 4 bits bajo ninguna circunstancia. El workflow soportado es NInfer-all (rama `master` de iamwavecut/ninfer-all), con imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta).

## Capacidades

- Suministro de la tabla n-gram PLE necesaria para ejecutar Qwen4-35B-A3B en NInfer-all sin que el motor tenga que construirla a partir de los pesos.
- Compatibilidad con multiples artefactos derivados de Qwen4-35B-A3B: QUASAR IQ2_S, GSQ-RCO (Q3_K, Q4_K_S, IQ2_S, IQ3_XXS, IQ3_S), NVFP4, Uncensored DealignAI, Q8_0, UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, MACaQ-R 3bit, Swift IQ3_XXS, Swift IQ4_XS, entre otros.
- Dos modos de residencia: `--ngram-residency disk` (por defecto, lectura bajo demanda de 16 filas por token) y `--ngram-residency ram` (carga completa previa de la tabla).
- No aplica generacion de texto, razonamiento, codigo, vision ni tool calling: esas capacidades residen en el modelo base Qwen4-35B-A3B, no en el fichero de tabla.
- No hay soporte de agentes, thinking mode ni capacidades multilingues propias del artefacto.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en NInfer-all con un artefacto cuantizado (QUASAR IQ2_S, GSQ-RCO Q4_K_S, NVFP4, etc.): se copia la tabla BF16 en el directorio del modelo y NInfer-all la lee durante la generacion sin cargarla en VRAM.
- Optimizacion de memoria en GPU: con residencia en disco, la tabla no consume VRAM y el modelo Qwen4-35B-A3B cuantizado cabe en GPUs de consumo con el presupuesto completo reservado a los pesos del LLM.
- Servidores con 38 GiB de RAM disponibles: la opcion `--ngram-residency ram` carga la tabla antes de aceptar peticiones, evitando la espera del primer prompt.
- Entornos con disco muy limitado: la variante Q8_0 reduce la tabla a 20,27 GiB, asumiendo una posible degradacion de calidad segun la advertencia de ISTA-DASLab.
- Reproduccion bit a bit de resultados con modelos GSQ-RCO: la variante BF16 garantiza que las filas coinciden exactamente con las usadas durante la cuantizacion, algo importante para evaluaciones comparativas reproducibles.
- Despliegue en contenedor: con las imagenes `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal/Volta), se puede montar el fichero de tabla como volumen de solo lectura y servir peticiones en un nodo con GPU Ampere o superior.
- Ahorro de ancho de banda en replicas locales: reutilizar una unica tabla BF16 compartida mediante un volumen de red (NFS, Ceph) para varios nodos que sirven variantes cuantizadas de Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: la tabla no consume VRAM en modo `disk`; en modo `ram` requiere 38,15 GiB de RAM del sistema (no de GPU). El presupuesto de VRAM viene determinado por el modelo base cuantizado (Qwen4-35B-A3B en QUASAR IQ2_S, GSQ-RCO Q4_K_S, NVFP4, Q8_0, etc.), cuyos requisitos exactos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible de forma directa; la imagen Docker CUDA 13.4 apunta a GPU modernas (Ampere/Hopper/Blackwell) y CUDA 12.9 a Pascal y Volta.
- Almacenamiento: BF16 38,15 GiB, Q8_0 20,27 GiB, IQ4_NL 10,73 GiB. Es el factor limitante principal, no la VRAM.
- Despliegue: NInfer-all (obligatorio); upstream NInfer no soporta el artefacto. vLLM, llama.cpp, Ollama y TGI no estan soportados por este formato.
- Latencia y throughput estimados: no disponible; la tabla se lee a 16 filas por token en modo disco, lo que introduce I/O dependiente del almacenamiento.
- Escalado: en modo `ram`, el primer prompt no espera a disco; en modo `disk`, la primera generacion sufre latencias de lectura hasta que la pagina queda en *page cache*.

## Comparativa con modelos similares

Comparativa de formatos de la tabla n-gram de Qwen4-35B-A3B:

| Variante | Tamano | Uso recomendado | Caveat |
|---|---:|---|---|
| BF16 | 38,15 GiB | Recomendado en todos los casos; filas identicas a las originales | Requiere 38,15 GiB en disco o RAM |
| Q8_0 | 20,27 GiB | Solo cuando el espacio en disco es critico | ISTA-DASLab advierte posible degradacion de la salida |
| IQ4_NL | 10,73 GiB | Solo si Q8_0 tampoco cabe | Nunca con modelos GSQ-RCO; desaconsejado en general |

No se dispone de modelos comparables alternativos publicados en la informacion proporcionada. Existe una tabla complementaria por cada artefacto cuantizado del mismo autor (ver lista de modelos enlazados en la seccion de enlaces), pero todos dependen de esta misma tabla, por lo que no constituyen una alternativa tecnica distinta.

## Limitaciones y advertencias

- Solo funciona con NInfer-all (fork de iamwavecut). La version upstream de NInfer no soporta el artefacto.
- No es un modelo generativo autonomo: requiere un modelo base Qwen4-35B-A3B cuantizado compatible y el motor NInfer-all.
- Los autores de los modelos GSQ-RCO advierten de que la tabla Q8_0 puede degradar la salida y desaconsejan las tablas de 4 bits en cualquier caso; IQ4_NL no debe usarse nunca con modelos GSQ-RCO.
- El tamano del repositorio (74,2 GB) es elevado para un artefacto auxiliar, ya que agrupa las tres variantes; conviene descargar solo la variante necesaria.
- El modo `disk` introduce latencia dependiente del almacenamiento en la primera generacion; sobre medios lentos (HDD, NFS lento) puede afectar al throughput.
- No se dispone de informacion sobre sesgos, alucinaciones o comportamiento multilingue del modelo base en esta ficha; dichos atributos pertenecen al modelo Qwen4-35B-A3B y a su cuantizacion concreta.
- Licencia Apache 2.0 aplicable al artefacto; el uso comercial del modelo base cuantizado puede estar sujeto a las licencias de los repositorios de origen (ISTA-DASLab y unsloth), que no se detallan aqui.
- No se han publicado benchmarks especificos del artefacto; las evaluaciones de calidad deben hacerse sobre el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all
- Modelo base GGUF (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base GGUF (ISTA-DASLab GSQ-RCO): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Discusion de ISTA-DASLab sobre la cuantizacion de la tabla: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/14
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentacion de Qwen4-35B-A3B en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/qwen4-35b-a3b.html#the-n-gram-tables
- Artefactos NInfer-all relacionados:
  - QUASAR IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
  - GSQ-RCO Q3_K: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q3_K-NInfer-all
  - GSQ-RCO Q4_K_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all
  - GSQ-RCO IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
  - GSQ-RCO IQ3_XXS Uncensored: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all
  - GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
  - NVFP4: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all
  - NVFP4 Abliterated: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all
  - Uncensored DealignAI Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all
  - Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all
  - UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all
  - UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
  - UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all
  - MACaQ-R 3bit: https://huggingface.co/WaveCut/Qwen4-35B-A3B-MACaQ-R-3bit-NInfer-all
  - Swift IQ3_XXS: https://huggingface.co/WaveCut/Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all
  - Swift IQ4_XS: https://huggingface.co/WaveCut/Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all
