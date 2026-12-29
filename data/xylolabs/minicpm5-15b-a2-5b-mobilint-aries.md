# Xylolabs/MiniCPM5-15B-A2.5B-Mobilint-ARIES

## Resumen

MiniCPM5-15B-A2.5B-Mobilint-ARIES es una compilación cuantizada en formato `.mxqpack` del modelo openbmb/MiniCPM5-15B-A2.5B, empaquetada por Xylolabs (Jiyong Youn, hletrd) para ejecutarse en la NPU Mobilint ARIES (MLA100). Se trata de un modelo de generación de texto con arquitectura MoE (mixture of experts), con 15 B de parámetros totales y 2,5 B activos por token, distribuido bajo licencia Apache 2.0 y soporte para inglés y chino.

La build aplica cuantización de 6 bits a los expertos, 8 bits al resto de pesos y 16 bits a las activaciones, reduciendo el requisito de memoria DRAM de la NPU a 10,66 GiB con un paquete de 11,89 GB. El modelo conserva el modo de razonamiento previo a la respuesta (etiquetas think) del modelo base y está pensado para despliegues en hardware NPU de borde o servidor con el runtime abierto `aries-rt` de Xylolabs.

Su relevancia radica en que permite ejecutar un LLM MoE de 15 B en una NPU dedicada con un consumo medido de 20,2 W en fase de decodificación y 10,69 tokens/s, lo que abre la puerta a inferencias locales de bajo consumo sin depender de GPU convencionales. Es un proyecto comunitario independiente, no afiliado ni respaldado por Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), basada en MiniCPM5 (detalle de capas no disponible) |
| Parametros totales | 15 B |
| Parametros activos | 2,5 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en expertos, 8 bits en resto de pesos, 16 bits en activaciones; formato `.mxqpack` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (empaquetado para Mobilint ARIES MLA100); repo de 11,89 GB |

## Arquitectura y entrenamiento

El modelo deriva de openbmb/MiniCPM5-15B-A2.5B (revisión `7fb38b9e63cf`), un transformer con mezcla de expertos de 15 B de parámetros totales y 2,5 B activos por token. La model card del paquete no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base; esos datos deben consultarse en la ficha de openbmb.

La contribución de esta build es la cuantización con precisión mixta ejecutada sobre la NPU: los expertos se almacenan en 6 bits, el resto de pesos en 8 bits y las activaciones se mantienen en 16 bits. El empaquetado `.mxqpack` está optimizado para la NPU MLA100 de Mobilint y se ejecuta mediante el runtime `aries-rt` (v0.5.0 o superior) junto con `aries-open-driver` en Linux x86-64. El modelo conserva el comportamiento de razonamiento previo a la respuesta del modelo base, mediante etiquetas think.

## Capacidades

- Generación de texto en inglés y chino con modo de razonamiento previo a la respuesta (etiquetas think).
- Razonamiento multi-paso aprovechando el modo de pensamiento del modelo base.
- Generación de código y matemáticas (capacidades heredadas del modelo base; sin benchmarks publicados en esta build).
- Ejecución local en NPU Mobilint ARIES (MLA100) con el runtime abierto `aries-rt`.
- Inferencia de bajo consumo: 20,2 W medidos durante la fase de decodificación.
- Soporte de cuantización mixta que reduce el DRAM de la NPU a 10,66 GiB.
- No se documenta tool calling, function calling ni capacidades de visión o audio en la información disponible.

## Casos de uso

- Asistentes conversacionales locales de bajo consumo: el modelo puede ejecutarse en una NPU MLA100 con 20,2 W en decodificación, adecuado para despliegues de borde en los que la potencia eléctrica es crítica y no se quiere depender de la nube.
- Razonamiento asistido en entornos sin GPU: gracias al modo de pensamiento (etiquetas think) y a los 2,5 B de parámetros activos, puede resolver consultas de razonamiento paso a paso con una huella de memoria de 10,66 GiB de DRAM en NPU.
- Generación de texto en inglés y chino en aplicaciones multilingües: el soporte nativo de ambos idiomas permite atender usuarios de las dos comunidades sin modelos separados.
- Prototipado de pipelines de inferencia sobre NPU: el runtime abierto `aries-rt` y el driver `aries-open-driver` permiten integrar el modelo en flujos de desarrollo en Linux x86-64 mediante simples comandos de línea de comandos.
- Evaluación de cuantización de precisión mixta: la build documenta KL frente al original FP32 (0,0070 en WikiText-2 y 0,0205 en chat), lo que la convierte en un caso de estudio para medir el impacto de 6/8/16 bits en un MoE.
- Servicio de chat interactivo con respuesta razonada: el comando `aries-rt pack-llm ... --chat` habilita conversaciones multi-turno con hasta 512 tokens de salida, útil para asistentes de soporte en entornos controlados.
- Investigación sobre despliegue de MoE en hardware especializado: la combinación MoE + NPU + cuantización mixta es un escenario poco documentado que este paquete permite reproducir con métricas publicadas.

