# zenlm/zen6-mlx

## Resumen
Zen 6 27B MLX es la edicion cuantizada para Apple Silicon de Zen 6 27B, un modelo denso de generacion de texto desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation. Se distribuye en formato MLX con cuantizacion afin mixta (4-bit y 8-bit) y soporta inferencia nativa mediante `hanzo-engine` y `mlx-lm`. Su proposito es ofrecer el modelo completo de 27B parametros en memoria unificada de equipos Mac con chip Apple Silicon, sin necesidad de GPU dedicada.

El modelo alcanza una longitud maxima de contexto de 262.144 tokens, lo que lo sitúa en la categoria de ventanas muy largas. El repositorio ocupa 27,6 GB e incluye 1.847 tensores repartidos en 4 shards (18.939.374.677 bytes en los pesos safetensors indexados). Esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su reempaquetado.

Su relevancia actual radica en que permite ejecutar un modelo de ~27B con contexto de cientos de miles de tokens en hardware de consumo de Apple, compitiendo con alternativas GGUF en el ecosistema local. Los tags y la model card identifican el modelo como un finetune de `zenlm/zen6`, con ediciones hermanas para NVIDIA (NVFP4/FP8) y GGUF ternario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (64 capas, hidden size 5.120, derivado de `qwen3_5` segun tags) |
| Parametros totales | ~27B (27B segun la model card; recuento de parametros sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MLX affine mixta (group_size=64): 384 modulos en 4-bit y 114 modulos en capas 40-63 en 8-bit |
| Idiomas soportados | Ingles, chino y multilingue (tags y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 1.847 tensores en 4 shards, 18.939.374.677 bytes |

## Arquitectura y entrenamiento
Zen 6 27B MLX es una edicion cuantizada de Zen 6 27B, un transformer denso de 64 capas con dimension oculta de 5.120 y hasta 262.144 posiciones maximas. La cuantizacion emplea esquema affine de MLX con `group_size=64` en configuracion mixta: 384 modulos se almacenan a 4-bit y 114 modulos ubicados en las capas 40 a 63 se mantienen a 8-bit, una estrategia que preserva precision en las capas superiores a cambio de un mayor consumo de memoria.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otros ajustes de preferencia. Tampoco se detalla el procedimiento de destilacion o cuantizacion mas alla de la descripcion del empaquetado MLX. Los pesos son derivados de los pesos canonicos de Zen 6 27B y se distribuyen con fichero SHA256SUMS para verificacion de integridad.

## Capacidades
- Generacion de texto conversacional y de proposito general, con soporte de contexto de 262.144 tokens para tareas de ventana larga (resumen de documentos extensos, analisis de repositorios, dialogos prolongados).
- Generacion de codigo: la model card incluye un ejemplo de implementacion de un ring buffer lock-free en Rust, lo que indica capacidades de programacion de sistemas.
- Razonamiento multi-paso y tareas de analisis estructurado derivadas del modelo base qwen3_5.
- Soporte multilingue con enfasis en ingles y chino; el tag `multilingual` sugiere cobertura adicional aunque no se enumeran idiomas concretos.
- Integracion con dos runtimes de inferencia locales: `hanzo-engine` y `mlx-lm`, ambos orientados a Apple Silicon.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso
- Asistente de codigo en local para desarrolladores con Mac: el modelo puede generar implementaciones de estructuras concurrentes, refactorizaciones y pruebas unitarias sin salida a la nube, aprovechando los 262.144 tokens de contexto para cargar archivos fuente completos de un proyecto pequeno o medio.
- Analisis de documentos extensos: contratos, informes tecnicos o actas de centenares de paginas caben en una sola pasada de contexto, reduciendo la necesidad de chunking y recuperacion.
- Resumen de repositorios y revisiones de cambios: la ventana larga permite introducir varios ficheros simultaneamente y pedir resumenes o auditorias de codigo heurísticas.
- Prototipado de agentes locales en Apple Silicon: al no requerir GPU dedicada, sirve para experiencias de desarrollo con inferencia privada en portatiles MacBook Pro o Mac Studio.
- Atencion al cliente o soporte tecnico offline: en despliegues con requisitos de privacidad estrictos, la inferencia local evita enviar conversaciones a servicios externos.
- Generacion de documentacion tecnica y traduccion asistida entre ingles y chino para equipos bilingues, aprovechando la cobertura de idiomas declarada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con modelos de tamano similar.

## Requisitos de hardware
- VRAM/unified memory estimada: los pesos indexados ocupan ~18,9 GB; con la sobrecarga de KV cache a 262.144 tokens y overhead de runtime, un despliegue completo puede superar con holgura los 32 GB de memoria unificada, aunque no se proporcionan cifras oficiales.
- Hardware objetivo: chips Apple Silicon con memoria unificada (M1/M2/M3/M4 Max o Ultra, Apple Silicon de Mac Studio). La cuantizacion MLX no esta pensada para GPU NVIDIA.
- Cabe en GPU de consumo de Apple: si, en configuraciones de gama alta con 32 GB o mas de memoria unificada; en configuraciones de 16 GB es probable que ni siquiera cargue dado el tamano del repositorio (27,6 GB).
- Opciones de despliegue: `hanzo-engine serve -m zenlm/zen6-mlx --port 36900` para servidor HTTP local, y `mlx_lm.generate --model zenlm/zen6-mlx --prompt "..."` para generacion CLI.
- Latencia y throughput: no se han publicado mediciones de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 27B MLX | ~27B densos | 262.144 | MLX affine mixta 4/8-bit | Apache-2.0 | Hugging Face (`zenlm/zen6-mlx`) |
| `zenlm/zen6` | ~27B densos | 262.144 (segun base) | NVFP4 / FP8 | Apache-2.0 | Hugging Face (edicion NVIDIA) |
| `zenlm/zen6-gguf` | ~27B densos | 262.144 (segun base) | GGUF ternario | Apache-2.0 | Hugging Face (edicion GGUF) |
| Modelos comparables externos | no disponible | no disponible | no disponible | no disponible | no disponible |

Las ediciones `zenlm/zen6` (NVIDIA) y `zenlm/zen6-gguf` (ternaria) son las referencias mas directas para comparar formato y plataforma; no se han listado modelos de otros desarrolladores al no aportar la fuente datos objetivos de comparacion.

## Limitaciones y advertencias
- La informacion disponible no documenta sesgos conocidos; el entrenamiento multilingue en ingles y chino puede implicar sesgos hacia esos idiomas.
- No hay evaluaciones publicadas de tasas de alucinacion ni de fidelidad en contexto largo; debe validarse en produccion antes de confiar en respuestas con 262.144 tokens utiles.
- El recuento de parametros (~27B) no esta verificado por la plataforma; las cifras de memoria y VRAM no deben inferirse directamente del recuento.
- La cuantizacion mixta (4-bit en la mayoria de modulos, 8-bit en capas 40-63) introduce una ligera perdida de precision frente a los pesos BF16/FP16 originales de Zen 6 27B, no cuantificada.
- El formato MLX esta restringido a Apple Silicon; no es portable a GPU NVIDIA o AMD sin reempaquetado adicional.
- La licencia Apache-2.0 permite uso comercial y redistribucion, pero requiere conservar avisos de copyright y NOTICE; consultar el fichero NOTICE por atribuciones de terceros.
- La model card no especifica limites por idioma mas alla del tag `multilingual`; conviene verificar comportamiento en lenguas distintas de ingles y chino.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/zenlm/zen6-mlx
- Licencia Apache-2.0: https://huggingface.co/zenlm/zen6-mlx/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen6-mlx/raw/main/NOTICE
- SHA256SUMS: https://huggingface.co/zenlm/zen6-mlx/raw/main/SHA256SUMS
- Edicion NVIDIA: https://huggingface.co/zenlm/zen6
- Edicion GGUF: https://huggingface.co/zenlm/zen6-gguf
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
