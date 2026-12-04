# san-digital/Qwen3.8-Flash-Next-DFlash2

## Resumen

Qwen3.8 Flash-Next DFlash2 es un modelo borrador (drafter) especulativo publicado por san-digital para acelerar la inferencia de Qwen3.8 Flash-Next dentro de Tokspur, un motor de inferencia optimizado para Apple Silicon. No es un modelo conversacional autonomo: su funcion es proponer hasta 15 tokens por ronda (con `block_size = 16`) que el modelo principal verifica uno a uno, de modo que mejora la velocidad de decodificacion sin alterar la respuesta final. Con 603 millones de parametros y un peso de 1,21 GB (788 MB cuantizado en carga), esta afinado especificamente para texto japones y otras lenguas CJK, trazas de razonamiento con etiquetas think y codigo.

El modelo parte del drafter upstream `incoai/Qwen3.8-Flash-Next-DFlash2` y se ha ajustado en dos fases contra estados ocultos capturados de `Qwen/Qwen3.8-Flash-Next` y su verificador `Q4_K` de Tokspur. La primera fase amplia el vocabulario a 65.536 filas (`cjk64k`) y el tamano de bloque, entrenando proyecciones delta semanticas de rango 256 sobre los embeddings congelados del modelo principal. La segunda fase alinea las taps de verificacion con la cuantizacion `Q4_K`.

Su relevancia actual es practica: en un Apple M5 Max con GPU de 40 nucleos y 128 GB de memoria unificada, este borrador eleva el throughput de 51,3 a entre 73,6 y 76,1 tokens/s en cargas japonesas con razonamiento, y de 60,2-66,7 a 218,2-224,4 tokens/s en codigo Rust de sistemas, segun los datos del autor. La licencia combina Qwen Community License 1.0 y Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa (dflash2) sobre transformer Qwen3; 81 tensores BF16 en esquema estandar |
| Parametros totales | 603.065.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio; carga cuantizada a 788 MB en Tokspur; verificador principal en Q4_K |
| Idiomas soportados | Japones y otras lenguas CJK; multilingue; codigo en ingles, Rust, Python, C++ y TypeScript |
| Licencia | Qwen Community License 1.0 y Apache License 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa disenado para el motor Tokspur, no un transformer generativo autonomo. Propone hasta 15 tokens por ronda con `block_size = 16` y el modelo principal verifica cada propuesta: en decodificacion greedy se conserva la eleccion del modelo principal y en muestreo se aplica rejection sampling que respeta su distribucion, incluso con la planificacion de propuestas `horizon`. El entrenamiento se realizo en dos etapas a partir del drafter `incoai/Qwen3.8-Flash-Next-DFlash2` (revision `a22a174`), usando estados ocultos capturados de `Qwen/Qwen3.8-Flash-Next` (revision `34567a47`) y su verificador `Q4_K`.

La etapa 1 expande el vocabulario a `cjk64k` (65.536 filas) y el tamano de bloque, y se entrena sobre 2.013 conversaciones auto-destiladas, unos 1,75 millones de tokens generados, que cubren revision legal, contractual y regulatoria japonesa, analisis de sistemas e ingenieria en japones, trazas de razonamiento con etiquetas think, respuestas directas sin razonamiento y codigo en ingles, Rust, Python, C++ y TypeScript. Las proyecciones delta semanticas de rango 256 se entrenan sobre los embeddings congelados del modelo principal y se pliegan de vuelta en el esquema estandar de 81 tensores BF16, por lo que no anaden coste en tiempo de ejecucion. La etapa 2 alinea las taps de verificacion con la cuantizacion `Q4_K` mediante entrenamiento conjunto (la model card se interrumpe en este punto de la descripcion).

## Capacidades

- Propuesta especulativa de hasta 15 tokens por ronda para acelerar la decodificacion del modelo principal sin cambiar su salida.
- Soporte nativo de texto japones y otras lenguas CJK mediante el vocabulario ampliado `cjk64k`.
- Acompaña trazas de razonamiento con etiquetas think y respuestas directas sin razonamiento.
- Cobertura de codigo en ingles, Rust, Python, C++ y TypeScript, con modo de especulacion en rafaga para Rust de sistemas.
- Integracion con Tokspur 0.6.0 o posterior, con opciones de vocabulario (`--dflash2-vocab-gather cjk64k`), busqueda (`--dflash2-lookup hybrid`), residencia en RAM (`--ple-ram-resident`) y staging BF16 de taps (`--dflash2-tap-dtype bf16`).
- No soporta tool calling, agentes ni vision por si mismo: esas capacidades residen en el modelo principal verificado.

## Casos de uso

- Revision legal japonesa acelerada: con el vocabulario `cjk64k` y hasta 7 borradores por ronda, el drafter eleva la redaccion de contratos y el analisis regulatorio de 44,1 a 68,2 tokens/s en prompts de 2.560 tokens, adecuado para despachos que procesan documentos largos en japones.
- Generacion de codigo Rust en produccion: la especulacion en rafaga con `block_size = 16` alcanza 218,2-224,4 tokens/s (3,3-3,7x sobre la cabeza MTP integrada), util en pipelines de CI/CD que necesitan generar o revisar codigo de sistemas con baja latencia.
- Asistentes de razonamiento en japones: mantiene la calidad de las trazas think del modelo principal mientras acelera entre 1,4 y 1,5x en cargas de 1.024 tokens de pensamiento seguidas de 768 de prosa.
- Despliegue local en Apple Silicon: con 788 MB en carga y staging BF16 de taps que ahorra 50,8 MiB de memoria Metal, cabe comodamente en equipos con memoria unificada de 128 GB y permite servir modelos Q4_K en estaciones de trabajo Mac.
- Procesamiento multilingue de codigo: en prompts de codigo muestreados con temperatura 0,6 y vocabulario de 32K alcanza 95,5 tokens/s, con una mejora medida del 8,5% en decodificacion de codigo (de 88,0 a 95,5 tokens/s, intervalo pareado del 95% entre +2,1% y +16,0%).
- Evaluacion comparativa de motores de inferencia: al ser un componente de Tokspur, sirve para medir el impacto de la decodificacion especulativa frente a la cabeza MTP integrada en cargas reales de codigo y japones.

