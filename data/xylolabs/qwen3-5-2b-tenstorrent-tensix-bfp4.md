# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base Qwen/Qwen3.5-2B, desarrollada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El problema que resuelve es la ejecucion eficiente de un modelo multimodal de 2.000 millones de parametros sobre aceleradores Tensix, cuyos formatos nativos de tiles y bloques de coma flotante no coinciden con los checkpoints estandar de transformadores.

El repositorio contiene unicamente la carpeta `bfp4-packed/`, que almacena los pesos cuantizados en formato de tiles Tensix (`tensix_pack.json`, `quant4.json`) y ocupa 2,6 GB. El esquema de cuantizacion aplica bfloat4_b a los bloques DeltaNet, atencion y MLP, mientras que el resto de los tensores permanece en bf16/float32. Segun la model card, la divergencia media en KL frente a BF16 es de 0,0577.

Es relevante porque permite ejecutar el modelo Qwen3.5-2B, de tipo image-text-to-text y con licencia Apache 2.0, directamente sobre hardware Tenstorrent mediante el runner `tensix-runner`, sin necesidad de reconvertir manualmente los pesos a los formatos nativos del acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas DeltaNet, atencion y MLP, segun la model card; no se detalla la configuracion exacta |
| Parametros totales | No disponible como dato verificado; el nombre del modelo indica 2B, pero el recuento de parametros del repositorio no esta verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en DeltaNet, atencion y MLP; bf16/float32 en el resto; almacenamiento en tiles Tensix |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no safetensors estandar pese a la etiqueta del repositorio; descomprimible a bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B pertenece a la familia Qwen3.5, descrita en la cita como orientada a agentes multimodales nativos. La model card de esta cuantizacion no detalla el numero de capas, dimensiones ocultas ni la composicion del dataset de entrenamiento del modelo base. Lo que si se especifica es que la cuantizacion aplica bfloat4_b a los bloques DeltaNet, atencion y MLP, dejando el resto de tensores en bf16 o float32, y que los pesos se almacenan como bytes de tiles Tensix.

El proceso de cuantizacion se apoya en las herramientas `tensix-bfp-gptq` y `tensix-runner` de Xylolabs. La carpeta empaquetada contiene valores identicos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0). No se informa de tecnicas de RLHF, DPO ni de decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multimodal image-text-to-text, segun el pipeline declarado.
- Razonamiento y matematicas: capacidades heredadas del modelo base Qwen3.5-2B, aunque no se detallan resultados concretos.
- Soporte multilingue limitado a ingles y coreano.
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner`.
- Desempaquetado a bf16 para su uso en Transformers mediante `tensix_bfp.packed`.
- No se menciona soporte explicito de tool calling, function calling, agentes multi-paso ni modo de razonamiento en la model card.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: el modelo se carga directamente en Wormhole o Blackhole con `tensix-runner` para tareas de descripcion de imagenes y respuesta a preguntas sobre imagenes, aprovechando el formato de tiles nativo sin conversion manual.
- Prototipado de pipelines image-text-to-text en entornos de bajo consumo: al ocupar 2,6 GB empaquetado, cabe en memoria de aceleradores Tensix de gama de entrada y permite experimentar con modelos multimodales sin GPU dedicada.
- Evaluacion de cuantizacion BFP4: investigadores pueden medir el impacto de bfloat4_b en DeltaNet, atencion y MLP comparando la salida con el checkpoint BF16 tras descomprimir con `tensix_bfp.packed`.
- Despliegue de asistentes en ingles y coreano: el soporte de ambos idiomas permite atender consultas y generar respuestas en estos dos idiomas en aplicaciones de atencion al cliente o documentacion.
- Generacion de codigo y tareas de razonamiento ligero: heredadas del modelo base Qwen3.5-2B, adecuadas para entornos donde el coste computacional debe ser minimo.
- Integracion en flujos de CI/CD de validacion de hardware: usar el modelo como carga de prueba para verificar que el firmware y el runner Tensix funcionan correctamente tras actualizaciones.
- Educacion e investigacion en aceleradores: permite estudiar el formato de tiles Tensix y la cuantizacion en bloque sobre un modelo real de 2B.

## Benchmarks y rendimiento

La model card reporta unicamente la divergencia KL media frente a BF16 para la carpeta `bfp4-packed/`:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 `bfp4-packed/` | DeltaNet, atencion y MLP en bfloat4_b; resto bf16/float32; tiles Tensix | 2,600 | 0,0577 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a `BENCHMARKS.md` para comparativas completas, pero no se incluyen sus valores. Tampoco hay resultados destacados en Blackhole (TT-QuietBox 2).

## Requisitos de hardware

- VRAM/memoria estimada: 2,6 GB para los pesos empaquetados en BFP4; al descomprimir a bf16 el requisito aumenta, aunque no se especifica la cifra exacta.
- GPU/NPU recomendadas: NPU Tenstorrent Tensix Wormhole y Blackhole (TT-QuietBox 2). No esta pensado para GPU NVIDIA o AMD en su formato empaquetado.
- Cabe en hardware consumer: no se indica compatibilidad con GPU de consumo; el formato de tiles Tensix requiere hardware Tenstorrent.
- Opciones de despliegue: `tensix-runner` (version e4361257 o posterior) para el formato empaquetado; Transformers tras descomprimir a bf16 con `tensix_bfp.packed` de `tensix-bfp-gptq`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4 | 2B (segun nombre, no verificado) | No disponible | Tiles Tensix BFP4 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | Safetensors bf16 | Apache 2.0 | GPU/CPU genericos |
| Otras cuantizaciones de Qwen3.5-2B (GGUF, AWQ, etc.) | 2B | No disponible | GGUF/AWQ | Apache 2.0 | GPU/CPU |

La comparativa se limita a la relacion con el modelo base y cuantizaciones genericas, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El formato de pesos es propietario de Tenstorrent (tiles Tensix); no se puede cargar directamente en Transformers sin descomprimir a bf16.
- Requiere `tensix-runner` e4361257 o posterior; versiones anteriores no son compatibles.
- La divergencia KL media de 0,0577 frente a BF16 implica una perdida de calidad medible respecto al modelo original.
- Solo soporta ingles y coreano; no hay soporte declarado de espanol.
- No hay resultados de benchmarks estandar publicados, lo que dificulta evaluar su rendimiento frente a alternativas.
- No hay resultados destacados en Blackhole (TT-QuietBox 2) segun la model card.
- El recuento de parametros del repositorio no esta verificado; el tamano de 2B proviene del nombre del modelo.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Riesgo de alucinacion inherente a modelos de 2B, no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y el archivo NOTICE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks (referenciado en la model card): ./BENCHMARKS.md (relativo al repositorio)
