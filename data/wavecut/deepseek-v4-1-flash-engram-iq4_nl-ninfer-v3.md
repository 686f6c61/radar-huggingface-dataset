# WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3 es un artefacto de tabla Engram, no un modelo de lenguaje completo. Lo publica WaveCut dentro del ecosistema NInfer, un motor de inferencia alternativo a llama.cpp mantenido en el repositorio iamwavecut/ninfer-all. El fichero empaqueta las dos tablas Engram del modelo DeepSeek-V4.1-Flash-1017 de ISTA-DASLab en un formato propietario (`.ninfer`) que el motor NInfer consume mediante el flag `--ngram-table`.

El contenido son 768.022.850 filas de 256 valores cada una (196,6B parametros efectivos repartidos en dos bloques Engram, los bloques 1 y 14), que codifican n-gramas de orden 2, 3 y 4 hasheados por cabeza. Cada bloque direcciona 24 filas por token. Las filas son bloques IQ4_NL de ISTA-DASLab copiados byte a byte, con un perfil de filas calientes de 345 MB para la modalidad de residencia en RAM.

Es relevante porque sin esta tabla cualquier conversion NInfer de DeepSeek-V4.1-Flash-1017 publicada sin ella no puede resolver sus filas Engram, y el motor rechaza tablas cuyo SHA-256 no coincida con el digest que declara el modelo. El fichero ocupa 110.940.717.396 bytes (103,32 GiB) y solo lo leen builds de la rama `master` de ninfer-all desde el commit 42376e907.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Engram (n-gramas hasheados) para modelo DeepSeek-V4.1-Flash-1017; no es un transformer en si |
| Parametros totales | 196,6B parametros en la tabla Engram (768.022.850 filas x 256 valores) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica a la tabla; el modelo consumidor se ejecuta con `--max-context 32768` en el ejemplo de la model card |
| Tipos de cuantizacion | IQ4_NL (bloques de 144 bytes por fila) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propietario NInfer v3); origen GGUF IQ4_NL |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una conversion de formato. Las filas provienen del fichero `DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf` publicado por ISTA-DASLab, copiadas byte a byte sin recuantizar. La conversion se ejecuto en 3 minutos y 29 segundos sobre 24 nucleos de un Threadripper 3960X usando la herramienta `tools.convert` del repositorio ninfer-all con la receta `deepseek_v41_gguf`.

Tecnicamente, la tabla Engram materializa n-gramas de orden 2, 3 y 4 que terminan en una posicion dada, hasheados por cabeza de atencion. Cada uno de los dos bloques Engram (1 y 14) direcciona 24 filas por token, lo que suma 48 filas (6,9 KB) por token en cada pasada. El fichero incluye un componente `engram` con metadatos de bloques, conteo de filas, formato y SHA-256 de las filas (`36ee7d378c25f61acf794b78a404eb4946b5233531f37f1024033bbd5f6b41a5`); el motor rechaza cualquier tabla cuyo digest no coincida. Adicionalmente incluye un perfil de filas calientes (`engram-broad-v1.hot`, 345 MB) generado con `ninfer-ngram-profile` para la modalidad `--ngram-residency ram-hot`.

## Capacidades

- Proporcionar las filas Engram que el motor NInfer necesita para ejecutar DeepSeek-V4.1-Flash-1017 con su componente de n-gramas activo.
- Servir de tabla compartida para todas las conversiones GSQ-RCO del modelo (IQ1_M, Coder IQ2_XXS, etc.): el fichero es identico entre builds.
- Modo de residencia en disco por defecto: el motor lee solo las filas direccionadas por cada pasada (48 por token, 6,9 KB) a traves de la cache de paginas del sistema operativo con lecturas posicionadas.
- Modo `ram-hot`: mantiene en memoria un perfil de 345 MB con las filas mas frecuentes para reducir latencia de E/S.
- Verificacion de integridad criptografica: el modelo declara el digest de la tabla que necesita y NInfer rechaza tablas distintas.
- No aporta por si misma generacion de texto, razonamiento, codigo, vision ni tool calling: esas capacidades residen en el modelo base que consume la tabla.

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash-1017 con NInfer: descargar este fichero junto a una conversion GSQ-RCO del modelo (por ejemplo IQ1_M) y arrancar `ninfer-serve` con `--ngram-table` apuntando a la tabla; sin ella el motor no puede resolver las filas Engram.
- Inferencia en servidores con poca RAM: con la residencia en disco por defecto, el motor no carga los 103 GiB de tabla, sino que lee 6,9 KB por token desde el fichero, lo que permite ejecutar el modelo en maquinas cuyo presupuesto de memoria no admite la tabla completa.
- Reduccion de latencia en produccion: activar `--ngram-residency ram-hot` para mantener en RAM el perfil de 345 MB con las filas mas solicitadas y evitar lecturas posicionadas en el caso comun.
- Replicacion de artefactos: verificar el SHA-256 de las filas y el digest del componente `engram` para auditar que una conversion NInfer concreta usa exactamente la tabla publicada por ISTA-DASLab.
- Conversiones propias: usar el comando documentado (`python -m tools.convert --recipe deepseek_v41_gguf --components engram`) como referencia para generar tablas compatibles a partir del GGUF original.
- Investigacion sobre n-gramas aumentados: analizar el impacto de los n-gramas de orden 2 a 4 hasheados por cabeza en la calidad de generacion del modelo base, comparando ejecuciones con y sin `--ngram-table`.
- Pipeline de CI de modelos: integrar la comprobacion de digest en el proceso de empaquetado para detectar tablas corruptas o desalineadas antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta tiempos de conversion (3 min 29 s en 24 nucleos de Threadripper 3960X) y volumenes de E/S (48 filas, 6,9 KB por token y pasada), no metricas de calidad ni de throughput de inferencia.

