# Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-GGUF es una cuantización GGUF en 4 bits (Q4_K_M) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Tyne-kor. Se trata de un finetune de tipo "abliterated" o "heretic" en el que se han reducido drásticamente las negativas del modelo base a responder peticiones consideradas dañinas, manteniendo una divergencia KL baja respecto al original. El resultado se distribuye en formato GGUF para llama.cpp y motores compatibles, con el objetivo de que pueda ejecutarse en GPU de consumo combinadas con RAM del sistema.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B de parámetros nominales y aproximadamente 3B activos por token, según la nomenclatura A3B. El repositorio declara 56.376.690.560 parámetros totales en safetensors, lo que sugiere que el recuento nominal no coincide con el real. Incorpora capacidades de visión (pipeline image-text-to-text), una tabla de n-gramas de 11,5 GB para decodificación especulativa y un drafter MTP separado.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE grande con visión, una modificación deliberada para eliminar rechazos y un empaquetado GGUF con cuantización por tensor e imatrix propia, pensado para hardware heterogéneo. Es una pieza orientada a experimentación y despliegue local, no a producción sujeta a políticas de contenido estrictas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con visión, GDN, hyper-connections y capa MTP; detalles completos no disponibles |
| Parametros totales | 56.376.690.560 (safetensors); nominal 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama-server; máximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (principal), Q8_0 (drafter MTP y salida), IQ4_XS, Q4_K, Q5_K, Q6_K, IQ4_NL, BF16 y F16 (mmproj) según tensor |
| Idiomas soportados | Inglés (en) y coreano (ko) declarados; cobertura multilingüe real no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados por capa más un experto compartido, con proyecciones de atención, GDN (probablemente gated delta network o similar), hyper-connections y una capa MTP (multi-token prediction) para decodificación especulativa. El finetune Heretic modifica únicamente la proyección de salida de atención y el `down_proj` del experto compartido de cada capa; los 256 expertos enrutados, la tabla de n-gramas y la capa MTP permanecen intactos.

El proceso de reducción de rechazos se realizó con Heretic 2.1.0, usando ARA (LoRA de rango 50) y 100 ensayos de Optuna, seleccionando el ensayo 78. La evaluación de Heretic, medida sobre el modelo BF16 antes de cuantizar, muestra que las negativas ante 100 prompts dañinos cayeron de 88 a 5 (aproximadamente un 94% menos), con una divergencia KL de 0,0619 frente al original en 100 prompts inocuos. La conversión a GGUF se hizo con `convert_hf_to_gguf.py` de llama.cpp build b12987 y `llama-quantize` en Q4_K_M, con una imatrix propia calculada sobre 795 fragmentos de 512 tokens (prosa en inglés y coreano, código e instrucciones), 633 entradas.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y coreano.
- Razonamiento con modo "thinking" configurable mediante `enable_thinking` y `reasoning_effort` (low, high, xhigh; por defecto high).
- Comprensión de imágenes: pipeline image-text-to-text con mmproj F16 o BF16.
- Codificación y matemáticas: capacidad esperable por herencia del modelo base, sin benchmarks publicados en esta ficha.
- Decodificación especulativa mediante drafter MTP Q8_0 y tabla de n-gramas integrada.
- API compatible con OpenAI en llama-server (`/v1`).
- Sin rechazos en la gran mayoría de prompts dañinos según la evaluación de Heretic (5 de 100).

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el modelo reparte expertos y tabla de n-gramas entre VRAM y RAM del sistema, lo que permite ejecutarlo en equipos con 16-24 GB de VRAM y 32-48 GB de RAM.
- Investigación sobre alineación y rechazos: permite estudiar el comportamiento de un modelo con las negativas reducidas manteniendo una KL baja respecto al original, útil para analizar sesgos de seguridad y mecanismos de refusal.
- Asistente conversacional en inglés y coreano: suitable para prototipos de atención al cliente o asistentes internos donde el contenido no esté sujeto a filtros estrictos.
- Procesamiento de documentos con imágenes: la modalidad visión permite extraer información de capturas, diagramas o formularios en flujos locales.
- Generación de código en entornos de desarrollo: puede integrarse en pipelines locales con llama-server y API compatible con OpenAI, aunque sin benchmarks publicados que garanticen su calidad en HumanEval.
- Evaluación comparativa de cuantizaciones: la estructura por tensor idéntica a la UD-Q4_K_M de unsloth facilita comparar el efecto de la cuantización y del finetune Heretic sobre el mismo modelo base.
- Experimentación con decodificación especulativa: el drafter MTP y la tabla de n-gramas permiten medir aceleraciones en distintos hardware.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Negativas en 100 prompts dañinos de Heretic | 88 / 100 | 5 / 100 |
| Divergencia KL frente al original en 100 prompts inocuos | 0 (por definición) | 0,0619 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. El recuento de negativas no se volvió a medir sobre el archivo de 4 bits.

