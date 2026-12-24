# Xylolabs/Ling-3.2-flash-Strata-tt-model

## Resumen

Ling-3.2-flash-Strata-tt-model es un paquete de despliegue optimizado para hardware Tenstorrent que ejecuta el modelo base inclusionAI/Ling-3.2-flash, un transformer de tipo MoE hibrido de 560.000 millones de parametros totales y 25.000 millones activos. Lo publica Xylolabs como proyecto comunitario independiente, con scripts y configuracion para servir el modelo sobre un QuietBox 2 con 4 chips Blackhole p300c (128 GB de GDDR6 en total) mediante las herramientas tt-strata, tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El modelo base combina 63 capas KDA (atención de decodificacion lineal) con 9 capas Gated Absorbed MLA, y una capa MoE de 512 expertos enrutados con top-8 mas un experto compartido. El paquete incluye pesos Strata preempaquetados con cuantizacion mixta S2_K y S15_5TRIT, embeddings column-sharded TP4 y KDA fusionada en BFP4, distribuidos en EP4+TP4 (4 chips).

Su relevancia reside en que demuestra la ejecucion de un modelo MoE de escala frontier en hardware no-GPU con un perfil de potencia medido de 151,5 W y 42,96 J/token, lo que abre una via de inferencia de bajo consumo para despliegues dedicados de un solo usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 63 capas KDA (atención de decodificacion lineal) + 9 capas Gated Absorbed MLA; MoE con 512 expertos enrutados (top-8) + 1 experto compartido |
| Parametros totales | 560.000 millones (560B) |
| Parametros activos | 25.000 millones (25B) |
| Longitud de contexto | 4.224 tokens por defecto |
| Tipos de cuantizacion | Strata mixta G=128: S2_K + S15_5TRIT; KDA TP4 en BFP4 |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos base); scripts y configuracion del bundle: Apache-2.0 |
| Formato de pesos | Store Strata preempaquetado (G=128, EP4+TP4); pesos base originales via inclusionAI/Ling-3.2-flash |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.2-flash emplea una arquitectura hibrida que alterna mecanismos de atención: 63 capas KDA, una forma de atención lineal con estado recurrente que reduce el coste de decodificacion respecto a la atención completa, y 9 capas Gated Absorbed MLA (Multi-head Latent Attention), que comprimen las representaciones KV para ahorrar memoria. La componente MoE dispone de 512 expertos enrutados con seleccion top-8 mas un experto compartido siempre activo, de modo que solo se activan 25B de los 560B de parametros por token.

El paquete de Xylolabs no reentrena el modelo: reorganiza y cuantiza los pesos para su ejecucion en 4 chips Blackhole. La cuantizacion Strata usa dos esquemas combinados (S2_K y S15_5TRIT) con granularidad de grupo de 128, fusiona la atencion KDA en formato BFP4 a lo largo de TP4 y reparte los embeddings por columnas. No se ha detallado en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens vistos ni el uso de RLHF o DPO. Tambien se menciona el soporte de decodificacion especulativa con MTP, aunque el perfil medido se ejecuta con MTP desactivado.

## Capacidades

- Generacion de texto autoregresiva en modo texto (sin vision ni audio).
- Razonamiento y generacion de codigo heredados del modelo base Ling-3.2-flash, sujetos al contexto efectivo de 4.224 tokens.
- Ejecucion de un MoE de gran escala (560B/25B activos) sobre hardware Tenstorrent Blackhole.
- Despliegue gestionado mediante tt-model (pull, serve, check, stop).
- Inferencia en paradigma single-user (max_num_seqs: 1).
- Integracion con el ecosistema tenstorrent: tt-strata, tensix-runner, tensix-kernels y ttnn 0.83.0.
- Soporte de perfil cuantizado preempaquetado (Strata store, ~139 GB) descargable desde Hugging Face.

## Casos de uso

- Investigacion de inferencia en aceleradores no-GPU: validar el comportamiento de un MoE de 560B en 4 chips Blackhole y comparar metricas energeticas (42,96 J/token, 151,5 W) frente a GPUs equivalentes.
- Prototipos de asistencia tecnica en entornos de baja potencia: el perfil p300x2 consume 151,5 W por torre, adecuado para despliegues dedicados donde la energia por token es el criterio principal.
- Demostracion y benchmarking de cuantizacion Strata: el store preempaquetado con S2_K + S15_5TRIT permite estudiar la perdida de calidad frente a la version en bfloat16 con checks de codicia (7/7 pass).
- Generacion de codigo y documentacion para un unico usuario en entornos de laboratorio: las 4.224 entradas de contexto cubren funciones, scripts y consultas autocontenidas.
- Evaluacion de pilas de software tt-mlir/ttnn: el bundle fija commits concretos de tt-strata, tensix-runner y tensix-kernels, lo que sirve como referencia reproducible para desarrolladores del ecosistema Tenstorrent.
- Despliegue local de un asistente de chat interno en centros de investigacion con recursos hardware limitados y un único flujo de usuario.
- Validacion de calidad de cuantizacion: comparar latencia (3,53 tok/s a d=0, 3,48 tok/s a d=4096) y salidas de codicia con la version no cuantizada para calibrar umbrales de enrutamiento de expertos.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT | pp512 | tg128 (d=0) | tg128 (d=4096) | Potencia | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 13,22 s | 38,7 tok/s | 3,53 tok/s | 3,48 tok/s | 151,5 W | 42,96 |

