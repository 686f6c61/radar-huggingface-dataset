# sync-strata/Melc-v2-M

## Resumen

Melc-v2-M es una requantizacion de los pesos expertos de Qwen4-35B-A3B en formato FITQ v2.0.0 (2,25 bits por peso), publicada por sync-strata para ejecutar el modelo en una sola GPU de consumo. No es un modelo nuevo: reempaqueta los pesos del modelo original de Qwen (arquitectura MoE, 35.000 millones de parametros totales y 3.000 millones activos, segun el sufijo A3B del identificador) en un payload de 9,87 GB (9,19 GiB) para reducir el requisito de memoria.

La relevancia del pack es de infraestructura mas que de capacidad: permite cargar un MoE de 35B en GPUs con 16-24 GB de RAM/VRAM siempre que se use el motor Sync-Strata v0.3.0 o posterior, un fork de Strata. El pack no funciona en llama.cpp ni en Strata upstream, y depende de un paquete compartido adicional (sync-strata/Melc-v2-shared) con la tabla PLE y el mmproj BF16.

La licencia es Apache 2.0, heredada del modelo base Qwen4-35B-A3B y de los componentes auxiliares de unsloth. El repositorio se publico el 29 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (requantizada con codec FITQ v2.0.0) |
| Parametros totales | 35B (segun el identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el sufijo A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ v2.0.0 a 2,25 bpw, s_row FP32, A8 con tamano de bloque 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack binario propietario de Sync-Strata: `dense.bin`, `experts.v3.bin`, `expert-profile.bin`, mas metadatos JSON/TXT (no es GGUF ni safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. El pack Melc-v2-M no altera ni reentrena esa arquitectura; solo sustituye los pesos de los expertos enrutados por una representacion cuantizada FITQ v2.0.0 de 2,25 bits por peso con rotacion Hadamard (metadatos en `hadamard.txt`), escala por fila (`s_row`) en FP32 y cuantizacion A8 en bloques de 128 elementos. Los pesos densos se sirven aparte en `dense.bin` (809.652.736 bytes) y los expertos enrutados en `experts.v3.bin` (9.059.696.640 bytes).

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones de decodificacion. El pack incorpora un perfil de uso de expertos por defecto (`expert-profile.bin`) y una tabla de anchos de bit por experto (`experts_k.txt`), lo que sugiere enrutado asimetrico con precision variable entre expertos, aunque el autor no detalla el mecanismo en la model card. Tampoco se indica si se aplico calibracion con datos especificos ni que conjunto se uso para generar las escalas.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base; no se documentan capacidades adicionales en la model card del pack.
- Capacidades de razonamiento, codigo y matematicas: no documentadas en la informacion disponible (dependen de Qwen4-35B-A3B, cuya ficha no se incluye).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas aparece vacio en el repo).
- Modo de pensamiento o etiquetas think: no disponible.
- Vision: el pack remite a un mmproj BF16 en sync-strata/Melc-v2-shared, lo que indica que la modalidad visual puede habilitarse con ese componente compartido; el autor no detalla el uso.
- Ejecucion en una sola GPU de consumo con 16-24 GB de RAM mediante Sync-Strata v0.3.0 o superior.

## Casos de uso

- Despliegue de un MoE de 35B en un PC con una RTX 3090, 4080 o 4090 de 24 GB: el pack comprime los expertos a 2,25 bpw y el payload total queda en 9,87 GB, de modo que cabe en VRAM unica junto con la cache KV si la longitud de contexto no es excesiva.
- Prototipado de inferencia local en estaciones de trabajo con 16 GB de RAM y GPU de 16 GB: el autor recomienda explicitamente 16-24 GB de RAM, lo que sitúa el caso de uso en hardware de consumo y no en servidores de datacenter.
- Evaluacion del codec FITQ v2.0.0 frente a cuantizaciones GGUF equivalentes: util para investigadores que comparan perdida de calidad a 2,25 bpw (Q4_K_M queda por encima de 4 bpw en GGUF, por lo que la comparacion a igual bit por peso no es directa).
- Experimentos de cuantizacion asimetrica por experto: el pack incluye `experts_k.txt` con anchos de bit por experto y `expert-profile.bin`, lo que permite analizar la distribucion de precision y su correlacion con el uso real de cada experto.
- Integracion en pipelines de sincronizacion de modelos: el nombre y el ecosistema (sync-strata, paquete compartido Melc-v2-shared reutilizable entre variantes S/M/L/XL) apuntan a un flujo donde se descarga una vez el paquete compartido y se intercambian packs de distinto tamano.
- Reproducibilidad y verificacion de integridad: `SHA256SUMS.txt` y `MANIFEST.json` permiten auditar el payload antes de cargarlo en produccion, algo util en entornos con controles de cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Tampoco se documentan cifras de perplejidad, perdida de calidad frente al modelo base en BF16 ni metricas de throughput y latencia.

## Requisitos de hardware

- VRAM/RAM recomendada: 16-24 GB de RAM segun el autor; el payload en disco es de 9,87 GB (9,19 GiB) y hay que sumar la cache KV y el paquete compartido Melc-v2-shared.
- GPU consideradas: cualquier GPU de consumo con 16-24 GB de memoria, como RTX 4080, 4090, 3090 o superiores; no se documentan requisitos especificos para A100, H100 o similares.
- Cabe en GPU de consumo: si, segun la recomendacion explicita del autor de 16-24 GB.
- Motores de despliegue: exclusivamente Sync-Strata v0.3.0 o posterior (fork de Strata). No carga en llama.cpp ni en Strata upstream, y no es un GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| sync-strata/Melc-v2-M | 35B totales / 3B activos (base Qwen4-35B-A3B) | no disponible | FITQ v2.0.0, 2,25 bpw | Apache 2.0 | Sync-Strata v0.3.0+ |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | nativo BF16 | Apache 2.0 | vLLM, TGI, transformers |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | llama.cpp, Ollama, LM Studio |
| Otras variantes Melc-v2 (S/L/XL) | no disponible | no disponible | FITQ v2.0.0 | Apache 2.0 | Sync-Strata v0.3.0+ |

La ventaja diferencial de Melc-v2-M frente a las alternativas GGUF es el espacio en disco y memoria (2,25 bpw frente a los 4-5 bpw habituales de GGUF); su desventaja es la dependencia de un motor concreto y de un paquete compartido, mas la ausencia de datos sobre perdida de calidad.

## Limitaciones y advertencias

- No es un modelo independiente: es un pack cuantizado. Cualquier limitacion del modelo base Qwen4-35B-A3B se traslada, y ademas se anade la perdida de calidad propia de una cuantizacion a 2,25 bpw.
- Compatibilidad restringida: solo funciona con Sync-Strata v0.3.0 o superior; no carga en llama.cpp, Ollama, vLLM, TGI ni Strata upstream.
- Dependencia obligatoria de sync-strata/Melc-v2-shared; sin ese paquete el modelo no puede cargarse.
- Calidad a 2,25 bpw: no se han publicado medidas de perplejidad ni benchmarks que cuantifiquen la degradacion respecto al BF16, algo especialmente relevante en tareas sensibles a precision como codigo y matematicas.
- Sesgos y alucinaciones: no documentados para el modelo base en la informacion proporcionada.
- Idiomas: el campo de idiomas del repositorio esta vacio, por lo que no hay garantia formal sobre el soporte multilingue de esta cuantizacion.
- Contexto: no se especifica en el pack; cargas largas pueden agotar los 16-24 GB recomendados al crecer la cache KV.
- Soporte de la comunidad: 0 descargas y 0 likes en el momento de la consulta, autor con un unico repositorio de pack conocido y motor fork vinculado a un repositorio personal, lo que supone un riesgo de mantenimiento a medio plazo.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar las licencias del modelo base y del mmproj compartido de unsloth (ambas Apache 2.0 segun la model card) y revisar `LICENSE` por si hubiera avisos adicionales.
- El autor describe el pack como orientado a inferencia en una sola GPU de consumo; no hay datos sobre rendimiento en entornos de servidor ni sobre escalado batch.

## Enlaces

- [Hugging Face: sync-strata/Melc-v2-M](https://huggingface.co/sync-strata/Melc-v2-M)
- [Paquete compartido: sync-strata/Melc-v2-shared](https://huggingface.co/sync-strata/Melc-v2-shared)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [GGUF de referencia: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Motor: Sync-Strata](https://github.com/hiruhiru2005/sync-strata)
- [Motor original: Strata](https://github.com/Niko1221/Strata)