## Requisitos de hardware

- Espacio en disco: 103,32 GiB para el fichero `.ninfer` completo; se recomienda almacenamiento local (NVMe) para el modo de residencia en disco por defecto, dado el acceso posicional por token.
- VRAM: no aplica a la tabla en si; la VRAM la determina el modelo base DeepSeek-V4.1-Flash-1017 que la consume, no disponible en la informacion proporcionada.
- RAM: minimo 345 MB adicionales si se usa `--ngram-residency ram-hot`; sin ese modo, la tabla no se carga en memoria y basta con la cache de paginas del sistema operativo.
- CPU: la conversion se valido en un Threadripper 3960X de 24 nucleos; no se documentan requisitos minimos de CPU para servir.
- GPU: no disponible en la informacion proporcionada; el motor se invoca con `--expert-residency host` en el ejemplo, lo que sugiere offload de expertos a memoria del sistema.
- Opciones de despliegue: exclusivamente NInfer (rama `master` de iamwavecut/ninfer-all desde el commit 42376e907). Los builds estandar de NInfer no pueden leer este fichero, y llama.cpp, vLLM, TGI u Ollama no lo soportan.
- Latencia y throughput: no disponibles; dependen del modelo base y del modo de residencia elegido.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada artefactos equivalentes de tabla Engram para otros modelos, ni conversiones comparables en formato NInfer v3 de otros autores.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo NInfer compatible (por ejemplo `WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3`) el fichero no sirve para generar texto.
- Compatibilidad muy restringida: solo lo leen builds de la rama `master` de ninfer-all desde el commit 42376e907; los builds estandar de NInfer fallan al leerlo.
- Dependencia estricta de digest: si el modelo declara un SHA-256 de tabla distinto, NInfer rechaza el fichero aunque el contenido sea equivalente.
- Requisito de disco elevado: 103,32 GiB, lo que excluye muchos entornos de desarrollo y obliga a planificar almacenamiento.
- Dependencia de E/S: el modo por defecto hace lecturas posicionadas por token; en almacenamiento lento (HDD, red) la latencia puede degradarse de forma significativa.
- Licencia MIT en el artefacto, pero el uso comercial del modelo base DeepSeek-V4.1-Flash-1017 y de las filas originales de ISTA-DASLab debe verificarse en sus respectivas fichas; la model card no aclara la cadena completa de licencias.
- Proyecto con financiacion precaria: el autor solicita patrocinadores para costear las GPU de NInfer-all, lo que implica riesgo de continuidad del mantenimiento.
- Sin datos de calidad ni de sesgos: al no incluir benchmarks ni evaluaciones, no es posible valorar el efecto de los n-gramas en la salida del modelo.
- Idiomas soportados no declarados: la ficha no especifica cobertura linguistica de la tabla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- Modelo base (GGUF de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Conversion IQ1_M companera: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Conversion Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit minimo del motor: https://github.com/iamwavecut/ninfer-all/commit/42376e907b16192999c085d4224a2219ac0438bf
- Commit del perfil de filas calientes: https://github.com/iamwavecut/ninfer-all/commit/c0321db023ee1d4ded4afbeaf7404327aadfe640
- Contacto del autor para patrocinio: https://selit.ski/#contact
