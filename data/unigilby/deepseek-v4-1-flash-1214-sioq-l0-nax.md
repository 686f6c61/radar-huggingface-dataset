# unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax

## Resumen

DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax es un reempaquetado sin pérdida (lossless) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` en el formato de contenedor SiOQ (Silicon-Optimized Quantization) v0.9.3, publicado por el usuario `unigilby`. No es un modelo nuevo ni un ajuste fino: es una redistribución de los pesos originales en 20 shards alineados a páginas de 16 KiB (`layout_abi=nax`), pensada específicamente para ejecutarse en Apple M5 Ultra con 512 GB de memoria unificada y Metal 4.1 NAX, servido mediante el runtime TensorFold (`tensorfold-dsv41`).

El modelo base es un transformer MoE multimodal (texto e imagen) de la familia DeepSeek V4.1, con tronco de texto completo, 40 capas de expertos enrutados y compartidos, torre de visión, un drafter MTP de 3 capas denominado DSpark y 8 tensores de proyección Engram. El pack conserva la precisión original del modelo oficial (FP8 UE8M0 en el tronco y MXFP4 en los expertos, con "0 bits lost" según el autor) y ocupa 286,81 GiB en disco.

Su relevancia es de nicho pero concreta: demuestra que un modelo MoE de gran tamaño puede servirse en hardware Apple Silicon con carga en frío de 10,7 s, decodificación especulativa de hasta 122,6 tok/s y contexto verificado de 131K tokens, todo con paridad bit a bit frente a la variante para M3 Ultra. Es, por tanto, una ficha de interés para quienes despliegan modelos grandes en estaciones de trabajo Mac en lugar de clústeres GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), con drafter MTP de 3 capas (DSpark) y proyecciones Engram |
| Parametros totales | No disponible (el pack contiene 96.081 tensores; no se indica el recuento de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (configurado con `--context 1048576`); NIAH verificado a 114.062 tokens |
| Tipos de cuantizacion | FP8 UE8M0 (tronco) y MXFP4 (expertos) heredados del modelo oficial; el repack es lossless ("0 bits lost") |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor SiOQ0001 v0.9.3 (20 shards `model-00000..00019.sioq`, 286,81 GiB, 0 archivos `.safetensors`), `layout_abi=1 (nax)` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `DeepSeek-V4.1-Flash-1214`: un transformer con mezcla de expertos (MoE) que combina un tronco de texto completo, 40 capas de expertos enrutados y compartidos, una torre de visión para entrada image-text-to-text, un drafter MTP (multi-token prediction) de 3 capas llamado DSpark con 2.401 tensores, y 8 tensores de proyección Engram. El pipeline declarado es `image-text-to-text`, lo que confirma el soporte multimodal de entrada.

El trabajo de este repositorio no es de entrenamiento, sino de empaquetado e inferencia. SiOQ (Silicon-Optimized Quantization) es un formato de pesos con mmap de copia cero y una pila de kernels de precisión mixta orientada a maximizar el ancho de banda de memoria por generación de ISA. El pack conserva la cuantización oficial del modelo base (FP8 UE8M0 en el tronco y MXFP4 en los expertos) sin pérdida adicional, y añade el template de chat oficial `1214` (`chat_template.jinja`) y el directorio `encoding/`. El runtime `tensorfold-dsv41` implementa decodificación especulativa con el drafter DSpark (hasta 3,23× de aceleración con paridad exacta de 0 bytes), planificación de lookup, calibración medida y tablas Engram en NVMe como compañeras.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y matemáticas: la suite de calidad reporta 95/100 en GSM8K y 89/100 en MMLU.
- Comprensión de imágenes (pipeline image-text-to-text) con torre de visión integrada; TTFT de visión medido en 0,81 s.
- Tool calling en paralelo: verificado con 2/2 llamadas paralelas parseadas correctamente.
- Decodificación especulativa con el drafter MTP DSpark integrado (3 capas, 2.401 tensores).
- Recuperación de contexto largo: NIAH superado a 114.062 tokens con recuperación exacta de passkey de 8 dígitos.
- Soporte de tablas Engram en NVMe para memoria externa de bajo coste en VRAM.
- Cumplimiento de instrucciones: 20/20 en la categoría Instructions de la suite de calidad.

## Casos de uso

- Asistente conversacional de contexto largo en estación de trabajo Mac: el modelo mantiene conversaciones multi-turno sobre documentos extensos gracias a su ventana de 1.048.576 tokens y al NIAH verificado a 114K, con TTFT de prefill de 1.541,3 tok/s en prompts de 8.661 tokens.
- Análisis de documentos con imágenes: al ser image-text-to-text, permite extraer información de capturas, diagramas o páginas escaneadas combinándolas con texto en una misma consulta; el TTFT de visión de 0,81 s lo hace viable en flujos interactivos.
- Generación de código asistida: la decodificación con DSpark MTP alcanza 106,5 tok/s en tareas de código, suficiente para autocompletado y generación de funciones en un IDE local sin depender de la nube.
- Agentes con tool calling en paralelo: el soporte verificado de 2/2 llamadas paralelas permite orquestar agentes que consultan varias herramientas en un solo turno, por ejemplo para búsqueda y cálculo combinados.
- Razonamiento matemático y resolución de problemas: con 95/100 en GSM8K, es adecuado para tutores o validadores de ejercicios en entornos educativos locales.
- Servicio multi-cliente en un solo equipo: con `--parallel 4` y 223,9 tok/s agregados con paridad exacta c=1 frente a c=4, puede atender a varios usuarios concurrentes desde una única máquina Apple M5 Ultra.
- Evaluación y auditoría de modelos MoE: al ser un repack lossless con paridad bit a bit frente a la variante M3 Ultra, sirve como referencia para validar kernels y cuantizaciones alternativas (por ejemplo, las variantes 2.9bpw y DynaMoE).

## Benchmarks y rendimiento

Rendimiento de inferencia medido en Apple M5 Ultra 512 GB con `tensorfold-dsv41` (`--parallel 4 --context 1048576 --vision`, DSpark MTP y tablas Engram compañeras):

| Metrica | Resultado | Notas |
|---|---:|---|
| Carga en frio del modelo | 10,7 s | mmap zero-copy de 287,1 GiB |
| Decode plano (`--no-drafts`) c=1 | 37,9 tok/s | quicksort greedy de 192 tokens |
| Decode con DSpark MTP c=1 (codigo / matematicas / chat / quicksort) | 106,5 / 84,7 / 69,1 / 122,6 tok/s | 3,23× de aceleracion especulativa, paridad exacta de 0 bytes |
| Agregado concurrente c=4 | 223,9 tok/s | paridad exacta c=1 == c=4 |
| Prefill (pp282 / pp2163 / pp8661) | 646,9 / 1.131,1 / 1.541,3 tok/s | medicion de TTFT en streaming |
| NIAH a 131K (114.062 tokens) | PASS | 1.313,7 tok/s, 86,8 s, passkey de 8 digitos |
| Vision + tool calling en paralelo | PASS | TTFT de vision 0,81 s; 2/2 llamadas parseadas |
| Paridad entre silicios frente a M3 Ultra L0 | 24/24 exacto (0,00000 KLD) | salida greedy bit-identica (0x47c9ccb6) |

Suite de calidad oficial de TensorFold (228 items, `digest=cb6d38c977a7`):

| Pack | Global (228) | GSM8K | MMLU | Instructions | Long-Context | Acuerdo vs L0 |
|---|---:|---:|---:|---:|---:|---:|
| L0-nax / L0-msimd (512 GB lossless) | 212/228 (93,0%) | 95/100 | 89/100 | 20/20 | 8/8 | referencia |
| Static 2.9bpw-nax (256 GB) | 209/228 (91,7%) | 95/100 | 86/100 | 20/20 | 8/8 | 223/228 (97,8%) |
| DynaMoE-2.1bpw-nax + 48 GiB hot (256 GB) | 209/228 (91,7%) | 94/100 | 87/100 | 20/20 | 8/8 | 225/228 (98,7%) |

No se han publicado resultados de benchmarks académicos independientes (MMLU, HumanEval, etc.) en la informacion disponible; las cifras anteriores proceden de la suite interna del autor.

## Requisitos de hardware

- Memoria: el pack ocupa 286,81 GiB y está orientado a Apple M5 Ultra con 512 GB de memoria unificada; requiere espacio en disco equivalente más las tablas Engram compañeras (188,834 GiB en NVMe).
- GPU recomendadas: Apple M5 Ultra (512 GB, Metal 4.1 NAX) es el objetivo principal. Existe variante para Apple M3 Ultra 512 GB (`SiOQ-L0-msimd`) y variantes para M5 Ultra 256 GB (DynaMoE 2.1bpw y Static 2.9bpw).
- GPU consumer: no cabe en GPUs consumer (RTX 4090, etc.) por el tamaño del pack; el diseño es exclusivo de memoria unificada de Apple Silicon de gama alta.
- Opciones de despliegue: `tensorfold-dsv41 serve` (runtime TensorFold, rama `sioq`), con flags `--parallel 4 --context 1048576 --vision --vision-max-images 16 --prompt-cache-gib 8`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frío de 10,7 s; decode de 37,9 tok/s sin drafter y hasta 122,6 tok/s con DSpark MTP; prefill de 646,9 a 1.541,3 tok/s; agregado de 223,9 tok/s con 4 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Tamano del pack | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax (este) | 286,81 GiB, 20 shards SiOQ | 1.048.576 tokens | 93,0% en suite 228; 106,5 tok/s en codigo con MTP | MIT | Hugging Face (unigilby) |
| DeepSeek-V4.1-Flash-1214-SiOQ-L0-msimd | No disponible | No disponible | Paridad 24/24 con L0-nax | MIT | Hugging Face (unigilby), para M3 Ultra 512 GB |
| DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax | No disponible (objetivo 256 GB) | No disponible | 91,7% en suite 228; acuerdo 97,8% vs L0 | MIT | Hugging Face (unigilby), para M5 Ultra 256 GB |
| DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-nax | No disponible (objetivo 256 GB + 48 GiB hot) | No disponible | 91,7% en suite 228; acuerdo 98,7% vs L0 | MIT | Hugging Face (unigilby), para M5 Ultra 256 GB |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está empaquetado exclusivamente para Apple Silicon con Metal 4.1 NAX; no es utilizable en GPUs NVIDIA/AMD ni con runtimes estándar (vLLM, llama.cpp, TGI, Ollama).
- Requiere el runtime propietario `tensorfold-dsv41` de la rama `sioq` de TensorFold, con variables de entorno experimentales (`TF_EXPERIMENTAL=deepseek`, entre otras); no hay garantía de estabilidad de API.
- El pack no incluye las tablas Engram: son un repositorio compañero separado de 188,834 GiB que debe descargarse y montarse en NVMe para el rendimiento anunciado.
- Los benchmarks proceden del autor del pack y de su suite interna de 228 items; no hay evaluación independiente publicada.
- La licencia MIT aplica al pack, pero conviene verificar las condiciones del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- Riesgo de alucinación no cuantificado en la informacion disponible; como cualquier modelo generativo, requiere validación en producción.
- Idiomas soportados no disponibles: la model card no declara cobertura multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (14 de diciembre de 2026): es un artefacto reciente y sin validación comunitaria.
- El contexto máximo anunciado (1.048.576 tokens) solo se ha verificado en NIAH hasta 114.062 tokens; el comportamiento más allá de esa longitud no está documentado.
- El rendimiento con cuantizaciones alternativas (2.9bpw, DynaMoE) muestra una caída de 1,3 puntos porcentuales en la suite de calidad frente al pack lossless.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Tablas Engram compañeras: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-engram
- Variante M3 Ultra 512 GB: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-msimd
- Variante M5 Ultra 256 GB DynaMoE: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-nax
- Variante M5 Ultra 256 GB Static: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax
