# pastashrimps/Hy4.1-flash-Unbound-MLX-Q8-ENGRAM-DFly2.1

## Resumen

Hy4.1-flash-Unbound-MLX-Q8-ENGRAM-DFly2.1 es una distribucion cuantizada en 8 bits para Apple Silicon del modelo Hy4.1-flash-Unbound-v1.0 de Nokeep Labs, a su vez una edicion "Unbound" del checkpoint base de Tencent Hunyuan (familia Hy4.1-flash). El paquete lo publica el usuario pastashrimps e integra en un unico snapshot el modelo de lenguaje, el codificador de vision SigLIP2, las tablas ENGRAM, el drafter DFly2.1 para decodificacion especulativa, el tokenizer y el procesador. La variante "Unbound" busca reducir negativas de respuesta, a costa de aumentar las respuestas seguras pero potencialmente erroneas.

Arquitectonicamente es un modelo MoE de Hunyuan con aproximadamente 220.000 millones de parametros totales y 11.300 millones activos en el camino de texto; una capa densa y 41 capas dispersas con 512 expertos enrutados por capa (16 seleccionados por token) mas un experto compartido. La configuracion nativa permite hasta 1.048.576 posiciones de contexto, aunque la capacidad real depende de la memoria y del runtime. El snapshot pesa 301,24 GB (280,55 GiB) repartidos en 132 ficheros safetensors y 2.255 tensores indexados, y esta pensado para un Mac de 256 GB de memoria unificada con SSD rapido y offload de ENGRAM.

Su relevancia radica en que muestra como se compone un release MLX a partir de shards cuantizados de terceros (Hygaard) mas los shards de comportamiento de la edicion Unbound, verificados con SHA-256 tensor a tensor. Es una referencia tecnica para quienes despliegan modelos MoE grandes en hardware Apple, no una distribucion de proposito general: el propio autor advierte de que la inferencia y la velocidad de esta build Q8 siguen sin probarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tencent Hunyuan MoE: 1 capa densa + 41 capas dispersas |
| Parametros totales | ~220B (aproximadamente) |
| Parametros activos | 11.3B en texto |
| Longitud de contexto | Hasta 1.048.576 posiciones en configuracion nativa (capacidad real segun memoria y runtime) |
| Tipos de cuantizacion | Q8 affine MLX (grupo 64, escalas y sesgos BF16) en expertos enrutados; resto de parametros en BF16/FP32/INT32 de origen |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors (132 ficheros, 2.255 tensores, 301,24 GB / 280,55 GiB) + assets MLX, tokenizer y processor |
| Explicaciones del moe | 20.992 expertos enrutados; 512 por capa dispersa, 16 por token + experto compartido |
| Tablas ENGRAM | 4 tablas BF16 (bigram y trigram) en capas 1, 11, 21 y 31 (base 0), 63.630.615.936 valores BF16, 118,02 GiB |
| Decodificacion especulativa | Drafter DFly2.1 integrado en BF16 (5 capas de draft, 91 tensores, cabeza de salida compartida) |
| Vision | SigLIP2 con pesos BF16 originales (441 tensores) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Hunyuan (tag `hy_v4_flash`): una capa densa inicial seguida de 41 capas dispersas, cada una con 512 expertos enrutados y un experto compartido, de los que se activan 16 expertos enrutados por token. Sobre el backbone se anaden cuatro tablas ENGRAM de embeddings de n-gramas (bigram y trigram) BF16 en las capas 1, 11, 21 y 31 (indices base 0), que suman 63.630.615.936 valores y 118,02 GiB, y que el author indica como identicas byte a byte a las distribuidas por Tencent. El codificador visual es SigLIP2 con pesos BF16 originales (441 tensores) y el componente especulativo es un drafter DFly2.1 integrado en BF16 con cinco capas de draft y cabeza de salida compartida, que permite MTP con profundidad fija.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Respecto al proceso de construccion de este snapshot: los shards de expertos enrutados del checkpoint BF16 original de Tencent y del de Nokeep eran identicos, lo que permitio reutilizar byte a byte los expertos Q8 de Hygaard sin recuantizar ni reentrenar. En total se combinaron 82 shards Q8 de Hygaard (expertos enrutados) + 4 shards de tablas ENGRAM + 1 de DFly2.1 + 16 de otros tensores sin cambios, mas 29 shards de Nokeep Unbound v1.0 con los cambios de comportamiento. Una comparacion tensor a tensor frente al Q8 de Hygaard identifico 297 tensores BF16 modificados en esos 29 shards: 210 proyecciones de atencion, 58 proyecciones de entrada y salida de los bancos de expertos y 29 proyecciones de expertos compartidos. El autor verifica los 132 digests SHA-256 y los layouts de tensor.

