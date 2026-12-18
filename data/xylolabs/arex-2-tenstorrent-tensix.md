# Xylolabs/AREX-2-Tenstorrent-Tensix

## Resumen
AREX-2-Tenstorrent-Tensix es una version cuantizada del modelo BAAI/AREX-2 (un fine-tune orientado a agentes de Qwen/Qwen3.8-27B), empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc., y su proposito es permitir ejecutar un modelo multimodal de tipo image-text-to-text sobre aceleradores Tensix usando formatos de bloque de punto flotante (bfloat4_b y bfloat8_b) en lugar de los habituales safetensors en BF16/FP16.

El modelo base es un transformer con atencion y capas DeltaNet (arquitectura hibrida) de aproximadamente 27B parametros, y el paquete ofrece dos variantes empaquetadas: BFP4 (18,572 GB) con KL media de 0,03640 frente a BF16, y BFP8 (31,927 GB) con KL media de 0,00082. La relevancia actual radica en que demuestra inferencia de un modelo de ~27B en hardware no-GPU (Blackhole p300c con limite de 180 W por placa), con metricas de rendimiento y energia publicadas, lo que lo convierte en una referencia para despliegue en aceleradores de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion y DeltaNet (hibrida), segun la model card del paquete |
| Parametros totales | No disponible de forma explicita; el modelo base se describe como Qwen/Qwen3.8-27B, por lo que se infiere ~27B (dato no confirmado en la ficha) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b (BFP4) y bfloat8_b (BFP8), con el resto de capas en bf16 |
| Idiomas soportados | No disponible (la evaluacion KL incluye WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 (coincide con el modelo base; modificaciones en NOTICE) |
| Formato de pesos | Tiles Tensix empaquetados (packed Tensix tiles) en carpetas `bfp4-packed/` y `bfp8-packed/`; el repo incluye safetensors como tag, y se puede desempaquetar a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento
El modelo base BAAI/AREX-2 es un fine-tune de Qwen/Qwen3.8-27B orientado a agentes, con una arquitectura que combina atencion clasica y capas DeltaNet (un mecanismo de atencion lineal/recurrente). El paquete de Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento mediante GPTQ con formatos de bloque de punto flotante propios de Tensix, donde atencion, DeltaNet y MLP se cuantizan a bfloat4_b o bfloat8_b y el resto de capas (incluida la LM head en BFP4) permanecen en bf16.

La evaluacion de la cuantizacion se realiza midiendo la divergencia KL respecto a BF16 sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat. Los resultados publicados son 0,03640 de KL media para BFP4 y 0,00082 para BFP8. El empaquetado usa tensix-bfp-gptq y la ejecucion se hace con tensix-runner y tensix-kernels sobre TT-NN 0.83.0; la decodificacion greedy-32 coincide con transformers (32/32) con PCC por capa >= 0,999972.

## Capacidades
- Generacion de texto y razonamiento en modo conversacional (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados: la model card indica que las ejecuciones con `--image` funcionan en Blackhole con tensix-runner 75a66da o posterior.
- Fine-tune orientado a agentes sobre el modelo base, segun la descripcion de BAAI/AREX-2 como "agent fine-tune".
- Capacidades multilingues: no disponibles de forma explicita; la evaluacion cubre ingles (WikiText-2) y coreano.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia en aceleradores Tenstorrent: desplegar un modelo de ~27B en Wormhole o Blackhole sin GPU, usando `bfp4-packed/` para minimizar huella (18,572 GB) o `bfp8-packed/` cuando se prioriza fidelidad (KL 0,00082).
- Servicio de chat multimodal en edge: el pipeline image-text-to-text permite atender consultas con imagen y texto en un TT-QuietBox 2 con hasta 4 chips, con throughput de decodificacion de 45,73 tok/s en 4 chips.
- Evaluacion de cuantizacion en produccion: usar los datos de KL (16.240 posiciones, WikiText-2 y Wikipedia coreana) como referencia para decidir entre BFP4 y BFP8 segun tolerancia a degradacion.
- Investigacion en formatos de bloque de punto flotante: el paquete sirve como caso practico de GPTQ con bfloat4_b/bfloat8_b y de empaquetado en tiles Tensix, reproducible con tensix-bfp-gptq.
- Despliegue con restriccion energetica: en Blackhole p300c (180 W por placa) el modelo BFP4 en 1 chip consume 77,9 W y 3,529 J/tok, adecuado para entornos con presupuesto termico o electrico limitado.
- Escalado por tensor parallelism: las configuraciones de 2 y 4 chips (TP2 y TP4) permiten aumentar prefill (de 1.008,12 a 1.785,25 tok/s en pp512) y decodificacion (de 21,45 a 45,73 tok/s en tg128) segun demanda.
- Conversion y portabilidad: desempaquetar a BF16 con `tensix_bfp.packed unpack` para inspeccionar pesos, validar contra transformers o reempaquetar con otra precision.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card (Blackhole p300c, limite 180 W por placa, batch 1, decodificacion trazada sin MTP, tensix-runner ce67aea/f80b900 y tensix-kernels 02d7470 sobre TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.008,12 | 21,45 | 20,99 | 22,08 | 77,9 | 3,529 |
| `bfp4-packed/` | 2 | 1.599,82 | 31,85 | 31,36 | 33,58 | 143,4 | 4,270 |
| `bfp4-packed/` | 4 | 1.785,25 | 45,73 | 45,41 | 52,70 | 264,6 | 5,020 |

Calidad de cuantizacion (KL media frente a BF16 sobre 16.240 posiciones):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b; resto bf16 | 18,572 | 0,03640 |
| `bfp8-packed/` | Atencion, DeltaNet y MLP en bfloat8_b; resto bf16 | 31,927 | 0,00082 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para detalles y comparativas, pero su contenido no se incluye en la informacion proporcionada.

## Requisitos de hardware
- VRAM/espacio de pesos: 18,572 GB para `bfp4-packed/` y 31,927 GB para `bfp8-packed/` (tamanos empaquetados en disco); el repo completo ocupa 47,0 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole). Las mediciones publicadas son sobre Blackhole p300c (180 W por placa) y TT-QuietBox 2.
- Configuraciones medidas: 1 chip (77,9 W), 2 chips en TP2 (143,4 W) y 4 chips en TP4 (264,6 W) para BFP4.
- GPU consumer: no aplica; el paquete esta en formato de tiles Tensix y requiere desempaquetado a BF16 para usarse en otro hardware.
- Despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; decodificacion de 21,45 tok/s (1 chip) a 45,73 tok/s (4 chips) en tg128, y prefill de 1.008,12 a 1.785,25 tok/s en pp512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-Tenstorrent-Tensix (BFP4) | ~27B (base Qwen3.8-27B, no confirmado) | No disponible | Tiles Tensix bfloat4_b/bfloat8_b, NPU Tenstorrent | Apache 2.0 | 18,572 GB, KL 0,03640, 21,45-45,73 tok/s segun chips |
| Xylolabs/AREX-2-Tenstorrent-Tensix (BFP8) | ~27B (base Qwen3.8-27B, no confirmado) | No disponible | Tiles Tensix bfloat8_b, NPU Tenstorrent | Apache 2.0 | 31,927 GB, KL 0,00082 |
| BAAI/AREX-2 | No disponible | No disponible | Pesos originales del modelo base | Apache 2.0 (heredada) | Fine-tune de agentes de Qwen/Qwen3.8-27B |
| Qwen/Qwen3.8-27B | ~27B (segun nombre) | No disponible | Pesos estandar | No disponible en la informacion | Modelo base original |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- El paquete esta empaquetado en tiles Tensix: no es directamente cargable en GPUs ni en frameworks estandar sin desempaquetar a BF16 con tensix-bfp-gptq.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03640 frente a BF16, tres ordenes de magnitud mayor que BFP8 (0,00082); para tareas sensibles a fidelidad conviene BFP8.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni datos de sesgo o alucinacion en la informacion disponible.
- Los idiomas soportados no estan documentados; la evaluacion solo cubre ingles y coreano.
- La longitud de contexto no esta indicada en la ficha.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las cifras de rendimiento corresponden a configuraciones concretas (Blackhole p300c, batch 1, decodificacion trazada sin MTP, versiones especificas de tensix-runner, tensix-kernels y TT-NN 0.83.0) y pueden variar con otras versiones o cargas.
- El soporte de imagen requiere tensix-runner 75a66da o posterior; versiones anteriores no lo cubren.
- Uso comercial permitido por la licencia Apache 2.0, pero deben respetarse las condiciones del modelo base BAAI/AREX-2 y de Qwen/Qwen3.8-27B.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Recursos graficos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
