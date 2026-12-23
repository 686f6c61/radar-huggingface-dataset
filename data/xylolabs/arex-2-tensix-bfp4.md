# Xylolabs/AREX-2-Tensix-BFP4

## Resumen

AREX-2-Tensix-BFP4 es una cuantización de precisión mixta en formato block floating point (BFP) del modelo multimodal BAAI/AREX-2, un fine-tune orientado a agentes construido sobre Qwen/Qwen3.8-27B. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent, y está empaquetado específicamente como tiles Tensix para las NPU Wormhole y Blackhole de Tenstorrent, con un formato por carpeta (`bfp4-packed/` y `bfp8-packed/`). La pipeline declarada es image-text-to-text, de modo que el modelo acepta entradas de imagen y texto.

La relevancia de esta release es de infraestructura más que de modelado: permite ejecutar un modelo de aproximadamente 27.000 millones de parámetros sobre aceleradores Tensix con pesos comprimidos a `bfloat4_b` en atención, DeltaNet y MLP, manteniendo el LM head en `bfloat8_b` y el resto en `bf16`. Según la model card, la carpeta BFP4 ocupa 18,572 GB empaquetada con una KL media de 0,03640 frente a BF16, mientras que la BFP8 ocupa 31,927 GB con una KL media de 0,00082. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (híbrida, según referencia a "Attention, DeltaNet & MLP" en la model card); deriva de Qwen/Qwen3.8-27B |
| Parametros totales | no disponible (la model card no declara el recuento; el repo pesa 47,0 GB pero no se infiere tamaño de pesos a partir del recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se reporta rendimiento con `d4096`, sin especificar la ventana máxima) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atención, DeltaNet y MLP en BFP4), `bfloat8_b` (LM head y capas en BFP8), `bf16` para el resto |
| Idiomas soportados | no disponible en la model card; la evaluación KL incluye WikiText-2 y Wikipedia en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix-bfp-gptq`; el repo declara librería `transformers` y tags `safetensors` |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 es un fine-tune para agentes de Qwen/Qwen3.8-27B; esta release no reentrena el modelo, sino que aplica cuantización post-entrenamiento de tipo GPTQ en block floating point y reempaqueta los pesos como tiles Tensix. La model card distingue tres bloques cuantizados: atención, DeltaNet y MLP. La mención explícita a DeltaNet sugiere un diseño híbrido que combina atención con capas de estado recurrente lineal, aunque no se detalla la proporción ni el número de capas.

No se publican en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), ni detalles del procedimiento de cuantización más allá de la precisión asignada por bloque. La validación de la cuantización se hace por divergencia KL: 16.240 posiciones sobre WikiText-2 test y Wikipedia en coreano, en plantilla plana y con plantilla de chat, con KL media de 0,03640 para BFP4 y 0,00082 para BFP8. También se reporta coincidencia greedy-32 de 32/32 frente a `transformers` en todas las configuraciones medidas, con PCC por capa >= 0,999972.

## Capacidades

- Generación de texto y razonamiento conversacional, con soporte de plantilla de chat (la evaluación KL incluye modo chat-templated).
- Entrada multimodal de imagen y texto: la pipeline es image-text-to-text y la model card indica que las ejecuciones con `--image` funcionan en Blackhole con `tensix-runner` v0.2.0 o superior.
- Capacidades de agente heredadas del fine-tune BAAI/AREX-2 sobre Qwen3.8-27B, aunque la model card no enumera funciones concretas de tool calling ni multi-step reasoning.
- Ejecución en NPU Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tensix-kernels` sobre TT-NN 0.83.0.
- Desempaquetado a BF16 para inspección o ejecución fuera de Tensix mediante `tensix-bfp-gptq`.
- Multilingüismo: no se declara lista de idiomas; la evaluación cubre inglés (WikiText-2) y coreano.

## Casos de uso

