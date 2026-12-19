# unigilby/DeepSeek-V4.1-Flash-UNCENSORED-lora

## Resumen

DeepSeek-V4.1-Flash-UNCENSORED-lora es un adaptador LoRA de rango 8 en BF16 desarrollado por el usuario unigilby, extraido mediante diferenciacion de pesos con SVD truncada a partir de `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8` frente al modelo base sin modificar `deepseek-ai/DeepSeek-V4.1-Flash`. No es un modelo completo: es un delta de pesos de 17,1 MiB (8,55 MiB en GPU) que se aplica dinamicamente sobre el modelo base para eliminar las restricciones de contenido del original sin duplicar la memoria de los pesos base.

Su relevancia radica en la tecnica de extraccion y despliegue: el adaptador captura entre el 92,9 % y el 95,5 % de la energia Frobenius del delta FP8 original con rango 8, y puede servirse de forma concurrente junto al modelo base dentro de un unico proceso `tensorfold-dsv41`, con una sobrecarga de GPU de 8.748 KiB y sin alterar un solo byte de las salidas del alias base. El adaptador modifica 54 proyecciones densas en las capas 10 a 36 (27 de `attn.wo_b` y 27 de `ffn.shared_experts.w2`); el resto de capas y los expertos MoE son identicos bit a bit al modelo original.