## Capacidades

- Generacion de texto e imagenes combinadas: entrada de texto e imagen, salida de texto (pipeline `image-text-to-text`, codificador SigLIP2).
- Razonamiento con modo explicito: la plantilla de chat acepta `high` para razonamiento y `no_think` para respuestas directas (etiquetas think para el modo con razonamiento).
- Generacion de codigo y matematicas: el autor etiqueta el modelo con `coding` y `reasoning`.
- Tool calling y function calling: soportado segun los tags (`tool-calling`).
- Decodificacion especulativa integrada: DFly2.1 con MTP a profundidad fija (perfil de arranque sugerido: profundidad 4, Lightning MTP).
- Multilingue limitado: solo ingles y chino declarados.
- Variante "Unbound": reduce negativas de respuesta; el propio autor advierte de que puede incrementar las suposiciones confiadas (alucinacion).
- Sin recuento oficial de parametros activos para el componente de vision ni rendimiento verificado de inferencia.

## Casos de uso

- Despliegue local en Mac Studio o Mac Pro de 256 GB: un unico snapshot incluye lenguaje, vision, ENGRAM, drafter y tokenizer, con offload de ENGRAM a SSD activado y expertos enrutados en memoria unificada. Es el escenario objetivo declarado por el autor.
- Asistencia conversacional con razonamiento controlado: la plantilla permite alternar entre `high` y `no_think`, adecuado para alternar entre respuestas directas y cadenas de razonamiento en un mismo servicio para un usuario unico.
- Investigacion sobre calidad de cuantizacion MLX Q8: el reparto por componentes (expertos Q8, atencion en precision original Unbound, ENGRAM BF16 identico a Tencent, DFly2.1 y vision BF16) facilita analisis reproducibles con verificacion SHA-256.
- Evaluacion de decodificacion especulativa con MTP: el modelo integra un drafter DFly2.1 BF16 con cinco capas y profundidad configurable, pensado para medir latencia y throughput con la opcion de profundidad 4.
- Prototipos de vision-lenguaje acotados: el codificador SigLIP2 permite tareas image-text-to-text en local (p. ej. investigacion de VLM o automatizacion de capturas con privacidad de datos), aunque sin benchmarks publicados en este release.
- Pruebas de comportamiento "uncensored": para investigadores que quieran medir la tasa de negativas frente a suposiciones, dado que el checkpoint Unbound esta orientado a reducir rechazos.
- Servido mediante API compatible con OpenAI: el autor publica una peticion compatible OpenAI en la guia de setup, util para prototipos en una maquina local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la inferencia y la velocidad de esta build Q8 siguen sin probarse ("Inference and speed on this Q8 build remain untested").

## Requisitos de hardware

