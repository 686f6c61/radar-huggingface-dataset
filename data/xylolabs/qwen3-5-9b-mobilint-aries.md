# Xylolabs/Qwen3.5-9B-Mobilint-ARIES

## Resumen

`Xylolabs/Qwen3.5-9B-Mobilint-ARIES` es un empaquetado cuantizado en formato `.mxqpack` del modelo base Qwen3.5-9B, preparado para ejecutarse en la NPU Mobilint ARIES (MLA100) mediante el runtime `mblt-open-runtime` (`aries-rt` v0.1.5 o superior) y el driver `aries-open-driver` 1.15.0 sobre `/dev/aries0`. Lo publica Xylolabs Inc., con cuantización y empaquetado a cargo de Jiyong Youn (hletrd), y constituye un proyecto comunitario independiente sin afiliación con Mobilint, Inc.

El modelo base Qwen3.5-9B, desarrollado por Alibaba (Qwen), es un modelo causal de lenguaje con codificador de visión, arquitectura híbrida que combina Gated Delta Networks con Mixture-of-Experts disperso, y soporte declarado de 201 idiomas y dialectos. El empaquetado de Xylolabs lo traslada a un formato ejecutable en NPU con dos variantes de precisión: W8A16 (Global8, 10,07 GB) y W4A16 mixta con W8, Hadamard y GPTQ (Global8, 7,98 GB).