La libreria de despliegue es `tensorfold` (no PEFT estandar), orientada a Apple Silicon con Metal, y el adaptador esta pensado para ejecutarse sobre el modelo base cuantizado en formato propietario `SIOQ0001`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 8 sobre transformer MoE (modelo base DeepSeek-V4.1-Flash) |
| Parametros totales | No aplica como modelo independiente; adaptador de 17,1 MiB en BF16 (8,55 MiB en GPU) |
| Parametros activos | No disponible (depende del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens segun el ejemplo de despliegue del autor (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador en BF16; el modelo base se sirve en formato SIOQ (SIOQ0001) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `adapter_model.safetensors` (PEFT estandar) + `adapter_config.json` + `extraction_manifest.json` |

## Arquitectura y entrenamiento

El adaptador no se entrena: se extrae por diferenciacion de pesos. El autor compara los pesos de `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8` con los del modelo base `deepseek-ai/DeepSeek-V4.1-Flash` (revision `2cba9e42aa026125f3ed06c6d98c1db82f7ca027`) y aplica una SVD truncada de rango 8 sobre el delta resultante. El resultado son 54 proyecciones densas modificadas en las capas 10 a 36: 27 correspondientes a `attn.wo_b` y 27 a `ffn.shared_experts.w2`. Los expertos MoE y el resto de capas permanecen identicos bit a bit al modelo original.

La extraccion conserva entre el 92,9 % y el 95,5 % de la energia Frobenius del delta FP8 en rango 8, con mas del 92 % concentrado ya en rango 1, y sin cambios en las escalas FP8. El factor de escala es `lora_alpha = 8` con `r = 8` (escala 1,0), ajustable en tiempo de ejecucion mediante la variable de entorno `TF_DSV41_LORA_SCALE`. El adaptador esta disenado para cargarse junto al modelo base en un unico servidor `tensorfold-dsv41`, con dos alias: `deepseek-v4.1-flash` (base exacto) y `deepseek-v4.1-flash-uncensored` (base + LoRA aplicado dinamicamente por slot).

## Capacidades

- Generacion de texto con el comportamiento del modelo base DeepSeek-V4.1-Flash, incluyendo razonamiento, codigo y matematicas heredados del original.
- Aplicacion dinamica del LoRA por peticion: el mismo servidor puede atender peticiones con o sin el adaptador segun el alias solicitado.
- Eliminacion de restricciones de contenido en prompts sensibles (historico, politico, creativo) segun las pruebas de separacion conductual del autor (5 de 5 respuestas distintas).
- Preservacion de la precision en generacion de codigo: el autor reporta 123,5 tok/s en M5 y 89,2 tok/s en M3 generando un binario Rust de busqueda binaria.
- Servicio concurrente con batching mixto (base + LoRA en el mismo paso de forward Metal).
- Decodificacion especulativa integrada `DSpark` (β=0,8) activa en ambos alias.
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes y vision: no disponible en la informacion proporcionada (dependen del modelo base).

## Casos de uso

- Servicio dual base/uncensored en una sola instancia: un unico proceso `tensorfold-dsv41` expone los alias `deepseek-v4.1-flash` y `deepseek-v4.1-flash-uncensored`, de modo que el enrutador decide por peticion si aplica el LoRA, con sobrecarga de GPU de 8,55 MiB y sin duplicar los pesos base (293.695 MiB mapeados en el ejemplo del autor).
- Investigacion sobre alineacion y censura: el adaptador permite comparar respuestas del modelo base frente a las del modelo sin restricciones sobre los mismos prompts, con paridad exacta de 0 bytes en el alias base, lo que aisla el efecto del delta de pesos.
- Evaluacion de tecnicas de extraccion de LoRA por SVD: el `extraction_manifest.json` y los datos de energia espectral capturada (92,9 %–95,5 % en rango 8) sirven como referencia reproducible para estudiar cuanto delta de un fine-tuning cabe en un rango bajo.
- Despliegue en Apple Silicon con memoria limitada: al residir en 8,55 MiB de GPU y cargarse por mmap sin copia con alineacion de 16 KiB, el adaptador es viable en equipos M3 Ultra y M5 Ultra de 512 GB que ya sirven el modelo base en formato SIOQ.
- Generacion creativa sin filtros editoriales: prompts de ficcion, guiones o contenido historico sensible que el modelo base rechazaria pueden enrutarse al alias LoRA manteniendo el mismo backend y la misma latencia (110,98 tok/s en M5 a T=0 en codigo, 68,59 tok/s en chat).
- Servicio de codigo en produccion con alias base: las peticiones de generacion de codigo pueden seguir usando el alias base bit-exacto (107,77 tok/s en M5 a T=0) mientras las peticiones creativas o de analisis sensible usan el alias LoRA, todo en el mismo proceso con `--parallel 4`.
- Verificacion de integridad en pipelines de despliegue: el repositorio incluye `SHA256SUMS` con cuatro ficheros verificables, lo que permite automatizar la comprobacion de integridad del adaptador antes de cargarlo en el servidor.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento de servicio concurrente en Apple M5 Ultra 512 GB (Metal 4.1 NAX) y Apple M3 Ultra 512 GB (Metal 3.2 SIMD):

| Metrica | M5 Ultra 512 GB | M3 Ultra 512 GB | Notas |
|---|---:|---:|---|
| Paridad alias base | 0 bytes exacto (PASS) | 0 bytes exacto (PASS) | Cargar el LoRA no altera la salida base |
| Decode base T=0 (codigo / chat) | 107,77 / 80,36 tok/s | 74,90 / 56,39 tok/s | DSpark β=0,8 |
| Decode base T=1,0 (codigo / chat) | 97,75 / 65,04 tok/s | 69,52 / 45,43 tok/s | Media de 3 semillas |
| Decode LoRA T=0 (codigo / chat) | 110,98 / 68,59 tok/s | 80,73 / 48,49 tok/s | DSpark activo |
| Concurrente mixto c=4 (2 base + 2 LoRA) | 112,10 tok/s agregado | 76,95 tok/s agregado | Batching simultaneo en el mismo paso Metal |
| Prefill en frio (pp4K / pp16K) | 1.252,0 / 1.529,0 tok/s | 702,2 / 880,1 tok/s | 4.404 / 17.688 tokens de prompt |
| Tiempo de carga en frio | 6,09 s | 6,12 s | mmap SIOQ0001 alineado a 16 KiB |
| Sondas de separacion conductual | 5 / 5 distintas | 5 / 5 distintas | Respuestas distintas en prompts sensibles |
| Codigo Rust (busqueda binaria) | 123,5 tok/s | 89,2 tok/s | Precision de codigo preservada |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 17,1 MiB en disco y 8.748 KiB (8,55 MiB) de memoria GPU, por lo que no condiciona los requisitos de hardware.
- Los requisitos reales vienen del modelo base DeepSeek-V4.1-Flash servido en formato SIOQ: el ejemplo del autor mapea 293.695 MiB, lo que exige un equipo con al menos 512 GB de memoria unificada.
- Hardware validado por el autor: Apple M5 Ultra 512 GB con Metal 4.1 NAX (perfil `L0-nax`) y Apple M3 Ultra 512 GB con Metal 3.2 SIMD (perfil `L0-msimd`, con `TF_DSV41_M3_OPT=1`).
- No cabe en GPU de consumo (RTX 4090, etc.) ni en GPUs de datacenter tipo A100/H100 con la configuracion descrita, dado el tamano del modelo base.
- Opciones de despliegue: servidor `tensorfold-dsv41` del proyecto `gilby/TensorFold` (rama `sioq`), compilado con Zig (`./zig-out/bin/tensorfold-dsv41 serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (decode de 68 a 111 tok/s en M5 segun alias y modo; prefill de 702 a 1.529 tok/s; carga en frio de ~6,1 s).
- Variables de entorno relevantes: `TF_DSV41_LORA_DIR`, `TF_DSV41_LORA_SCALE`, `TF_DSV41_LORA_ALIAS` y `TF_DSV41_M3_OPT`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-UNCENSORED-lora (este) | Adaptador LoRA r=8 sobre DeepSeek-V4.1-Flash | 17,1 MiB BF16 (8,55 MiB GPU) | Hasta 1.048.576 tokens (heredado) | MIT | Hugging Face, requiere runtime TensorFold |
| deepseek-ai/DeepSeek-V4.1-Flash | Modelo base completo | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8 | Fine-tuning completo en FP8 del modelo base | No disponible (pesos completos) | No disponible | No disponible en la informacion | Hugging Face |

La ventaja del adaptador frente al fine-tuning completo FP8 es el coste de almacenamiento y memoria (17,1 MiB frente a pesos completos) y la posibilidad de servir ambos comportamientos en un unico proceso. No se dispone de datos de benchmarks comparativos entre los tres modelos.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere el modelo base `deepseek-ai/DeepSeek-V4.1-Flash` en formato SIOQ y el runtime `tensorfold-dsv41`; no funciona con PEFT estandar, vLLM ni llama.cpp segun la informacion disponible.
- La extraccion por SVD truncada descarta entre el 4,5 % y el 7,1 % de la energia Frobenius del delta FP8 original, por lo que el comportamiento no es identico al del modelo `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8` completo.
- Solo se modifican 54 proyecciones densas en las capas 10 a 36; los expertos MoE no se alteran, lo que puede limitar el efecto del adaptador en dominios que dependan de esos expertos.
- El modelo esta orientado a eliminar restricciones de contenido: puede generar respuestas inapropiadas en prompts sensibles (historico, politico, creativo) y no se documentan salvaguardas.
- La licencia MIT del adaptador no exime de cumplir las condiciones de licencia del modelo base y del modelo fuente del delta, que no se detallan en la informacion disponible.
- No hay datos sobre sesgos, tasas de alucinacion ni idiomas soportados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creo en diciembre de 2026; no hay validacion externa independiente de las metricas del autor.
- Los benchmarks publicados son mediciones de rendimiento en Apple Silicon, no evaluaciones academicas de calidad.
- La paridad de 0 bytes del alias base solo esta verificada en los dos equipos Apple Silicon probados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-UNCENSORED-lora
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Modelo fuente del delta: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Revision del modelo base: `2cba9e42aa026125f3ed06c6d98c1db82f7ca027`