## Benchmarks y rendimiento

Datos de throughput en tokens/s publicados por el autor en un Apple M5 Max con GPU de 40 nucleos y 128 GB de memoria unificada.

| Carga | Cabeza MTP integrada | DFlash2 upstream | Este drafter | Ganancia sobre MTP |
|---|---:|---:|---:|---:|
| Japones, MSA cloud, 1.024 thinking + 768 prosa, greedy | 51,3 | 60,4 | 73,6 a 76,1 | 1,4 a 1,5x |
| Misma carga, temperatura 0,6 | 45,6 | 57,6 | 64,0 a 67,9 | 1,4 a 1,5x |
| Japones, redline de contrato, 2.560 tokens, greedy | 44,1 | 57,4 | 68,2 | 1,5x |
| Japones, revision directa sin thinking, 1.536 tokens | 43,0 | 58,8 | 72,4 | 1,7x |
| Codigo multilingue muestreado (vocabulario 32K, temp. 0,6) | no disponible | no disponible | 95,5 | no disponible |
| Rust de sistemas, greedy | 60,2 a 66,7 | 135,4 | 218,2 a 224,4 | 3,3 a 3,7x |

En ejecuciones ABBA contrabalanceadas con `hybrid` sobre 16 prompts de codigo y 16 de japones (temperatura 0,6, `top_p` 0,95), Tokspur 0.6.0 con este checkpoint, staging BF16 y planificacion `horizon` elevo la decodificacion de codigo de 88,0 a 95,5 tokens/s (+8,5%) con 2,24 a 2,64 tokens aceptados por ronda, manteniendo el japones en 67,9 tokens/s (1,37 a 1,39 tokens aceptados por ronda). El pico publicado de 165 tokens/s sobre una peticion Rust completa uso una revision anterior de este drafter.

## Requisitos de hardware

- VRAM estimada: 1,21 GB de descarga y 788 MB en carga cuantizada; el staging BF16 de taps anade memoria Metal (50,8 MiB menos que la alternativa por defecto).
- GPU de referencia del autor: Apple M5 Max con GPU de 40 nucleos y 128 GB de memoria unificada.
- Cabe en GPU de consumo con memoria unificada amplia; no se han publicado mediciones para GPUs discretas NVIDIA o AMD.
- Despliegue exclusivamente mediante Tokspur 0.6.0 o posterior (0.5.0-0.5.1 fijan la revision `1ddcc67`; 0.3.1-0.4.0 fijan `dd826e3`), con los comandos `tokspur pull --dflash2` y `tokspur serve --speed-preset --drafter dflash2 --shared-prefix-cache`.
- Latencia y throughput: los valores medidos oscilan entre 64,0 y 224,4 tokens/s segun carga, con 247,5 tokens/s post-TTFT en prefijos cacheados para Rust de sistemas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Rust, greedy) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este drafter (DFlash2 Tokspur) | 603 M | no disponible | 218,2 a 224,4 tokens/s | Qwen Community 1.0 + Apache 2.0 | Hugging Face, via Tokspur |
| DFlash2 upstream (`incoai`) | no disponible | no disponible | 135,4 tokens/s | no disponible | Hugging Face |
| Cabeza MTP integrada de Tokspur 0.2.2 | no disponible | no disponible | 60,2 a 66,7 tokens/s | no disponible | Incluida en Tokspur |

No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) para estos modelos borrador, ya que su funcion es acelerar la decodificacion y no generar respuestas de forma autonoma.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere el modelo principal `san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF` y Tokspur 0.6.0 o posterior; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Las mediciones de rendimiento provienen de un unico entorno (Apple M5 Max, 40 nucleos, 128 GB) y no se han validado en otras plataformas.
- El modo `--speed-preset` cambia kernels Metal y puede alterar ligeramente la salida respecto al servidor por defecto, con independencia del drafter usado.
- El ajuste esta sesgado hacia japones, CJK y codigo; el rendimiento en otras lenguas o dominios no esta documentado.
- La licencia combina Qwen Community License 1.0 y Apache 2.0, con posibles restricciones de uso comercial heredadas del modelo base; conviene revisar el archivo LICENSE antes de desplegar en produccion.
- La model card original queda interrumpida en la descripcion de la etapa 2 de entrenamiento, por lo que faltan detalles sobre la alineacion con `Q4_K`.
- No se han publicado evaluaciones de sesgo ni de tasa de alucinacion del drafter; al verificar el modelo principal cada token, el riesgo de alucinacion recae en el modelo verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Modelo principal (GGUF Q4_K): https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter upstream: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Web de Tokspur: https://tokspur.com/
- Guia de inicio: https://tokspur.com/get-started/
- Guia de modelos: https://tokspur.com/docs/models/
- Resultados: https://tokspur.com/results/
- Guia de configuracion: https://tokspur.com/docs/configuration/
- Repositorio GitHub: https://github.com/san-digital/tokspur
- Licencia: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE
