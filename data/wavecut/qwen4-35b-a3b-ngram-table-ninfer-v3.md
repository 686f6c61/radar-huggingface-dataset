# WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3

## Resumen

`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3` es un artefacto auxiliar, no un modelo completo: contiene las tablas n-gram del embedding por capa (PLE) de Qwen4-35B-A3B, empaquetadas en formato v3 para NInfer-all, el fork de NInfer mantenido por iamwavecut. Cualquier conversión a NInfer de Qwen4-35B-A3B publicada sin su tabla lee las filas desde uno de estos ficheros, de modo que el repositorio resuelve una dependencia obligatoria del motor de inferencia.

El modelo subyacente, Qwen4-35B-A3B, es un MoE de 35.000 millones de parámetros totales y 3.000 millones activos (según la nomenclatura A3B del identificador) al que se le ha añadido una tabla de embeddings por capa que el motor consulta en tiempo de inferencia. Este repositorio no incluye los pesos del modelo: solo las tablas, en tres formatos de fila (BF16, Q8_0 e IQ4_NL), y se apoya en los GGUF ya convertidos de `unsloth/Qwen4-35B-A3B-GGUF` y `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`.

Su relevancia es operativa: con 248.995 descargas y un tamaño de repositorio de 74,2 GB, es la pieza que permite ejecutar las cuantizaciones de Qwen4-35B-A3B en NInfer-all. Solo funciona con ese fork; el NInfer upstream no lo soporta. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla n-gram de embeddings por capa (PLE) para un transformer MoE (Qwen4-35B-A3B); el artefacto no contiene pesos del modelo |
| Parametros totales | 35B (modelo base, según nomenclatura Qwen4-35B-A3B); parametros de la tabla: no disponible |
| Parametros activos | 3B (modelo base, según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (38,15 GiB), Q8_0 (20,27 GiB), IQ4_NL (10,73 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefactos NInfer v3); tabla n-gram en BF16/Q8_0/IQ4_NL |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino una tabla de n-gram correspondiente al embedding por capa (PLE) de Qwen4-35B-A3B, almacenada en formato de filas con tres precisiones alternativas. El motor lee 16 filas por token desde disco con `--ngram-residency disk` (valor por defecto) y nunca carga la tabla en memoria de GPU; la tabla solo ocupa espacio en disco y caché de página. Con 38,15 GiB de RAM libres puede usarse `--ngram-residency ram`, que carga la tabla completa antes de aceptar peticiones y elimina la espera de disco en el primer prompt.

El autor no documenta datos de entrenamiento ni proceso de ajuste, porque no hay entrenamiento: las filas BF16 son las originales del modelo base copiadas bit a bit. Las versiones Q8_0 e IQ4_NL son cuantizaciones de esas filas. Los autores de los modelos GSQ-RCO advierten en una discusión del repositorio `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` que Q8_0 puede degradar la salida y desaconsejan por completo las tablas de 4 bits.

## Capacidades

- Suministro de la tabla n-gram del embedding por capa (PLE) necesaria para ejecutar Qwen4-35B-A3B en NInfer-all.
- Compatibilidad con los artefactos NInfer-all de Qwen4-35B-A3B publicados por WaveCut: QUASAR IQ2_S, GSQ-RCO (Q3_K, Q4_K_S, IQ2_S, IQ3_XXS, IQ3_S), NVFP4, NVFP4 Abliterated, Uncensored DealignAI Q4_K_M, Q8_0, UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, MACaQ-R 3bit y Swift (IQ3_XXS, IQ4_XS).
- Selección de precisión de la tabla según el espacio en disco disponible, con recomendación explícita de BF16.
- Carga opcional de la tabla completa en RAM para eliminar la latencia de disco en el primer prompt.
- Capacidades propias del modelo base (generación de texto, razonamiento, código): no disponibles en esta ficha, ya que el artefacto no las documenta.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en NInfer-all: el caso principal es aportar la tabla n-gram que el motor exige; sin ella, las conversiones de Qwen4-35B-A3B a NInfer no arrancan o no producen resultados fieles.
- Ejecución en máquinas con poca VRAM: con `--ngram-residency disk`, la tabla no consume memoria de GPU, de forma que el límite de VRAM lo marca solo el modelo cuantizado, no la tabla.
- Servidores con RAM abundante y requisitos de latencia: con `--ngram-residency ram` y la tabla BF16 (38,15 GiB) se evita la lectura de disco en el primer prompt, útil en entornos de servicio con peticiones intermitentes.
- Reproducción fiel de resultados de referencia: usar la tabla BF16 permite obtener las filas originales bit a bit, necesario al validar cuantizaciones GSQ-RCO o al comparar contra el modelo sin cuantizar.
- Entornos efímeros o contenedores con cuota de disco ajustada: la tabla Q8_0 (20,27 GiB) reduce a la mitad el espacio necesario cuando BF16 no cabe, asumiendo la advertencia de degradación del autor.
- Investigación sobre cuantización de embeddings por capa: las tres variantes permiten medir el impacto de Q8_0 e IQ4_NL frente a BF16 en la misma arquitectura de motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Espacio en disco para la tabla: 38,15 GiB (BF16, recomendado), 20,27 GiB (Q8_0) o 10,73 GiB (IQ4_NL). El repositorio completo ocupa 74,2 GB.
- RAM: 38,15 GiB adicionales si se usa `--ngram-residency ram`; con el modo por defecto (`--ngram-residency disk`), la tabla no se carga en memoria, solo en caché de página.
- VRAM: el artefacto no ocupa VRAM de forma permanente; la VRAM depende exclusivamente del GGUF de Qwen4-35B-A3B que se ejecute (no disponible en esta ficha).
- GPU: no disponible en la información proporcionada. El autor distribuye imágenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9` (esta última para Pascal y Volta).
- Opciones de despliegue: NInfer-all (fork de iamwavecut; el NInfer upstream no lo soporta), mediante binario de sus GitHub Releases o las imágenes Docker citadas. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano de tabla | Uso recomendado |
|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3 (este) | Tabla n-gram PLE en BF16, Q8_0 e IQ4_NL | 38,15 / 20,27 / 10,73 GiB | BF16 en todos los modelos, salvo los que el autor asocia a Q8_0 o IQ4_NL |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all | Pesos cuantizados del modelo | No aplica (nombra la tabla BF16) | Requiere esta tabla en BF16 |
| WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all | Pesos cuantizados del modelo | No aplica (nombra la tabla Q8_0) | Requiere esta tabla en Q8_0 |
| NInfer upstream | Motor sin soporte de artefactos NInfer-all v3 | No disponible | No compatible |

No se dispone de datos de rendimiento para comparar cuantitativamente con otras alternativas de despliegue.

## Limitaciones y advertencias

- El artefacto no funciona con NInfer upstream: solo con NInfer-all (`master` de iamwavecut/ninfer-all).
- Solo sirve para Qwen4-35B-A3B en sus variantes NInfer-all; no es un modelo utilizable de forma autónoma.
- La tabla Q8_0 puede degradar la salida según los autores de los modelos GSQ-RCO, que desaconsejan el uso de tablas de 4 bits en cualquier circunstancia.
- IQ4_NL no debe usarse nunca con los modelos GSQ-RCO y, con el resto, solo si Q8_0 tampoco cabe en disco.
- Las tablas están vinculadas a artefactos concretos: cada modelo de la lista del autor nombra una tabla específica, y usar otra puede afectar a la fidelidad de la salida.
- El modo en disco introduce lecturas de 16 filas por token desde el almacenamiento del sistema, con latencia dependiente del dispositivo.
- Licencia Apache 2.0 declarada para el artefacto; las condiciones de los modelos base (unsloth, ISTA-DASLab y el propio Qwen4-35B-A3B) no se detallan en la información disponible.
- Sesgos, riesgo de alucinación y cobertura idiomática: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentación de NInfer-all sobre Qwen4-35B-A3B y las tablas n-gram: https://iamwavecut.github.io/ninfer-all/docs/qwen4-35b-a3b.html#the-n-gram-tables
- NInfer (upstream): https://github.com/Neroued/ninfer
- Modelo base GGUF (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base GGUF (ISTA-DASLab, GSQ-RCO): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Discusión sobre degradación con tablas Q8_0: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/14