Es relevante porque demuestra la portabilidad de un modelo de ~9B a aceleradores NPU dedicados con costes energéticos medidos (24,71 W y 2,589 J/token en la variante W4A16 a 9,55 tok/s), con degradación de calidad documentada frente a FP32 mediante divergencia KL y tasa de acierto top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base: causal language model con vision encoder, híbrido Gated Delta Networks + sparse Mixture-of-Experts. Empaquetado: formato propietario `.mxqpack` para NPU Mobilint ARIES (MLA100) |
| Parametros totales | 9B (según el nombre del modelo base; reparto exacto no disponible) |
| Parametros activos | No disponible (el modelo base declara MoE disperso; número de activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (Global8) y W4A16 mixed-W8 con Hadamard+GPTQ (Global8) |
| Idiomas soportados | En el empaquetado: en, zh, ko, multilingual. El modelo base declara 201 idiomas y dialectos |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (formato propietario para NPU; el repo base usa safetensors/Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B combina Gated Delta Networks (GDN) con un Mixture-of-Experts disperso, lo que según el autor del modelo base permite inferencia de alto rendimiento con baja latencia y coste reducido. Incluye un codificador de visión integrado en un esquema de early fusion sobre tokens multimodales, con paridad declarada frente a Qwen3 y superación de los modelos Qwen3-VL en razonamiento, código, agentes y comprensión visual. El entrenamiento declara RL a escala en entornos multimilionarios de agentes, además de preentrenamiento y postentrenamiento; no se detallan número de tokens ni composición del dataset en la información disponible.

El empaquetado de Xylolabs no reentrena el modelo: aplica cuantización (en la variante de 4 bits, Hadamard más GPTQ con pesos mixtos W8) y compila para la NPU con `mblt-open-compiler` (builds de desarrollo anteriores a `v0.1.1`). La cuantización se organiza en bloques denominados Global8, con prefill por lotes de 8 núcleos y `M=64`. La evaluación se realizó sobre WikiText-2 de 256 tokens y prompts de chat en inglés y coreano frente a FP32 de Hugging Face.

## Capacidades

- Generación de texto autorregresiva en modo chat, con decodificación greedy documentada.
- Ids ampliamente multilingües: el empaquetado cubre inglés, chino y coreano; el modelo base declara 201 idiomas y dialectos.
- Capacidades multimodales heredadas del modelo base (codificador de visión y early fusion con tokens visuales), aunque el empaquetado se distribuye con pipeline `text-generation`.
- Perfil orientado a despliegue en NPU con runtime `aries-rt`, incluyendo soporte de prefill y decode en el dispositivo.
- Capacidades de razonamiento, código y agentes atribuidas al modelo base en la descripción de Qwen3.5, sin benchmark detallado en esta ficha.
- El empaquetado no documenta tool calling, function calling ni modo de pensamiento explícito; se consideran no disponibles a nivel de esta variante.

## Casos de uso

- Inferencia local en NPU sin GPU: despliegue de un modelo de ~9B en hardware Mobilint MLA100 con un consumo medido de 24,71 W en W4A16, adecuado para entornos con restricciones térmicas o de potencia.
- Asistentes multilingües multilingües en inglés, chino y coreano: el bundle declara soporte de chat en EN y KO con calidad medida frente a FP32 (KL 0,0014 en W8 y 0,0397 en W4A16).
- Prototipado de pipelines de generación de texto en edge o servidor embebido, usando `aries-rt pack-llm` con flags `--chat`, `--prompt` y `--max-tokens`.
- Evaluación de cuantización en producción: permite comparar dos presupuestos de memoria y calidad (10,07 GB frente a 7,98 GB de archivo; 7,43 frente a 5,49 GiB de DRAM en NPU) con métricas de divergencia KL y top-1 publicadas.
- Investigación sobre eficiencia energética: la card reporta 2,589 J/token y TTFT de 807,1 ms a 128 tokens en la variante W4A16, útil para estudios de coste por token.
- Integración en flujos de agentes de código: la card propone un prompt de arranque para que un agente de programación ejecute el modelo en `aries-rt`, lo que facilita la automatización del despliegue.
- Prototipos de agentes y razonamiento multi-paso heredados del modelo base Qwen3.5-9B, sujetos a la verificación de las capacidades del runtime.

## Benchmarks y rendimiento

| Metrica | W8A16 (Global8) | W4A16 mixed-W8 Hadamard+GPTQ |
|---|---:|---:|
| Tamano del archivo | 10,07 GB | 7,98 GB |
| DRAM en NPU | 7,43 GiB | 5,49 GiB |
| Wiki KL (top-1) | 0,0011 (96,88 %) | 0,0299 (92,58 %) |
| Chat KL (top-1) | 0,0014 (99,22 %) | 0,0397 (92,58 %) |
| Velocidad (MLA100) | 7,31 tok/s (decode 32-tok & EOS) | 9,55 tok/s (+30,6 % vs W8, tg128) |
| TTFT | 442,7 ms a 12 tokens | 807,1 ms a 128 tokens |
| Consumo | No disponible | 24,71 W; 2,589 J/token |

Mediciones en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy) frente a Hugging Face FP32. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Acelerador Mobilint MLA100 (ARIES) con firmware 1.2.8; no hay soporte documentado para GPU en este empaquetado.
- Memoria DRAM en NPU: 7,43 GiB para W8A16 y 5,49 GiB para W4A16.
- No cabe en GPU de consumo porque el formato `.mxqpack` está compilado para NPU; el modelo base sí se distribuye en safetensors para Transformers, vLLM o SGLang.
- Software: `mblt-open-runtime` (`aries-rt` v0.1.5 o superior), `aries-open-driver` 1.15.0 en `/dev/aries0`, y `mblt-open-compiler` (builds antes de `v0.1.1`) para recompilar.
- Rendimiento medido: 7,31 tok/s en W8A16 y 9,55 tok/s en W4A16; TTFT 442,7 ms a 12 tokens (W8) y 807,1 ms a 128 tokens (W4).
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este empaquetado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision/Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Mobilint-ARIES | 9B (base) | No disponible | `.mxqpack` (W8A16 / W4A16) | Apache-2.0 | NPU MLA100 |
| Qwen/Qwen3.5-9B | 9B | No disponible | safetensors FP (Transformers, vLLM, SGLang, KTransformers) | Apache-2.0 | GPU/CPU |
| Alternativas de ~9B con arquitectura híbrida y MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable directo documentado es el modelo base Qwen3.5-9B; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo original, sino una cuantización de Qwen3.5-9B: la fidelidad frente a FP32 se reduce de 99,22 % a 92,58 % de top-1 en chat al pasar a W4A16.
- Versiones antiguas de `aries-rt` rechazan texto en hindi, bengalí y vietnamita y coreano descompuestos; se requiere v0.1.5 o superior.
- El paquete está ligado a un firmware y un driver concretos (fw 1.2.8, driver 1.15.0); cambios de versión pueden afectar a la ejecución.
- El formato `.mxqpack` no es portable a GPUs convencionales ni a runtimes estándar de Hugging Face.
- Proyecto comunitario no afiliado ni respaldado por Mobilint, Inc.; las marcas Mobilint y ARIES son propiedad de dicha empresa.
- El modelo base puede alucinar y arrastra los sesgos de su dataset de entrenamiento; no se documentan mitigaciones específicas en este empaquetado.
- La card no detalla la longitud de contexto, el número de parámetros activos ni los benchmarks estándar; no se deben asumir valores más allá de los reportados.
- El repo figura con 0 descargas y 0 likes en el momento de la consulta, por lo que la validación externa de la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-mobilint-aries/
- Repositorio `mblt-open-suite`: https://github.com/XylolabsInc/mblt-open-suite
- Repositorio `mblt-open-compiler`: https://github.com/XylolabsInc/mblt-open-compiler
- Repositorio `mblt-open-runtime`: https://github.com/XylolabsInc/mblt-open-runtime
- Driver `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