Datos medidos en TT-QuietBox 2 (4x Blackhole p300c, anillo 1x4, 180 W/chip), batch 1, decodificacion simple (MTP desactivado), ttnn 0.83.0, sumatorio hwmon a 4 Hz. Comprobaciones de codicia: 7/7 pass. Memoria por chip: 31,73 GiB.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Cuatro chips Blackhole en anillo 1x4 (2x p300c, 128 GB de GDDR6 en total) para servir en EP4+TP4; no es posible ejecutarlo en GPU consumer ni en configuraciones de menos de 4 chips.
- Memoria de pesos por chip: ~31,73 GiB en el perfil p300x2.
- Descarga inicial del store Strata cuantizado: ~139 GB desde Xylolabs/Ling-3.2-flash-Strata (salvo que se pase --store con una copia local).
- Sistema operativo: Linux x86_64; TT-KMD >= 2.11; tt-model-manager; SFPI 7.96.0 (se instala en el venv si el toolchain del host difiere).
- Flujo de ejecucion gestionado con tt-model (pull, serve, check, stop) sobre ttnn 0.83.0.
- No compatible con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible: solo se documenta el stack Tenstorrent.
- Rendimiento medido: TTFT de 13,22 s con ISL 512 y OSL 128; 38,7 tok/s en prefill (pp512); 3,53 tok/s en generacion con 1 usuario; 151,5 W y 42,96 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-Strata-tt-model | 560B totales / 25B activos | 4.224 | 4x Blackhole (128 GB GDDR6) | MIT (pesos) / Apache-2.0 (bundle) | Hugging Face, requiere kit Tenstorrent |
| inclusionAI/Ling-3.2-flash | 560B / 25B | No disponible | GPU de gran escala | MIT | Hugging Face |
| Alternativas MoE frontier comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con modelos como DeepSeek-V3 o Qwen3-MoE no se ha incluido porque la informacion proporcionada no ofrece datos verificables de estos modelos para esta ficha.

## Limitaciones y advertencias

- Solo funciona sobre 4 chips Blackhole en anillo 1x4; no hay soporte CUDA ni ruta de ejecucion en GPU consumer.
- La cuantizacion S2_K + S15_5TRIT y la fusion BFP4 de KDA pueden introducir degradacion de calidad frente al modelo en bfloat16; el autor solo reporta 7/7 comprobaciones de codicia, lo que es una evidencia muy limitada.
- Contexto efectivo reducido a 4.224 tokens, muy por debajo de los modelos MoE frontier tipicos; cualquier flujo que requiera ventanas largas queda limitado.
- Modalidad unicamente de texto; sin vision, audio ni tool calling documentado.
- Maximo 1 usuario concurrente (max_num_seqs: 1); el throughput agregado es bajo (3,53 tok/s).
- No se especifican los idiomas soportados, lo que dificulta evaluar su calidad en castellano.
- El paquete consume ~139 GB de disco en la primera puesta en marcha si no se pasa --store.
- Los scripts del bundle son Apache-2.0, pero los pesos heredan la licencia MIT de inclusionAI; el cumplimiento debe verificarse con el repositorio base.
- La etiqueta MIT en Hugging Face cubre los pesos base, no necesariamente las dependencias de Tenstorrent, sujetas a sus propias licencias y marcas.
- Proyecto comunitario independiente sin respaldo de Tenstorrent Inc.; las garantias de soporte y mantenimiento son limitadas.
- Los commits de tt-strata, tensix-runner y tensix-kernels estan fijados en install.sh, lo que puede producir roturas al actualizar el software base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata-tt-model
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Store Strata cuantizado: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata
- Repositorio tt-strata: https://github.com/XylolabsInc/tt-strata/tree/346db6f12aab733b9db7a188467b9e42d904e3e0
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestion de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Benchmarks del bundle: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata-tt-model/blob/main/BENCHMARKS.md