- Objetivo declarado: Mac Apple Silicon con 256 GB de memoria unificada y SSD rapido. Con offload de ENGRAM (118,02 GiB) quedan 162,53 GiB de otros ficheros de pesos, ademas de memoria para calculo, caches y sistema operativo.
- Espacio en disco: mas de 301,25 GB libres para el snapshot, mas espacio para caches. El aviso de descarga recomienda margen adicional.
- GPU NVIDIA/AMD: no disponible la verificacion en esta build (formato MLX para Apple Silicon).
- Consumer GPU: no viable por tamano de pesos y necesidad de offload de ENGRAM a SSD.
- Despliegue: oMLX con soporte integrado de Hy4.1 Flash DFly2.1. Hygaard reporta que oMLX 0.8.9 de serie rechaza nueve parametros de draft incluso con MTP desactivado, por lo que se requiere una build especifica.
- Perfil sugerido por el autor: un modelo, una peticion, Lightning MTP a profundidad fija 4, vision activada y cache KV sin comprimir. Ajustes de generacion por defecto: temperatura 0.9 y top-p 1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pastashrimps/Hy4.1-flash-Unbound-MLX-Q8-ENGRAM-DFly2.1 | ~220B totales / 11,3B activos | 1.048.576 posiciones en config nativa | Sin probar en esta build | tencent-hy-license | Hugging Face, snapshot v1.0.2, 0 descargas al publicarse |
| nokeepai/Hy4.1-flash-Unbound-v1.0 | Mismo backbone ~220B / 11,3B activos | Igual que la base | No disponible | tencent-hy-license | Hugging Face, modelo base |
| Hygaard/Hy4.1-flash-Q8-MLX | Mismo backbone, solo expertos enrutados en Q8 | Igual que la base | No disponible | No disponible en la informacion | Hugging Face, fuente de los shards Q8 |

## Limitaciones y advertencias

- La edicion "Unbound" reduce negativas de respuesta, pero el propio autor advierte de que puede aumentar las suposiciones presentadas con seguridad.
- La conversión a Q8 introduce error de cuantizacion residual frente a BF16 en los expertos enrutados.
- Solo se declaran ingles y chino; el soporte multilingue fuera de esos idiomas no esta verificado.
- Licencia `tencent-hy-license` (other) asociada al modelo base; deben revisarse las condiciones de uso comercial en el LICENSE del repositorio antes de produccion.
- Inferencia y velocidad de esta build Q8 no verificadas; los 0 descargas y 0 likes son coherentes con una publicacion reciente (creada el 2026-12-27).
- Dependencia de una build especifica de oMLX; el runtime estandar reportado rechaza parametros de draft.
- El contexto maximo de 1.048.576 posiciones es la configuracion nativa; la capacidad real depende de la memoria disponible y del runtime, y el autor recomienda empezar con prompts cortos.
- El servido requiere activar el offload de ENGRAM en un Mac de 256 GB; sin ese offload, el consumo de memoria unificada supera ampliamente las configuraciones de Mac habituales.
- Aviso de espacio: mas de 301,25 GB libres solo para el snapshot antes de caches.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pastashrimps/Hy4.1-flash-Unbound-MLX-Q8-ENGRAM-DFly2.1
- Modelo base: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Shards Q8 de expertos enrutados (Hygaard): https://huggingface.co/Hygaard/Hy4.1-flash-Q8-MLX/tree/43f3a933b712a9912284d11b734fa497670718b2
- Guia de ejecucion (oMLX setup): https://huggingface.co/pastashrimps/Hy4.1-flash-Unbound-MLX-Q8-ENGRAM-DFly2.1/blob/v1.0.2/RUNNING.md
- Detalles de construccion: https://huggingface.co/pastashrimps/Hy4.1-flash-Unbound-MLX-Q8-ENGRAM-DFly2.1/blob/v1.0.2/provenance/build.json
- Licencia: https://huggingface.co/pastashrimps/Hy4.1-flash-Unbound-MLX-Q8-ENGRAM-DFly2.1/blob/v1.0.2/LICENSE
- Manifest de checksums: https://huggingface.co/pastashrimps/Hy4.1-flash-Unbound-MLX-Q8-ENGRAM-DFly2.1/blob/v1.0.2/SHA256SUMS
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
