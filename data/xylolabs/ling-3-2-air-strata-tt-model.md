# Xylolabs/Ling-3.2-air-Strata-tt-model

## Resumen

Ling-3.2-air-Strata-tt-model es un paquete de despliegue optimizado por Xylolabs para ejecutar el modelo inclusionAI/Ling-3.2-air sobre aceleradores Tenstorrent Blackhole P300x2. No se trata de un modelo entrenado desde cero, sino de un port comunitario que empaqueta los pesos originales con el stack de inferencia Strata, tensix-runner y tensix-kernels, y expone un servidor HTTP compatible con la API de OpenAI.

El modelo base Ling-3.2-air es un transformer de tipo mixture-of-experts (MoE) con atención multi-head latente (MLA) y KDA, según las etiquetas de la model card. El port está pensado para ejecutarse en 4 chips Blackhole conectados en un anillo 1x4 (TT-QuietBox 2 o 2 x p300c), con paralelismo tensor y experto (TP4+EP4) y una tienda de pesos EP4 local de unos 260 GB en NVMe.

Su relevancia radica en que permite evaluar modelos MoE grandes sobre hardware no-GPU (Tenstorrent) con un flujo de trabajo reproducible mediante tt-model, aunque se trata de un port experimental de comunidad, con soporte de un solo usuario y contexto por defecto de 4.224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA y KDA (según tags de la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto (configurable según el servidor) |
| Tipos de cuantizacion | no disponible (el port usa pesos del modelo base; se menciona tensix-bfp-gptq en el repositorio de Xylolabs, sin detalle de cuantizacion aplicada) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); scripts y servidor del bundle: Apache-2.0 |
| Formato de pesos | Tienda de pesos EP4 local generada desde los pesos upstream de inclusionAI/Ling-3.2-air (formato nativo de Strata; no se indica safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.2-air es un transformer de tipo mixture-of-experts con atención multi-head latente (MLA) y KDA, según las etiquetas de la model card. No se dispone de información sobre el número de parámetros totales o activos, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

El port de Xylolabs no modifica los pesos: los carga desde inclusionAI/Ling-3.2-air (commit `d2c0f18ceafe`) y los empaqueta en una tienda EP4 local de aproximadamente 260 GB en NVMe para su ejecución en 4 chips Blackhole con paralelismo TP4+EP4. La pila de inferencia se compone de tt-strata, tensix-runner y tensix-kernels sobre ttnn 0.83.0, y expone un servidor HTTP compatible con OpenAI. La decodificación se realiza en modo traced plano con MTP desactivado.

## Capacidades

- Generación de texto en modo servidor HTTP compatible con la API de OpenAI.
- Ejecución de un modelo MoE con paralelismo tensor y experto (TP4+EP4) sobre 4 chips Blackhole.
- Soporte de un único usuario concurrente (`max_num_seqs: 1`).
- Contexto por defecto de 4.224 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de modelos MoE sobre hardware Tenstorrent: el port permite medir latencia y throughput de Ling-3.2-air en Blackhole P300x2 sin depender de GPUs, con métricas publicadas (TTFT 885 ms, 86,45 tokens/s de generación, 578,46 tokens/s de prefill para ISL 512 / OSL 128).
- Prototipado de servicios compatibles con OpenAI: al exponer un servidor HTTP con API OpenAI, se puede integrar en clientes y frameworks existentes para pruebas de integración y desarrollo de aplicaciones.
- Investigación en paralelismo TP4+EP4: el bundle sirve como referencia reproducible para estudiar el reparto de expertos y tensores en 4 chips Blackhole con anillo 1x4.
- Benchmarking de la pila ttnn 0.83.0: permite comparar el rendimiento de tensix-runner y tensix-kernels frente a otras implementaciones sobre el mismo modelo base.
- Validación de paridad numérica: la model card indica que la paridad capa por capa en CPU FP32 pasa, lo que permite usar el port para verificar corrección numérica de kernels.
- Despliegue en entornos con TT-QuietBox 2: para equipos que ya disponen de 4 chips Blackhole en anillo 1x4 y quieren servir un modelo de texto sin GPUs.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 885,0 | 578,46 | 86,45 | 189,6 | 2,193 | 4 chips TP4+EP4 d0 (d4096: 84,52; 17,50 GiB/chip) |

Medido en TT-QuietBox 2 (4 x Blackhole p300c, 1x4 FABRIC_1D_RING, 125 W TDP por chip), batch 1, decodificación traced plana (MTP desactivado), ttnn 0.83.0, potencia medida con hwmon a 4 Hz sumada en los 4 chips.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 17,50 GiB por chip (4 chips Blackhole P300x2), según la tabla de rendimiento.
- GPU recomendadas: no aplica; requiere 4 chips Tenstorrent Blackhole p300c en un anillo 1x4 (TT-QuietBox 2 o 2 x p300c).
- No cabe en GPU de consumo: el port está diseñado exclusivamente para Blackhole.
- Almacenamiento: tienda de pesos EP4 local de aproximadamente 260 GB en NVMe; la primera carga construye la tienda desde los pesos upstream.
- Tiempo de carga en frío: aproximadamente 64 s hacia GDDR6 de los 4 chips una vez empaquetada la tienda Strata.
- Despliegue: tt-model (tt-model pull / serve / check / stop), con servidor HTTP compatible con OpenAI en el puerto 20000; requiere Linux x86_64, TT-KMD >= 2.11 y ttnn 0.83.0.
- Latencia y throughput: TTFT 885 ms, prefill 578,46 tok/s, generación 86,45 tok/s, 189,6 W y 2,193 J/tok para ISL 512 / OSL 128 con un usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-Strata-tt-model | no disponible (MoE, base Ling-3.2-air) | 4.224 tokens por defecto | TTFT 885 ms, 86,45 tok/s en 4 x Blackhole | MIT (pesos) / Apache-2.0 (bundle) | Hugging Face, port comunitario |
| inclusionAI/Ling-3.2-air | no disponible | no disponible | no disponible | MIT | Hugging Face (modelo base) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Requiere 4 chips Blackhole conectados en un anillo 1x4 (TT-QuietBox 2 o 2 x p300c); no funciona en GPU ni en configuraciones menores.
- La primera puesta en marcha construye una tienda de pesos EP4 local de unos 260 GB en NVMe desde los pesos upstream, salvo que se proporcione un directorio `--store` existente.
- Servicio solo de texto, un único usuario (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens.
- Port comunitario experimental: la paridad capa por capa en CPU FP32 pasa, pero no se han ejecutado suites completas de tareas downstream.
- La carga en frío de pesos tarda aproximadamente 64 s hacia GDDR6 de los 4 chips una vez empaquetada la tienda Strata.
- Licencia: los pesos mantienen la licencia MIT de inclusionAI/Ling-3.2-air; los scripts y el servidor del bundle son Apache-2.0. Verificar términos upstream antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-Strata-tt-model
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/a5dd6a4ce54401fde6a4760b99ef5c58c6f9a60a
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
