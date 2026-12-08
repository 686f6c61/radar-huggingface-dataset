# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-2.25bpw es una cuantizacion extrema del modelo Qwen4-35B-A3B, desarrollada por Xylolabs mediante su formato propietario Sushi STQ (Sushi Ternary Quantization) a 2,25 bits por peso. El modelo base, Qwen4-35B-A3B, es un modelo MoE (Mixture of Experts) de la familia Qwen4 de Alibaba, con arquitectura hibrida que combina atencion lineal y atencion dispersa, disenado para inferencia eficiente y aplicaciones agenticas de largo horizonte. Esta version cuantizada reduce el backbone de lenguaje completo, la torre de vision, el drafter MTP y una tabla n-gram por capa a un formato que cabe en memoria unificada de Apple Silicon de 16-24 GB.

El interes de esta ficha radica en que representa un caso de cuantizacion agresiva por debajo de 4,5 bits por peso, orientada a hardware de consumo (Apple Silicon) donde el modelo original no cabria. La cuantizacion emplea tecnicas de Full-Hessian LDLQ por experto, refit ponderado por Hessian y alineacion de escala KL de extremo a extremo, con el objetivo de preservar la fidelidad de las probabilidades logaritmicas respecto al BF16 original.

El modelo conserva la modalidad image-text-to-text del original y esta publicado bajo licencia Apache 2.0. Su relevancia actual es la de permitir ejecutar localmente un MoE de ~27,4 mil millones de parametros reales en un Mac con memoria unificada limitada, a costa de una degradacion medible en la divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa), transformer con DeltaNet y torre de vision |
| Parametros totales | 27.413.622.163 (~27,4 mil millones) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, ~3 mil millones activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ 2,25 bpw (PAIR1 K=1,5 a 3,5 en expertos enrutados; SPEC1 K=6,0 en atencion densa/DeltaNet/expertos compartidos; 8-bit group_size=64 affine en embeddings, LM head, router y proyecciones pequenas; BF16 en tabla n-gram) |
| Idiomas soportados | no disponible (la model card menciona evaluacion en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 54,0 GB; 50,25 GiB totales, 12,106 GiB de pesos GPU residentes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con un hibrido de atencion lineal y atencion dispersa, disenada para inferencia eficiente. Incluye un mecanismo DeltaNet, expertos compartidos, proyecciones PLE, una torre de vision y un drafter MTP (Multi-Token Prediction) para decodificacion especulativa. La cuantizacion de Xylolabs preserva todos los modulos: backbone de lenguaje, torre de vision (`model-trunk.safetensors`), drafter MTP (`mtp-0.safetensors`) y una tabla n-gram por capa en BF16 sin perdida (`ngram-00000..00010.safetensors`).

El proceso de cuantizacion aplica Full-Hessian LDLQ por experto con ventana 16 (`pair1-w16-v1`), refit ponderado por Hessian (`svh`) y alineacion de escala KL de extremo a extremo. Los expertos enrutados usan precision mixta PAIR1 con K entre 1,5 y 3,5 mediante MCKP asimetrico global sobre 5-6 grupos. La atencion densa, DeltaNet, expertos compartidos y proyecciones PLE usan SPEC1 K=6,0. Embeddings, LM head, router y proyecciones pequenas se cuantizan a 8 bits con group_size=64 y Block-OBS con Hessian completa. El drafter MTP usa PAIR1 K=4,0 con n=64. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Razonamiento y codigo: la model card menciona evaluacion en fragmentos de codigo retenidos.
- Capacidades de vision: incluye torre de vision completa en la cuantizacion.
- Capacidades multilingues: se menciona evaluacion en coreano; el resto de idiomas no esta detallado.
- Decodificacion especulativa mediante drafter MTP incluido en el paquete.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base Qwen4 esta disenado para aplicaciones agenticas de largo horizonte, aunque no se detalla en esta cuantizacion.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta disenado para Macs con 16-24 GB de memoria unificada, usando `sushi serve` para cargar los 12,1 GiB de pesos GPU residentes y transmitir la tabla n-gram de 40,6 GiB. Adecuado para desarrolladores que quieren probar un MoE grande sin GPU dedicada.
- Prototipado de asistentes multimodales: al conservar la torre de vision, permite experimentar con tareas image-text-to-text en local antes de escalar a la API de Qwen Cloud.
- Evaluacion de tecnicas de cuantizacion: util como referencia practica para estudiar el impacto de STQ a 2,25 bpw frente a las variantes de 3 y 4 bpw del mismo autor, comparando divergencia KL y acuerdo top-1.
- Generacion de codigo asistida en local: la model card reporta evaluacion en fragmentos de codigo retenidos (KL 0,146 y top-1 80,66% en held-out), lo que permite usar el modelo para autocompletado o generacion de codigo con calidad degradada pero funcional en hardware de consumo.
- Educacion e investigacion: permite a investigadores sin acceso a clusters ejecutar un MoE de ~27 mil millones de parametros para experimentos de interpretabilidad o evaluacion de robustez.
- Desarrollo de pipelines de decodificacion especulativa: el drafter MTP incluido permite experimentar con tecnicas de aceleracion de inferencia en un entorno controlado.
- Pruebas de despliegue con `sushi`: sirve como banco de pruebas para el runtime `beamivalice/sushi` con soporte Qwen4 STQ PAIR1/SPEC1 en macOS.

## Benchmarks y rendimiento

La model card reporta divergencia KL y acuerdo top-1 frente a log-probabilidades exactas en PyTorch BF16, no benchmarks estandar como MMLU o HumanEval. Se presentan los datos de la variante 2,25 bpw y sus hermanas para comparacion interna:

| Pack | Pesos GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27% | 0,025427 / 92,50% | 0,053775 / 88,80% |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72% | 0,042563 / 90,48% | 0,083656 / 86,00% |
| Xylolabs 2,25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91% | 0,084552 / 87,54% | 0,146374 / 80,66% |

KL de prompt estandar-4: 0,099739 (85,87% top-1). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,106 GiB de pesos GPU residentes mas 40,6 GiB de tabla n-gram transmitida; total del repo 50,25 GiB.
- Hardware objetivo: Apple Silicon con 16-24 GB de memoria unificada.
- GPU dedicadas: no aplicable segun la model card; el runtime `sushi` esta orientado a macOS sobre Apple Silicon.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 16-24 GB; no se documenta soporte para GPUs NVIDIA consumer.
- Opciones de despliegue: `sushi serve` (beamivalice/sushi, version 1.9.2 o superior con soporte Qwen4 STQ PAIR1/SPEC1). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-2.25bpw | ~27,4 mil millones | no disponible | Apache 2.0 | safetensors STQ | Hugging Face, runtime sushi |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-3bpw | ~27,4 mil millones | no disponible | Apache 2.0 | safetensors STQ | Hugging Face |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-4bpw | ~27,4 mil millones | no disponible | Apache 2.0 | safetensors STQ | Hugging Face |
| Qwen4-35B-A3B (base) | ~27,4 mil millones | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face, vLLM, SGLang, TokenSpeed |

Las tres cuantizaciones comparten arquitectura y licencia; difieren en tamano (12,1 / 14,9 / 18,7 GiB de pesos GPU) y en fidelidad (KL media 0,131 / 0,072 / 0,044). La 2,25 bpw es la mas agresiva y la unica que apunta explicitamente a 16 GB de memoria unificada.

## Limitaciones y advertencias

- Degradacion medible: la KL media de 0,131 y el acuerdo top-1 de 83,91% en WikiText-2 indican una divergencia notable respecto al BF16 original; no es adecuada para tareas que requieran maxima fidelidad.
- Dependencia de runtime: requiere `sushi` en Apple Silicon macOS; no es compatible directamente con vLLM, llama.cpp ni transformers estandar sin conversion.
- Tabla n-gram transmitida: 40,6 GiB deben transmitirse desde disco, lo que puede afectar la latencia y requiere almacenamiento rapido.
- Idiomas: solo se documenta evaluacion en coreano ademas del ingles implicito; el rendimiento en castellano no esta verificado.
- Sesgos y alucinacion: no se documentan sesgos especificos, pero la cuantizacion agresiva puede aumentar la tasa de alucinacion respecto al modelo base.
- Tool calling y agentes: no se confirma soporte en esta cuantizacion, aunque el modelo base este orientado a uso agentico.
- Licencia: Apache 2.0 permite uso comercial, pero el runtime `sushi` puede tener sus propias condiciones.
- Actualizacion de config: el 2026-12-06 se cambio `expert_quant.k` de 3,5 a 4 para cargar bajo `sushi 1.9.2`; versiones anteriores del runtime pueden no cargar el modelo correctamente.
- Contexto: la longitud de contexto del modelo base no se detalla en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Variante 4bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Repositorio del runtime sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
