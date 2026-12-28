# zenlm/zen5-mini-gguf

## Resumen

Zen 5 Mini · GGUF es un listado de especificacion y documentacion publicado por Zen LM (proyecto conjunto de Hanzo AI, Inc., San Francisco, y Zoo Labs Foundation) dentro de su coleccion Zen 5 de modelos compactos de razonamiento. El repositorio se presenta bajo licencia Apache-2.0 y etiquetado como GGUF, pero **no contiene pesos descargables**: la model card indica explicitamente que la revision actual no incluye pesos `.gguf` y que estos no se publicaran hasta completar la alineacion canonica en BF16 de 16 bits y obtener un recibo independiente `hanzo-gate` con 12/12 PASS. El archivo `NOTICE` identifica **MiniMax-M2.5** como referencia upstream de esta especificacion.

El modelo resuelve, por tanto, una funcion de documentacion y trazabilidad de la linea Zen 5, no de inferencia inmediata. Su relevancia practica ahora mismo es limitada: cualquiera que quiera ejecutar un modelo de la familia Zen 5 debe recurrir a la variante publicada con pesos vivos, Zen 5 Nano 9B (`zenlm/zen5`, cuantizacion MLX 4-bit, 9,39 GB, con recibos de evaluacion verificados), o a otras generaciones de la linea (Zen 6, Zen 7). El repositorio ocupa 138,3 GB en Hugging Face y registra 318 descargas y 0 likes en el momento de redactar esta ficha.

Al no existir pesos, la arquitectura, el tamano de parametros y la longitud de contexto de este listado no se detallan en la informacion disponible mas alla de la referencia a MiniMax-M2.5 y de la descripcion de la linea Zen 5 como "9B Nano hybrid GDN + MoE specs".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en el repositorio (referencia upstream: MiniMax-M2.5; la linea Zen 5 se describe como hybrid GDN + MoE en la documentacion del autor) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF indicado en la etiqueta del repositorio; sin pesos publicados. No se especifican tipos concretos de cuantizacion |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (atribuciones upstream en `NOTICE`) |
| Formato de pesos | GGUF (planificado; actualmente 0 B de pesos descargables) |

## Arquitectura y entrenamiento

La model card de este listado no aporta detalles propios sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de postentrenamiento (RLHF o DPO). La unica informacion tecnica vinculante es que la especificacion se referencia contra **MiniMax-M2.5** como upstream y que la linea Zen 5 se describe en el catalogo del autor como "9B Nano hybrid GDN + MoE specs", es decir, una combinacion hibrida de capas Gated DeltaNet (atencion lineal) y mezcla de expertos.

El criterio de publicacion anunciado exige dos condiciones: alineacion canonica en BF16 de 16 bits y una verificacion independiente `hanzo-gate` con resultado 12/12 PASS, junto con un recibo "Blind SEI". Hasta que se cumplan, no hay artefactos ejecutables en este repositorio. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, modos de pensamiento, etc.) en la informacion proporcionada.

## Capacidades

- No hay capacidades verificables, porque no existen pesos descargables en esta revision; cualquier afirmacion al respecto seria una extrapolacion no respaldada.
- Segun el catalogo de la linea Zen 5, la generacion se orienta a razonamiento compacto y a una variante "Nano" de 9B, pero este listado concreto no documenta capacidades operativas.
- No se documenta soporte de tool calling, function calling, uso de agentes, modo "thinking" ni capacidades multilingues para esta especificacion.
- No se documenta ninguna capacidad multimodal (vision, audio).
- La funcionalidad actual del repositorio es documental: indice de la linea Zen 1-8, enlaces a colecciones y estado de cumplimiento de la puerta de calidad.

## Casos de uso

