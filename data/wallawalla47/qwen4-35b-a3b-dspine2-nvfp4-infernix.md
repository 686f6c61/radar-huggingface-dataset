# wallawalla47/Qwen4-35B-A3B-DSpine2-NVFP4-Infernix

## Resumen
Qwen4-35B-A3B-DSpine2-NVFP4-Infernix es un artefacto complementario de decodificación especulativa (draft model) para el modelo MoE Qwen4-35B-A3B de Tencent, cuantizado a NVFP4 y empaquetado para el motor de inferencia Infernix, desarrollado por wallawalla47. No es un modelo autónomo: Infernix lo carga junto a un artefacto principal de Qwen4-35B-A3B y, en cada ronda de decodificación, propone hasta siete tokens que el modelo completo verifica, de modo que cada token final sigue siendo elección del modelo principal.

El drafter deriva del checkpoint DSpine2-b8 de Tencent (revisión 52c91fbb36fb9e9e6de6300869b931fd9b18c97e) y ocupa unos 388,9 MB en disco (0,4 GB de repositorio). Su relevancia es acotada pero específica: está pensado para contextos de agente largos con una sola petición simultánea, donde decodifica un 9 % más rápido que el drafter DFlash2 incluido por defecto, aunque en prompts cortos es entre un 6 % y un 23 % más lento. El propio autor advierte que es trabajo de aficionado generado en gran parte con IA y que puede contener imprecisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (drafter companion para un modelo MoE; el autor menciona proyecciones de atención, MLP, Gated DeltaNet y contexto) |
| Parametros totales | No disponible (pesos del drafter: 388.878.852 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del artefacto principal y de `--max-context`) |
| Tipos de cuantizacion | NVFP4 (4 bits, escalas por error cuadrático mínimo, activaciones de 16 bits) en 46 proyecciones grandes; `q8_g32_fp16` (8 bits, una escala FP16 por cada 32 pesos) en 58 proyecciones pequeñas; normas, convoluciones, escalas, sesgos y tablas de tokens sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (artefacto propietario del motor Infernix); `config.json` solo como metadato para el Hub |

## Arquitectura y entrenamiento
El artefacto es un draft model para decodificación especulativa: en cada ronda propone hasta siete tokens que el modelo Qwen4-35B-A3B completo verifica, garantizando que la salida final corresponde al modelo principal. El drafter lee las tablas de embedding y la cabeza de salida del artefacto principal, por lo que este repositorio contiene únicamente sus propias capas. La conversión se realizó con la receta `qwen4_35b_a3b_dspine2_nvfp4` de Infernix a partir del checkpoint de Tencent: las 46 proyecciones grandes (queries de atención, MLP, entradas, contexto y cola de Gated DeltaNet, que representan el 88 % de los valores) se cuantizaron a NVFP4 con escalas elegidas por mínimo error cuadrático y activaciones de 16 bits, mientras que 58 proyecciones menores usaron `q8_g32_fp16`.

No se dispone de datos sobre el entrenamiento del drafter original (número de tokens, composición del dataset, si hubo RLHF o DPO). Como innovación técnica, el motor Infernix admite `--draft-tokens auto`, que elige la longitud de borrador de cada ronda a partir de las probabilidades del propio drafter calibradas por petición; un valor fijo de 7 resultó más lento. El artefacto requiere una compilación de Infernix desde `main` del 20 de diciembre de 2026 o posterior, y la release `windows-2026.12.15` lo rechaza.

## Capacidades
- Generación de texto acelerada mediante decodificación especulativa: propone hasta siete tokens por ronda que el modelo principal verifica.
- Funciona como drafter opcional junto a cualquier artefacto Qwen4-35B-A3B para Infernix (NVFP4 Dense8, NVFP4, FP8 y Swift FP8).
- Optimizado para contextos de agente largos con una petición simultánea.
- Soporte de concurrencia de 1 a 8 peticiones con `--max-concurrency`; con `--draft-tokens auto` en los artefactos NVFP4, las rondas de una a tres peticiones usan borradores y las de cuatro o más decodifican sin ellos.
- Modo `--reproducible` para que la salida de una petición no dependa de lo que se ejecute al lado.
- Compatibilidad con todos los formatos de KV cache salvo `vq2` y `k4v2`.
- No es un modelo de propósito general: no genera texto por sí solo ni tiene capacidades de visión, audio o tool calling propias.

