# orphytype/Qwen4-35B-A3B-Ora-3.5bpw-kestrel

## Resumen

Qwen4-35B-A3B-Ora-3.5bpw-kestrel es un paquete de pesos cuantizados a 3,5 bits por peso (bpw) del modelo Qwen4-35B-A3B-Ora, un modelo de mezcla de expertos (MoE) de 35 mil millones de parametros totales y 3 mil millones de parametros activos, con capacidades multimodales de imagen y texto. Lo publica el usuario orphytype, que lo reempaqueta a partir de la version GGUF de Ora Computing (oracomputing/Qwen4-35B-A3B-Ora-GGUF), a su vez derivada del modelo base del equipo Qwen. El formato propietario `kestrel` esta disenado para ejecutarse en GPUs Intel Arc de 8 a 16 GB mediante el motor homonimo kestrel, que aprovecha la pila Level Zero y la arquitectura Xe2.

El interes de esta publicacion es la accesibilidad: un modelo MoE de 35B con vision y contexto de 192K tokens comprimido en un paquete de unos 17,77 GiB de pesos mas tablas auxiliares, pensado para hardware de consumo Intel Arc (por ejemplo, una Arc B580 de 12 GB). Incluye un encoder de vision BF16 de 861 MiB y una tabla de decodificacion especulativa basada en MTP (multi-token prediction) embebida en el bloque `blk.40`.

Se trata, por tanto, de un artefacto de inferencia listo para ejecutar, no de un modelo entrenado desde cero: la innovacion esta en la cuantizacion Ora a 3,5 bpw, el motor kestrel y el soporte de decodificacion especulativa MTP sobre hardware Intel. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con encoder de vision; tags indican `mixture-of-experts`, `vision`, `mtp` |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | 192K tokens (indicado en el benchmark del autor) |
| Tipos de cuantizacion | Ora 3,5 bpw; tabla PLE / n-gram en `IQ4_NL`; encoder de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.kestrel` (propietario del motor kestrel), GGUF auxiliar (`IQ4_NL`), `mmproj-*.gguf` para vision |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, al que se anade un encoder de vision de 768x768 que permite la entrada image-text-to-text. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia al modelo base original del equipo Qwen y no se reproduce aqui.

La contribucion tecnica de este repositorio es el reempaquetado: los pesos se cuantizan a 3,5 bpw con el esquema Ora, se separa una tabla PLE / n-gram en `IQ4_NL` (10,73 GiB) y se embebe un cabezal MTP en el bloque `blk.40` (17,77 GiB) para decodificacion especulativa. El motor kestrel (v0.4.0) explota Level Zero sobre GPUs Intel Arc Xe2 y aplica una tecnica de cache KV denominada SealKV-K4V4, lo que permite mantener contexto de 192K en GPUs de 12 GB. El flag `--mtp` activa la prediccion multi-token para acelerar la generacion.

## Capacidades

- Generacion de texto y razonamiento en modo multimodal (image-text-to-text).
- Procesamiento de imagenes mediante el encoder de vision BF16 de 768x768.
- Decodificacion especulativa con MTP (`--mtp`) para reducir latencia por token.
- Ventana de contexto larga de 192K tokens gracias a la cache SealKV-K4V4.
- Soporte de mezcla de expertos con solo 3B parametros activos, lo que reduce el coste computacional por token.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPUs de consumo Intel Arc: el paquete esta dimensionado para 8-16 GB de VRAM, de modo que un usuario con una Arc B580 de 12 GB puede ejecutar un MoE de 35B sin cloud, usando `kestrel serve --mtp`.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o formularios combinando el encoder de vision con la ventana de 192K tokens para documentos largos.
- Procesamiento de contexto largo en un solo equipo: resumenes de codigo, actas o expedientes de decenas de miles de tokens caben en la cache SealKV-K4V4 sin necesidad de truncar.
- Prototipado de asistentes multimodales en entornos con hardware Intel: util para equipos que ya disponen de estaciones Arc y quieren evitar GPUs NVIDIA.
- Evaluacion de tecnicas de cuantizacion agresiva (3,5 bpw): sirve como banco de pruebas para medir la perdida de calidad frente al modelo en BF16 o GGUF de mayor precision.
- Despliegue en edge o estaciones de trabajo sin conexion: el paquete completo (unos 31,5 GB de repo) cabe en disco local y no requiere llamadas a APIs externas, lo que encaja en escenarios de privacidad estricta.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmark (`assets/benchmark.png`) ejecutada en una Intel Arc B580 de 12 GB con Ryzen 5 5600, 32 GB de RAM, SealKV-K4V4, 192K de contexto y flag `--mtp`, pero no se proporcionan los valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8-16 GB segun el autor; el paquete principal son 17,77 GiB de pesos mas 10,73 GiB de tabla PLE / n-gram y 861 MiB de encoder de vision, con gestion de cache SealKV-K4V4 para ajustarse a 12 GB.
- GPU recomendadas: Intel Arc de 8 a 16 GB, con arquitectura Xe2 (el benchmark usa una Arc B580 de 12 GB). No se indica soporte para NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en Intel Arc B580 (12 GB) y modelos equivalentes de la gama; no se garantiza en GPUs de 8 GB sin recortes adicionales.
- Opciones de despliegue: motor kestrel v0.4.0 (unico soportado oficialmente para el formato `.kestrel`); los ficheros GGUF auxiliares son compatibles con el ecosistema GGUF, pero el paquete principal no es un GGUF estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que `--mtp` acelera la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ora-3.5bpw-kestrel | 35B | 3B | 192K | Apache 2.0 | Paquete `.kestrel` para Intel Arc |
| oracomputing/Qwen4-35B-A3B-Ora-GGUF (base) | 35B | 3B | no disponible | Apache 2.0 | GGUF estandar |
| Modelos MoE de ~30-40B de la familia Qwen (genericos) | ~30-40B | variable | variable | variable | GGUF / safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- La cuantizacion a 3,5 bpw es agresiva y puede degradar la calidad frente al modelo en BF16, especialmente en tareas de razonamiento y codigo; no se aportan metricas de perdida.
- El formato `.kestrel` es propietario del motor kestrel: no es portable a llama.cpp, vLLM, Ollama ni TGI sin conversion, y el paquete principal no es un GGUF estandar.
- El soporte de hardware esta limitado a GPUs Intel Arc (Level Zero / Xe2); no hay indicacion de funcionamiento en NVIDIA, AMD ni CPU.
- Los idiomas soportados no estan documentados; no se puede garantizar calidad en castellano ni en otros idiomas distintos del ingles.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base del equipo Qwen conviene verificar las condiciones del modelo original antes de redistribuir.
- El repositorio tiene 313 descargas y 2 likes, lo que sugiere una validacion comunitaria muy limitada; no se recomienda para produccion critica sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orphytype/Qwen4-35B-A3B-Ora-3.5bpw-kestrel
- Modelo base GGUF: https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF
- Motor kestrel (GitHub): https://github.com/orphytype/kestrel
- Releases de kestrel: https://github.com/orphytype/kestrel/releases/latest
