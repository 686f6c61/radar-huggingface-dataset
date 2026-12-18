# Xylolabs/Arete-27B-Tenstorrent-Tensix

## Resumen

Arete-27B-Tenstorrent-Tensix es una cuantizacion del modelo NousResearch/Arete-27B (a su vez un ajuste supervisado de Qwen/Qwen3.8-27B) empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El autor es Xylolabs, que publica el modelo bajo licencia Apache 2.0 con pesos en formato safetensors organizados como tiles Tensix empaquetados, con una precision por carpeta.

El modelo resuelve el problema de ejecutar un LLM de 27.000 millones de parametros sobre aceleradores Tenstorrent, donde el formato nativo es block floating point (bfloat4_b y bfloat8_b) y no el BF16/FP16 habitual en GPU. Ofrece dos variantes: BFP4 (18,572 GB empaquetados, KL medio de 0,02909 frente a BF16) y BFP8 (31,927 GB, KL de 0,00071), lo que permite elegir entre huella reducida y fidelidad numerica casi exacta.

Su relevancia actual radica en que demuestra inferencia de un modelo de 27B en hardware no-GPU con metricas publicadas de throughput, consumo y energia por token (por ejemplo, 52,75 tok/s sostenidos con 4 chips Blackhole en BFP4 a 262,2 W).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B, con atencion y capas DeltaNet) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en block floating point; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL incluye WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, un ajuste supervisado de Qwen/Qwen3.8-27B. La model card menciona explicitamente capas de atencion, DeltaNet y MLP como los bloques cuantizados a bfloat4_b o bfloat8_b, mientras que el resto de pesos (incluida la LM head en BFP4) permanece en bf16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica principal es el pipeline de cuantizacion block floating point orientado a Tensix: los pesos se empaquetan como tiles nativos de la NPU con una precision por carpeta, y se publica una herramienta (`tensix-bfp-gptq`) para desempaquetar de vuelta a BF16. La fidelidad se mide con divergencia KL sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat. En BFP4 el KL medio es 0,02909; en BFP8, 0,00071. Ademas, la decodificacion greedy de 32 tokens coincide 32/32 con transformers, con PCC por capa >= 0,999975.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y conversacion con plantilla de chat (la evaluacion KL incluye modo chat-templated).
- Capacidades heredadas del modelo base Qwen3.8-27B y del ajuste de NousResearch; no se detallan en la informacion disponible cuales son exactamente.
- Soporte multilingue parcialmente evidenciado por la evaluacion en ingles (WikiText-2) y coreano (Wikipedia); no hay lista oficial de idiomas.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se menciona modo thinking ni etiquetas think en la model card.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un LLM de 27B en aceleradores Wormhole o Blackhole usando `tensix-runner`, sin necesidad de GPU NVIDIA, con吞吐 medido de 21 a 52 tok/s segun numero de chips y precision.
- Servicio de chat en produccion con restricciones de energia: la variante BFP4 con 4 chips Blackhole consume 262,2 W y 4,971 J/tok, adecuada para entornos donde el consumo por token es un criterio de diseno.
- Evaluacion y prototipado en BFP8: con KL de 0,00071 frente a BF16, es la opcion para tareas sensibles a la fidelidad numerica (generacion larga, analisis de codigo) donde la perdida de calidad de BFP4 no es aceptable.
- Investigacion en cuantizacion block floating point: el par de variantes BFP4/BFP8 con metricas KL publicadas sirve como referencia reproducible para estudiar el impacto de precisiones bajas en modelos de 27B.
- Despliegue edge o on-premise con huella reducida: los 18,572 GB de BFP4 permiten alojar el modelo en un nodo Tenstorrent de un solo chip con 21,09 tok/s de decodificacion y 84,9 W.
- Integracion en pipelines de generacion de texto por lotes: el prefill pp512 alcanza 1.019 tok/s en un chip Blackhole y 2.176 tok/s en cuatro, util para procesar prompts largos en tareas de resumen o clasificacion.
- Conversacion multilingue en ingles y coreano: la evaluacion KL cubre ambos idiomas, lo que respalda su uso en aplicaciones que requieran esas dos lenguas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| bfp4-packed | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| bfp4-packed | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| bfp8-packed | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| bfp8-packed | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

Fidelidad respecto a BF16 (KL medio sobre 16.240 posiciones):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| bfp4-packed | 18,572 | 0,02909 |
| bfp8-packed | 31,927 | 0,00071 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole); el modelo no esta pensado para GPU convencional en su formato empaquetado.
- Huella de almacenamiento: 18,572 GB para `bfp4-packed/` y 31,927 GB para `bfp8-packed/` (tamano del repo en Hugging Face: 47,0 GB).
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c (limite de placa de 180 W).
- Potencia observada: de 84,9 W (1 chip, BFP4) a 281,6 W (4 chips, BFP8).
- Throughput de decodificacion: 21,09 tok/s en 1 chip BFP4 hasta 52,75 tok/s sostenidos en 4 chips BFP4.
- No cabe en GPU de consumo en formato nativo Tensix; para GPU habria que desempaquetar a BF16 con `tensix-bfp-gptq`, y en ese caso no se proporcionan requisitos de VRAM.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: los valores de la tabla de benchmarks (prefill pp512, decode tg128, decode d4096 y sostenido) son las unicas cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tenstorrent-Tensix (BFP4) | 27B | no disponible | Tiles Tensix BFP4, Tenstorrent | Apache 2.0 | Hugging Face, 102 descargas |
| Arete-27B-Tenstorrent-Tensix (BFP8) | 27B | no disponible | Tiles Tensix BFP8, Tenstorrent | Apache 2.0 | Hugging Face, 102 descargas |
| NousResearch/Arete-27B | 27B | no disponible | BF16, GPU generica | no disponible en la informacion | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B | 27B | no disponible | BF16, GPU generica | no disponible en la informacion | Hugging Face (modelo original) |

La comparativa se limita a la familia de origen porque no se han proporcionado datos de modelos alternativos de otros autores. La diferencia clave entre las dos variantes de Xylolabs es el compromiso tamano/fidelidad: BFP4 reduce el peso a 18,572 GB con KL de 0,02909, mientras que BFP8 ocupa 31,927 GB con KL de 0,00071.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL medio de 0,02909), que puede acumularse en generaciones largas o tareas de alta precision.
- El modelo esta empaquetado para Tensix; no es directamente ejecutable en GPU, CPU ni otros aceleradores sin desempaquetar a BF16.
- No se dispone de lista oficial de idiomas ni de evaluaciones de sesgo; la unica evidencia multilingue es la evaluacion KL en ingles y coreano.
- No hay datos publicados de benchmarks de tareas (razonamiento, codigo, matematicas), por lo que el rendimiento cualitativo del modelo base no esta verificado en esta ficha.
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplican las limitaciones habituales de un LLM de 27B.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de marcas indica que es un proyecto comunitario independiente no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las modificaciones respecto al modelo base se documentan en el fichero `NOTICE`, que conviene revisar antes de redistribuir.
- El numero de descargas (102) y de likes (0) es bajo, lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