## Benchmarks y rendimiento

Datos publicados en la model card para el archivo `minicpm5-15b-a2.5b-mla100.mxqpack`:

| Metrica | Valor |
|---|---|
| Tamano del archivo | 11,89 GB |
| DRAM de la NPU | 10,66 GiB |
| KL (WikiText-2 / chat) | 0,0070 / 0,0205 |
| Top-1 (WikiText-2 / chat) | 97,7% / 94,9% |
| Velocidad de decodificacion | 10,69 tok/s |
| Tiempo hasta el primer token | 11,3 s |
| Potencia (solo decodificacion) | 20,2 W |

Notas de medición: KL se calcula frente al original FP32 sobre 256 tokens (menor es mejor); la velocidad corresponde a 512 tokens generados tras un prompt de 128 tokens; la potencia cubre solo la fase de decodificación. El detalle completo está en `BENCHMARKS.md`, `accuracy-by-size.csv` y `MANIFEST` del repositorio.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU: Mobilint ARIES (MLA100), con 10,66 GiB de DRAM ocupados por el modelo.
- Sistema operativo y entorno: Linux x86-64, con `aries-open-driver` y `mblt-open-runtime` v0.5.0 o superior (instalación vía script `install.sh --prebuilt`).
- Almacenamiento: 11,89 GB para el archivo `.mxqpack`.
- Consumo: 20,2 W durante la decodificación.
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en CPU con llama.cpp u Ollama: el formato `.mxqpack` está ligado a la NPU MLA100.
- No hay soporte documentado para vLLM, TGI ni llama.cpp en esta build.
- Rendimiento: 10,69 tok/s de decodificación y 11,3 s hasta el primer token, sobre 512 tokens generados con prompt de 128 tokens.
- Primera ejecución: el `Quickstart` recomienda descargar con `hf download` y lanzar `aries-rt pack-llm` con `--chat`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-15B-A2.5B-Mobilint-ARIES | 15 B total / 2,5 B activos (MoE) | no disponible | `.mxqpack` | NPU Mobilint ARIES MLA100 | Apache 2.0 | 10,69 tok/s, 20,2 W, KL 0,0070/0,0205 |
| openbmb/MiniCPM5-15B-A2.5B | 15 B total / 2,5 B activos (MoE) | ver ficha del modelo base | pesos originales (no documentado aqui) | GPU/CPU | Apache 2.0 (el paquete hereda la del base) | no disponible en esta informacion |
| Otros modelos MoE de ~15 B / 2-3 B activos | ~15 B / ~2 B | variable | GGUF/safetensors | GPU/CPU | variable | no disponible en esta informacion |

No se han encontrado en la información proporcionada comparativas directas frente a otros modelos MoE del mismo tamaño en hardware NPU; la ventaja diferencial es el soporte específico para la NPU ARIES MLA100 y las métricas de consumo (20,2 W) y latencia (11,3 s TTFT).

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino: no hay evidencia de soporte robusto para otros idiomas, español incluido.
- Longitud de contexto no especificada en la información disponible; debe verificarse en la ficha del modelo base antes de producir aplicaciones con ventanas largas.
- Dependencia de hardware propietario: el formato `.mxqpack` solo funciona en NPU MLA100 con `aries-rt` y `aries-open-driver`, lo que impide su uso en GPU o CPU convencionales.
- El paquete no es oficial de Mobilint: es un proyecto comunitario independiente; "Mobilint" y "ARIES" son marcas de Mobilint, Inc.
- Riesgo de alucinación inherente al modelo base; no se han publicado benchmarks de conocimiento factual (MMLU u otros) para esta build.
- La cuantización introduce degradación respecto al original FP32 (KL 0,0205 en chat), aceptable en métricas de perplejidad pero no cuantificada en tareas de razonamiento o código.
- Licencia Apache 2.0: permite uso comercial con atribución, pero revisar `NOTICE` y compatibilidad con las obligaciones de marca registrada de Mobilint.
- El modelo "piensa" antes de responder (etiquetas think): prever mayor latencia y posibles formatos de salida con secciones de razonamiento que deben gestionarse en producción.
- TTFT alto (11,3 s) frente a 10,69 tok/s de decodificación: no es adecuado para aplicaciones interactivas de baja latencia sin optimización adicional.
- Cero descargas y cero likes en el repositorio en el momento consultado: proyecto recién publicado, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Mobilint-ARIES
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-mobilint-aries/
- Suite abierta: https://github.com/XylolabsInc/mblt-open-suite
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks internos: `BENCHMARKS.md`, `accuracy-by-size.csv` y `MANIFEST` en el repositorio de Hugging Face
- Licencia: `LICENSE` en el repositorio; atribución en `NOTICE`
