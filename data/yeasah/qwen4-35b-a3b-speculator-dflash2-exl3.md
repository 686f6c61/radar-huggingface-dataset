# yeasah/Qwen4-35B-A3B-speculator.dflash2-exl3

## Resumen

`yeasah/Qwen4-35B-A3B-speculator.dflash2-exl3` es una cuantización a EXL3 (4,00 bits por peso) del modelo borrador (drafter) especulativo `RedHatAI/Qwen4-35B-A3B-speculator.dflash2`, construido sobre la familia Qwen4-35B-A3B. No es un modelo de generación autónomo: es un drafter de decodificación especulativa en formato DFlash2 que propone tokens candidatos para que un modelo objetivo (target) los verifique. El objetivo nunca cambia lo que genera; el drafter solo acelera la inferencia.

La relevancia de esta publicación es práctica: reduce el borrador original de 0,82 GiB (16 bits) a 0,38 GiB en el revision `4.00bpw`, un 47 % del tamaño original, manteniendo los mismos tensores y un `config.json` en el formato nativo DFlash, legible tanto por vLLM como por exllamav3. El drafter se usa junto a un modelo objetivo en vLLM mediante el plugin `vllm-exl3-plugin`.

El modelo lo publica el usuario `yeasah` bajo licencia Apache 2.0 y se distribuye a través de la librería `speculators`. El repositorio ocupa 0,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa DFlash2 (formato nativo DFlash); arquitectura interna del transformer no detallada en la información disponible |
| Parametros totales | No disponible (el repo ocupa 0,4 GB; el original pesa 0,82 GiB a 16 bits) |
| Parametros activos | No disponible (el nombre del modelo base sugiere configuración MoE 35B-A3B, pero no se confirma en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 4,00 bits por peso (BPW); los codebooks del selector de candidatos permanecen a 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (tensores compatibles con vLLM y exllamav3 mediante `config.json` en formato nativo DFlash) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DFlash2 derivado del commit `49ab9ca9` de `RedHatAI/Qwen4-35B-A3B-speculator.dflash2`. En decodificación especulativa, el drafter propone un bloque de tokens candidatos y el modelo objetivo los verifica en paralelo; el resultado final es idéntico al del objetivo, pero se reduce el número de pasos de decodificación. El bloque máximo propuesto por paso es de 7 tokens (`num_speculative_tokens: 7`, correspondiente al tamaño de bloque menos uno), aunque el autor advierte que el valor óptimo suele ser menor y depende del objetivo, del hardware y del tamaño de lote.

La conversión a EXL3 se realizó con exllamav3 en el commit `d3bc601934` y, según el autor, no requiere calibración: cada capa se cuantiza contra una matriz identidad (Hessian identidad). El drafter no incluye embeddings ni cabeza de salida propios; toma prestados los del modelo objetivo, por lo que la cuantización de esas piezas la determina el objetivo. Una restricción técnica importante: este drafter lee la salida de embedding del objetivo como una de sus entradas, algo que exllamav3 no puede proporcionar, de modo que solo funciona en vLLM. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa en vLLM (método `dflash`).
- Verificación delegada en el modelo objetivo: no altera la distribución de salida del objetivo, solo la velocidad de decodificación.
- Funcionamiento con el plugin `vllm-exl3-plugin` para cargar pesos EXL3.
- Compatibilidad de tensores entre el formato nativo DFlash y las herramientas vLLM y exllamav3 (aunque la ejecución real queda restringida a vLLM).
- Selección de candidatos con codebooks a 16 bits para preservar precisión en esa etapa.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo; al ser un drafter, estas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción con vLLM: configurar `speculative_config` con `method: "dflash"` y el drafter EXL3 junto a un modelo objetivo compatible para reducir la latencia por token generado.
- Servicios de chat de alta concurrencia: el drafter pesa solo 0,38 GiB, por lo que puede convivir en la misma GPU que el objetivo sin consumir VRAM significativa, manteniendo el throughput en lotes grandes.
- Despliegue en GPUs con VRAM ajustada: la reducción del 47 % frente al borrador original permite reservar más memoria al modelo objetivo o a la caché KV.
- Experimentación con longitudes de borrador: el autor indica que `num_speculative_tokens: 7` es el máximo del bloque y no un valor ajustado; este modelo sirve para barrer configuraciones según objetivo, hardware y tamaño de lote.
- Evaluación de la cuantización EXL3 sin calibración en drafters: útil para medir la tasa de aceptación de tokens especulados frente al drafter original a 16 bits.
- Integración en pipelines de investigación con vLLM: comparar el rendimiento de decodificación especulativa DFlash2 frente a otros métodos de especulación en el mismo servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye tasas de aceptación de tokens, speedups ni mediciones de latencia en la model card.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,38 GiB en revision `4.00bpw` (frente a 0,82 GiB del original a 16 bits); hay que sumar la VRAM del modelo objetivo y de la caché KV.
- GPU recomendadas: no disponible; al ejecutarse en vLLM con el plugin EXL3, es aplicable a GPUs NVIDIA compatibles con vLLM (A100, H100, RTX 4090, etc.), pero el autor no especifica modelos concretos.
- Cabe en GPU de consumo: sí, por tamaño del drafter (0,38 GiB); la viabilidad global depende del modelo objetivo.
- Opciones de despliegue: vLLM con `vllm-exl3-plugin` (única opción soportada, porque el drafter necesita la salida de embedding del objetivo que exllamav3 no proporciona). No se indica soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Tamano en disco | Licencia | Motor soportado |
|---|---|---|---|---|
| `yeasah/Qwen4-35B-A3B-speculator.dflash2-exl3` (4.00bpw) | EXL3, 4,00 BPW | 0,38 GiB | Apache 2.0 | vLLM con `vllm-exl3-plugin` |
| `RedHatAI/Qwen4-35B-A3B-speculator.dflash2` (original) | 16 bits | 0,82 GiB | No disponible en la información proporcionada | vLLM (formato speculators) |
| Otros drafters DFlash2 para Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible |

El autor indica que el drafter original está entrenado para objetivos concretos y recomienda consultar su model card para conocerlos; no se dispone de esa lista ni de comparativas de rendimiento frente a otros métodos de especulación.

## Limitaciones y advertencias

- Solo funciona en vLLM: el drafter consume la salida de embedding del modelo objetivo, que exllamav3 no puede proporcionar.
- No es un modelo independiente: requiere un modelo objetivo compatible y no genera texto por sí solo.
- La cuantización EXL3 se hizo sin calibración (Hessian identidad), lo que puede degradar la tasa de aceptación frente al drafter original a 16 bits; los codebooks del selector de candidatos se mantienen a 16 bits.
- El valor `num_speculative_tokens: 7` es el máximo del bloque, no un valor ajustado; usarlo sin barrer puede empeorar el rendimiento.
- Al heredar embeddings y cabeza de salida del objetivo, la precisión de esas piezas depende de la cuantización del objetivo.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación propios del drafter; al no alterar la salida del objetivo, estos riesgos recaen en el modelo objetivo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar también la licencia del modelo objetivo y del plugin `vllm-exl3-plugin`.

## Enlaces

- Hugging Face: https://huggingface.co/yeasah/Qwen4-35B-A3B-speculator.dflash2-exl3
- Revision 4.00bpw: https://huggingface.co/yeasah/Qwen4-35B-A3B-speculator.dflash2-exl3/tree/4.00bpw
- Modelo base (drafter original): https://huggingface.co/RedHatAI/Qwen4-35B-A3B-speculator.dflash2
- Commit del modelo base: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-speculator.dflash2/tree/49ab9ca915c9e1feb7df30313b1c6b3fb42eba4a
- Plugin vLLM EXL3: https://github.com/yeasah/vllm-exl3-plugin
- Fork de exllamav3 usado en la conversión: https://github.com/yeasah/exllamav3/commit/d3bc6019344c6abd617b191945a4e7152c7e72e2
