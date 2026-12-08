# OrientLuna/MiniMini-H3-Regen2K

## Resumen

MiniMini-H3-Regen2K es un checkpoint de refinamiento latente de segunda etapa (Stage-2) para superresolucion de video a 1080p y 2K, desarrollado por OrientLuna. Se construye sobre MiniMax-H3 y sobre los adaptadores de refinamiento de Efficient-Large-Model/Open-H3-Regenerate-2K, integrados en una base podada con cuantizacion mixta W3A8 / W4A8 y SVDQuant. El resultado es un motor compacto de 8,8 GiB que se ejecuta como parte de un pipeline video-to-video dentro de ComfyUI mediante el runtime OrbitX2V.

El modelo aborda un problema concreto del refinamiento de video generativo: la perdida de legibilidad de rotulacion en chino y japones (por ejemplo, letreros como 居酒屋 o ラーメン) cuando se aplica una reprogramacion de ruido agresiva en la segunda etapa. Para ello incorpora el fichero regen_profiles.json, que define tres perfiles de sigmas (creative, balanced y text_preserve) que permiten priorizar la fidelidad de los trazos tipograficos frente a la sintesis de microtextura.

Es relevante porque demuestra que es posible reducir un motor de refinamiento de video de alta resolucion a menos de 16 GiB de VRAM en GPUs de consumo, manteniendo la preservacion de texto CJK y ofreciendo tiempos de refinamiento y decodificacion medidos sobre una RTX 4090. No es un modelo de lenguaje ni un generador de video completo: es un componente especializado de un pipeline mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint de refinamiento latente Stage-2 sobre MiniMax-H3; FFN podada a [8960, 14336]) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de video, no de texto) |
| Tipos de cuantizacion | Mixta W3A8 / W4A8 con SVDQuant; formato w3a8_int8 (codebook de 8 entradas) |
| Idiomas soportados | No disponible (preservacion de rotulacion en CJK e ingles como capacidad visual) |
| Licencia | MiniMax H3 Community License Agreement (con restricciones territoriales) |
| Formato de pesos | safetensors (minimini-h3-regen2k-svdq-v1.0.safetensors) + regen_profiles.json |

## Arquitectura y entrenamiento

El checkpoint parte de MiniMax-H3 y de los adaptadores de refinamiento de Open-H3-Regenerate-2K. La base se ha podado y cuantizado de forma mixta (W3A8 / W4A8) con SVDQuant, reduciendo las anchuras de la FFN a [8960, 14336]. El modelo opera como Stage-2 dentro de un pipeline de superresolucion: recibe latentes de Pass-1 ya reescalados y aplica un refinamiento de 3 pasos con un VAE rapido no causal de 24 capas (fast_h3_vae_noncausal_24l_bf16), que decodifica 1080p en unos 10,5 s frente a los 33,8 s del VAE estandar de 36 capas.

La innovacion principal es el control del ruido de arranque del refinamiento mediante perfiles de sigmas en regen_profiles.json. El perfil creative (t_start = 0,909375) reinyecta ruido de forma agresiva y distorsiona la rotulacion CJK; balanced (t_start = 0,50) y text_preserve (t_start = 0,30) reducen ese ruido y preservan la legibilidad de los letreros con el mismo coste de 3 pasos. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Superresolucion y refinamiento latente de video a 1080p y 2K (pipeline video-to-video).
- Preservacion de rotulacion en chino, japones e ingles (CJK text preservation) en escenas con texto en imagen.
- Seleccion de perfil de refinamiento mediante sigmas configurables: creative, balanced (por defecto recomendado) y text_preserve.
- Refinamiento en 3 pasos con VAE rapido de 24 capas para decodificacion acelerada.
- Integracion en ComfyUI mediante el plugin ComfyUI-OrbitX2V y el nodo OrbitX2VLoadH3UNET.
- Soporte de modo streaming con chunking para reducir el pico de VRAM (keep=32 a 1080p, keep=8 y window3 keep=36 a 2K).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de vision/video, no de lenguaje.

## Casos de uso