- **Verificacion de procedencia de un modelo:** un ingeniero de plataforma puede consultar este repositorio antes de integrar una variante Zen 5 en un pipeline y confirmar que no hay pesos publicados y que la publicacion depende de un recibo `hanzo-gate` 12/12 PASS, evitando descargar 138,3 GB sin obtener artefactos utilizables.
- **Auditoria de licencias y atribuciones:** el `NOTICE` documenta MiniMax-M2.5 como referencia upstream; un equipo legal o de compliance puede usar ese rastro para revisar obligaciones de atribucion en una cadena Apache-2.0.
- **Seleccion de una alternativa ejecutable:** dado que este listado no es ejecutable, el repositorio sirve como punto de entrada para redirigir a Zen 5 Nano 9B (`zenlm/zen5`, MLX 4-bit, 9,39 GB) con recibos de evaluacion verificados, o a Zen 6 / Zen 7 segun requisitos de tamano.
- **Seguimiento de la puerta de calidad como referencia interna:** equipos que publican modelos propios pueden adoptar el esquema anunciado (alineacion BF16 + verificacion independiente + recibo SEI) como plantilla de control de versiones de pesos.
- **Trazabilidad de linaje en investigacion:** el repositorio mantiene una tabla completa de la linea Zen 1-8 con repositorios y colecciones asociados, util para construir grafos de dependencia entre generaciones de modelos.
- **Punto de control antes de despliegues en produccion:** en un entorno con politicas de aprobacion de artefactos, este listado actua como registro de "no apto para despliegue", evitando que un pipeline de CI descargue un modelo sin pesos validados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos, por lo que no existen mediciones de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion asociadas a esta especificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no haber pesos publicados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con la informacion actual; el repositorio ocupa 138,3 GB en Hugging Face, un tamano de almacenamiento que no indica el tamano de un modelo descargable concreto.
- Opciones de despliegue: no aplicables mientras no existan `.gguf` validados; para alternativas vivas de la misma familia, la documentacion del autor menciona MLX 4-bit para Zen 5 Nano 9B y GGUF `PTQ1_0` (GGML type 143, 1,75 bpw) para Zen 7 Mini 35B-A3B, con un componente `PLE-Q4_0.gguf` en RAM del host.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 5 Mini · GGUF (este listado) | No disponible | No disponible | Sin pesos (0 B) | Apache-2.0 | Solo documentacion |
| Zen 5 Nano 9B (`zenlm/zen5`) | 9B (Nano) | No disponible | Pesos MLX 4-bit, 9,39 GB, SEI v1.0 25,51 | Apache-2.0 | Descargable |
| Zen 7 Mini 35B-A3B GGUF | 35B-A3B (MoE) | No disponible | GGUF `PTQ1_0` 1,75 bpw, 10,35 GB core | Apache-2.0 | Descargable |
| Zen 6 Mini (`zenlm/zen6-gguf`) | 27B denso en la linea Zen 6 | No disponible | GGUF | Apache-2.0 | Descargable |

La comparativa se limita a la propia familia Zen porque la informacion proporcionada no incluye modelos de terceros con los que contrastar parametros y rendimiento. El dato diferenciador de este listado frente al resto es precisamente la ausencia de pesos.

## Limitaciones y advertencias

- **No es un modelo ejecutable:** la revision actual contiene 0 B de pesos `.gguf`; no puede cargarse en llama.cpp, Ollama, vLLM ni en ningun runtime compatible con GGUF.
- **Riesgo de consumo inutil de almacenamiento:** el repositorio ocupa 138,3 GB; una descarga automatizada en un pipeline de CI/CD consumiria ese espacio sin aportar un modelo funcional.
- **Referencia upstream incompleta:** MiniMax-M2.5 se cita como referencia en `NOTICE`, sin detallar condiciones de uso asociadas ni el alcance de la derivacion.
- **Sin datos de idioma, contexto ni sesgo:** no hay informacion sobre idiomas soportados, ventana de contexto, sesgos conocidos ni tasas de alucinacion.
- **Sin benchmarks ni recibos:** no existe recibo `hanzo-gate` ni evaluacion publicada para esta especificacion, por lo que no puede acreditarse calidad de inferencia.
- **Licencia Apache-2.0 sin restricciones comerciales explicitas**, pero las atribuciones del upstream deben revisarse en el archivo `NOTICE` antes de un uso comercial derivado.
- **Estado cambiante:** el autor indica que los pesos se publicaran tras completar la alineacion BF16 y la verificacion independiente, de modo que la ficha debe revalidarse si el repositorio se actualiza.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen5-mini-gguf
- Zen LM: https://zenlm.io
- Modelos: https://zenlm.io/models
- Documentacion: https://docs.hanzo.ai/docs/models/zen
- Investigacion: https://zenlm.io/research
- Blog: https://zenlm.io/blog
- Papers: https://papers.hanzo.ai
- Coleccion Zen 5: https://huggingface.co/collections/zenlm/zen-5-compact-reasoning-with-nano
- Zen 5 Nano 9B: https://huggingface.co/zenlm/zen5
- Zen 6 GGUF: https://huggingface.co/zenlm/zen6-gguf
- Zen 7 Mini 35B-A3B GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- HIP-0311 / HIP-0300: https://hips.hanzo.ai
- Zen 8 (vista previa privada): https://zenlm.io/zen8