## Casos de uso
- Aceleración de agentes de contexto largo: en flujos de agente con prompts extensos y una sola petición activa, el drafter decodifica un 9 % más rápido que DFlash2, que es el escenario para el que está diseñado.
- Inferencia local en una RTX 5090: permite ejecutar Qwen4-35B-A3B en una única GPU consumer Blackwell con decodificación especulativa, usando el artefacto principal NVFP4 Dense8 recomendado.
- Servicio de un solo usuario con peticiones secuenciales: con `--max-concurrency 1` y `--draft-tokens auto`, cada ronda aprovecha el borrador calibrado por petición.
- Evaluación comparativa de drafters: sirve para medir el impacto de DSpine2 frente a DFlash2 en cargas de trabajo propias antes de fijarlo en producción.
- Reproducción determinista de resultados: con `--reproducible` se garantiza que la salida de una petición sea idéntica independientemente de la concurrencia o de otros procesos.
- Despliegue con presupuesto de VRAM ajustado: el drafter consume unos 1 GB de VRAM (pesos y tablas derivadas de la cabeza y el embedding) y, al no cargarse DFlash2 a su lado, la KV cache en los artefactos NVFP4 es un 3,5 % menor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta comparativas de velocidad frente a DFlash2: un 9 % más rápido en contextos de agente largos y entre un 6 % y un 23 % más lento en prompts cortos. También indica que `--lm-head-draft` fue entre un 1 % y un 3 % más rápido en prompts cortos pero entre un 1 % y un 8 % más lento tras prompts largos, y que un valor fijo de `--draft-tokens 7` fue más lento que `auto`.

## Requisitos de hardware
- VRAM estimada: unos 1 GB para el drafter (pesos y tablas derivadas de la cabeza y el embedding del modelo principal), adicionales al artefacto principal Qwen4-35B-A3B.
- GPU recomendada: RTX 5090 (Blackwell), único objetivo declarado del motor Infernix para Qwen4-35B-A3B.
- No cabe ni está pensado para GPUs consumer anteriores; el artefacto usa NVFP4, formato ligado a Blackwell.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), con `infernix-serve.exe` y `--draft-model`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; solo las comparativas relativas frente a DFlash2 mencionadas arriba.
- Requiere una build de Infernix desde `main` del 20 de diciembre de 2026 o posterior.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DSpine2-NVFP4-Infernix | Drafter NVFP4 para Infernix | 388,9 MB | Depende del modelo principal | 9 % más rápido que DFlash2 en contextos largos; 6-23 % más lento en cortos | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| DFlash2 (RadixArk) | Drafter incluido por defecto en los artefactos Infernix | No disponible | Depende del modelo principal | Referencia base; mejor en prompts cortos | No disponible | Incluido en los artefactos Qwen4-35B-A3B para Infernix |
| Checkpoint DSpine2-b8 de Tencent | Modelo base del drafter | No disponible | No disponible | No disponible | Apache 2.0 (según este artefacto) | Hugging Face (tencent/Qwen4-35B-A3B-DSpine2-b8) |

## Limitaciones y advertencias
- El autor declara explícitamente que el artefacto, la receta de conversión, el motor y gran parte de la model card se hicieron con IA (principalmente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o inexacto.
- No es un modelo autónomo: sin un artefacto principal de Qwen4-35B-A3B y su volumen de n-gramas no puede usarse.
- En prompts cortos es entre un 6 % y un 23 % más lento que el drafter DFlash2 incluido por defecto, por lo que no conviene usarlo en cargas de trabajo con prompts breves.
- En la ruta por defecto, el texto puede diferir del texto sin drafter cuando dos palabras puntúan casi igual; `--reproducible` mitiga este efecto.
- Con `--max-concurrency` de cuatro o más peticiones y `--draft-tokens auto`, las rondas decodifican sin borradores, perdiendo la ventaja del drafter.
- Los formatos de KV cache `vq2` y `k4v2` no están soportados.
- Requiere una compilación muy reciente de Infernix; la release `windows-2026.12.15` lo rechaza.
- Licencia Apache 2.0 según el repositorio; el autor incluye LICENSE y NOTICE de Tencent con atribución y cambios, pero no se detallan restricciones adicionales.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Idiomas soportados: no disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-DSpine2-NVFP4-Infernix
- Modelo base del drafter: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Releases de Infernix: https://github.com/Wallawalla47/Infernix/releases
- Artefacto principal recomendado (NVIDIA NVFP4 Dense8): https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Artefacto principal NVIDIA NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix
- Artefacto principal NVFP4 Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Artefacto principal NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Artefacto principal FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Artefacto principal Swift FP8: https://huggingface.co/Wallawalla47/Swift-Qwen4-35B-A3B-FP8-Infernix