- Inferencia multimodal en NPU Tenstorrent: desplegar un modelo de ~27B con entrada de imagen y texto sobre TT-QuietBox 2 (Blackhole), usando la carpeta `bfp4-packed/` para maximizar el throughput por vatio en lugar de recurrir a GPUs.
- Servicio de chat de baja potencia: con 1 chip Blackhole y BFP4 se obtienen 21,45 tok/s en `tg128` con 77,9 W y 3,529 J/tok, un perfil adecuado para asistentes internos con presupuesto energético restringido.
- Escalado horizontal en clúster Tensix: la carpeta BFP4 escala de 1 a 4 chips pasando de 21,45 a 45,73 tok/s en `tg128` y de 1.008,12 a 1.785,25 tok/s en `pp512`, útil para servir varios usuarios concurrentes con réplicas por nodo.
- Evaluación de precisión de cuantización: usar las dos carpetas como referencia para medir el impacto de `bfloat4_b` frente a `bfloat8_b` (KL 0,03640 frente a 0,00082) antes de fijar una precisión en producción.
- Investigación en formatos block floating point: el paquete permite reproducir el pipeline de cuantización y desempaquetado con `tensix-bfp-gptq` para estudiar la degradación por capa en atención, DeltaNet y MLP.
- Prototipado de agentes sobre hardware no-GPU: al estar empaquetado para `tensix-runner`, sirve para validar flujos de agente en entornos Tenstorrent antes de portar la lógica a otras plataformas.
- Desempaquetado a BF16 para fine-tuning o evaluación con `transformers`: la carpeta empaquetada se convierte a BF16 y se usa en pipelines estándar cuando no se dispone de NPU Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.008,12 | 21,45 | 20,99 | 22,08 | 77,9 | 3,529 |
| `bfp4-packed/` | 2 | 1.599,82 | 31,85 | 31,36 | 33,58 | 143,4 | 4,270 |
| `bfp4-packed/` | 4 | 1.785,25 | 45,73 | 45,41 | 52,70 | 264,6 | 5,020 |
| `bfp8-packed/` | 2 | 1.348,05 | 23,17 | 22,89 | 24,03 | 148,3 | 6,171 |
| `bfp8-packed/` | 4 | 2.017,04 | 37,83 | 36,58 | 40,35 | 277,1 | 6,869 |

Calidad de cuantización frente a BF16 (KL media sobre 16.240 posiciones en WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención, DeltaNet y MLP `bfloat4_b`; LM head `bfloat8_b`; resto `bf16` | 18,572 | 0,03640 |
| `bfp8-packed/` | Atención, DeltaNet y MLP `bfloat8_b`; resto `bf16` | 31,927 | 0,00082 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole; las mediciones publicadas son sobre Blackhole p300c en TT-QuietBox 2.
- Memoria: la carpeta BFP4 empaquetada ocupa 18,572 GB y la BFP8 31,927 GB; el repo completo pesa 47,0 GB. No se indica VRAM ni HBM mínima por chip.
- Configuraciones medidas: 1, 2 y 4 chips para BFP4; 2 y 4 chips para BFP8.
- GPU consumer: no disponible; el paquete está pensado para Tensix y no se documenta ejecución en GPU. La alternativa es desempaquetar a BF16, cuyo requisito de memoria no se especifica.
- Despliegue: `tensix-runner` (v0.2.0 o superior para entrada de imagen) con `tensix-kernels` y TT-NN 0.83.0; descarga con `hf download`; desempaquetado con `tensix-bfp-gptq`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento y latencia: ver tabla de benchmarks; el mejor perfil energético es BFP4 con 1 chip (3,529 J/tok) y el mayor throughput es BFP8 con 4 chips (2.017,04 tok/s en `pp512`, 37,83 tok/s en `tg128`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-Tensix-BFP4 | no disponible (base ~27B) | no disponible | BFP4/BFP8 empaquetado Tensix | Apache 2.0 | Hugging Face, 42 descargas |
| BAAI/AREX-2 (base) | no disponible | no disponible | BF16 original | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.8-27B (modelo origen) | ~27B según nomenclatura | no disponible | BF16 original | no disponible en esta ficha | Hugging Face |

La comparativa se limita a la relación de linaje declarada en la model card: AREX-2 es un fine-tune de agente de Qwen/Qwen3.8-27B y esta release es su cuantización para Tensix. No hay datos de benchmarks de tareas que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,03640 frente a BF16, muy superior a la de BFP8 (0,00082); para tareas sensibles a precisión conviene evaluar BFP8 o BF16.
- El paquete está acoplado al stack Tensix (`tensix-runner`, `tensix-kernels`, TT-NN 0.83.0); no es un checkpoint portable estándar y requiere desempaquetado para usarse con `transformers`.
- La model card no documenta sesgos, tasas de alucinación, idiomas soportados ni límites de contexto; estos datos deben validarse con el modelo base BAAI/AREX-2.
- Las mediciones son de batch 1 y decodificación trazada sin MTP; el throughput en producción con batching real puede diferir.
- El soporte de imagen requiere `tensix-runner` v0.2.0 o superior; versiones anteriores no lo cubren.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base, con modificaciones anotadas en `NOTICE`; deben conservarse los avisos correspondientes en uso comercial.
- El recuento de parámetros está sin verificar y no debe usarse para estimar tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo origen de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/arex-2-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