- Restauracion y reescalado de metraje con rotulacion: en escenas urbanas con letreros en chino o japones, el perfil text_preserve mantiene los trazos legibles mientras se sintetiza detalle de lluvia y textura, adecuado para postproduccion de contenido asiatico.
- Refinamiento de salidas de generacion de video: se usa como Stage-2 tras un Pass-1 de menor resolucion para llevar el resultado a 1080p o 2K con un coste de 3 pasos de refinamiento.
- Superresolucion de video para archivo y patrimonio: el ejemplo de validacion con ceramica sin esmaltar (raw unglazed stoneware clay) muestra su uso para recuperar microtextura en material de catalogo.
- Pipelines de ComfyUI en produccion: al integrarse mediante el workflow minimini_h3_regen2k_1080p_balanced.json, encaja en flujos de trabajo existentes de artistas tecnicos y estudios pequenos.
- Prototipado en GPU de consumo: con streaming y keep reducido, permite probar refinamiento 2K en tarjetas de 16 GiB, util para iteracion rapida sin clúster.
- Generacion de material de demostracion y comparativas: los perfiles de sigmas permiten producir variantes controladas (creative frente a balanced frente a text_preserve) para evaluar trade-offs de textura y fidelidad tipografica.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de tiempo y VRAM del autor, no benchmarks academicos estandar.

| Perfil | Sigmas (3 pasos) | VAE | Refinamiento + decodificacion 1080p (RTX 4090) | VRAM pico | Observacion de rotulacion |
|---|---|---|---|---|---|
| creative | [0,9094, 0,8571, 0,6667, 0,0] | Fast 24L | 176,26 s + 10,46 s (keep=50) / 175,76 s + 9,71 s (keep=32) | 14,38 GiB / 12,92 GiB | Distorsiona 居酒屋 / RAMEN |
| balanced | [0,50, 0,30, 0,12, 0,0] | Fast 24L | 176,04 s + 10,54 s (keep=50) | 18,07 GiB | Mantiene rotulacion CJK e ingles |
| text_preserve | [0,30, 0,18, 0,08, 0,0] | Fast 24L | 176,01 s + 10,54 s (keep=50) | 18,07 GiB | Mayor fidelidad de trazos |

En modo streaming, el pico de VRAM baja a 12,92 GiB (keep=32 a 1080p), 14,06 GiB (keep=8 a 2K) y 13,08 GiB (window3 keep=36 a 2K). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,07 GiB en modo residente completo (keep=50) a 1080p; entre 12,92 y 14,06 GiB en modo streaming segun resolucion y keep.
- GPU recomendadas: RTX 4090 para el modo residente medido; GPUs de 16 GiB como RTX 5060 Ti 16G funcionan con streaming y, en Stage-1 con Qwen3-VL 32B, requieren --reserve-vram 3.5 o --lowvram.
- Cabe en GPU de consumo: si, con streaming y keep reducido; el modo residente completo supera los 16 GiB.
- Despliegue: ComfyUI con el plugin ComfyUI-OrbitX2V y el runtime OrbitX2V v0.4.1 (pip install orbit-x2v[dense]); requiere comfy-kitchen >= 0.2.42 para w3a8_int8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: refinamiento de aproximadamente 176 s mas decodificacion de aproximadamente 10,5 s por clip a 1080p en RTX 4090; el VAE rapido de 24 capas decodifica en unos 10,5 s frente a 33,8 s del VAE estandar de 36 capas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-Regen2K | Refinamiento latente Stage-2 | 8,8 GiB | 1080p / 2K | MiniMax H3 Community License | Hugging Face y ModelScope |
| Open-H3-Regenerate-2K | Refinamiento Stage-2 (origen de adaptadores) | No disponible | 2K | No disponible | Hugging Face |
| MiniMax-H3 | Modelo base de generacion de video | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- El perfil creative distorsiona la rotulacion CJK (por ejemplo, RAMEN pasa a RARIEN); para escenas con texto debe usarse balanced o text_preserve.
- El modo residente completo a 1080p supera los 16 GiB de VRAM; en GPUs de consumo es obligatorio el streaming con keep reducido.
- Dependencia estricta de versiones: requiere OrbitX2V v0.4.1 y comfy-kitchen >= 0.2.42; versiones anteriores fallan con errores de formato de cuantizacion o de codebook.
- La licencia MiniMax H3 Community License Agreement incluye restricciones territoriales aplicables; debe revisarse LICENSE y NOTICE antes de uso comercial.
- Es un componente de un pipeline mayor: necesita modelos acompanantes (Qwen3-VL 32B, VAE de video y audio, upscaler latente) que no forman parte del repositorio.
- No se dispone de informacion sobre sesgos, tasas de alucinacion visual ni cobertura idiomatica mas alla de la preservacion de rotulacion CJK e ingles.
- El repositorio es reciente (creado en diciembre de 2026) y con pocas descargas (87) y ningun like, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Regen2K
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Regen2K
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Open-H3-Regenerate-2K: https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K
- Plugin ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Runtime OrbitX2V: pip install orbit-x2v[dense] (v0.4.1)