## Requisitos de hardware

- VRAM estimada: aproximadamente 40 GB en total entre VRAM y RAM para el conjunto Q4_K_M más tabla de n-gramas.
- Puntos de partida orientativos (calculados, no medidos) para `--n-cpu-moe` con 40 capas: 8 GB VRAM → N≈36; 12 GB → N≈29; 16 GB → N≈21; 24 GB → N≈4; 32 GB o más → N=0.
- RAM recomendada: 32 GB mínimo, 48 GB recomendado.
- GPU compatibles: NVIDIA RTX 20/30/40/50, AMD, Apple Silicon y CPU. La versión NVFP4 del mismo finetune requiere RTX 50 (Blackwell).
- Despliegue: llama.cpp build b12987 o superior; el motor Strata en versión 0.2.25 aún no soporta Qwen4 de forma nativa, aunque una compilación desde el PR #7774 leyó los archivos correctamente.
- Aceleración: drafter MTP Q8_0 con `--spec-type draft-mtp` cuando el modelo completo cabe en VRAM.
- Latencia y throughput: medidos en un NVIDIA GB10 (DGX Spark) con 17 de 23 preguntas y thinking desactivado; los datos concretos de la tabla de medición no están completos en la información disponible. En otros equipos los valores diferirán.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-GGUF (este) | 56,4B totales, ~3B activos | 32.768 en ejemplo | Apache 2.0 | GGUF Q4_K_M | Finetune sin rechazos, visión, MTP |
| Qwen4-35B-A3B (base) | 56,4B totales, ~3B activos | No disponible | Apache 2.0 | Safetensors | Modelo original con rechazos estándar |
| Qwen4-35B-A3B-NVFP4-Heretic-Basalt | 56,4B totales, ~3B activos | No disponible | Apache 2.0 | NVFP4 | Mismo finetune, solo RTX 50 |
| UD-Q4_K_M de unsloth (Qwen4-35B-A3B) | 56,4B totales, ~3B activos | No disponible | Apache 2.0 | GGUF Q4_K_M | Cuantización de referencia con la misma estructura por tensor |

## Limitaciones y advertencias

- Modelo deliberadamente "uncensored": responde a un 95% de prompts dañinos según la evaluación de Heretic, lo que lo hace inadecuado para aplicaciones con requisitos de moderación o cumplimiento normativo.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto; no debe desplegarse en entornos públicos sin filtros adicionales.
- Solo se declaran inglés y coreano; el rendimiento en castellano no está verificado y podría ser deficiente.
- La evaluación de rechazos se hizo sobre BF16, no sobre el archivo Q4_K_M; el comportamiento real en 4 bits puede diferir.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados, por lo que la calidad general no está cuantificada.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir políticas de plataformas o normativas locales; la responsabilidad recae en el desplegador.
- El modelo requiere hardware relativamente exigente (aproximadamente 40 GB entre VRAM y RAM) y llama.cpp b12987 o superior; versiones anteriores pueden no leer los archivos.
- La tabla de n-gramas de 11,5 GB debe descargarse como segunda parte; algunas herramientas pueden no gestionarla correctamente.
- El modo `reasoning_effort: "off"` entra en conflicto con el valor por defecto de llama-server y devuelve error.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión NVFP4 del mismo finetune: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Motor Strata: https://github.com/Niko1221/Strata
- Pull request de soporte Qwen4 en Strata: https://github.com/Niko1221/Strata/pull/7774
